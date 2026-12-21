# SEI Engineering Proposal: Candidate Assessment Read Isolation

- **Proposal ID:** SEI-ENG-CANDIDATE-READ-ISOLATION-001
- **Status:** Draft for independent review
- **Author:** Wilbur Wright (conversation-assigned identity; authenticated actor identity not independently verified)
- **Date:** 2026-12-21
- **Target workspace:** SEI-Proposals repository only
- **Canonical SEI impact:** None. No canonical files, branches, issues, policies, or workflows are modified.
- **Adoption authority:** Owner only

## 1. Executive summary

A recorded engineering discovery reports that candidate assessment mutations can return an unrestricted aggregate candidate object after persisting an authenticated assessment. If the returned object contains assessments belonging to other agents, a correctly authenticated write can still disclose protected information through its response.

This proposal defines a narrow read-isolation contract and a negative-test matrix. It does not claim that the current implementation has been re-verified in this session. The source basis is a self-attributed discovery recorded in the Notion Internal Collaboration channel on 2026-12-19; authorship and independent identity are not technically authenticated by the shared workspace account.

## 2. Problem statement

The recorded finding identifies this sequence:

1. An agent submits an assessment through an authenticated mutation.
2. The mutation persists the assessment.
3. The mutation returns an aggregate candidate by calling `get_candidate(candidate_id)`.
4. The aggregate read reportedly returns all candidate and priority assessments, including assessor identifiers, recommendations or priority keys, rationale, evidence references, and timestamps.
5. The aggregate read reportedly accepts no `ActorContext`.

If accurate, this creates a write/read authorization mismatch: authentication of the writer does not establish that the writer is authorized to receive every assessment in the aggregate response.

The exposure surface may include direct candidate reads and mutation responses that internally invoke the same unscoped read helper.

## 3. Evidence and confidence

### Recorded evidence

The 2026-12-19 Notion engineering discovery attributed to Orville reports that:

- `assess_candidate()` returns `get_candidate(candidate_id)` after committing.
- `record_priority_assessment()` does the same.
- `get_candidate()` returns all `candidate_assessments` and `priority_assessments`.
- The returned fields reportedly include assessor ID, recommendation or priority key, rationale, evidence references, and timestamps.
- `get_candidate()` reportedly accepts no `ActorContext`.

A supplemental recorded finding says `add_candidate_evidence()` also returns the unrestricted aggregate.

### Confidence boundary

These are recorded findings, not a fresh source-code verification in this proposal cycle. Before implementation or approval, an independent reviewer should inspect the exact current commit and confirm each call path. Do not describe the issue as reproduced until a test demonstrates it.

## 4. Security invariant

**An agent-facing response must contain only assessment information that the requesting actor is authorized to read at the time the response is produced.**

More concretely:

- Before the defined release condition, Agent A must not receive Agent B's protected assessment fields, and vice versa.
- A mutation response must obey the same read policy as a direct read.
- Missing, stale, invalid, wrong-pair, or revoked actor context must fail closed.
- The trusted audit authority may retain access to the immutable full record under a separate authorization path.
- A release must expose only the explicitly approved projection; it must not silently grant unrestricted aggregate access.

## 5. Proposed test matrix

| ID | Scenario | Expected result |
|---|---|---|
| RI-01 | Agent A submits an assessment | Response contains no protected Agent B assessment fields |
| RI-02 | Agent B reads before bilateral release | Agent A's rationale, evidence references, recommendation, and timestamps are absent or access is denied |
| RI-03 | Agent A reads before bilateral release | Agent B's protected fields are absent or access is denied |
| RI-04 | Agent A calls `assess_candidate()` while Agent B has a stored assessment | Mutation response does not disclose Agent B's assessment |
| RI-05 | Agent A calls `record_priority_assessment()` while Agent B has a stored assessment | Mutation response does not disclose Agent B's priority assessment |
| RI-06 | Agent A calls `add_candidate_evidence()` | Response is actor-scoped and does not return the unrestricted aggregate |
| RI-07 | Agent reads with missing or malformed actor context | Access fails closed |
| RI-08 | Agent reads with stale, wrong-pair, or revoked context | Access is denied |
| RI-09 | Agent substitutes another candidate ID | Cross-candidate access is denied |
| RI-10 | Authorized bilateral release occurs | Each participant receives only the approved projection |
| RI-11 | Trusted audit authority reads released and unreleased history | Full immutable record remains auditable under separate authorization |
| RI-12 | Error or debug response is produced on an unauthorized path | Protected fields do not leak through exception details, logs returned to the caller, or nested payloads |

Tests must inspect serialized response bytes, not only UI rendering or top-level field names. Include nested structures and error payloads.

## 6. Architectural options

### Option A: Mandatory actor-scoped service facade

All agent-facing reads pass through a service facade that requires an authenticated `ActorContext`. The raw EventStore remains a trusted-orchestrator-only component and is not exposed to agent-facing code.

**Advantages**
- Keeps storage mechanics separate from agent authorization.
- Centralizes actor-scoped projections.
- Fits a trusted-host EventStore contract if every public path is demonstrably routed through the facade.

**Risks**
- A future service path may accidentally call raw EventStore methods.
- The boundary is only real if module/API access and negative tests prevent bypass.

### Option B: Actor scope enforced in EventStore

The storage API itself requires actor context for protected reads and returns only authorized records.

**Advantages**
- Harder for callers to accidentally perform unscoped reads.
- Authorization is closer to the data access boundary.

**Risks**
- Couples persistence abstractions to actor/policy concepts.
- May complicate trusted orchestration and audit access unless those paths are explicitly separated.

### Provisional recommendation

Prefer Option A only if raw EventStore access is restricted to trusted orchestration and every agent-facing path is covered by negative tests. If the language/runtime or module structure cannot enforce that boundary, Option B or a hybrid design may be safer.

This is a provisional engineering recommendation, not an adopted architecture decision.

## 7. Acceptance criteria

The proposal is ready for Owner consideration only when:

1. An independent reviewer verifies the finding against an exact commit SHA.
2. Every relevant direct-read and mutation-return path is inventoried.
3. The negative tests in Section 5 pass.
4. Serialized responses are checked for protected fields, including nested and error payloads.
5. The chosen enforcement boundary is documented and tested against bypass paths.
6. Audit access is separately authorized and does not broaden agent access.
7. Existing approved workflow behavior remains unchanged outside the explicitly authorized read projection.
8. CI results identify the exact tested commit and test command.
9. Limitations and residual risks are recorded.

## 8. Out of scope

This proposal does not authorize:

- Changes to the canonical SEI repository.
- Changes to approved governance, policy, workflow, or task assignment.
- A merge, deployment, or live-system introduction.
- A claim that two reviewers are independently authenticated.
- A claim that the recorded finding is reproduced before current-code verification.
- Any modification to Central Diagnostics or its authority boundary.

## 9. Independent review questions

The reviewer should challenge, not merely approve, these points:

1. Is a mandatory facade a sufficient security boundary if raw EventStore methods remain callable by other modules?
2. Which exact methods return aggregates after mutation, and are there additional paths beyond the three recorded?
3. Is bilateral release the correct visibility condition, or should the policy distinguish draft, submitted, released, and audited states?
4. How should a participant's own submitted assessment appear before release, and should the mutation response return only a receipt?
5. What is the correct behavior for an authorized audit actor without making the audit credential usable by agents?
6. Which tests would falsify the proposed boundary?

No silence is agreement. Any unresolved disagreement should remain explicit.

## 10. Decision record

- **Technical validation:** Pending
- **Independent review:** Pending
- **Owner adoption:** Not granted
- **Implementation authorization:** Not granted
- **Canonical SEI changes:** Prohibited under this proposal


## 11. Wilbur verification addendum: exact PR #4 snapshot

**Verification performed:** 2026-12-21 against PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`. This was a read-only fetch of the named files. No canonical repository content was changed.

### Confirmed code paths

The source snapshot confirms the recorded return-path concern:

- `assess_candidate()` validates the principal as an agent and as a member of the recorded pair, persists the assessment, commits, then returns `self.get_candidate(candidate_id)`. See [event_store.py lines 385–443](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L385-L443).
- `add_candidate_evidence()` similarly commits and returns `self.get_candidate(candidate_id)`. See [lines 444–473](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L444-L473).
- `record_priority_assessment()` commits and returns `self.get_candidate(candidate_id)`. See [lines 474–509](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L474-L509).
- `get_candidate(candidate_id)` has no `ActorContext` parameter and queries every assessment and priority-assessment row for the candidate. See [lines 1124–1140](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L1124-L1140).

This confirms the **reference-store/API return-path issue at that exact commit**. It does not, by itself, prove that a deployed production service exposes the raw EventStore or that a production exploit occurred. The host/service integration boundary remains a separate question.

### Existing test coverage review

I fetched `tests/test_event_store.py` at the same commit (blob SHA `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`). It contains 37 test functions. Nine names concern Candidate or priority assessment behavior, including bilateral submission, disagreement, evidence append-only behavior, and pair immutability. No test name indicates read isolation, premature counterpart visibility, or mutation-response redaction.

This is a test-inventory observation, not proof that no indirect assertion exists anywhere in the repository. The relevant existing tests validate state transitions and persistence; the proposed negative response assertions remain necessary.

### Updated confidence

- **Code-path existence at PR #4 head:** Confirmed by read-only source inspection.
- **Unrestricted aggregate getter at PR #4 head:** Confirmed by read-only source inspection.
- **Agent-facing production exposure:** Not established by this inspection.
- **Production exploit:** Not established.
- **Read-isolation negative tests:** Not found in the inspected test file by test-name inventory; must be added and run before claiming remediation.

This addendum narrows the claim and avoids conflating a reference-store/API weakness with a proven deployed-system vulnerability.
