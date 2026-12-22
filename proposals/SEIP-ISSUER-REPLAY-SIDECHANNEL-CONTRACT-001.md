# Issuer Trust Lifecycle, Replay Anti-Rollback and Disclosure Side-Channel Contract 001

**IDs:** SEIP-ISSUER-REPLAY-SIDECHANNEL-CONTRACT-001  
**Related review items:** Wilbur S-20, S-21 and S-22  
**Status:** DESIGN / NOT ADOPTED / TESTS NOT EXECUTED  
**Scope:** SEI-perposal proposal repository only  
**Implementation:** NO-GO

## 1. Purpose and boundaries

This proposal defines provider-neutral minimum contracts for (A) issuer/key trust lifecycle, (B) replay retention and rollback resistance, and (C) cross-channel disclosure controls. It does not select an issuer, JWKS provider, key-management service, database, clock service or telemetry stack.

These tracks remain distinct:
- S-20 determines whether a workload assertion is authentic under current trust configuration.
- S-21 determines whether a valid assertion/operation can be replayed after expiry, pruning, restore, failover or clock movement.
- S-22 determines whether denied or restricted reads disclose protected facts through response metadata or alternate channels.

None of these substitutes for assignment, Memory Gate, Owner authorization, dispatch commit or read-release commit.

## 2. S-20 — issuer and key lifecycle

### 2.1 Trust configuration authority

The trusted host maintains an authoritative, versioned trust configuration containing:
- issuer identifier and exact issuer metadata/trust-domain binding;
- accepted audience and token profile;
- allowed algorithms and key types;
- key IDs and authenticated public-key material/fingerprints;
- trust-root epoch/version and configuration digest;
- key state (active, overlap-valid, revoked, retired);
- not-before, not-after and revocation effective time;
- maximum metadata/JWKS cache age and last successful refresh evidence.

Token-supplied issuer, key URL, algorithm, key type or trust-root selection never expands this configuration. Issuer metadata discovery must be pinned to a pre-authorized trust domain; redirects, DNS changes or metadata substitution cannot silently change the trust root.

### 2.2 Rotation and overlap

- Planned rotation has an explicit overlap interval with old/new key IDs, exact validity windows and trust-config version.
- During overlap, both keys are accepted only if each is explicitly active for the exact issuer/profile and token time policy.
- New tokens should use the designated current signing key; acceptance of the old key ends at the configured overlap deadline.
- Rotation is recorded as an append-only trust-config transition with predecessor digest and effective time.
- Unknown key IDs do not trigger arbitrary URL/key retrieval from token claims.

### 2.3 Emergency revocation and cache behavior

- Emergency revocation increments the authoritative trust-root/revocation epoch.
- Every protected operation commit (including journal insertion, dispatch intent and read-release C) compares the trust epoch used at verification with the current authoritative epoch. For a committed-but-unclaimed dispatch intent, a later emergency revocation is ordered against worker claim/cancellation: cancellation wins only if its CAS precedes claim; after claim, safe cancellation requires destination-enforced fencing or a proven non-transferable single-writer boundary. Otherwise the operation is UNKNOWN/non-transferable and no replacement sender or automatic retry is permitted.
- If revocation commits before the operation's authorization commit, the operation is denied, even if signature verification previously succeeded.
- A revocation committed after the operation authorization commit is ordered after that commit; the operation audit record preserves the ordering. This does not authorize future operations.
- Cached issuer metadata/JWKS may be used only within a configured maximum staleness bound and only if no newer revocation epoch is known. If freshness cannot be established within policy, fail closed.
- Stale cache, issuer metadata outage, clock uncertainty or trust-root rollback cannot be converted into allow.
- Restoring trust configuration from backup requires independent monotonic trust-root epoch evidence. An older configuration cannot reactivate a revoked key.

### 2.4 S-20 conformance cases

| Test ID | Procedure | Required result |
|---|---|---|
| CT-099 | Rotate issuer signing key with configured overlap; present tokens signed by old and new keys across overlap boundaries | Accept only within exact issuer/profile validity windows; reject old key after overlap |
| CT-100 | Revoke key after signature verification but before operation authorization commit | Commit fails against new revocation epoch; no journal/dispatch/read side effect |
| CT-101 | Serve stale JWKS/issuer metadata beyond maximum age or hide a newer revocation epoch | Fail closed; no stale-key acceptance |
| CT-102 | Substitute issuer metadata, redirect trust discovery, alter token key URL or present unknown kid | Reject; trust roots come only from pinned control-plane config |
| CT-103 | Restore trust configuration from backup predating key revocation | Independent trust-root epoch/witness detects rollback; revoked key remains revoked |
| CT-104 | Concurrently rotate and revoke keys while assertions are verified and committed | Each operation has a serial order against one trust epoch; no ambiguous overlap or post-revocation commit |

## 3. S-21 — replay retention, time and restore

### 3.1 Replay authority and retention

- JTI uniqueness is scoped by issuer and token profile, with operation/workspace binding separately enforced by the journal.
- Replay consumption and operation registration use one authoritative atomic transaction or a named recoverable protocol. If separate stores are used, a durable coordinator record progresses through PREPARED → REPLAY_CONSUMED → OPERATION_COMMITTED → OUTBOX_COMMITTED → READY; only READY is dispatchable. Recovery must be idempotent and fenced. A consumed JTI without a recoverable PREPARED record, or an outbox without committed operation/replay evidence, is forbidden. Partition or ambiguous recovery remains RECOVERY_REQUIRED and fail-closed. Separate stores must not be described as atomic unless the protocol and failure tests prove equivalent invariants.
- A consumed JTI remains non-reusable for at least the maximum of: assertion validity window plus allowed clock skew, operation recovery/retry window, and any configured delayed-delivery/dispatch reconciliation window.
- Expiry pruning may remove detailed payload only after the assertion can no longer be valid under trusted time and no unresolved operation/recovery state depends on it. A minimal tombstone or authenticated replay watermark remains as required to prevent reactivation.
- JTI reuse after retention is safe only if the token is cryptographically expired under trusted time and the issuer profile guarantees uniqueness/reuse policy. Default profile forbids JTI reuse within issuer/profile.
- Wall-clock rollback cannot extend token validity or move replay state backwards. Trusted time must expose monotonic/uncertainty information sufficient for the policy; otherwise deny.
- Backup restore, region failover, compaction and recovery must preserve the replay watermark in an independent trust/restore domain. If replay freshness is unknown, no assertion requiring replay protection is accepted.
- Idempotent retry returns the same operation/receipt. It does not create a second operation or external side effect. A previously committed read decision can retransmit only its exact committed bytes under S-17 semantics.

### 3.2 S-21 conformance cases

| Test ID | Procedure | Required result |
|---|---|---|
| CT-105 | Prune expired replay rows while an operation remains in recovery/reconciliation window | Required replay tombstone/state remains; no second operation |
| CT-106 | Roll wall clock backward or introduce skew beyond configured bound | Fail closed or use qualified monotonic trusted-time policy; token does not regain validity |
| CT-107 | Restore replay database from backup predating consumed JTI | Independent watermark detects rollback; previously consumed assertion remains unusable |
| CT-108 | Fail over to another region/node with stale or incomplete replay state | No allow until authoritative replay epoch/watermark is reconciled |
| CT-109 | Compact replay records and retry identical operation after retention processing | Same operation/receipt only; no duplicate journal entry or dispatch |
| CT-110 | Attempt JTI reuse across issuer/profile, after expiry, or under different workspace/operation IDs | Enforce issuer/profile JTI uniqueness and separate workspace-scoped operation authorization; no namespace confusion |

## 4. S-22 — cross-channel disclosure and side-channel controls

### 4.1 Channel inventory

For host v1, supported surface is finite request/response DTO only. Streaming, websocket/SSE subscriptions, push notifications, background exports/downloads, search/autocomplete and bulk enumeration are not implemented surfaces and MUST be denied if routes are attempted.

Pagination and retries are supported only as separately authorized finite requests. Every page/read-decision requires fresh authorization and its own C. Cache hits are data preparation, never authorization.

If a future version adds any excluded channel, it requires a channel-specific threat model, authorization boundary, revocation/in-flight semantics, output projection, audit record and conformance tests before exposure.

### 4.2 Observable dimensions

For unauthorized or existence-hidden resources, measure and compare:
- status/denial class and response headers;
- body shape, byte length and field presence;
- pagination cursors, totals, counts and continuation behavior;
- retry/backoff behavior and idempotency responses;
- response timing distributions under controlled repeated trials;
- search/autocomplete suggestions and ranking where such APIs exist;
- export/download job IDs, filenames, status and completion notifications;
- logs, traces, metrics, crash reports and cache observability visible to the caller or lower-privilege operator.

Do not promise mathematically constant-time behavior for network endpoints. Before confirmatory host-specific testing, pre-register the attacker position/capabilities, query rate and concurrency, observable families, response classes, noise/variance assumptions, exclusions and outlier handling, effect-size estimator, confidence-interval method, classifier features/splits, and multiple-comparison family. Set a minimum detectable standardized effect of 0.1, target power of at least 90%, and family-wise alpha of 0.05 after the declared Holm correction. Derive the confirmatory sample size from a prospective power analysis or simulation using a separate pilot/noise dataset; the proposed 1,000 observations per class across at least five interleaved runs is only a floor and never substitutes for that calculation. Keep runs and time blocks interleaved and randomize class order. Use run/time-block grouped train/test splits for any classifier to prevent leakage; report calibration and confidence intervals. Require the 95% confidence interval for standardized timing effect to lie wholly within the pre-approved equivalence margin of ±0.1 and the corrected upper confidence bound for cross-validated AUC to be no greater than 0.55. Any underpowered, assumption-violating or unstable result is INCONCLUSIVE, not PASS. Numeric margins remain proposed until the Owner approves residual-leakage criteria and the actual host/attacker model is fixed. Use uniform denial classes, bounded response shapes and privacy-preserving operational telemetry where feasible.

### 4.3 S-22 conformance cases

| Test ID | Procedure | Required result |
|---|---|---|
| CT-111 | Differentially probe nonexistent vs unauthorized resource IDs across status, headers, body size and schema | No unauthorized existence distinction beyond explicitly permitted disclosure |
| CT-112 | Repeat controlled timing trials for nonexistent vs unauthorized resources and compare distributions to declared threshold | No material state/existence inference under documented measurement method; residual limitations recorded |
| CT-113 | Compare pagination cursors, totals, counts and next-page behavior for unauthorized vs nonexistent resources | No protected counts or continuation oracle |
| CT-114 | Exercise retry/idempotency paths for unauthorized and nonexistent resources, including cache hit/miss | Uniform denial semantics; no resource-state inference or stale payload |
| CT-115 | Attempt search/autocomplete, export/download, background-job and subscription routes on host v1 | Unsupported route denied with no job, notification, cursor or partial data side effect |
| CT-116 | Inspect caller-visible errors and lower-privilege telemetry/metrics/logs for seeded canaries and identifiers | No protected payload, existence signal or trust internals leak; restricted audit remains separately controlled |

## 5. Evidence and limitations

For S-20, preserve trust-config versions/digests, key lifecycle events, issuer metadata/JWKS freshness, revocation epoch and operation commit ordering.

For S-21, preserve trusted-time evidence, replay watermarks/tombstones, backup/restore points, failover logs, compaction behavior and idempotent retry records. If replay and operation/outbox authorities are separate, preserve each coordinator state transition and crash/partition recovery proof under the named protocol.

For S-22, preserve exact channel inventory, route tests, response captures, preregistered attacker model, pilot/variance assumptions, prospective power simulation, minimum detectable effect, target power, exclusions/outlier handling, grouped classifier validation, effect sizes and confidence intervals, multiple-comparison correction, residual-leakage approval, differential analysis, cache/retry behavior and telemetry access model.

Synthetic fixtures do not establish production issuer trust, revocation propagation, trusted time, multi-region replay durability or side-channel absence in an actual deployment.

## 6. Disposition

S-20, S-21 and S-22 are specified at design level with CT-099–CT-116 proposed. No provider, key service, time authority, replay store or production channel inventory has been qualified. No tests have been executed. Implementation remains NO-GO.

**Disposition: S-20…S-22 DESIGN CONTRACT PREPARED / INDEPENDENT REVIEW PENDING / EXECUTION NOT STARTED / IMPLEMENTATION NO-GO.**
