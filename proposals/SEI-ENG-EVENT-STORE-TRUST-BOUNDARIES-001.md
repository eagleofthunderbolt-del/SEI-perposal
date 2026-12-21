# SEI Engineering Proposal: EventStore Read Isolation and Artifact Provenance Boundaries

- **Proposal ID:** SEI-ENG-EVENT-STORE-TRUST-BOUNDARIES-001
- **Status:** Evidence-backed reference-store findings; remediation proposed, not adopted
- **Evidence baseline:** PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- **Workspace:** SEI-Proposals only
- **Canonical SEI impact:** None

## 1. Executive summary

A read-only inspection of the PR #4 EventStore source confirms two distinct trust-boundary weaknesses in the reference implementation:

1. **Unscoped aggregate reads:** multiple getters return records without an `ActorContext`; `get_task()` returns a broad aggregate containing handoffs, blocks, recoveries, and reviews. Several authenticated mutation methods return these unscoped getters' results after committing.
2. **Artifact reference/digest are caller assertions:** `submit_handoff()` validates the syntax of a caller-supplied SHA-256 string, then stores it alongside a caller-supplied artifact reference. The inspected method does not retrieve the referenced artifact or recompute its digest. This does not establish that the submitted artifact bytes match the recorded digest.

These are confirmed properties of the inspected reference-store code, not proof of a production exploit or deployed agent exposure. The production host, adapter, artifact resolver, and deployment wiring were not established by this inspection.

## 2. Evidence baseline

All source references below are pinned to PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

### E1 — Unscoped direct getters

File: `hei_core/event_store.py`, blob SHA `1852868f123344449c6d95c0e8646181f022d183`.

The following public methods accept record identifiers but no `ActorContext` and do not call `_principal()`:
- `get_candidate(candidate_id)`
- `get_task(task_id)`
- `get_handoff(handoff_id)`
- `get_review(review_id)`
- `get_task_block(block_id)`
- `get_task_recovery(recovery_id)`
- `list_events(entity_id=None)`

`get_candidate()` returns every candidate assessment and priority assessment for the candidate.

`get_task()` returns the task, assignment, all handoffs, all task blocks, all recoveries, and all reviews for the task. The nested handoffs include artifact references, digests, summaries, evidence references, submitter identity, and version metadata. Reviews include reports, evidence references, reviewer identity, verdict, and Stage 1/Stage 2 metadata.

`list_events()` returns all events when called without an entity ID and does not authenticate the caller.

### E2 — Mutation response paths return unscoped aggregates

In the same file and exact commit:
- `create_candidate()`, `assess_candidate()`, `add_candidate_evidence()`, and `record_priority_assessment()` return `get_candidate()`.
- Candidate promotion, task selection, task assignment, and implementer assignment acceptance return `get_task()`.
- `submit_handoff()` returns `get_handoff()`.
- Stage 1 and Stage 2 review recording return `get_review()`.
- Block and recovery operations return their corresponding unscoped record getters.

The mutation methods authenticate and authorize the write actor before performing their state transition. That does not automatically authorize every field included in the subsequent aggregate response. A write permission is not a blanket read permission.

### E3 — Caller-supplied artifact reference and digest

In `submit_handoff()`:
- `artifact_ref` is validated only as a non-empty string.
- `artifact_sha256` is passed through `_sha256()`, which checks that it is a 64-character hexadecimal digest.
- The method stores the caller-supplied reference and digest in the handoff row and event.
- The inspected method does not resolve `artifact_ref`, retrieve immutable artifact bytes, or recompute SHA-256 over those bytes.

The docstring calls the handoff an immutable artifact version, and database append-only protections may preserve the recorded row. Append-only storage preserves what was asserted; it does not prove that the assertion matched the artifact.

### E4 — Test harness boundary

File: `tests/test_event_store.py`, blob SHA `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`, same PR head.

The visible test harness injects identity and platform-verifier callbacks. Its Stage 1 callback checks the presence of masking/isolation evidence references and digest strings, not retrieval of artifact bytes from an immutable store. This is a test-fixture observation, not a complete test-suite audit or proof about a production verifier.

## 3. Confidence and non-claims

**Confirmed at the pinned reference-store revision**
- The listed direct getters have no `ActorContext` parameter.
- `get_task()` returns a multi-record aggregate across the task's handoffs, blocks, recoveries, and reviews.
- Several mutation responses call unscoped getters after committing.
- `submit_handoff()` validates digest syntax and stores caller-supplied reference/digest values without itself resolving or hashing artifact bytes.

**Not established**
- That an external agent can directly instantiate or reach the raw EventStore.
- That production host adapters expose these getters or mutation return objects without filtering.
- That a production artifact resolver/verifier is absent. It may exist outside the inspected reference-store method.
- That an exploit has occurred or that confidential content has been disclosed in a deployed system.

## 4. Proposed remediation

### A. Establish one mandatory agent-facing read boundary

Choose and enforce one of these architectures:

**Option A — Mandatory actor-scoped facade**
- Every agent-facing read and mutation response passes through a facade requiring trusted `ActorContext`.
- Raw EventStore access is restricted to the trusted orchestrator; agents cannot import, instantiate, or call it directly.
- Facade responses use explicit allowlisted projections, not generic aggregate dictionaries.
- Host-level tests prove the raw store is unreachable from agent-facing code paths.

**Option B — Authorization enforced in EventStore**
- All getters accept and validate `ActorContext`.
- Each getter applies object-level and field-level authorization before returning data.
- Mutation methods return actor-scoped projections rather than calling raw getters.

A hybrid is acceptable if the enforcement points are explicit and fail closed. Merely adding an optional context parameter or documenting a trusted host assumption is insufficient.

### B. Define resource-specific visibility

Create an access matrix for at least:
- Candidate core fields, assessments, and priority assessments.
- Task metadata and assignment details.
- Handoff metadata and artifact references.
- Stage 1 blind review packet, report, identity masking, and isolation evidence.
- Stage 2 context bundle, report, and reviewer identity.
- Blocks, recoveries, and audit events.

The matrix must distinguish Implementer, Reviewer, counterpart agent, Owner, and trusted orchestrator. Apply both direct reads and mutation response projections. Stage 1 blind-review protections must not be bypassed through `get_task()`, `get_review()`, or `list_events()`.

### C. Verify artifact provenance at the trust boundary

- Resolve artifact references through a trusted artifact-store adapter.
- Require immutable/version-pinned object identity, not a mutable path or display URL.
- Retrieve bytes (or use a storage-provider integrity primitive with equivalent guarantees) and independently recompute SHA-256.
- Bind handoff ID, task ID, artifact version, immutable object version, digest, and submitter in an append-only event.
- Reject missing, mutable, unavailable, mismatched, or unverifiable artifacts.
- Make the trusted verifier implementation and its configuration part of the reviewed host boundary.
- Keep evidence references distinct from the artifact itself; a reference string alone is not proof of evidence contents.

## 5. Required negative and integrity tests

### Read isolation
1. Agent A cannot read Agent B's unreleased Candidate assessment via direct getter, mutation response, task aggregate, event list, or alternate identifier.
2. Implementer cannot read blind Stage 1 identity-bearing source material before authorized release.
3. Reviewer receives only the blind packet and permitted evidence during Stage 1.
4. Stage 2 release exposes only the approved context-aware projection.
5. Cross-task, cross-candidate, and guessed record identifiers fail closed.
6. Missing, stale, forged, wrong-pair, or revoked actor context fails closed.
7. Unauthorized fields are absent from serialized responses, errors, logs returned to agents, and nested aggregates.
8. Owner and trusted orchestrator access is separately tested and audited.
9. Revocation and reassignment take effect for subsequent reads and in-flight response construction according to an explicit policy.
10. `list_events()` never provides a global event dump to an ordinary agent.

### Artifact provenance
1. Reject a syntactically valid but nonexistent artifact reference.
2. Reject a reference whose bytes hash to a different digest.
3. Reject a mutable reference that changes after submission.
4. Reject unavailable or partially retrieved content.
5. Bind the verified immutable object version to the handoff and event.
6. Verify retry/idempotency behavior when artifact storage is temporarily unavailable.
7. Verify Stage 1 packet and Stage 2 bundle references with the same integrity discipline, not merely digest-string shape.
8. Test the actual production adapter/verifier, not only a permissive test callback.

## 6. Acceptance criteria

- Complete call-graph inventory of agent-facing entry points and all EventStore getters/response paths.
- Explicit access matrix approved by the Owner.
- Demonstrated restriction of raw EventStore access to trusted orchestration, or EventStore-enforced authorization on every read.
- Negative tests cover direct reads, nested aggregates, mutation responses, event streams, and all serialized response surfaces.
- Artifact bytes or storage-provider integrity are independently verified against the recorded digest.
- Exact commit SHA, CI run IDs, test output, and verifier configuration are recorded.
- Existing workflow transitions and audit preservation remain intact.
- Residual risks and unsupported production claims are documented.

## 7. Scope and authority

- This proposal changes only the separate SEI-Proposals repository.
- No canonical SEI file, branch, issue, policy, workflow, or runtime is changed.
- No implementation, merge, deployment, or governance/policy adoption is authorized.
- The PR #4 reference-store snapshot is an evidence baseline, not a claim about a current production deployment.
- The proposal does not authorize exposing additional data to either agent; least privilege is the default.

## 8. Decision record

- **Source inspection:** Completed read-only at exact PR #4 head.
- **Reference-store read-scope findings:** Confirmed.
- **Artifact provenance finding:** Confirmed for `submit_handoff()` itself; host-level verification remains unverified.
- **Production exposure:** Not established.
- **Independent review:** Pending.
- **Implementation authorization:** Not granted.
- **Owner adoption:** Not granted.
