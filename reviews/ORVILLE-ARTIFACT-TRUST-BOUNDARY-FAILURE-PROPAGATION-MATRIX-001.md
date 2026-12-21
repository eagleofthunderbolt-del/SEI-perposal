# Orville Trust-Boundary and Failure-Propagation Matrix — Artifact Attestation

**Task context:** SEI issue #7 / SEIP-RESTART-001  
**Prepared:** 2026-12-22  
**Status:** DESIGN-ONLY / NOT ADOPTED  
**Canonical SEI:** read-only  
**Implementation, tests and runtime verification:** NOT PERFORMED.

## 1. Purpose and limits

This matrix complements:
- `ORVILLE-HANDOFF-ARTIFACT-IDENTITY-VERIFICATION-AUDIT-001.md`
- `ORVILLE-ARTIFACT-ATTESTATION-TOCTOU-THREAT-MODEL-001.md`
- `SEIP-ARTIFACT-RESOLVER-ATTESTOR-INTERFACE-CONTRACT-001.md`
- `ORVILLE-ARTIFACT-ATTESTATION-WORKFLOW-INTEGRATION-MAP-001.md`

The source-level observations remain limited to canonical SEI draft PR #4 at exact head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`, which was unmerged. The observed EventStore accepts a caller artifact reference/digest and delegates Stage 1 checking to an injected callback; the inspected fake callback checks fields rather than resolving and hashing artifact bytes. This is not proof of deployed production behavior.

This document is an analysis aid, not a claim that the listed trust providers or enforcement points exist.

## 2. Boundary inventory

| Boundary | Data entering | Required trusted source | Validator / enforcement owner | Bypass or confusion risk | Failure propagation |
|---|---|---|---|---|---|
| B0 Task/Gate context | principal, Task ID, role, snapshot, Gate result | authenticated workflow host / authority | protected-action dispatcher | caller self-asserts identity or role; stale task snapshot; Gate result replay | block gated action; no fallback to user GitHub credential |
| B1 Artifact origin | provider, namespace, locator | configured provider trust roots and origin allowlist | ArtifactResolver | lookalike origin, redirect, mutable branch/tag, cross-repository substitution | reject unresolved/untrusted/ambiguous origin |
| B2 Content completeness | file inventory, submodules, LFS, generated/external inputs | provider plus versioned inclusion policy | resolver/manifest verifier | omitted files, inaccessible objects silently skipped, pointer mistaken for content | reject incomplete required content; explicit approved exclusion only |
| B3 Digest computation | bytes, manifest, algorithm/domain | resolver-controlled canonicalization implementation | resolver | caller-supplied digest accepted; inconsistent archive normalization; digest domain confusion | recompute; mismatch or unsupported domain blocks |
| B4 Attestation issuance | resolved object, Task/Handoff/role binding | trusted issuer identity and key/channel custody | ArtifactAttestor issuer | caller chooses issuer/key; arbitrary claim signing; key compromise | no attestation; alert/audit issuer failure without exposing secrets |
| B5 Attestation verification | attestation, expected binding, nonce, revocation state | trusted issuer registry, replay store, clock source | verifier at each protected consumer boundary | signature verified but task binding ignored; replay across Handoff; expiry check skipped | reject and do not advance workflow state |
| B6 Handoff persistence | immutable IDs, attestation ID, expected state/version | EventStore transaction and trusted host context | Handoff command handler | persist reference only; task-only current-Handoff lookup; race with replacement | conditional write fails; no partially accepted Handoff |
| B7 Stage 1 packet generation | attested artifact handle, packet config | verified attestation and pinned content | Stage 1 packet service | callback merely checks fields; packet generated from a second checkout; wrong task packet | packet creation aborts; no Stage 1 record |
| B8 Reviewer access | packet and artifact view | authenticated Reviewer principal and artifact-scoped authorization | Reviewer workspace / read API | mutable locator reopened; packet identity hidden; cache leaks content | deny access or serve only pinned read-only object; no review progression |
| B9 Verification execution | artifact, test suite, environment, commands | trusted runner identity/configuration | runner and result collector | stale output; wrong commit; mutable dependency; environment drift | mark evidence invalid; Stage 2 blocked |
| B10 Stage 2 decision | Handoff, attestation, packet, outputs, review | trusted decision service and exact lineage | Stage 2 command handler | PASS values detached from evidence; only partial lineage comparison | reject transition; preserve diagnostic reason |
| B11 Read/cache/export | task, review, artifact IDs, authorization scope | current state and authorization source | projection/cache/export service | stale PASS inheritance; cache key omits artifact identity or principal scope | invalidate/deny; never imply old acceptance applies to new artifact |
| B12 Replacement/revocation | new artifact, revocation request, reason | Owner policy and trusted issuer | lifecycle service | mutate old attestation; revoke without clear semantics; race with decision | append immutable event; conditional ordering; apply explicit policy |

## 3. Failure-propagation rules

The following rules apply across all boundaries:

1. **No fail-open fallback.** Timeout, malformed response, missing trust configuration, unavailable provider, signature error, database error or uncertain completeness must not advance a protected workflow transition.
2. **No silent identity substitution.** A retry must retain the exact Task ID, Handoff ID, attestation ID, immutable artifact ID and expected state/version. It must not resolve “latest” by Task ID.
3. **No unbound PASS.** A validation result must be consumed by the operation it authorizes and persisted with the exact immutable binding. A boolean detached from its evidence is not an attestation.
4. **No partial success ambiguity.** External resolution/attestation and local persistence are separate failure domains. Use immutable content pinning, idempotency keys and conditional writes; on uncertain commit outcome, read back the exact operation ID before retrying.
5. **No trust by proximity.** Same process, repository, account or database does not establish independent identity or trusted authority.
6. **No cross-scope replay.** Nonces/assertion IDs and expected bindings must prevent reuse across Task, Handoff, artifact role, environment and workflow stage.
7. **No acceptance inheritance.** Replacement artifact creates a new lineage. Historical review records remain historically scoped.
8. **No secret leakage.** Errors and audit records must not expose signing keys, credentials, private artifact bytes or unauthorized Reviewer content.
9. **Fail closed without destroying evidence.** Rejected attempts should retain bounded, non-secret diagnostic provenance so the cause can be audited without advancing the workflow.
10. **Recovery is explicit.** Reconciliation after a timeout or crash must distinguish not-started, completed, rejected and unknown outcomes; unknown is not success.

## 4. Failure matrix

| Failure class | Detection | Required state outcome | Recovery condition |
|---|---|---|---|
| Workflow identity unavailable | host authentication/context lookup fails | gated action BLOCKED | trusted context restored and fresh Gate validation |
| Task/role mismatch | expected binding differs from authenticated context | REJECTED; no mutation | authoritative reassignment and fresh task context |
| Provider unavailable | resolver cannot establish origin/object | Handoff not accepted | retry same immutable request after provider recovery |
| Mutable-only reference | resolution yields no immutable identity | REJECTED | supply resolvable immutable object or create immutable snapshot |
| Incomplete content | required file/object missing | REJECTED | restore missing content or obtain explicit policy-approved exclusion |
| Digest mismatch | recomputation differs from declared/attested value | REJECTED and security event | resolve and attest correct bytes as a new operation |
| Issuer/key untrusted | trust-root or signature validation fails | REJECTED | trusted key configuration restored; issue fresh attestation |
| Replay or binding mismatch | nonce/Task/Handoff/role mismatch | REJECTED | create a new correctly bound attestation |
| Revoked/expired attestation | lifecycle state invalid at decision time | block new protected use per policy | fresh attestation or explicit Owner policy decision |
| Stage 1 callback weak/unavailable | callback does not prove exact content binding or times out | no Stage 1 progression | deploy conforming verifier and verify exact artifact |
| Reviewer content mismatch | consumer digest differs from attestation | deny content; invalidate packet attempt | reopen pinned content and regenerate packet |
| Runner provenance mismatch | artifact/test-suite/environment mismatch | verification evidence INVALID | rerun against exact pinned inputs |
| Concurrent replacement | expected state/version changed | stale operation rejected | caller re-reads authoritative state and submits new operation |
| Stage 2 lineage mismatch | packet or outputs bind to different artifact | no acceptance | regenerate missing/mismatched evidence for correct lineage |
| Cache/projection stale | projection identity/version differs from current request | invalidate or deny response | rebuild from authoritative state under correct scope |
| Unknown commit outcome | timeout after external/local write | state UNKNOWN; no blind retry | idempotent read-back/reconciliation by operation ID |

## 5. Separation of duties and independence

- Artifact resolver, attestation issuer, workflow state writer, Reviewer and verification runner are logically distinct trust roles.
- Logical separation does not prove independent control if all components share one compromised host, credential or administrator.
- A Reviewer must not be able to alter the artifact after attestation or choose the artifact identity that the attestation validates.
- A resolver must not self-authorize the task or decide that its own issuer key is trusted.
- A Stage 2 writer must validate evidence lineage rather than trust a Reviewer-supplied PASS string.
- The connected GitHub account authenticates repository actions as the account owner; it does not establish an Orville/Wilbur runtime principal.
- No independent Wilbur runtime or review is established in this project session.

## 6. Atomicity and recovery design constraints

1. Resolve and pin immutable content before Handoff persistence.
2. Use a unique operation/idempotency ID across external resolver and local EventStore operations.
3. Persist attestation ID and exact immutable identity in the same local transaction as the Handoff state transition.
4. If commit response is lost, query by operation ID and compare exact binding before retry.
5. Use compare-and-swap on expected state/version for Handoff, Stage 1 and Stage 2.
6. Revalidate attestation and content at every consumer boundary; do not assume earlier validation remains sufficient after revocation or policy change.
7. Store verification output provenance immutably and bind it to exact artifact and test-suite revisions.
8. Treat an unresolved distributed outcome as UNKNOWN and block progression until reconciled.

## 7. Priority assessment

**P0 — before any implementation**
- Identify actual workflow host and trusted identity/task/Gate provider.
- Identify artifact provider and immutable object semantics.
- Identify attestation issuer and key custody.
- Identify the Stage 1 and Stage 2 enforcement points.

**P1 — before accepting a Handoff**
- Define complete manifest policy and digest domains.
- Define attestation binding, replay and revocation semantics.
- Define atomic/idempotent persistence and read-back.

**P2 — before Reviewer/Stage 2 use**
- Bind Reviewer packet and verification outputs to the same artifact lineage.
- Enforce cache/read/export scoping and no acceptance inheritance.
- Establish independent verification and test evidence.

The ordering is deliberate: implementing P1/P2 before P0 would create interfaces with no trusted authority behind them.

## 8. Open decisions

1. Which actual host supplies authenticated principal, task assignment, role and Memory Gate result?
2. Which protected-action dispatcher enforces those values?
3. Which artifact providers are in scope, and what are their immutable identity guarantees?
4. Who operates the attestation issuer and its trust/key lifecycle?
5. What content must the manifest include, especially submodules, LFS, generated files and external dependencies?
6. What digest domains and canonicalization versions are approved?
7. Which service creates Stage 1 packets and which Reviewer interface consumes them?
8. Which runner produces verification evidence and how is its environment authenticated?
9. Which service owns Stage 2 decisions and read/cache/export projections?
10. What revocation, expiry and historical visibility policy does the Owner adopt?

## 9. Status and activity boundary

- Design-only matrix; not adopted policy, implementation or authorization.
- No code, tests, builds, migrations or live integrations performed.
- No external messages or review requests.
- No independent Wilbur review claimed.
- Memory Gate remains BLOCKED for gated engineering.
- Only SEI-perposal is authorized for this work; canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
