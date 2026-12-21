# SHOUTER-T-002 authoritative scope reconciliation — superseding addendum — 2026-12-21

## Status and purpose

This is a proposal-workspace reconciliation of the authoritative SHOUTER-T-002 Task Record and its append-only Owner amendments, with the downstream TC-010 qualification record and current Owner product decisions. It corrects the earlier ORVILLE-SHOUTER-T002-ACCEPTANCE-GAP-MATRIX-001 where that matrix described durable Master state as a possible T-002 gap.

**Controlling correction:** durable production pause/Master state is not a T-002 deliverable. The authoritative T-002 scope amendment explicitly transfers production pause durability and crash consistency to TC-004. The general ledger, response/event/command identity storage, deduplication, tombstones, migrations, reservation transactions, reconciliation APIs and capacity ceilings are superseded and excluded.

This addendum does not amend Notion, Shouter, Odin or canonical SEI. It is a proposal-side source reconciliation only.

## 1. Source hierarchy and controlling corrections

1. Original T-002 task record: historical fixed scope and start record, including the original normalized-event/SQLite ledger design.
2. Owner correction of 2026-12-16: Shouter does not require a retained identity ledger, tombstones, ledger migrations, ledger-based deduplication or request/queue ceiling.
3. AI B scope-reconciliation disposition and controlling amendment of 2026-12-17: ACCEPT WITH REQUIRED CHANGES; the amendment reconciles T01–T31, revises T-002 scope and transfers durable pause to TC-004. The task record states that AI B verified/accepted the task specification level against commit `6d5bbd3c9d272bf10a3050a428e4aa66000801f4`. This is not acceptance of an implementation or product.
4. Amendment 2 — Owner command-observation correction: removes response-completion and generation-finality proof as prerequisites; requires confirmed intended-source/message observation and complete text capture. This amendment does not add platform producers to T-002.
5. Later Owner product-contract correction: current commands may appear as exact standalone lines anywhere in the designated message, prose may precede/follow; the operative reserved syntax is exact column-zero `> //Shouter-`, with quoted/fenced exclusions and ambiguity rejection. NotifyOwner attempts the exact payload then Master OFF until manual Owner ON; NotifyButContinue notifies and leaves Master ON; ImDeactivating requests exact composer text `Wake up and read`. The former Resume Shouter/authentication flow is superseded. Automatic submission is not approved.
6. TC-010 candidate/self-review: a separate Android control-shell integration candidate; technically ready for formal qualification/Owner gate review after PR #24 correction, but formally QUALIFICATION ONLY / NOT PROMOTED / NOT ASSIGNED / NOT STARTED. Self-review is not independent review.

Where earlier task text conflicts with later controlling amendments, preserve it as historical evidence and apply the later amendment. Do not silently restore superseded vectors.

## 2. Current T-002 deliverable

The authoritative amended T-002 boundary is:

**Platform-neutral, deterministic command parser, processor and ingress core; terminal-observation data contract; deterministic JVM tests for Owner-defined command semantics; and platform adapter interfaces/contracts plus test fakes only.**

Retained responsibilities:

- Parse the exact Owner-defined command syntax and fail closed for malformed, attached, ordinary, ambiguous or otherwise inactive command-like text.
- Map the three commands to their exact local core outcomes:
  - ImDeactivating -> local insertion request for exact text `Wake up and read`;
  - NotifyOwner -> local Owner-notification request and the core's command-pause behavior;
  - NotifyButContinue -> local Owner-notification request without entering or clearing pause.
- Keep requested/local outcomes distinct from external delivery, insertion, submission or verified receipt.
- Carry the amended observation evidence: source identity, designated assistant-message text snapshot, observation disposition, designated-message scope and text-capture disposition. Fail closed on unknown source, uncertain observation, unknown/user/mixed scope, missing boundary/text, clipped/truncated or ambiguous capture.
- Provide separate GPT Web and ChatGPT Android adapter interfaces/contracts and fake adapters only.
- Maintain deterministic JVM tests for parser, ingress and core command semantics.

The accepted narrow artifacts remain bounded:
- PR #11: adapter interfaces/contracts and test fakes, historically accepted by AI B at exact head `862ef56e6e6606e32ac9c31b3908000379c3f356`; not real platform observers.
- PR #13: historical in-memory explicit Resume/clearance transition; its old product-level Resume premise is superseded by later manual Master ON.
- PR #14: historical typed D2 authentication result for that superseded Resume flow; not a current product requirement.
- PR #20: parser/typed-request increment at exact head `fea2a0a79f4931d3b22389fb3929095111e86fe4`, exact-head JVM/build CI success and AI A self-review for that narrow increment; not independent review and not full task acceptance.
- PR #24: TC-010 qualification-only harness correction, not T-002 production integration.

No one artifact cited above establishes full Shouter product acceptance.

## 3. Explicitly excluded from T-002

The controlling amendment transfers or supersedes the original T01–T31 obligations as follows:

### Superseded, not to be reintroduced
- Versioned normalized event schema as product wire contract.
- Response/event/command IDs as durable identity or deduplication keys.
- Participant-scoped identity reservation and uniqueness constraints.
- SQLite ledger, schema migration, atomic reservation/request transaction.
- Tombstones, retained identity history, event replay/reconciliation, append-only ledger audit.
- 10,000-entry retention and 256-active-request or equivalent capacity ceiling.
- General event/request persistence and crash recovery.
- Generic RESPONSE_FINISHED as an activation trigger.
- BrokenLoopReported and unrelated event categories.

### Transferred to downstream tasks
- TC-003: production notification transport/delivery and its outcomes.
- TC-004: production Owner-controlled pause/Master state durability, crash consistency, manual reactivation/clearance behavior and corresponding tests. Apply the later Owner decision: NotifyOwner -> Master OFF until manual Owner ON; do not revive the superseded biometric Resume Shouter flow.
- TC-005: GPT Web/Chrome producer implementation and qualification.
- TC-006: ChatGPT Android producer implementation and qualification.
- TC-007: Android background/split-screen runtime behavior.
- TC-008: composer insertion adapter and insertion outcomes.
- TC-009: Android instrumentation/build runner and bounded emulator/device test infrastructure as defined by its own qualification.
- TC-010: separate Android control-shell integration candidate covering app-shell controls/persistence, deterministic state/effect orchestration and fake ports, subject to its own formal qualification/promotion/assignment/start gates.

The amendment assigns durable production pause specifically to TC-004. TC-010's qualification record separately describes a control-shell candidate with persistence/migration/process-death acceptance obligations. Do not collapse these into T-002, and do not assume TC-010 has started.

## 4. Owner product semantics that downstream tasks must honor

- Master OFF suppresses all Shouter activity, including observation and effects.
- Fresh install Master OFF.
- Auto Follow is a separate preference with explicit initialization; Master OFF overrides its activity.
- Legacy Master migration, if performed by its authorized downstream owner: absent OFF; paused OFF; active/not paused ON; cleared/resumed ON; corrupt/unreadable OFF. Persist and read back before declaring migration complete.
- NotifyOwner: attempt notification with the exact validated parenthesized payload; after the attempt set Master OFF regardless of POSTED, DENIED, FAILED or exception; remain OFF until manual Owner ON. A local post result is not proof of receipt or reading.
- NotifyButContinue: attempt notification with exact payload and leave Master ON.
- ImDeactivating: request insertion of exact text `Wake up and read`; no automatic submission is approved.
- Exact reserved syntax and quoted/fenced handling follow the latest Owner correction, not older terminal-finality or Resume semantics.

## 5. T-002 acceptance status versus product status

The task record marks T-002 STARTED under its recorded R1 task-start gate. Its task specification was reconciled at specification level. That does not imply:
- all implementation PRs are merged or accepted;
- the full product is accepted;
- TC-003 through TC-010 are promoted, assigned or started;
- live Chrome/Android producers exist or are qualified;
- production pause persistence, notification delivery or composer insertion is verified.

Historical CI success is scoped to the exact commit and commands recorded in the source. PR #20's exact-head JVM test/build success does not establish Android instrumentation or live integration. PR #24's exact-head success is qualification-harness evidence only.

## 6. Next work boundary and recommendation

No new T-002 implementation is recommended from this reconciliation. The current reusable core is parser/processor/ingress plus observation contract and adapter interfaces/fakes. Remaining live platform and durable product state are separate downstream responsibilities.

The next useful proposal-side action is to maintain a task-to-artifact traceability table that maps each retained T-002 requirement to exact accepted source/test artifacts, and each transferred requirement to its downstream task record. This should not create new product requirements or claim any downstream gate has passed.

Before any downstream engineering, verify its own current task record, promotion/assignment/task-start status and action-specific authorization. This assistant's Owner-directed Shouter role consolidation means any current review by this assistant is SELF-REVIEW — NOT INDEPENDENT REVIEW. No independent reviewer should be invented or inferred.

## 7. Activity and gate statement

- Source records consulted: SHOUTER-T-002 task record and append-only amendments; TC-010 candidate and self-review records.
- This addendum is proposal-only and confined to SEI-perposal.
- No tests/builds/platform actions were executed in this session.
- No writes were made to canonical SEI, Shouter, Odin or Notion.
- No current SEI Memory Gate pass is claimed for gated SEI engineering.
- No new downstream task promotion, assignment, task-start, R2/R3 authorization, merge or release is claimed.
