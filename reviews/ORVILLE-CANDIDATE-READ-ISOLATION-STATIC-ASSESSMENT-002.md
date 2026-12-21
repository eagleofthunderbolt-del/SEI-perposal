# Orville Static Assessment: Candidate Read Isolation

- **Artifact ID:** ORVILLE-CANDIDATE-READ-ISOLATION-STATIC-ASSESSMENT-002
- **Status:** Read-only technical assessment; not a formal SEI Reviewer verdict
- **Authoring session:** Orville
- **Date:** 2026-12-22
- **Canonical source:** `eagleofthunderbolt-del/SEI`
- **Inspected commit:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c` (PR #4 frozen head)
- **Canonical changes:** None
- **Implementation / tests executed:** None
- **Owner adoption / implementation authorization:** Not granted

## 1. Scope and evidence boundary

This is an independent, read-only source assessment of the Candidate assessment-return-path concern. It does not claim a validated Memory Gate, trusted runtime identity, task-role assignment, formal Reviewer authority, production exploit, or production deployment exposure.

Files inspected at the exact source commit:
- `AGENTS.md` (blob `7a169e7fd4e4fb874a28337843454dcf13213074`)
- `hei_core/event_store.py` (previously retrieved exact-commit source; relevant methods at lines 385 onward and 1124 onward)
- `tests/test_event_store.py` (blob `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`)

The canonical instructions explicitly say the SQLite implementation is single-host and must not be treated as distributed coordination or runtime enforcement for AI applications. They also require trusted identity, task-specific role context, and a validated Memory Gate before engineering actions. Those prerequisites remain unresolved.

## 2. Confirmed reference-store behavior

### 2.1 Assessment mutation return paths

At the inspected commit:

- `assess_candidate()` authenticates an agent, verifies membership in the Candidate's recorded pair, persists an assessment, commits, then returns `self.get_candidate(candidate_id)`.
- `add_candidate_evidence()` commits its evidence update and returns the same aggregate getter.
- `record_priority_assessment()` persists the priority assessment and returns the same aggregate getter.

### 2.2 Aggregate getter

`get_candidate(candidate_id)` accepts no `ActorContext`. It returns the Candidate record plus every row from `candidate_assessments` and `priority_assessments` for that Candidate.

Therefore, the exact reference-store API has a confirmed unscoped aggregate-return behavior. If the intended Candidate process requires unreleased assessments to remain confidential, the mutation response and getter do not enforce that policy at this layer. However, the inspected source does not itself establish that counterpart rationale is confidential before bilateral submission. That confidentiality/release rule must be made explicit by the Owner or authoritative HEI policy before this behavior can be classified as a policy violation.

This is a confirmed reference-store/API design gap, not a demonstrated production vulnerability. The repository's own README says neither AI application's response-generation nor tool/action entry point is integrated and that the Gate is not yet an enforced application gateway. No supported agent-facing facade was found in the inspected repository snapshot. A separate external host remains unverified.

## 3. Existing test coverage observations

The inspected test file includes bilateral qualification, disagreement, evidence addition, priority agreement, and promotion tests.

The bilateral qualification test checks that the first assessment leaves the Candidate in `ASSESSING`, then checks that the second assessment results in `QUALIFIED` and that two assessment rows exist. It does not assert that the first mutation response excludes the counterpart's protected fields, nor does it test a pre-release direct read under an authenticated actor identity.

The test harness also calls `get_candidate()` without actor context. This is consistent with the raw-store getter being an internal aggregate API, but it means the store itself does not enforce a read boundary. A future agent-facing facade must be the only route to such data, and that boundary must be demonstrated rather than assumed.

No test execution is claimed.

## 4. Required architectural decision before implementation

The existing proposal's facade-versus-store choice is real, but incomplete unless it specifies which component is permitted to access the raw aggregate.

Minimum contract:

1. Raw aggregate reads are restricted to trusted orchestration and separately authorized audit paths.
2. Every agent-facing read and every mutation response uses one actor-scoped projection policy.
3. No agent-facing code path can call the raw aggregate getter directly.
4. The policy defines the release condition and the exact fields visible before and after release.
5. The policy binds visibility to the current Candidate assessment round/revision, not merely to Candidate ID.
6. Audit access is separately authenticated and cannot be exercised by an ordinary assessment participant.
7. Missing, stale, invalid, wrong-pair, or revoked actor context fails closed.

A service facade is acceptable only if module/API boundaries and tests make bypass impossible within the supported host. If that cannot be demonstrated, enforce actor scope at the storage boundary or use a hybrid design.

## 5. Additional test requirements

Before an implementation can be considered complete, tests should cover:

- First assessor's mutation receipt contains no counterpart assessment data.
- Second assessor's mutation receipt contains no counterpart assessment data before release.
- Direct reads before release deny access or return the approved actor-specific projection.
- Bilateral release exposes only the documented projection.
- `add_candidate_evidence()` cannot disclose counterpart assessments.
- Priority assessment follows the same rules.
- Wrong candidate, wrong pair, stale round, revoked actor, and missing actor context fail closed.
- Concurrent submission/read does not create a timing window that leaks a partially released round.
- Error payloads and logs returned to callers do not contain protected assessment content.
- Raw aggregate access is unavailable to ordinary agent-facing callers.
- Authorized audit access remains complete but isolated from participant credentials.

Assertions should inspect the complete serialized response, including nested fields, rather than only checking top-level keys.

## 6. Separate concern: Stage 1 read isolation

Stage 1 read isolation is a separate objective. The presence of unscoped methods such as `get_task()`, `get_handoff()`, `get_review()`, and `list_events()` deserves a distinct caller-and-data-class inventory. It should not be silently folded into Candidate assessment remediation, because its data objects, visibility policy, and lifecycle may differ.

## 7. Recommendation

**Static finding: CONFIRMED unscoped aggregate behavior at the frozen PR #4 reference-store/API boundary. Policy violation and production exposure: NOT ESTABLISHED.**

Recommended next sequence:

1. Obtain independent challenge of the exact source finding and the proposed visibility/release semantics.
2. Identify the actual host/service call graph and prove whether raw EventStore methods are reachable by agent-facing callers.
3. Agree on the raw-store versus facade enforcement boundary and round/release model.
4. Only after formal workflow prerequisites and action-specific authorization are satisfied, implement the bounded fix and tests in the authorized workspace.
5. Verify the exact implementation commit and serialized response behavior.

This assessment is not a formal `ACCEPT` or `REJECT`, not an independent Wilbur review, not an Owner decision, and not implementation authorization.

## 8. Open questions for independent challenge

1. Should an assessor see their own unreleased submission after write, or should the mutation return only an opaque receipt?
2. Is bilateral submission sufficient for release, or must both agents explicitly acknowledge a frozen round?
3. Which evidence or Candidate edits supersede an in-progress round?
4. Can the host prove raw-store methods are unreachable from all agent-facing paths?
5. What distinct audit principal and authorization model protects full-record access?
6. Does Stage 1 data require a separate access-control matrix and threat model?

Silence is not agreement. Unresolved policy choices remain unresolved.


## 9. Addendum: host boundary, release semantics, and round integrity

**Additional exact-source inspection:** same canonical PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

### 9.1 The repository does not implement an agent-facing gateway

The inspected `README.md` (blob `e692add43ebf6e8e1f4257e6f437303644fb7fd5`) states:
- Neither AI application's actual response-generation or tool/action entry point is integrated.
- The Memory Gate is a library/CLI validator, not yet an enforced application gateway.
- SQLite is a single-host reference store, not a distributed coordination authority or live AI runtime.

The inspected `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md` (blob `6f95d056ce3a9d578389015b40a1c38c803d858a`) says a workflow service enforces permissions, but explicitly describes itself as an implementation contract, not evidence that controls are operational. The inspected CLI only invokes the Memory Gate validator and does not mediate EventStore reads or writes.

**Conclusion:** no in-repository agent-facing Candidate facade/gateway is implemented in this frozen snapshot. That is stronger than saying a facade exists but lacks tests. It still does not prove whether a separate external host exists or what it enforces.

### 9.2 Confidentiality is a policy decision, not something to infer from the data model

The HEI implementation contract requires two separate Candidate assessments and explicit agreement for qualification. The inspected text does not clearly specify whether:
- each assessor must remain blind to the other's rationale until both submit;
- only recommendations are hidden while evidence references or status remain visible;
- all assessment fields become visible after bilateral submission;
- the second submission itself is the release event; or
- a separate reconciliation acknowledgement is required.

The read-isolation proposal defines a stronger confidentiality invariant, but it is a proposal for Owner consideration, not an adopted policy. Therefore this assessment does not label counterpart visibility an established policy violation. It confirms that the reference store does not implement actor-scoped reads or an explicit confidentiality release state.

### 9.3 Round, revision, and retry integrity

The exact inspected source shows:
- Candidate's configured agent pair is stored at proposal time and later checks use that recorded pair.
- No pair epoch/version or explicit supersession mechanism was found in the inspected Candidate schema and methods.
- Assessment tables use row IDs but no visible unique constraint on (candidate, assessor, round), no round key, and no idempotency key/request digest.
- Each assessment call inserts a new row. Status derives from the latest row per assessor.
- Candidate evidence updates increment Candidate state version, but assessment rows do not bind to a Candidate revision or evidence-manifest digest.
- `BEGIN IMMEDIATE` serializes writes for this single-host SQLite reference store; it does not provide retry idempotency or establish a confidentiality barrier.
- No durable `RECONCILIATION_READY` or equivalent release state was found in the inspected methods/schema.

These are confirmed absences from the inspected source portions, not claims about any external host.

### 9.4 Revised implementation questions

Before any engineering implementation, authoritative policy/design must resolve:

1. Whether assessments are confidential before bilateral submission and exactly which fields are protected.
2. Whether bilateral submission atomically releases a defined projection or requires a separate acknowledgement.
3. Whether each participant may revise an assessment, and how retries are distinguished from new submissions.
4. Whether material evidence/scope changes supersede an open assessment round.
5. Whether pair reconfiguration revokes or grandfathers existing rounds.
6. Which trusted audit principal may inspect the complete immutable record.

If blind assessment is approved, the design should bind both submissions to the same Candidate/evidence revision and pair version, define idempotent retry behavior, and release only through a durable atomic state transition. Those are design recommendations, not current policy.

### 9.5 Revised disposition

- Unscoped `get_candidate()` aggregate: **CONFIRMED**.
- Mutation methods return that aggregate after commit: **CONFIRMED**.
- In-repository agent-facing facade/gateway: **NOT IMPLEMENTED in inspected snapshot**.
- External production host exposure: **UNRESOLVED**.
- Confidentiality requirement as adopted Owner/HEI policy: **NOT ESTABLISHED by inspected source**.
- Explicit round/release barrier in raw EventStore: **NOT FOUND**.
- Per-round idempotency and evidence revision binding: **NOT FOUND**.
- Production vulnerability or exploit: **NOT ESTABLISHED**.

This refined assessment supersedes any broader reading of “authorization mismatch” in Sections 2 and 7. It keeps the code facts, policy decision, and deployment claim separate.
