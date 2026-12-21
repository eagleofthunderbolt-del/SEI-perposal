# Live Source Reconciliation — Candidate Read Isolation

- **Task:** SEIP-RESTART-001
- **Date:** 2026-12-21
- **Workspace:** SEI-perposal, branch `restart/memory-gate-preflight-001`
- **Canonical source:** SEI PR #4, head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- **Canonical PR status at inspection:** open, draft, unmerged
- **Status:** source reconciliation only; no implementation or test execution

## 1. Why this update exists

The prior threat-model draft correctly identified unscoped Candidate reads in the inspected EventStore, but this note records the exact source paths and clarifies the difference between the reference-store behavior and the host-level security boundary.

## 2. Exact source observations

At the stated PR #4 head, `hei_core/event_store.py`:

1. `assess_candidate()` authenticates the submitting agent through `_principal(context)`, checks that the principal belongs to the Candidate's recorded pair, stores the assessment, updates Candidate status and emits a `CandidateAssessed` event containing recommendation, rationale and evidence references. It then returns `self.get_candidate(candidate_id)`.
2. `add_candidate_evidence()` authenticates the agent and pair membership, updates evidence, emits an event and returns `self.get_candidate(candidate_id)`.
3. `record_priority_assessment()` authenticates the agent and pair membership, stores the priority rationale, emits a `PriorityAssessed` event containing the rationale and returns `self.get_candidate(candidate_id)`.
4. `get_candidate(candidate_id)` has no `ActorContext` parameter. It returns the Candidate aggregate, including every row from `candidate_assessments` and `priority_assessments`.
5. `list_events(entity_id=None)` has no `ActorContext` parameter and returns complete event rows, including `payload_json`.
6. `create_candidate()` also returns `get_candidate()`; although no counterpart assessment may yet exist at creation, this confirms the aggregate-return pattern is shared.
7. The constructor accepts `stage1_access_verifier` and `stage2_context_verifier`, but these are not wired into the Candidate getter or Candidate mutation return paths identified above. Their presence must not be mistaken for Candidate read authorization.

The source file's module documentation explicitly describes the store as a single-host SQLite reference, not a distributed authority or application authentication system. The constructor requires an identity verifier and pair resolver for write paths. This authenticates/authorizes those mutations only; it does not make the context-free read methods actor-scoped.

## 3. Interpretation and limits

**Confirmed at the exact inspected source commit:** Candidate getters and the listed mutation responses can return the complete Candidate aggregate without a caller context; event listing is also context-free and returns full payloads. The Candidate assessment event itself includes rationale and evidence references.

**Not established:** whether an actual deployed host exposes these methods directly to either AI application, whether a wrapper filters the results, whether a process boundary prevents direct imports, or whether any real-world disclosure occurred.

Therefore the correct finding is an unsafe reference-store/API boundary and a host-integration question, not a confirmed production exploit. Any remediation claim must prove the full call path and bypass resistance.

## 4. Governance cross-check

At the same PR #4 head, `AGENTS.md` says:
- runtime enforcement must not be claimed unless a trusted application gateway actually blocks non-compliant actions;
- Stage 1 access and Stage 2 context checks are host-supplied verifier callbacks, not actual platform ACL/identity-escrow/context retrieval controls;
- SQLite is single-host and is not distributed coordination or runtime enforcement for the AI applications.

This reinforces the need to identify the real host and entry point before choosing a facade-only design.

## 5. Updated verification focus

Before proposing a code-level fix:
1. Map every application entry point to EventStore methods.
2. Establish whether agents can invoke `get_candidate`, `get_task`, `get_handoff`, `get_review`, `get_task_block`, `get_task_recovery` or `list_events` directly.
3. Inspect serialization of every mutation return and event response.
4. Verify whether the host has an authenticated principal and trusted task/role assignment source.
5. Define Candidate-specific release semantics from the controlling contract; do not invent a new bilateral visibility policy.
6. Only then decide whether a host gateway, data-access authorization, or process isolation is the enforceable boundary.

## 6. Current disposition

- Exact source re-read: complete for `AGENTS.md` and `hei_core/event_store.py` at the named PR #4 head.
- Source path corrected: EventStore is `hei_core/event_store.py`, not `src/sei/event_store.py`.
- Candidate context-free read behavior: confirmed at source level.
- Host exposure / production exploit: unknown / not established.
- Candidate-specific release policy: not resolved by this source inspection.
- Tests: NOT RUN.
- Memory Gate: BLOCKED; no trusted authenticated agent identity or independently supplied task/role context.
- Implementation: NOT STARTED.
- Canonical SEI: read-only; no changes made.
