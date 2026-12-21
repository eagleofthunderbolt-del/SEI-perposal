# Orville Review: Candidate and Task Read-Isolation Challenge

**Review ID:** SEIP-REVIEW-READ-ISOLATION-002  
**Status:** Source review complete; policy and host boundary unresolved  
**Reviewer attribution:** Orville (ChatGPT operating in this project)  
**Canonical source:** SEI draft PR #4, exact head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Scope:** Static inspection only. No tests executed. Canonical SEI remains read-only.

## Executive disposition

The source-level API gap is confirmed. The stronger claim that this is an exploitable agent-facing disclosure is **not established**.

The EventStore explicitly describes itself as a single-host SQLite reference, not an application authentication system. Its public Python getters are unscoped, and several write methods return aggregate records through those getters. This is a real boundary hazard if the EventStore is exposed directly to agents. The frozen repository does not establish such an agent-facing caller or host adapter.

Therefore:

- **A — Candidate assessment isolation:** QUALIFY. Unscoped getter and mutation-response exposure are confirmed in the reference API. Whether pre-submission confidentiality is required by adopted policy remains unresolved.
- **B — Stage 1/task read isolation:** QUALIFY. Unscoped task, handoff, review and event reads are confirmed. The Stage 1 verifier protects a write transition, not these read methods. Actual external host enforcement remains unknown.
- **C — Handoff artifact integrity:** QUALIFY. The EventStore stores a caller-supplied reference and digest; its Stage 1 callback receives both and could verify them. The repository does not show a concrete resolver/recomputation integration. The standalone review-packet utility does not close that gap by itself.
- **D — Shouter command grammar:** NOT REVIEWED IN THIS REPORT. Requires a separate exact-current-parser and test-source inspection; no compatibility conclusion is made here.

## Exact source observations

All references below are to canonical PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

### A. Candidate getter and mutation return values

1. `hei_core/event_store.py:1-5` explicitly calls the module a single-host SQLite reference and says it is not a distributed authority or application authentication system.
2. `hei_core/event_store.py:385-442`:
   - `assess_candidate()` authenticates the supplied ActorContext and checks membership in the Candidate's recorded pair (lines 389-409).
   - It records the assessment and emits an event containing recommendation, rationale and evidence references (lines 410-440).
   - After commit it returns `self.get_candidate(candidate_id)` (line 442).
3. `hei_core/event_store.py:1124-1140`:
   - `get_candidate(candidate_id)` takes no ActorContext.
   - It returns the Candidate's full assessment and priority-assessment collections (lines 1134-1139).
4. The same aggregate-return pattern appears at `add_candidate_evidence()` (line 472) and `record_priority_assessment()` (line 507).

This confirms a direct-call disclosure path in the reference API: an authorized pair member invoking a mutation receives the aggregate containing all recorded assessments. It does **not** prove the host sends that aggregate to an agent. The host may discard the return value or serialize a restricted receipt.

### B. Task, handoff, review and event getters

At the same exact source head:

- `get_task_block()`: `event_store.py:1083-1091`, no actor context.
- `get_task_recovery()`: `event_store.py:1093-1101`, no actor context.
- `get_handoff()`: `event_store.py:1103-1111`, no actor context.
- `get_review()`: `event_store.py:1113-1122`, no actor context.
- `get_task()`: `event_store.py:1142-1172`, no actor context; returns assignment, handoffs, blocks, recoveries and reviews.
- `list_events()`: `event_store.py:1174-1181`, no actor context; with `entity_id=None`, returns the complete event table.

The Stage 1 path is materially different from these getters. `record_stage1_review()` authenticates the Reviewer, checks assignment, and calls the injected `stage1_access_verifier` with task/handoff/reviewer, packet and artifact identifiers (lines 848-897). That callback can enforce platform isolation for the Stage 1 write. It does not automatically impose read authorization on `get_task()`, `get_handoff()`, `get_review()` or `list_events()`.

### C. Test coverage observed

Test file: `tests/test_event_store.py`, blob `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`.

- Candidate bilateral transition test: lines 121-140.
- Candidate disagreement/status tests: lines 144-155 and nearby.
- Event append-only/audit test: lines 373-387.
- Stage 1 successful workflow and task status test: lines 523-557.
- Stage 1 role rejection: lines 559-575.
- Stage 1 fail-closed when no host verifier is configured: lines 578-590.

These tests exercise state transitions, actor checks on writes, event append-only behavior and the injected Stage 1 verifier. In the inspected sections, they do not assert that one assessor cannot read the other's pre-submission rationale, that mutation return values are redacted, or that unassigned/wrong-task callers are denied by getter APIs. This is a bounded assertion-level observation, not a claim that no indirect assertion exists anywhere in the test suite.

The harness's Stage 1 callback at `tests/test_event_store.py:35-41` only checks truthiness of attestation fields. It is a test double, not evidence of production platform ACL enforcement.

## Counterevidence and alternative explanation

The strongest counterevidence is the module's own boundary statement at lines 1-5: this is a single-host reference store, not an application authentication system. The constructor requires an identity verifier and accepts a Stage 1 host verifier, while workflow deployment may be expected to place an authenticated facade in front of this store.

That architecture is plausible, but no such facade/caller is demonstrated in the frozen repository tree. Consequently the accurate classification is:

**Confirmed unscoped reference-store API; external exposure and policy violation unresolved.**

For Candidate visibility in particular, the workflow contract evidence previously inspected requires separate assessments and explicit agreement, but does not clearly state that each assessment and rationale must remain confidential from the counterpart until both submit. An Owner policy decision is required before treating pre-submission secrecy as a mandatory invariant.

## Minimal acceptance tests for a future host boundary

These are proposed tests, not executed tests and not an implementation authorization.

1. **Mutation response redaction:** after Agent A submits, the serialized response returned to Agent A and any event/outbox payload must not disclose fields restricted by the adopted visibility policy.
2. **Cross-assessor pre-release read:** Agent B cannot obtain Agent A's restricted assessment/rationale through Candidate getter, mutation response, event list, logs, exception payloads or alternate route before the policy's release condition.
3. **Wrong-task and unassigned reads:** a principal not assigned to a task cannot read its task, handoff, review, block/recovery or event records through the host-facing API.
4. **Stage 1 blind read:** the Reviewer receives only the sanitized packet and permitted metadata; Implementer identity, private reasoning and prohibited history remain inaccessible through every host route, not merely the Stage 1 write callback.
5. **Raw-store containment:** prove that agent-facing runtime code cannot obtain a raw EventStore handle or invoke unscoped getters directly.
6. **Authorized internal access:** trusted internal post-write state transitions continue to work without exposing an undocumented bypass to agent-facing code.
7. **Event-list default:** unauthenticated `list_events(None)` is not reachable from an agent-facing route; filtered event reads enforce the same policy as record reads.
8. **Policy-specific Candidate release:** tests encode the Owner-selected visibility rule. Do not hard-code private-until-bilateral-release unless that rule is adopted.

## Priority assessment

| Candidate | Source confidence | Impact if directly exposed | Fixability | Current disposition |
|---|---|---|---|---|
| Candidate read/response isolation | High for API behavior; low for external exposure | Potential premature disclosure of counterpart assessment | Moderate; depends on policy and host boundary | Continue policy/host investigation |
| Stage 1/task read isolation | High for unscoped getter behavior; low for external exposure | Potential disclosure of assignment, handoff, review and blind-stage data | Moderate; requires complete host-route inventory | Keep as distinct residual |
| Artifact reference-to-packet binding | High that EventStore does not resolve bytes itself; unknown external callback implementation | Potential wrong/mutable artifact reviewed under a claimed digest | Moderate/high; needs trusted resolver integration | Continue host/resolver discovery |

I do not recommend implementing a read-isolation state machine inside the EventStore before the Owner selects Candidate visibility policy and the actual host boundary is identified. If a trusted host facade already exists, the narrow fix may belong there. If no such facade exists, the architectural problem is broader than a getter patch.

## Limitations

- Source is an open draft PR snapshot, not canonical-main release.
- No production host or deployed integration was identified in the connected repository inventory; external private/deployed infrastructure remains unknown.
- No tests were run in this review.
- No implementation, canonical repository modification, outbound collaboration message, or policy adoption occurred.
- Wilbur-attributed GitHub comments are useful technical input but are not independent authenticated review: the visible comments use the same connected Owner account.
