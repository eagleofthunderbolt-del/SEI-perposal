# SHOUTER-T-002 acceptance-gap matrix against controlling Owner decisions — 2026-12-21

## Purpose and evidence boundary

This matrix reconciles the SHOUTER-T-002 task record, its append-only Owner corrections, narrow implementation/review records for PRs #11–#14 and #20, and the separate TC-010 qualification record. It is a read-only source assessment recorded in SEI-perposal.

No changes were made to Shouter, Odin, canonical SEI or Notion. No tests/builds/device actions/live app interactions/comments/merges were performed. CI outcomes below are retrieved historical exact-head records, not newly executed runs.

The Shouter task record contains an Owner-directed role consolidation: ChatGPT/AI A now holds both Implementer and Reviewer roles for Shouter. New self-review must be labeled SELF-REVIEW — NOT INDEPENDENT REVIEW. Historical AI B reviews remain valid for the exact artifacts they reviewed. Do not claim a new independent Wilbur/AI B review.

## 1. Controlling product decisions

The latest Owner corrections supersede earlier conflicting task prose and candidate implementations:

- Shouter parses the supplied conversation-content snapshot directly; no separate author-classification layer.
- No response-completion or generation-finality proof is a prerequisite.
- The active reserved command grammar is a complete standalone column-zero `> //Shouter-` line; nested blockquotes and fenced-code occurrences are excluded; multiple active commands are ambiguous and fail closed.
- Fresh install: Master OFF.
- Auto Follow is separate and independently initialized/toggled.
- Legacy Master migration is one-time/idempotent: absent OFF; paused OFF; active/not-paused ON; cleared/resumed ON; corrupt/unreadable OFF. Persist/read back before declaring migration complete.
- NotifyOwner: attempt exact validated notification payload, then Master OFF regardless of POSTED/DENIED/FAILED/exception; remain OFF until Owner manually turns Master ON. A local post result is not proof of receipt/read.
- NotifyButContinue notifies and leaves Master ON.
- ImDeactivating requests exact insertion text `Wake up and read`; it does not imply Send/Submit.
- Owner explicitly removed general response/identity ledgers, tombstones, ledger migrations, ledger-based deduplication, 10,000-entry retention and 256-active-request/queue ceilings.
- Automatic submission is not approved.

The qualification register is marked unverified; these are documentary Owner-decision records, not proof of runtime enforcement.

## 2. Increment-by-increment matrix

| Increment / artifact | Evidence and narrow disposition | Current relationship to controlling decisions | Remaining gap / treatment |
|---|---|---|---|
| PR #11 adapter contracts | Exact head `862ef56e6e6606e32ac9c31b3908000379c3f356`; historical AI B accepted the narrow platform-neutral adapter-contract increment; exact-head workflow #198 passed JVM tests/build. | Contract/fake boundary remains useful; it does not implement observers. | No real Chrome DOM or Android Accessibility observer, live capture, instrumentation or platform handoff. Preserve only as interface/fake evidence. |
| PR #12 SQLite normalized-event ledger | Rejected by historical AI B due to prohibited general ledger/deduplication/capacity and RESPONSE_FINISHED trigger; closed without merge. | Direct conflict with Owner's no-ledger and literal-command rules. | Permanently exclude from integration baseline; do not revive its schema or identity-reservation design. |
| PR #13 explicit Owner Resume state transition | Historical AI B accepted the narrow platform-neutral transition at exact head `3064f2d9eb5fb57c7225adbff769cd4681c2bdea`; JVM/build CI passed. | Encodes pause plus explicit Resume Shouter / clearance gate. Later Owner product behavior replaces this with NotifyOwner -> Master OFF until manual Owner ON. | Historical review remains valid for old narrow transition only. Do not treat Resume Shouter authentication as current product behavior without a new Owner decision. |
| PR #14 typed fresh D2 authentication result | Typed platform-neutral authentication outcome built on PR #13; corrective commit `3de900ba1aae3dacb6f96f63fd974fd3d2bd49ee` addressed a stale Boolean test helper. | Same old explicit Resume Shouter flow; later manual Master ON decision supersedes its product premise. | No Android BiometricPrompt/device-auth UI or binding evidence. Treat as historical design, not current required implementation. |
| PR #20 parser and typed requests | Exact head `fea2a0a79f4931d3b22389fb3929095111e86fe4`; exact-head Core workflow #454 passed JVM tests and debug APK build; AI A self-review passed only this parser/typed-request increment. | Closest reusable current core artifact: direct conversation-content parsing, reserved syntax, fail-closed ambiguity, typed local requests, no finality gate or general ledger. | No persistent Master/Auto Follow state, live observers, notification delivery, composer insertion, or app-shell integration. PR remains draft/unmerged; self-review is not independent review. |
| PR #24 TC-010 qualification harness | Exact head `9c924cb3c4e847fcf08df4c61c9c5d89707eb9cf`; exact-head Core run #458 passed JVM tests/build; harness delegates parser to PR #20. | Demonstrates test-harness reuse, not runtime state implementation. | TC-010 remains qualification-only / not promoted / not assigned / not started. Fake/in-memory behavior is not durable-state or process-death evidence. |
| PR #16/#17 qualification branches | Historical candidate branches; PR #17 carried earlier workflow and policy assumptions. | Superseded by PR #20 parser reference and later Owner corrections. | Do not use as integration base. |
| PR #46 / v1.2 contract branch | Earlier audit found finality, final-line-only and pause/clearance assumptions. | Conflicts with later Owner corrections. | Stale; not a current contract or integration base. |

## 3. What is actually reusable now?

**Reusable reference:** PR #20's parser and typed local-request boundary. PR #11's adapter interfaces/fakes remain useful as platform-neutral contract material. PR #24 shows that a qualification harness can call the production parser instead of forking parser logic.

**Not demonstrated:** one integrated T-002 artifact combining parser, current Master/Auto Follow state behavior, adapter event normalization, local effect routing and required state persistence. None of the cited narrow PRs establishes the whole product.

**Do not overstate:** PR #11's accepted interface contracts are not actual platform observers. PR #20's successful JVM/build workflow is not Android instrumentation. PR #24's fake harness is not a running Android control shell. PR #13/#14's historical acceptance does not make their old Resume Shouter flow current.

## 4. Acceptance-gap register

| ID | Area | Evidence state | Gap / decision needed | Work boundary |
|---|---|---|---|---|
| G-01 | Current parser semantics | PR #20 exact-head JVM/build pass and self-review | Reconfirm parser vectors against the latest Owner syntax/quoted/fenced rules at exact source head; no new test run performed here. | T-002 local, if still in task scope. |
| G-02 | Normalized adapter input | PR #11 interface/fake contract accepted historically | Determine whether the current task requires additional normalization beyond the parser's conversation-content snapshot; do not invent source-authenticity or author-classification checks. | T-002 local contract only. |
| G-03 | Master state transitions | Owner decisions define OFF/ON behavior; PR #13/#14 implement superseded Resume flow | Reconcile current core API so NotifyOwner attempt always results in Master OFF; NotifyButContinue leaves state unchanged/ON; manual Owner toggle is the only reactivation path. | Design-only until current T-002 scope and task amendment are verified. |
| G-04 | Fresh install and legacy migration | Exact Owner mapping exists in TC-010 record and PR #17 candidate history | Verify whether this requirement is in current T-002 scope or belongs only to TC-010; candidate harness is not production persistence. | TC-010 remains not promoted/assigned/started. |
| G-05 | Persistence and process death | Not proven by cited JVM/fake tests; same-process DB recreation is not reboot evidence | Current Owner behavior requires Master OFF to persist until manual ON. Define minimum durable preference/state contract without reviving a general event ledger. | Separate task/qualification and applicable gate required. |
| G-06 | Auto Follow | Separate independent toggle; no complete runtime evidence | Determine exact interaction with Master OFF, fresh install and manual ON; avoid assuming a command toggles it. | Scope/Owner decision check before implementation. |
| G-07 | Notification effect | PR #20 produces typed local request only | No real notification provider/delivery; distinguish attempted/post result from actual receipt. | Separate platform/effect task and authorization. |
| G-08 | Composer insertion | ImDeactivating text is exact; no insertion proof | Insertion-only path, target composer/focus behavior and no automatic submission need separately authorized acceptance. | Excluded from current parser increment. |
| G-09 | GPT Web / Android producers | PR #11 contracts/fakes only | Live DOM/accessibility observation, source boundaries, background behavior, instrumentation and device acceptance absent. | TC-005/TC-006 separate; not promoted/started in retrieved records. |
| G-10 | CI reliability | Historical workflows sometimes passed; later pre-runner failures documented | Root cause of runner_id=0 failures was not determined in the task record. Do not treat no-step failures as code failures or change workflows under T-002. | Separate operational task. |
| G-11 | Integration/merge | PRs #11/#13/#14/#20/#24 are draft/unmerged in records | No merged integration baseline or product release. | No merge/release authority inferred. |

## 5. Scope reconciliation before further engineering

The original T-002 description refers to a platform-independent normalized-event core and local durable state. Later records split responsibilities and amend the product:

- General response/event/identity ledger and deduplication are explicitly prohibited.
- Durable Master OFF behavior and legacy migration are recorded in the separate TC-010 qualification candidate, which is not promoted or started.
- The historical explicit Resume Shouter/D2 authentication implementation in PR #13/#14 predates the later manual Master ON decision.
- PR #20 is only parser/typed-request increment.
- PR #11 is only adapter contracts/fakes.

Therefore, the next engineering step must not be a new state-store implementation by assumption. First reconcile the active T-002 task record with the latest Owner amendments and the TC-010 split. If durable Master preference is outside the currently authorized T-002 scope, keep it in TC-010 and do not silently absorb it.

## 6. Recommended next action

Produce a narrowly scoped, non-executing T-002 scope-reconciliation decision note that:
1. lists original T-002 deliverables and every later superseding Owner amendment;
2. distinguishes retained core behavior from TC-010/TC-004/TC-005/TC-006 ownership;
3. marks PR #13/#14's Resume/D2 path as historical and superseded by manual Master ON;
4. proposes the smallest current parser/typed-request/adapter contract baseline;
5. records unresolved state-persistence and Auto Follow scope questions without implementing them.

Only after the task boundary is authoritative should a new implementation task or PR be proposed. No canonical SEI or Shouter changes are authorized by this report.

## 7. Current gate and activity status

- Work in this report is proposal-only and confined to SEI-perposal.
- No tests/builds/platform actions were executed in this session.
- The cited workflow runs are historical exact-head evidence.
- No current Memory Gate pass is established for gated engineering.
- No new task promotion, assignment, task-start, R2 authorization, merge or release is claimed.
- Owner-directed Shouter role consolidation means any current review by this assistant is self-review, not independent review.
