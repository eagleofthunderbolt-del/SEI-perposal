# Shouter repository topology and current-contract reconciliation — 2026-12-21

## Scope and evidence boundary

Read-only inspection of Shouter repository metadata, branch inventory, PR #8/#9/#10/#16/#46, the `shouter-contract-v1.2` branch document, and the Notion “Shouter — Parallel Workstream Contract and Qualification Register — 2026-12-16” through its append-only Owner corrections dated 2026-12-17.

All writes for this report are confined to SEI-perposal. No Shouter/Odin/canonical SEI changes, comments, merges, tests, builds, emulator/device actions or live platform interactions occurred. Notion record verification status is unverified; its contents are treated as documentary Owner decisions, not runtime proof.

## 1. Repository topology correction

Shouter default branch is `main`, latest inspected commit `0aa85d4306a6d90f83cf7aa82153c1320432b2b8`, message “Keep only the Shouter plugin project on main”.

The repository has numerous parallel Android implementation/qualification branches, including:
- `hei-pilot-002/shouter-state-core-qualification`
- `hei-pilot-002/shouter-command-observation`
- `hei-pilot-002/shouter-ingress-boundary-fix`
- `hei-pilot-002/shouter-t-002-core`
- `shouter-contract-v1.2`
- `fix/terminal-ingress-payload-safety`
- multiple `hei-pilot-002/*` and `shouter/*` integration branches.

Therefore, the earlier statement that the Android implementation was simply “in branches and draft PRs” is correct but incomplete: the default branch is deliberately plugin-only, and the Android development history is fragmented across numerous unmerged branches/PRs. A default-branch-only audit cannot establish current Android implementation state. A branch/PR lineage map is required.

## 2. Authoritative current product correction

The Notion qualification register append at 2026-12-17 records:
- Owner removed response-completion and generation-finality proof as prerequisites for recognition (TC-005/TC-006 correction).
- Owner selected command-placement Option B: a complete standalone command line anywhere in the designated assistant-authored message; assistant prose may appear before or after.
- Owner product update #7799838845 superseded NotifyOwner pause/authentication/clearance/Resume Shouter with exact-payload notification followed by Master OFF until manual Owner ON.
- NotifyButContinue sends exact payload and leaves Master ON.
- ImDeactivating inserts exactly `Wake up and read`.
- Auto Follow is a separate direct ON/OFF toggle; Master OFF overrides all Shouter activity.
- Automatic submission is not approved; send/replace/focus semantics remain unresolved.
- TC-003 through TC-009 remain qualification preparation only / not promoted / not assigned / not started in the retrieved register.

These dated append-only Owner corrections supersede earlier historical sections of the same register, including the 2026-12-16 response-completion/finality wording and old pause/clearance semantics.

## 3. T-002 core amendment lineage

PR #8 is open/draft/unmerged at head `b1f3f232fde63020861762d53b90c6f23ab825d9`. Its body records AI B's scoped acceptance of the platform-neutral T-002 implementation at code/test commit `a2328be9c07e3e356a7beef6b09a58dab2ed832d`, and exact-head JVM/build CI evidence for the accepted implementation and documentation-only follow-ups. This acceptance is limited to the platform-neutral T-002 core, not full product acceptance.

PR #10 is open/draft/unmerged at head `df074c0b7aebf93f681bb416ac33ba7f92f89425`. It removes response-completion and generation-finality fields and requires observed text/snapshot dispositions. Its body says it preserves terminal-position parser behavior and old pause/clearance semantics, but those two aspects were superseded by later Owner decisions:
- Option B was selected after PR #10: standalone command line anywhere in the designated assistant message.
- Owner product update #7799838845 replaced pause/clearance with Master OFF/manual ON.

PR #10's exact-head CI evidence is JVM unit tests and debug APK assembly only; no Android instrumentation/live integration is established by that evidence. PR #10 is not merged, and downstream TC-005/TC-006 remain unpromoted/unassigned/unstarted in the retrieved register.

PR #16 contains the state-core qualification candidate. The register records Owner Option B and parser correction at commit `5efc769020d6c273d6c675198358db371348405d`. PR #16 remains open/draft/unmerged at a later CI-split correction head `d993051f71f8e09841d9c2a7498c7c354862de37`. Its historical qualification record says candidate promotion/assignment/task-start were not performed. The record's later exact-head CI history includes unresolved instrumentation/runner failures; do not infer product acceptance.

## 4. PR #46 is incompatible with later Owner decisions

PR #46 remains open/draft/unmerged at head `ed3312d4f462c72616c32ae42c515d9c7c8751bd`. Its description and branch-added `docs/SHOUTER-CONTRACT-v1.1.md` contain three substantive stale requirements:

1. Completion/finality gate: requires confirmed response completion and terminal finality. Superseded by the 2026-12-17 Owner correction.
2. Final-line-only placement: requires command to be the final nonblank line and rejects following prose. Superseded by Owner Option B, which allows a standalone command line anywhere in the designated assistant message, with prose before or after.
3. Old pause/clearance: retains NotifyOwner pause and explicit clearance. Superseded by Owner product update #7799838845, which sends the notification then switches Master OFF until manual ON.

PR #46 also describes a snapshot-completeness requirement. The later current contract requires an actual designated assistant-message text snapshot, but the inspected Owner correction removes generation-finality as a prerequisite. Do not conflate complete text capture with proving the model has finished generating.

## 5. Contract v1.2 branch is also stale

The `shouter-contract-v1.2` branch file labels itself “Owner-approved final protocol revision” but contains:
- response completion/finality based on Stop-control absence and a five-second stability timer;
- command final-line requirement;
- pause/explicit-clearance behavior;
- automatic-submission switch semantics.

These conflict with the later 2026-12-17 Owner correction and product update. The branch document's self-description does not override the later dated Owner decision record. Treat v1.2 as stale historical/proposal content until its provenance and current status are reconciled. It must not be used as controlling current policy.

## 6. Reconciled conclusion

- Main is plugin-only; Android development is distributed across unmerged branches and draft PRs.
- T-002 core has a scoped accepted implementation/review lineage, but this is not end-to-end product acceptance.
- PR #10 corrects the finality gate but predates later command-placement and state-behavior corrections.
- PR #16 contains a qualification-only parser revision aligned to Option B, but is not promoted or started as a downstream production task.
- PR #46 and the v1.2 contract branch encode superseded behavior and should not be treated as current.
- TC-005/TC-006 live platform integration and TC-003/004/007/008/009 remain separately gated in the retrieved Owner register.
- No task promotion, task assignment, task start, action-specific R2 authorization, Memory Gate validation, or live platform capability is established by this report.

## 7. Recommended next work

1. Build a source/branch/PR lineage matrix for the command/state core, with each behavior tied to exact source commit, Owner decision date, reviewer disposition and CI evidence.
2. Mark PR #46 and `shouter-contract-v1.2` as stale against the later Owner corrections; request reconciliation through the authorized Shouter workflow, not by modifying Shouter from this SEI-perposal task.
3. Reassess PR #16's state-core candidate against the latest Owner contract and exact current branch head; distinguish candidate qualification from production task promotion.
4. Only then identify whether any downstream candidate has been promoted, assigned and task-started. No TC-005/TC-006 live integration work should be inferred from T-002's core acceptance.

No independent authenticated Wilbur review is claimed.
