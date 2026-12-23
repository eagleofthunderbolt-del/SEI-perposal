# SEI Mainline vs Workflow Candidate: Provenance Clarification 001

- **Status:** PREPARATORY RECONCILIATION NOTE
- **Date checked:** 2026-12-22
- **Canonical repository:** `eagleofthunderbolt-del/SEI` (read-only)
- **Proposal destination:** `eagleofthunderbolt-del/SEI-perposal`
- **Related PR:** SEI draft PR #4
- **Related proposal records:** `CANDIDATE-VISIBILITY-HOST-BOUNDARY-INVENTORY-001.md`, `CANDIDATE-ASSESSMENT-VISIBILITY-DECISION-RECORD-001.md`
- **Authorization:** No canonical repository changes, merge, implementation, or policy adoption authorized.

## 1. Why this clarification is necessary

The prior host-boundary inventory accurately inspected commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`, but that commit is the head of draft PR #4, not the current default-branch head. Describing it simply as the canonical repository snapshot can blur the distinction between the repository's default branch and an unmerged candidate. This note corrects that provenance distinction.

## 2. Current repository and PR state

Read-only GitHub metadata returned:

- Default branch: `main`
- Current `main` head: `e8d858dba2fa399dd68f009e06d682d034995aa0`
- Main tree: `3dca19b4d8425c79febf01e5bd00fdaf61abfdd4`
- Main tree recursive response: not truncated; three entries total:
  - `REPOSITORY-TRANSFER.md`
  - `docs/OWNER-FACING-RESPONSE-AND-SHOUTER-COMMAND-PROTOCOL.md`
  - `docs/` directory
- Draft PR #4 remains OPEN and DRAFT, unmerged:
  - Head branch: `reconciliation/workflow-v0.3`
  - Head SHA: `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
  - 82 commits, 30 changed files, 4,642 additions reported by PR metadata.
  - PR title: `[DRAFT] HEI reconciliation candidate v0.3: workflow, two-stage review and recovery`

The compare between PR #4 head and current main reports a diverged history. The candidate head is not an ancestor of current main. The PR's recorded merge base is the repository's initial commit. The PR has not been merged.

## 3. Correct interpretation of the host-boundary finding

There are two different scopes:

### Current default branch

The current `main` tree does not contain `hei_core/event_store.py`, the EventStore implementation, or an agent-facing service. It consists of repository-transfer documentation and the Owner-facing Shouter command protocol. Therefore, no EventStore gateway or service can be inferred from current main because the EventStore candidate itself is not present on main.

### Unmerged workflow candidate in PR #4

The prior host-boundary inventory inspected the complete recursive tree at PR #4's exact head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`. In that candidate tree:
- the EventStore reference implementation is present;
- the module describes itself as a single-host SQLite reference, not an application authentication system;
- the CLI exposes Memory Gate validation only;
- no actual AI application response/action entry point is integrated;
- PR #4's own body explicitly says neither actual AI application's response/action entry point is integrated.

Thus the accurate statement is:

**No actual agent-facing EventStore host integration is present in the inspected PR #4 candidate, and the EventStore candidate is not present on current main. External application integration and deployment state remain unknown.**

This is not evidence of a production vulnerability, nor evidence that a production host is safe.

## 4. Governance and security implications

- PR #4 remains draft and unmerged. Its candidate implementation must not be described as deployed, adopted, or part of current main.
- The prior static concern remains scoped to the unmerged reference-store candidate: actor-unscoped aggregate retrieval and mutation responses that return the aggregate.
- The actual external AI application repositories and deployed host call graphs remain unidentified in this investigation.
- The Owner visibility decision remains UNRESOLVED.
- No tests were run as part of this metadata/tree reconciliation.
- No implementation or Candidate promotion is authorized.
- Phase 2 remains PAUSED.
- Canonical SEI was queried read-only only.

## 5. Required next evidence

1. Preserve the distinction between current main and unmerged PR #4 in all future reports.
2. Identify the actual AI application repositories from Owner-designated sources or explicit repository links.
3. Inspect their authenticated request/action entry points and trace any calls to the candidate EventStore or equivalent state store.
4. Reconcile the Owner visibility policy before proposing access-control implementation.
5. Treat PR #4 as an unmerged candidate until its governance and review gates are independently satisfied.

This note supersedes any ambiguous wording in earlier proposal reports that could be read as saying PR #4's EventStore is already part of current canonical main.
