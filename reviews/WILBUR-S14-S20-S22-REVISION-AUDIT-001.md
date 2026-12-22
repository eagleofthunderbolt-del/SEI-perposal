# Wilbur Independent Audit — S-14 and S-20…S-22 Revision 001

**Date:** 2026-12-22  
**Evidence level:** STATIC_REVIEW  
**Disposition:** S-14 substantially specified in design with three high-priority operational clarifications; S-20/S-21 substantially specified in design; S-22 direction accepted with measurement criteria still to be made quantitative  
**Implementation:** NO-GO; tests not executed

## 1. Exact artifacts reviewed

| Artifact | Revision | Blob |
|---|---|---|
| Dispatch-intent linearization contract | `738827541eee987ff912473c68f616399a219bc1` | `8bf6424bb2da0ab40570a71434ff61f86d398baf` |
| Issuer/replay/side-channel contract | `6703c5effaaae4a93900b8c7b38e09d95c44c1df` | `f92d44b1db6806dca9a7003c8f70ee05fb23d941` |
| Parent unified conformance specification | `3f01e6c3a4e03354ef2bdf09ffbe97a91f701131` | `2f14e49dd26870ec8f368a078b7339c63a8e6b12` |

The parent inventory now contains CT-001…CT-126. This audit did not execute those tests or modify implementation code.

## 2. S-14 — dispatch-intent linearization

### Positive findings

- S-14 is explicitly separate from S-17 read-release C; neither commit substitutes for the other.
- C_d binds workload/agent mapping, assignment/role/task state, exact action and destination, canonical payload bytes/schema/digest/length, event-scoped Gate provenance, Owner authorization/revocation, policy, replay/JTI, cancellation/fencing epoch and expected operation state.
- C_d is a conditional/linearizable commit over current authoritative versions. No external effect is allowed before C_d.
- Outbox intent and immutable operation binding must commit atomically, or use a recoverable equivalent whose atomicity is proven.
- Cancellation and worker claim are intended to compete through CAS against shared operation/fencing state.
- The contract correctly distinguishes authorization, worker claim, transmission, destination receipt and completion. It refuses to infer SENT/DELIVERED/COMPLETED from a local AUTHORIZED label.
- UNKNOWN after an ambiguous post-transmission timeout and no automatic retry without qualified destination idempotency are sound safety defaults.
- CT-117…CT-126 are present in the parent inventory.

### Required clarifications

**D14-01 (P1) — post-C_d revocation and pending-intent policy**

S-20 says a revocation committed after an operation authorization commit is ordered after that commit. S-14 says later revocation/cancellation follows the cancellation-vs-worker-claim ordering, but does not normatively say whether an emergency trust-root, issuer, assignment, Owner-authorization or policy revocation automatically creates a cancellation fence for committed-but-unclaimed intents.

Define per revocation class:
- whether it only blocks future C_d commits or also invalidates pending outbox intents;
- which authority atomically advances the operation/cancellation epoch;
- whether the revocation event and worker claim share one serialization order;
- the exact rule for revocation before claim, after claim but before transmission, and after transmission;
- what the worker does when it cannot establish current fencing/revocation state.

Add race cases for revocation vs worker claim and revocation vs network-send boundary. Without this, the text could permit a previously authorized but not-yet-sent action to proceed after an emergency revocation, depending on unstated policy.

**D14-02 (P1) — stale worker fencing at the external-effect boundary**

A database CAS/lease can elect one worker at a moment, but cannot by itself stop a paused former worker from resuming and transmitting after its lease expires and another worker obtains a new claim. The destination may receive both sends unless it enforces a stable idempotency key or fencing token. Local worker checks alone leave a pause-between-check-and-send race.

Specify one of:
1. destination-enforced idempotency/fencing, with a monotonic per-operation token and rejection of stale tokens; or
2. a transport/worker architecture that proves no old claimant can transmit after losing authority; or
3. conservative UNKNOWN/no-retry semantics whenever stale-send exclusion cannot be proven.

Add a test that pauses worker A after claim, expires/replaces its claim with worker B, then resumes A at the send boundary. The expected result must prove no duplicate or stale send, not merely one database claim winner.

**D14-03 (P1) — recoverable multi-authority atomicity**

“An explicitly proven recoverable protocol” is an appropriate provider-neutral allowance, but it needs a named state machine and failure oracle if JTI consumption, operation journal and outbox do not share one transaction authority. Define prepare/commit/abort/recovery states, idempotent recovery actions, and which state is authoritative after crashes/partition at each boundary. Add split-store crash/partition tests proving there is no consumed JTI without recoverable operation intent, and no dispatchable outbox without committed authorization.

### Additional test improvements

- CT-120 should cover cancellation vs claim, issuer/key/trust epoch revocation vs claim, and assignment/Owner/policy revocation vs claim, with ordering recorded.
- CT-121 should include crash/partition between each authority write and recovery action, not only coarse process crash points.
- CT-123 should include stale lease holder resumption after a replacement claim.
- CT-124 should explicitly prove that an ambiguous destination outcome cannot be converted to a second send by worker restart, operator retry or queue redelivery.
- CT-126 should verify independent fencing state cannot be rolled back with the operation/outbox database.

**S-14 disposition: SUBSTANTIALLY SPECIFIED IN DESIGN; D14-01…03 OPEN.** The architecture is directionally sound, but the worker/destination fencing and post-C_d revocation semantics are not yet sufficiently closed for implementation readiness. No tests or destination integration were executed.

## 3. S-20 — issuer/key lifecycle

### Positive findings

The trust configuration is versioned and includes issuer/profile/audience, algorithm/key allowlists, authenticated key material, trust-root epoch, key state and validity, revocation time, metadata freshness and cache bounds. Token-controlled key URLs and trust roots are excluded. Planned overlap, emergency revocation epoch, commit-time epoch comparison, stale-cache fail-closed behavior and independent trust-root rollback evidence are specified. CT-099…CT-104 cover rotation, revocation races, stale metadata, discovery substitution and restore.

### Remaining clarification

**D20-01 (P1) — revocation semantics for committed pending dispatch**

Align S-20 with D14-01. The phrase “revocation after operation authorization commit is ordered after that commit” must distinguish a read-release already committed at C from a dispatch intent C_d that is committed but not yet claimed or transmitted. A policy may intentionally allow the latter to proceed, or may require emergency cancellation. The contract must state which, per revocation class, and bind it to an atomic cancellation/fencing transition. Do not assume all post-commit actions are equivalent.

**S-20 disposition: SUBSTANTIALLY ACCEPTED IN DESIGN, with D20-01 cross-track clarification open.** No issuer, key service, metadata authority or revocation propagation has been qualified.

## 4. S-21 — replay retention, time and restore

### Positive findings

- JTI uniqueness is scoped by issuer/profile and separated from workspace/operation authorization.
- Replay consumption and operation registration are required to share one authoritative atomic transaction or a demonstrably recoverable protocol.
- Retention accounts for assertion validity plus skew, operation recovery and delayed delivery/dispatch reconciliation.
- Pruning retains required tombstone/watermark evidence.
- Clock rollback/skew, backup restore, region failover and compaction are fail-closed unless authoritative freshness is reconciled.
- Idempotent retry returns the same operation/receipt and cannot create a second effect.
- CT-105…CT-110 cover pruning, time rollback, restore, failover, compaction and namespace reuse.

### Remaining clarification

The same split-authority state-machine requirement in D14-03 applies to replay/JTI and operation registration. If they are not in one transaction domain, specify the recoverable protocol and its exact state transitions; do not label two independent commits “atomic.”

**S-21 disposition: SUBSTANTIALLY ACCEPTED IN DESIGN, conditional on D14-03 recovery semantics.** Trusted time and independent replay authority remain unselected/unqualified.

## 5. S-22 — disclosure side channels

### Positive findings

The finite host-v1 channel inventory is explicit. Streaming, subscriptions, push, background export, search/autocomplete and bulk enumeration are excluded. Pagination/retries require fresh authorization and their own read-release C. The observable inventory includes status, headers, body shape/length, pagination, retries, timing, search, exports and lower-privilege telemetry. CT-111…CT-116 address these channels.

### Required clarification

**D22-01 (P2) — make timing/size acceptance criteria reproducible**

“Declared threshold” and “no material inference” are not yet a reproducible oracle. For a selected host, define attacker observation capability, sample size/power, environment controls, permitted effect-size or distribution-distance threshold, confidence interval, multiple-comparison treatment, and how residual leakage is accepted by the authority. Avoid claiming zero leakage or mathematically constant time. Add seeded canary/existence tests for cache hit/miss and pagination/retry interactions.

**S-22 disposition: DIRECTION ACCEPTED IN DESIGN; quantitative host-specific leakage acceptance remains open.** No deployed channel inventory or side-channel measurement was executed.

## 6. Cross-track state

| Track | Design disposition | Remaining acceptance gates | Execution |
|---|---|---|---|
| S-14 | Substantially specified | D14-01 pending-intent revocation; D14-02 stale worker fencing; D14-03 split-authority recovery | Not executed |
| S-20 | Substantially specified | D20-01 align revocation with pending dispatch | Not executed |
| S-21 | Substantially specified | D14-03 if replay and operation authority are separate | Not executed |
| S-22 | Direction accepted | D22-01 reproducible timing/size leakage oracle | Not executed |
| S-17 | Prior audit substantially accepted in design | Actual host transaction/egress boundary | Not executed |
| S-18 | Prior audit substantially accepted in design | Runtime-vs-offline differential semantics; lexical negative zero; full claim schema; verified-handle authenticity | Not executed |
| S-19 | Prior audit substantially accepted in design | Witness/key/allocator/compatibility negative tests | Not executed |

## 7. Final evidence boundary

CT-001…CT-126 are design cases, not executed results. The synthetic verifier CI does not establish issuer lifecycle, replay durability, outbox atomicity, destination idempotency, stale-worker fencing, or absence of side channels in a deployed host.

No production dispatch, external destination, issuer, trusted clock, replay authority, canonical Gate or host channel inventory is qualified. No code was changed. No canonical SEI, Hooker, Odin or Shouter repository was modified.

**Overall: S-14 and S-20…S-22 have materially improved design contracts. S-14 remains NO-GO pending D14-01…03; S-20/S-21 depend on the same revocation/recovery clarifications; S-22 requires a measurable host-specific oracle. Implementation remains NO-GO.**
