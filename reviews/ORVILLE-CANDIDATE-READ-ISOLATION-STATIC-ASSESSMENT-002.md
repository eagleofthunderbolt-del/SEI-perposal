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

Therefore, the exact reference-store API has a confirmed authorization mismatch: the mutation authenticates and authorizes the writer, but its return value is an unscoped aggregate containing the counterpart's assessment records where such records exist.

This finding is limited to the reference-store API at the inspected commit. It does not establish that an external agent-facing service exposes this method or these mutation return values.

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

**Static finding: CONFIRMED at the frozen PR #4 reference-store/API boundary.**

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
