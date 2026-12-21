# Orville SEI Runtime Reality and Enforcement Architecture Audit

**Prepared:** 2026-12-22  
**Workspace:** SEI-perposal / SEIP-RESTART-001  
**Status:** READ-ONLY REPOSITORY AUDIT / PROPOSAL WORKSPACE RECORD  
**Canonical SEI writes:** NONE  
**Runtime tests or deployments:** NOT PERFORMED.

## 1. Executive conclusion

The available repository evidence does not identify a production SEI runtime or an application gateway that enforces the SEI workflow. This is not merely an unlocated software component: the Owner-confirmed project identity recorded on the `reconciliation/sei-workflow-identity` branch explicitly defines SEI as a workflow, not software, app, AI runtime, scheduler, transport or repository. The repository is a supporting workspace containing documentation and experimental/reference code.

The technical implementation branches contain a useful HEI-namespaced reference prototype. They do not establish an operational SEI runtime:
- the technical-foundation README labels the code an isolated implementation branch, not a production deployment;
- its Memory Gate validates snapshots locally, but neither AI application's response-generation or tool-execution entry point is integrated;
- the EventStore depends on injected identity, agent-pair, eligibility, priority, Stage 1 and Stage 2 callbacks;
- the operational smoke test supplies in-process fake credentials and a local SQLite database;
- SQLite is explicitly single-host and not distributed coordination;
- no actual AI application runtime source or production host adapter is present in the inspected repository trees.

Therefore the previous ArtifactResolver/Attestor designs should remain provider-neutral proposals. There is no identified production host, resolver, attestation issuer or enforcement dispatcher to integrate against. Further generic interface expansion has low value until an actual host/provider is identified.

## 2. Scope and evidence method

Read-only inspection of the private canonical repository `eagleofthunderbolt-del/SEI`:
- default branch `main` at `e8d858dba2fa399dd68f009e06d682d034995aa0`;
- `implementation/hei-technical-foundation` at `2a2e2c2157f3228c90cb6f1369019156a0ad49ff`;
- `mvp/initial-memory-gate` at `d4d5224cbb6025171782ee54de4cfa56835b1ddc`;
- `test/hei-operational-smoke` at `8c333e5fdb925771429f13d23d1084c37bb5798a`;
- `reconciliation/sei-workflow-identity` at `a8389bd5270b3be5ebd6ef3b68c534a2a2612f5e`;
- `integration/workflow-contract-v0.2` at `a497ff25b41155468277b6616496b7cc3d4ac597`;
- `evidence/migration-cryptographic-completion-004` at `b25e8f4b8f44205b06219b5e27e8ec57e31eb5ec`;
- `work/sei-independent-review-2026-12-20` at `caa1c0682715153f76cf9bebcf5f868f4c4a8e7b`.

Inspected repository metadata, recursive trees, selected README/AGENTS/STATUS/identity/workflow/Memory Gate/EventStore/test files, open PR metadata and selected Actions run/job metadata. This is a bounded repository audit, not an exhaustive audit of private external deployments, local devices, unconnected applications or systems not represented in connected repository access.

## 3. Canonical default branch reality

At audit time:
- default branch: `main`;
- head commit: `e8d858dba2fa399dd68f009e06d682d034995aa0`;
- recursive tree: three tracked paths only:
  - `REPOSITORY-TRANSFER.md`;
  - `docs/OWNER-FACING-RESPONSE-AND-SHOUTER-COMMAND-PROTOCOL.md`;
  - `docs/` directory.

The canonical default branch therefore does not contain the HEI EventStore, Memory Gate, task engine, packet builder, diagnostics implementation, application gateway or workflow runtime. It contains project/transfer documentation and the response/command protocol.

The repository metadata reports default branch `main`; the inspected implementation and reconciliation branches are separate refs and must not be conflated with canonical main.

## 4. Owner-confirmed project identity record

The file `PROJECT-IDENTITY.md` on branch `reconciliation/sei-workflow-identity` states:
- SEI is a workflow performed by the Owner and participating AI applications.
- SEI is not software, an app, an AI runtime, scheduler, transport or repository.
- This GitHub repository is a supporting project workspace.
- Its code is experimental/reference code and not the workflow itself.
- Passing tests do not establish that the workflow is followed or operationally validated.

The branch README repeats the same distinction and says current baseline reconciliation and operational preflight remain incomplete.

PR #5, “Clarify SEI as the workflow and preserve HEI as history,” is OPEN, DRAFT and UNMERGED. Its body describes the identity/naming clarification as Owner direction and says it does not change workflow authority, pilot status or operational conformance. The file itself labels the identity record “Owner-confirmed, 2026-12-19.” Since PR #5 is unmerged, this audit records the content as a clearly attributed Owner-confirmed proposal/branch record, not as content present on canonical main.

## 5. Reference implementation branches

### 5.1 MVP Memory Gate branch

Branch `mvp/initial-memory-gate` contains:
- `AGENTS.md`, `MVP.md`, `STATUS.md`;
- `validate_memory_gate.py`;
- `hei_contracts.py`;
- `memory-header.json` fixture;
- unit tests and GitHub Actions workflow.

The MVP instructions explicitly say the checked-in manifest is a CI fixture, not evidence that a Gate was performed for a later response. The validator checks task/role fields, timezone-aware retrieval time, source paths, SHA-256 snapshots and exact quotations. Its own MVP contract says validation does not prove that an AI read the files before composing the manifest; application-level retrieval provenance and entry-point integration are required.

The branch's CI run #49585468810 for commit `d4d5224cbb6025171782ee54de4cfa56835b1ddc` completed SUCCESS. That validates the configured branch workflow, not per-response enforcement in an AI application.

### 5.2 Technical foundation branch

Branch `implementation/hei-technical-foundation` contains a Python package:
- SQLite EventStore;
- local Memory Gate snapshot validator;
- review packet builder;
- diagnostics benchmark evaluator;
- unit/integration tests;
- GitHub Actions test workflow.

Its README explicitly labels this an isolated reference implementation, not a production deployment. It explicitly states:
- neither AI application's actual response-generation or tool-execution entry point is integrated with Memory Gate;
- the review-packet builder does not create hosting-platform ACLs, identity escrow or a secure append-only evidence store;
- diagnostics does not collect agent telemetry, trigger runs or independently acquire source records;
- no agent application/runtime source code was found in the accessible HEI repository or installed repositories;
- SQLite is a local single-host reference, not a distributed database or multi-host concurrency authority.

The branch CI run #49585640007 for commit `2a2e2c2157f3228c90cb6f1369019156a0ad49ff` completed SUCCESS. This is repository unit-test evidence only.

### 5.3 Operational-smoke branch

Branch `test/hei-operational-smoke` contains the reference implementation plus `tests/test_operational_smoke.py` and a unified CI workflow.

The smoke test creates:
- an in-memory Python credential dictionary mapping test tokens to `Principal` values;
- an `authenticate(context)` function that looks up those fake credentials;
- two in-process agent contexts and one Owner context;
- a local SQLite database under pytest's temporary directory;
- injected agent-pair, eligibility and priority callbacks, with the latter two returning `True`.

It then exercises Candidate qualification, priority, promotion, selection, Owner authorization, assignment and Implementer acceptance. This is useful integration coverage for the reference EventStore contract. It is not a real two-AI application test, external authentication test, deployed host test or distributed concurrency test.

The branch's `AGENTS.md` itself says the SQLite implementation is single-host and must not be treated as distributed coordination or runtime enforcement for the AI applications.

CI run #49607494915 for commit `8c333e5fdb925771429f13d23d1084c37bb5798a` completed SUCCESS. The job shows the combined test suite and committed Memory Gate fixture validation passed. It does not show real application entry-point enforcement.

## 6. Identity and enforcement boundary findings

### F-RUN-01 — No SEI runtime is established

**Finding:** No production SEI runtime is identified in the inspected canonical main tree or HEI prototype branches.

**Confidence:** High for the inspected repository evidence.  
**External deployment status:** Unknown; not ruled out.

### F-RUN-02 — Memory Gate is a library/CLI/CI control, not an application-entry-point gate

The technical foundation implements `validate_memory_snapshot` and `validate_memory_event`. The latter accepts independently expected commit, tree, agent ID, role and task ID as function arguments. Its own docstring says these values must come from a trusted caller outside the event manifest and that the manifest's identity is a claim, not authentication.

This is a sound separation in the validator's contract. However, the inspected repository does not supply the actual trusted caller/application gateway that authenticates the principal, resolves current task/role and prevents response/action execution when validation fails. The reference code cannot enforce those conditions merely by existing in the repository.

### F-RUN-03 — EventStore authentication is an injected integration seam

The EventStore constructor requires an `identity_verifier` and `agent_pair_resolver`; eligibility, priority, Stage 1 access and Stage 2 context checks are callbacks. The EventStore documents that the host application must supply the trusted verifier and approved policy callbacks.

The operational smoke test supplies a local fake credential map. That demonstrates callback behavior under controlled test conditions, not production authentication or application identity binding.

### F-RUN-04 — Review isolation and artifact integrity remain host responsibilities

The reviewed reference code requires Stage 1 and Stage 2 verifier callbacks and fails closed when absent or when they return anything other than `True`. The callback contract alone does not establish that it actually enforces Reviewer ACLs, resolves packet/artifact bytes, recomputes digests, or checks provenance. Prior F-ART-01 remains an accurate source-level concern for the unmerged PR #4 snapshot, not a production exploit claim.

### F-RUN-05 — Local concurrency is not shared workflow authority

The EventStore uses SQLite transactions and `BEGIN IMMEDIATE` for local serialized writes. The README and AGENTS explicitly limit it to single-host operation. No shared production database, network lock service, distributed coordinator or multi-host authority was identified.

### F-RUN-06 — CI is repository-local validation only

GitHub Actions runs tests and validates committed fixtures. The workflows use `contents: read`, checkout the repository, install Python dependencies and execute pytest/fixture validation. They do not integrate with the ChatGPT Web or Android response/action entry points, authenticate agent sessions, enforce live task roles or act as a generic project test executor.

## 7. Branch and PR status interpretation

Relevant PRs returned OPEN and UNMERGED:
- PR #1: HEI MVP Memory Gate/evidence contracts (non-draft at last search).
- PR #2: HEI technical foundation (draft).
- PR #4: HEI reconciliation candidate v0.3 (draft).
- PR #5: SEI workflow identity clarification (draft).
- PR #6: Notion knowledge-record migration (draft).

PR #4 explicitly states its smoke test uses simulated credentials and in-process agents, SQLite is single-host, and neither AI application's response/action entry point is integrated. It also labels Stage 1/Stage 2 callbacks as host-supplied, not platform ACL or context retrieval controls.

PR #5 explicitly says its identity/naming clarification does not change pilot status or operational conformance.

The `reconciliation/sei-workflow-identity` branch head `a8389bd5270b3be5ebd6ef3b68c534a2a2612f5e` has two completed failing CI runs (#50527316889 and #50526951569) in the returned metadata. The available job-step summary did not expose a step-level failure reason. Do not infer the cause or treat the branch as CI-validated. This is separate from the successful older smoke/foundation branch runs.

## 8. Consequence for the artifact-attestation proposals

The existing ArtifactResolver/ArtifactAttestor proposal remains useful as a future host contract, but there is currently no evidence-based integration target.

Do not:
- invent a production host or issuer;
- wire a resolver to the Owner's GitHub credential and call that agent authentication;
- treat an EventStore callback as proof of platform enforcement;
- interpret successful CI as live workflow conformance;
- call the local SQLite store a shared workflow authority;
- promote any historical HEI branch into canonical SEI main without Owner adoption and the required review.

The highest-value next input is not another abstract interface. It is identification by the Owner of the actual application/runtime or orchestration surface, if one exists, together with the trusted identity/task provider and the boundary that can block an action.

## 9. Recommended next actions

1. Preserve this audit as the current evidence-based runtime baseline.
2. Keep the ArtifactResolver/Attestor and integration-map documents proposal-only.
3. Reconcile any future implementation proposal against canonical SEI main and the Owner-confirmed SEI-as-workflow identity record, not historical HEI branch code alone.
4. If an actual runtime/host is identified, inspect its authentication, task/role source, Gate invocation, action dispatcher, artifact resolver and Stage 1/Stage 2 consumers read-only first.
5. Only after host/provider evidence, Owner policy decisions, task-specific authorization and successful required Memory Gate should implementation be considered.

## 10. Activity and assurance status

- Canonical SEI inspected read-only; no files, branches, PRs, issues or settings changed.
- SEI-perposal is the only authorized write workspace.
- No tests, builds, deployments, device actions, live application interactions or outbound messages performed in this audit.
- No independent Wilbur review or authentication claimed.
- External/private deployments not represented in connected repository evidence remain UNKNOWN.
- This report is an Orville read-only audit, not adopted SEI policy.
