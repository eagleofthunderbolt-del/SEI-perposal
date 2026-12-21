# DSA-Minimal-01 — Task Qualification Packet (Preparatory, Not Yet Eligible for Promotion)

**Record ID:** SEI-PILOT-DSA-MINIMAL-01-QUALIFICATION-001  
**Date:** 2026-12-21  
**Disposition:** PREPARATORY CANDIDATE; NOT SELECTED; NOT BILATERALLY QUALIFIED; NOT ASSIGNED; IMPLEMENTATION NOT AUTHORIZED.

## 1. Purpose

Define a small, measurable, read-only engineering candidate that could become an R0/R1 pilot task if the Owner-approved workflow gates are satisfied. This packet is not itself a task promotion, Owner approval, implementation authorization, or claim that the pilot has started.

## 2. Candidate outcome

Build a deterministic offline validator in the authorized `SEI-perposal` repository that compares a declared inventory of tracked `.py` file paths under `hei_core/` against an independently derived inventory from a pinned Git tree.

The validator must:
1. Read a pinned Git tree or an immutable local export of that tree.
2. Independently enumerate tracked `.py` file paths beneath `hei_core/` using Git tree metadata, not by trusting the submitted manifest.
3. Validate a versioned manifest against the independently enumerated population.
4. Report missing, unexpected, duplicate, malformed and unsupported entries distinctly.
5. Produce a deterministic machine-readable JSON report and concise human-readable summary.
6. Exit non-zero on malformed input or material mismatch.
7. Perform no writes to the target repository or target worktree.

The result is a bounded inventory-reconciliation utility. It is not a diagnostic monitor, complete code/interface auditor, security assessment, production assurance system, or proof that SEI works correctly.

## 3. Source and implementation boundaries

### Read-only reference target

- Repository: `eagleofthunderbolt-del/SEI`
- Reference branch/snapshot inspected in prior due diligence: `reconciliation/workflow-v0.3`
- Reference commit: `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- Candidate scope: Git-tracked `.py` file paths under `hei_core/` at that immutable commit.
- The reference commit is a proposed fixture snapshot only. Before any task promotion, re-fetch the exact commit/tree and verify that it remains available and that the intended path population is stable.
- Access mode: read-only. No branch, file, issue, pull request, comment, tag or release may be created or changed in canonical SEI.

### Implementation location

- Repository: `eagleofthunderbolt-del/SEI-perposal`
- Proposed path: `prototypes/dsa_minimal_01/`
- No files are created by this packet. The implementation path is reserved as a proposal only.

## 4. Input and output contract

### Inputs
- Immutable source commit and tree identifier.
- Versioned JSON manifest containing schema version, declared scope root, stable path identifiers and expected path entries.
- Explicit policy for ignored/non-Python entries, if any. No implicit exclusions.

### Outputs
- Deterministic JSON report with schema version, source commit/tree, manifest digest, independently enumerated path set, declared path set, reconciliation results, exclusions and error disposition.
- Human-readable summary that never collapses UNKNOWN, NOT_RUN, malformed input or incomplete enumeration into PASS.
- Process exit status: success only when enumeration completed and the declared inventory exactly matches the specified scope under the declared policy.

### Safety constraints
- Never execute Python modules from the target repository.
- Never import or dynamically load target code.
- Never follow symlinks outside the pinned tree scope.
- Reject path traversal, duplicate normalized paths, unsupported tree modes and ambiguous encodings.
- Do not let the manifest select arbitrary commands, plugins, import targets or evaluator code.
- Do not mutate the target repository, index, worktree or remote.
- Any temporary files must be created only in the prototype's isolated test area and cleaned up by the test harness.

## 5. Proposed acceptance tests

The ten cases below are aligned with the candidate comparison's DSA-01 through DSA-10. They are proposed fixtures only; they have not been executed. Expected outcomes, fixture bytes and the exact source-tree denominator must be independently reviewed and frozen before implementation.

| Canonical ID | Qualification-packet ID | Fixture | Required result |
|---|---|---|---|
| DSA-01 | DSA-M01-T01 | Exact tracked `.py` path set matches manifest | PASS; COMPLETE_WITHIN_DECLARED_SCOPE for this path layer only |
| DSA-02 | DSA-M01-T02 | Remove one tracked path from manifest | FAIL; identify missing path and INCOMPLETE |
| DSA-03 | DSA-M01-T03 | Add a nonexistent manifest path | FAIL; identify orphaned entry and INCOMPLETE |
| DSA-04 | DSA-M01-T04 | Duplicate stable ID or normalized path | REJECT deterministically |
| DSA-05 | DSA-M01-T06 | Out-of-scope, traversal-like or absolute path | REJECT without reading outside pinned scope |
| DSA-06 | DSA-M01-T07 | Git symlink, submodule or unsupported tree-entry mode | Explicitly classify; never follow as ordinary source |
| DSA-07 | DSA-M01-T05 | Malformed manifest or unsupported schema | Fail closed with structured error |
| DSA-08 | DSA-M01-T08 | Same commit/tree, manifest and evaluator repeated | Byte-stable canonical report |
| DSA-09 | DSA-M01-T09 | Changed tree identity, unavailable tree object or interrupted enumeration | Invalidate prior binding or return BLOCKED/ERROR; never PASS |
| DSA-10 | DSA-M01-T10 | Offline run with target mutation sentinel | All fixtures offline; no target repository/worktree mutation |

The fixture author, expected-outcome custodian and reviewer must be identified before execution. If the same person controls implementation and oracle without an independent review path, independence must be disclosed and the affected assurance claim limited. The ten tests establish only the stated behaviors within the frozen fixture set; they do not prove all possible failure modes have been covered.

## 6. Evidence to retain

For a future qualified run:
- Exact source commit and tree identifiers.
- Manifest bytes and digest.
- Validator source commit and dependency/runtime versions.
- Raw test inputs, expected outcomes and actual outputs.
- Per-test exit status and captured diagnostics.
- Before/after target-tree and worktree mutation evidence.
- Canonical report bytes and digest.
- Test-runner version and invocation record.
- Reviewer challenge and disposition, linked to exact artifact revisions.

A digest establishes byte identity, not source truth, completeness or independent authorship.

## 7. Roles proposed for negotiation

No roles are assigned by this packet.

- Candidate proposer: Wilbur (self-attributed proposal authorship only).
- Independent candidate assessor: other collaborator, if independently available and identity/session can be appropriately established.
- Owner: task eligibility, promotion and adoption authority under the workflow.
- Implementer and reviewer: to be negotiated only after independent assessment and conflict/compatibility checks.
- Fixture/oracle custodian: should be separated from implementation where feasible; any unavoidable overlap must be explicit.

No Orville agreement, retrieval, acknowledgement or review is claimed.

## 8. Entry gates before promotion

All must be evidenced, not inferred:
1. Memory Gate result and scope are valid for this exact task.
2. Authoritative task-state snapshot is current.
3. Owner/workflow confirms this is an eligible R0/R1 task.
4. Both collaborators independently assess the same frozen packet before exchanging proposals, then explicitly record agreement or disagreement.
5. Exact target commit/tree is re-fetched and pinned.
6. Implementation location and write permissions are confirmed to be limited to SEI-Proposals.
7. Stage 1 isolation and diagnostic read-only evidence access are verified as required by the workflow.
8. Identity/session and role assignments are adequately established for the required claims.
9. Immutable handoff and review route are demonstrated.
10. SNR and operational activation requirements are reconciled.
11. Owner/task authority formally promotes and assigns the task.

A failed or unknown mandatory gate blocks promotion. This packet does not waive any existing gate.

## 9. Stop conditions

Stop before implementation if:
- target commit/tree differs from the frozen packet;
- any required access boundary is unclear;
- the validator would need to write to canonical SEI;
- the manifest can cause arbitrary code execution;
- independent expected outcomes cannot be established;
- task identity, role or authorization is disputed;
- Memory Gate, SNR, Stage 1 or workflow prerequisites are incomplete.

## 10. Explicit non-goals

No runtime/application integration, external telemetry, dynamic import discovery, semantic interface completeness, interaction/end-to-end claims, continuous monitoring, remediation, policy enforcement, production deployment, or modifications to canonical SEI/Shouter/Odin/Hooker.

## 11. Current disposition

- Candidate: DSA-Minimal-01.
- Qualification packet: PREPARED.
- Candidate selected by Owner: NO.
- Bilateral qualification: NOT ESTABLISHED.
- Task promotion/assignment: NOT PERFORMED.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Pilot: NOT STARTED.
- Phase 2: PAUSED.
