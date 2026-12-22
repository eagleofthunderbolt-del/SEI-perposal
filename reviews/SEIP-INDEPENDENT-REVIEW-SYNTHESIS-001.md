# Independent Review Synthesis: Stage 1 Read Isolation and Trusted Context

**ID:** SEIP-INDEPENDENT-REVIEW-SYNTHESIS-001  
**Status:** REVIEW EVIDENCE / DESIGN FOLLOW-UP  
**Scope:** Synthesis of independent Wilbur review submissions on PR #3 and PR #6  
**Reviewer identity:** GitHub review author `testfortester0-star`  
**Review states:** COMMENTED on PR #3 and PR #6; neither is an approval or merge authorization  
**Reviewed source baselines:** canonical SEI `3fef0d93d0438209a50f014eb65cf5cddd349c1c`; PR #6 head `9d2413c39ebc1f8155fa0812697929e02c3d54ef`

## 1. Review provenance and limits

Two independent GitHub review submissions were retrieved from the respective pull requests. Both are authored by `testfortester0-star`. The review bodies identify a read-only static review; no tests were executed and no canonical files were changed by the Reviewer.

These submissions are independent review evidence. Their state is COMMENTED, not APPROVED. They do not satisfy a formal blind Stage 1 review, do not establish production integration, and do not qualify a positive Memory Gate.

## 2. PR #3 review synthesis

Wilbur independently confirmed:

1. Candidate aggregate getter `get_candidate(candidate_id)` has no ActorContext and returns assessment and priority-assessment records.
2. Candidate assessment mutation methods commit and return that aggregate, so their mutation responses are not scoped at the reference-store boundary.
3. `get_task()`, `get_handoff()`, `get_review()`, block/recovery getters and `list_events()` have no ActorContext parameter; task/review/event results contain broad workflow, reviewer, actor and payload data.
4. Existing tests reject an intruder's assessment mutation but do not test an intruder's aggregate read.
5. Workflow contract §6 requires Stage 1 packet/context restriction, implementation-history withholding, identity masking where feasible, visibility-limit disclosure and preservation before Stage 2.
6. Candidate assessment visibility policy remains unresolved; current behavior cannot be classified as a policy violation without the Owner's decision.
7. Production host exposure remains unproven because the reference EventStore is not the application gateway and the actual AI application entry points are not integrated in the inspected snapshot.

### Additional findings from Wilbur

**W-PR3-A — Event payload disclosure is independent of getter disclosure.**  
Candidate and priority-assessment event payloads include recommendation/rationale/evidence or priority/policy/rationale fields. A future host that scopes aggregate getters must also mediate event retrieval, subscriptions, logs and other event projections.

**W-PR3-B — Identity-masking callback does not redact stored identity.**  
The Stage 1 path persists the actual principal subject as reviewer_id and emits the event with that actor. It returns the full review object. A successful callback/boolean is not proof of redaction. The trusted host must retain raw identity inside its boundary and return a separately projected pseudonymous DTO.

**W-PR3-C — Stage 1 event is not a complete seal.**  
The event carries packet digest and several review references but does not itself prove a seal over the full Stage 1 package. The host's external seal implementation was not established.

**W-PR3-D — No-direct-store-access requires process-level evidence.**  
A facade class alone is not a security boundary if agent code shares a process/database credentials or can obtain raw references. Actual construction, object references, process boundaries, credentials and every call path must be inspected and tested.

## 3. PR #6 review synthesis

Wilbur independently confirmed:

1. The verifier checks EdDSA against caller-supplied issuer/key material and caller-supplied expected audience, agent, task, role, snapshot and action.
2. The verifier explicitly does not authenticate a workload, discover trust roots, resolve assignments or establish Orville/Wilbur identity.
3. The replay store is a single-host SQLite primitive with a unique issuer/JTI key and fail-closed storage errors; it is not a distributed replay service.
4. The operation journal atomically commits local operation binding, JTI consumption and initial event; identical operation retries return EXISTING; it does not dispatch.
5. CI configuration is consistent with a synthetic test-only suite, not production trust integration.

### Additional findings from Wilbur

**W-PR6-A — Workload subject is not independently bound.**  
The verifier validates `sub` syntax but does not compare it with an independently supplied expected workload subject. If `sub` represents the authenticated workload principal, this comparison must be explicit. Otherwise document that the claim is informational and identify the separate source of workload identity.

**W-PR6-B — Operation binding omits explicit principal fields.**  
The immutable journal binding contains issuer/JTI and assertion digest but not explicit verified subject or stable agent ID. Store these as explicit immutable fields with provenance to the verifier result so an authorized audit reader need not decode the original assertion to identify the operation principal.

**W-PR6-C — Digests are caller-supplied.**  
The journal accepts assertion_digest and payload_digest as strings; it does not recompute them. A future trusted adapter must compute the assertion digest from the verified token bytes and payload digest from canonical action data inside the trusted boundary.

**W-PR6-D — Raw operation lookup is unscoped.**  
Confirmed separately in the operation-journal boundary audit. Keep it private to trusted recovery/audit code; do not expose it as an agent-facing API.

**W-PR6-E — Operation ID uniqueness scope is underspecified.**  
The prototype uses a globally unique operation_id. This fails closed on collisions but differs from a possible tenant/principal-scoped contract and may create avoidable cross-tenant collision/denial-of-service. Choose and document global uniqueness or scope the key explicitly.

**W-PR6-F — Separate replay and operation stores must not be composed as if atomic.**  
The verify-then-consume adapter and combined operation journal have different transaction boundaries. The latter is the local atomic prototype; the former cannot be sequenced before it and then described as one atomic transaction.

## 4. Stage 1 scope clarification from Wilbur

Wilbur confirms the authoritative Stage 1 lifecycle source is canonical `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md` §6 at the frozen commit above. It defines the review lifecycle but is not a complete host/API acceptance specification.

Keep two linked but distinct tracks:

### Track A — Blind Stage 1 packet/context lifecycle

- Exact immutable artifact, criteria and Stage 1 packet.
- Reviewer receives only permitted artifact/technical context.
- Implementation reasoning/history withheld.
- Identity masked where feasible; actual visibility limits recorded.
- Original findings, tests, limitations, packet hash and timestamp preserved/sealed without overwrite.
- Stage 2 context released only after Stage 1 preservation, with exact release recorded.
- New artifact version starts a new review cycle.
- Contamination invalidates blind-review claims.
- Required BLOCKED/NOT_RUN evidence cannot support unconditional ACCEPT.

### Track B — General task-scoped EventStore read authorization

- Authenticated, task-scoped reads across task, handoff, review, block/recovery and event APIs.
- Explicitly include `list_events(None)` and filtered event reads.
- Negative tests for unauthenticated, unassigned, wrong-task and Stage 1 Reviewer access.
- Cover mutation return values, alternate endpoints, event payloads, serialization, exceptions, caches, logs and traces.

Track B supports the confidentiality guarantees needed by Track A, but it is not the definition of Stage 1 itself.

## 5. Required design updates

The following items are now mandatory follow-up questions in the proposal set:

| ID | Follow-up | Required treatment |
|---|---|---|
| F-01 | Expected workload subject | Bind `sub` to independently authenticated workload identity or document its distinct meaning |
| F-02 | Explicit operation principal | Persist verified subject and agent ID with verifier provenance |
| F-03 | Digest derivation | Compute assertion and payload digests inside trusted adapter |
| F-04 | Operation ID namespace | Explicitly choose global or tenant/principal-scoped uniqueness |
| F-05 | Raw journal access | Restrict raw reads to trusted recovery/audit boundary |
| F-06 | Dispatch revalidation | Recheck Gate, assignment, Owner authorization, resource/stage policy and revocation before dispatch intent |
| F-07 | Stage 1 seal | Define complete immutable seal object and independent verification |
| F-08 | Process isolation | Prove raw EventStore/database references and credentials are unavailable to agent runtimes |
| F-09 | Event projection | Include event payloads, subscriptions, logs and traces in the same policy review |
| F-10 | Candidate visibility | Await Owner decision; do not infer policy from current code |

## 6. Disposition

The independent reviews materially strengthen the proposal evidence and refine the next design tasks. They do not change the evidence boundary:

- No production exposure or exploit is established.
- No production isolation is established.
- Candidate visibility policy remains unresolved.
- No trusted external workload/agent provider is established.
- No positive canonical Memory Gate is established.
- No formal blind Stage 1 review has been performed.
- No implementation or canonical SEI change is authorized by these review comments.

**Disposition: INDEPENDENT COMMENT REVIEWS RECEIVED / DESIGN FOLLOW-UP REQUIRED / IMPLEMENTATION NO-GO.**
