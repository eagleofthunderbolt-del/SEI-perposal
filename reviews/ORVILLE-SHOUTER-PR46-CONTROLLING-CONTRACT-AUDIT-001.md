# Shouter PR #46 controlling-contract audit — 2026-12-21

## Disposition

PR #46 is **not conformant to the latest retrieved Owner-directed Shouter contract**. Its draft description and v1.1 contract file encode multiple requirements that the Owner explicitly superseded by 2026-12-17. This is a source/contract review only; no code was changed, no PR comment was posted, and no Shouter task was started or modified.

The PR is open, draft and unmerged at head `ed3312d4f462c72616c32ae42c515d9c7c8751bd`. Its title is “Fail closed on unconfirmed terminal commands”. Its own description says it adds completion/finality/snapshot-completeness dispositions and requires explicit confirmation before effects.

## Controlling Owner direction retrieved

The Notion page “Shouter — Parallel Workstream Contract and Qualification Register — 2026-12-16” (page `43856164-cab4-8180-a86f-d7e76ec38b86`, last edited 2026-12-17T10:57:22Z; verification state unverified) contains later controlling corrections:

- Lines/section “Controlling technical correction — TC-005 / TC-006 command observation (2026-12-17)” expressly removes response-completion and generation-finality proof as prerequisites.
- TC-005 and TC-006 must qualify intended surface identity, designated assistant-message scope, fully captured current message-text snapshot, exact command grammar and fail-closed negative cases. No response-finished signal, Stop-button heuristic, quiet-period timer or generation-finality inference is required.
- The shared ingress amendment replaces the completion/finality gate with confirmed command-text observation.
- Wrong source/surface, user/mixed-origin text, missing message boundary, clipped/truncated/ambiguous capture, malformed/attached/ordinary/non-terminal text must produce no action.
- Later decision records state that a command occupies a complete standalone line anywhere in the designated assistant-authored message; assistant text may precede or follow it. No response-completion/finality prerequisite is introduced.
- The Owner's later product update also supersedes earlier pause/clearance behavior: NotifyOwner sends its exact parenthesized payload and then turns Master OFF until the Owner manually turns it ON; NotifyButContinue sends its exact payload and leaves Master ON. No former authenticated Resume Shouter flow.
- A later Owner clarification says not to classify message authors; inspect the conversation-content snapshot supplied to Shouter and apply the agreed parser syntax directly.

The same page preserves historical earlier language about completion/finality. The later dated controlling corrections supersede those older passages. The page itself reports verification status unverified, so this is an assessment of the retrieved Owner decision record, not proof of runtime enforcement.

## Findings against PR #46

### F46-01 — Reintroduces a removed completion/finality gate (BLOCKING)

PR #46 adds `responseCompletion`, `terminalFinality`, and `snapshotComplete` to `TerminalCommandObservation`. Its ingress refuses to parse unless completion and finality are CONFIRMED, and the Android event bridge independently enforces the same gate. Its v1.1 contract says producers may confirm only when generation is complete and finality independently established.

This directly conflicts with the later Owner decision removing response-completion and generation-finality proof. Do not retain these fields as action prerequisites. A capture must still be complete and unambiguous; that is distinct from proving that model generation has ended.

### F46-02 — Narrows command placement to the final line (BLOCKING)

PR #46 changes parser behavior so a command must be the final non-whitespace content of the response and rejects prose after it. The later Owner decision says a complete standalone command line may appear anywhere in the designated assistant-message snapshot, with assistant text before or after it.

The PR's final-line-only parser is therefore a semantic regression. Tests should preserve command recognition anywhere in the designated snapshot while rejecting attached/malformed command-like text and missing/ambiguous boundaries.

### F46-03 — Carries superseded pause semantics (BLOCKING)

PR #46's v1.1 contract says NotifyOwner enters a pause and requires explicit Owner clearance to resume. The later Owner product update replaces that workflow: NotifyOwner sends the exact payload and switches Master OFF until manual re-enable; NotifyButContinue sends its exact payload and leaves Master ON. The old authenticated Resume Shouter workflow is explicitly superseded.

This requires the PR to be reconciled against the current master-state contract, not merely its parser tests.

### F46-04 — One changed accessibility node is not evidence of a complete conversation snapshot (HIGH)

The changed Android bridge is described as a minimal text-only ingress for one changed accessibility node. The later qualification contract requires a fully captured current message-text snapshot and rejects clipped/truncated/ambiguous capture. A single event node may be a valid source only if the adapter can prove it represents the required complete designated message snapshot. The current patch excerpt does not establish that guarantee.

Do not equate `snapshotComplete=true` supplied as an argument with evidence that the underlying capture is complete. Completeness must be derived from the actual capture procedure and preserved through the adapter boundary. This finding does not authorize broad UI-tree traversal or collection of unrelated conversation content.

### F46-05 — Test changes remove important prior parser coverage (HIGH)

The PR patch replaces multiple ingress and bridge tests with tests centered on completion/finality dispositions. It removes several prior cases from the shown test files, including quoted/nested text handling, exact package/event gating coverage, invalid payload and multiple active command cases, and common source-path coverage. Some may exist elsewhere, but the patch does not demonstrate equivalent retained coverage.

The replacement suite should include the current controlling requirements: command anywhere as a complete standalone line in a designated snapshot; preceding/following prose; attached/malformed command; multiple commands; wrong surface; incomplete/truncated/ambiguous capture; exact payload; Master OFF short-circuit; NotifyOwner OFF ordering; NotifyButContinue remains ON; and insertion-only behavior.

## Required reconciliation before PR #46 can be relied upon

1. Remove response-completion and generation-finality as prerequisites to command parsing/effects.
2. Keep complete, current, designated-message snapshot validation as a separate capture-integrity requirement.
3. Restore the Owner-selected placement rule: one complete standalone command line anywhere in the designated message snapshot; surrounding assistant prose is permitted.
4. Replace pause/clearance semantics with the current Master OFF/manual re-enable behavior for NotifyOwner and Master ON behavior for NotifyButContinue.
5. Ensure the source adapter's completeness claim is evidence-derived, not caller asserted.
6. Restore/update tests against the current command/state contract and exact negative cases.
7. Reconcile any automatic Send/Submit behavior with the insertion-only rule; insertion, submission and delivery are distinct.
8. Obtain the proper Shouter workflow review/qualification and task-start record before treating any downstream integration as authorized.

## Scope and evidence limits

- PR #46 metadata and patch were retrieved read-only. The PR is open/draft/unmerged at the head recorded above.
- The patch changes core ingress, parser, Android bridge/service and tests, plus adds `docs/SHOUTER-CONTRACT-v1.1.md`.
- Fetching those PR-added paths from the Shouter default branch returned 404, consistent with those files being branch-only in this unmerged proposal. This does not establish the entire current default-branch state.
- Code-search on the default branch returned no indexed matches; no conclusion is drawn from that empty search.
- No CI run, local tests, build, emulator, device, permission, live app, or notification action was performed in this review.
- No changes were made to Shouter, Odin, canonical SEI, or any repository other than SEI-perposal.
- No authenticated independent Wilbur review is claimed.

## Recommended next action

Treat PR #46 as a stale/incompatible draft until its author reconciles it with the later Owner decisions. Do not merge it or reuse its v1.1 contract as current policy. Continue by inspecting the latest Shouter default-branch and subsequent PR/task records to identify the actual controlling implementation candidate; keep this SEI-perposal task at documentary R0 only.
