# Candidate Assessment Visibility: Decision Record 001

- **Record ID:** CANDIDATE-ASSESSMENT-VISIBILITY-DECISION-RECORD-001
- **Status:** PROPOSED FOR OWNER DECISION; no policy selected
- **Scope:** Candidate assessment and priority-assessment visibility only
- **Reference source:** `eagleofthunderbolt-del/SEI` commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- **Related assessment:** `ORVILLE-CANDIDATE-READ-ISOLATION-STATIC-ASSESSMENT-002`
- **Implementation status:** None; no tests executed by this record
- **Authorization:** This record does not authorize implementation, Candidate promotion, or changes to canonical SEI.

## 1. Purpose

Resolve the policy question that must precede any implementation decision: what may one Candidate assessment participant see about the other participant's assessment, and under what release condition?

The inspected reference store returns the complete Candidate aggregate from `assess_candidate()`, `add_candidate_evidence()`, and `record_priority_assessment()`. Its `get_candidate(candidate_id)` method accepts no actor context and includes assessment and priority-assessment rows.

This is a source-level behavior. Whether it violates policy depends on an explicit visibility rule. The inspected source does not establish that rule, and this record does not invent one.

## 2. Decision authority and current state

**Decision owner:** Owner / the authority designated by the applicable HEI governance.

**Current decision:** UNRESOLVED.

No option below is adopted by default. Silence, implementation convenience, existing code behavior, or a passing test must not be treated as policy approval.

## 3. Policy options

### Option A — Blind until bilateral release

Each participant may submit and revise their own assessment but cannot inspect the counterpart's protected assessment fields until a defined bilateral release event.

The policy must specify:
- whether recommendation, rationale, evidence references, timestamps, and revision history are all protected;
- whether submission by both participants automatically releases the round;
- whether a separate acknowledgement or reconciliation event is required;
- what each participant receives in their own mutation response before release.

**Benefits:** reduces anchoring and direct influence between assessments.

**Costs and risks:** requires a durable round/release state, revision binding, atomic release semantics, and careful handling of retries and evidence changes.

### Option B — Shared assessment record

Both authorized participants may inspect the complete assessment record throughout the assessment lifecycle.

The policy must specify:
- whether visibility is limited to the recorded Candidate pair;
- whether audit principals have a separate access path;
- whether mutation receipts may return the complete record;
- how pair changes and revoked participants affect access.

**Benefits:** simpler collaboration and less visibility-state machinery.

**Costs and risks:** does not preserve blind assessment; participants may be influenced by counterpart rationale before submitting their own assessment.

### Option C — Field-scoped visibility

Participants may see a defined subset of counterpart information before release, while protected fields remain hidden until a specified event.

The policy must specify:
- exact fields visible at each lifecycle state;
- the release condition for protected fields;
- whether visibility differs between qualification and priority assessment;
- how the projection is versioned and audited.

**Benefits:** allows collaboration while preserving selected independent judgments.

**Costs and risks:** creates a more complex field-level policy and increases the chance of accidental disclosure through nested response objects, errors, or logs.

## 4. Decisions required regardless of option

1. **Participant scope:** Is access limited to the two agents recorded on the Candidate, and what happens after pair reconfiguration?
2. **Assessment fields:** Which fields are visible to the submitting participant, counterpart, Owner, and audit principal?
3. **Mutation receipts:** What exact response may each mutation return?
4. **Release event:** What durable state transition makes protected fields visible, if any?
5. **Revision semantics:** Can an assessor revise a submission? Does a material evidence or scope change invalidate prior submissions?
6. **Round identity:** Must each assessment bind to a Candidate revision, evidence-manifest digest, and pair version?
7. **Retry semantics:** How are idempotent retries distinguished from new submissions?
8. **Audit access:** Which separately authenticated principal can retrieve the full record, and how is that access recorded?
9. **Failure behavior:** What happens for missing, stale, revoked, or mismatched actor context?

## 5. Minimum technical acceptance conditions after policy adoption

These are proposed verification conditions, not implemented controls.

- Every agent-facing read and mutation response follows the adopted visibility policy.
- A caller cannot bypass the policy by invoking the raw aggregate getter through an agent-facing path.
- The complete serialized response is checked, including nested objects, error payloads, and relevant logs.
- Access is bound to authenticated actor identity and the current Candidate pair/version.
- If blind or field-scoped release is selected, release is bound to the defined assessment round and Candidate/evidence revision.
- Concurrent submission, read, revision, and release operations cannot expose protected fields before the authorized release transition.
- Missing, stale, revoked, wrong-pair, and wrong-round contexts fail closed.
- Authorized audit access is separately authenticated and does not reuse ordinary participant credentials.
- Tests exercise every public host/API path, not only direct EventStore unit methods.
- The deployed host boundary is identified and verified. A facade proposal or reference-store unit test alone is insufficient evidence that raw-store access is unreachable.

## 6. Architecture implications

The raw aggregate getter may remain an internal orchestration/audit primitive only if the actual host makes that boundary enforceable and demonstrates that ordinary agent-facing callers cannot reach it.

A service facade is acceptable only when:
- the host routes all agent-facing operations through it;
- raw EventStore access is unavailable to untrusted callers;
- mutation responses use the same policy projection as reads;
- tests demonstrate that bypass paths are blocked.

If the host cannot enforce those conditions, actor-scoped enforcement at the storage boundary or a hybrid design should be evaluated.

No architecture is selected by this record.

## 7. Evidence boundary and non-claims

The related static assessment reports:
- unscoped aggregate getter: CONFIRMED in the inspected reference-store source;
- mutation methods return that aggregate: CONFIRMED;
- in-repository agent-facing gateway: NOT IMPLEMENTED in the inspected snapshot;
- external host exposure: UNRESOLVED;
- adopted confidentiality requirement: NOT ESTABLISHED by the inspected source;
- production vulnerability or exploit: NOT ESTABLISHED.

No tests or production probes are claimed here. This record does not establish an external host's call graph or runtime access controls.

## 8. Owner decision

**Selected option:** UNRESOLVED

**Approved field visibility matrix:** NOT PROVIDED

**Approved release condition:** NOT PROVIDED

**Approved round/revision semantics:** NOT PROVIDED

**Decision reference and date:** NOT PROVIDED

Until the decision is recorded by the proper authority, implementation must not assume blind assessment, shared assessment, or field-scoped visibility as adopted policy.

## 9. Next gated sequence

1. Obtain the Owner's policy decision and record its authoritative reference.
2. Identify the actual host/service call graph and all agent-facing access paths.
3. Map each path to the adopted visibility matrix.
4. Produce a bounded implementation specification and negative-test matrix.
5. Confirm workflow prerequisites and action-specific authorization.
6. Implement only in the authorized proposal workspace, then independently review and verify the exact commit.

This record is preparatory documentation only. It does not unpause Phase 2, satisfy the Memory Gate, promote a Candidate, or authorize implementation.


## 10. Additional source-boundary verification

A further read of the same canonical source snapshot clarifies the intended trust boundary.

In `hei_core/event_store.py`:
- The module docstring describes the module as a single-host SQLite reference, not an application authentication system.
- `ActorContext` is documented as opaque credential/session context supplied by the host application.
- `EventStore.__init__` requires an injected identity verifier and agent-pair resolver.
- The identity verifier is used by actor-aware mutation methods, but `get_candidate(candidate_id)` accepts no actor context and performs no identity or pair check.

In `tests/test_event_store.py`:
- The harness defines an `intruder` principal.
- `test_candidate_requires_two_distinct_configured_agent_assessments` verifies that the intruder cannot submit an assessment.
- The same test does not attempt an intruder call to `get_candidate()`.
- The harness's own `qualify()` helper calls `get_candidate()` without actor context.

This confirms an asymmetric test boundary: unauthorized mutation is covered; unauthorized aggregate retrieval is not covered by the inspected tests.

It does **not** establish that an external host exposes the raw getter to an untrusted caller. The module documentation explicitly places authentication in the host-supplied verifier boundary, and the inspected PR #4 description states that actual AI application response/action entry points are not integrated. Therefore production reachability remains unproven.

### Revised evidence classification

| Question | Evidence-based status |
|---|---|
| Is the reference getter actor-scoped? | No |
| Do mutation methods authenticate and check pair membership? | Yes, in the inspected methods |
| Does the inspected test suite reject unauthorized aggregate reads? | No such test identified in the inspected test file |
| Does the reference module claim to be the application authentication system? | No; its module docstring disclaims that role |
| Is a production agent-facing route to the getter demonstrated? | No |
| Is production exploitability established? | No |

This additional finding sharpens the verification requirement: inspect the actual host integration when one exists, and test every reachable agent-facing route. A unit test that directly calls the reference getter cannot, by itself, establish either production exposure or production isolation.
