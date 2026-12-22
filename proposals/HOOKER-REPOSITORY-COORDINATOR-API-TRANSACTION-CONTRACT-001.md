# Hooker Repository Coordinator API and Transaction Contract 001

**Status:** PROPOSAL — NOT ADOPTED  
**Design baseline:** Hooker PR #18 static snapshot `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Related:** coordinator threat model, threat traceability matrix, execution journal, Android lifecycle/cutover review  
**Scope:** API-level contract and transaction pseudocode. No source implementation, tests, builds, or device experiments.

## 1. Purpose and non-goals

Define a narrow repository boundary that serializes workflow state, durable event history, operation reservation, migration fencing, and evidence reconciliation.

The coordinator can guarantee local transactional consistency if correctly implemented on the selected database. It cannot make a UI click and a remote application's message acceptance atomic. It cannot authenticate destination evidence unless a separately trusted evidence provider is specified.

Non-goals:
- claim exactly-once delivery;
- infer delivery from composer text, clipboard, click return, or legacy status;
- authenticate an AI identity from accessibility text;
- treat local hash chains as tamper-proof;
- choose unresolved product policies on behalf of the Owner.

## 2. Core data model

All IDs are opaque, immutable identifiers. Use cryptographically strong random IDs where generation is local. Never reuse IDs after abandonment or migration.

### Workflow
- `workflow_id`
- `created_at`
- `workflow_policy_version`
- `lifecycle_state`

### Execution
- `execution_id`
- `workflow_id`
- `execution_state`
- `projection_version` (monotonic integer)
- `created_event_id`
- `last_event_sequence`
- `unresolved_operation_count`

### Event
- `event_id` unique
- `workflow_id`, `execution_id`
- `sequence_no` unique per execution
- `event_type`
- `schema_version`
- `occurred_at` informational only
- `recorded_at` informational only
- `command_id` unique idempotency key
- `payload` typed, privacy-minimized data
- `evidence_ref` nullable immutable reference

Ordering authority is `sequence_no`, not wall-clock timestamps.

### Operation
- `operation_id` unique
- `workflow_id`, `execution_id`
- `destination_binding`
- `response_id`
- `response_digest`
- `state`
- `reservation_epoch`
- `intent_event_id`
- `dispatch_attempt_count`
- `evidence_ref` nullable

### Content object
- `response_id` unique
- `workflow_id`, `execution_id`
- `object_locator`
- `digest_algorithm`
- `digest`
- `byte_length`
- `content_state` (STAGED, ACCEPTED, QUARANTINED)
- `created_event_id`

### Migration
- `batch_id` unique
- `migration_state`
- `repository_epoch`
- `inventory_manifest_digest`
- `last_committed_item_key`
- `verification_report_ref`

## 3. State machines

### Operation states

`PREPARED → RESERVED → DISPATCH_INTENT_RECORDED → DISPATCH_RETURNED`

From any dispatch-intent state, interruption or insufficient evidence leads to `UNKNOWN`.

Only a validated evidence command may transition:
- `DISPATCH_RETURNED → DELIVERY_CONFIRMED`
- `UNKNOWN → DELIVERY_CONFIRMED`
- `UNKNOWN → DELIVERY_REJECTED`

The exact allowed evidence-driven terminal transitions require an approved receipt policy. No automatic transition from UNKNOWN to retryable is allowed. A new operation ID is not a retry of the same logical action unless an explicit, audited reconciliation policy permits it.

### Execution states

`CREATED → ACTIVE → AWAITING_RECONCILIATION → COMPLETED`

Any unresolved external operation keeps the execution non-complete. Explicit abandonment is a separate append-only event and does not imply non-delivery.

### Migration states

`NOT_STARTED → REQUESTED → QUIESCING → SNAPSHOT_FROZEN → INVENTORIED → IMPORTING → VERIFIED → CUTOVER_COMPLETE`

Failure states:
- `MIGRATION_BLOCKED`
- `MIGRATION_FAILED`

Recovery resumes from the last durable checkpoint. It never clears legacy data automatically.

## 4. Public command surface

Do not expose generic `save(snapshot)`, `setStatus(id, SENT)`, or arbitrary `update(fields)` methods.

Proposed typed API:

```text
createExecution(CreateExecutionCommand) -> ExecutionResult
appendEvent(AppendEventCommand) -> AppendResult
acceptContent(AcceptContentCommand) -> ContentResult
reserveOperation(ReserveOperationCommand) -> OperationResult
recordDispatchReturn(DispatchReturnCommand) -> OperationResult
recordDestinationEvidence(DestinationEvidenceCommand) -> OperationResult
markOperationUnknown(UnknownOperationCommand) -> OperationResult
reconcileOperation(ReconcileOperationCommand) -> OperationResult
abandonExecution(AbandonExecutionCommand) -> ExecutionResult
requestMigration(MigrationRequest) -> MigrationResult
freezeMigrationInventory(FreezeInventoryCommand) -> MigrationResult
commitMigrationBatch(MigrationBatchCommand) -> MigrationResult
verifyMigration(MigrationVerificationCommand) -> MigrationResult
completeMigration(MigrationCutoverCommand) -> MigrationResult
```

Every command includes:
- unique `command_id`;
- expected `repository_epoch`;
- workflow/execution IDs where applicable;
- expected `projection_version` where applicable;
- typed payload;
- caller context for audit attribution.

Caller context is not proof of a trusted external AI identity. App-internal attribution and SEI trusted-agent authorization are separate systems.

## 5. Common transaction rules

Every mutating command follows this order inside one database transaction:

1. Look up `command_id`. If already committed, return its original result without repeating effects.
2. Read repository epoch and migration state.
3. Reject if expected epoch differs.
4. Validate workflow/execution/operation foreign-key bindings.
5. Validate expected projection version.
6. Validate legal transition and typed payload schema.
7. Enforce unique IDs and idempotency constraints.
8. Append immutable event.
9. Update projection and related rows.
10. Commit atomically.

No UI action, file copy, network call, or other external side effect occurs inside a database transaction. Transactions must be short and bounded.

### Pseudocode: append state event

```text
function appendEvent(cmd):
    begin transaction

    prior = findCommandResult(cmd.command_id)
    if prior exists:
        commit
        return prior

    assert cmd.expected_repository_epoch == repository.epoch
    assert repository.migration_state not in {QUIESCING, SNAPSHOT_FROZEN,
                                               INVENTORIED, IMPORTING, VERIFIED}
    execution = loadExecutionForUpdate(cmd.execution_id)
    assert execution.workflow_id == cmd.workflow_id
    assert execution.projection_version == cmd.expected_projection_version
    assert legalTransition(execution.state, cmd.event.type)
    assert eventIdUnused(cmd.event.event_id)

    seq = execution.last_event_sequence + 1
    insert immutable Event(cmd, seq)
    applyProjection(execution, cmd.event)
    execution.projection_version += 1
    execution.last_event_sequence = seq
    storeCommandResult(cmd.command_id, result)

    commit
    return result
```

The exact SQL locking/transaction mode must be selected and tested for the chosen Room/SQLite version. Pseudocode does not prescribe an unsafe `SELECT FOR UPDATE` API where SQLite does not provide one.

## 6. Content acceptance protocol

Content bytes and database metadata cannot be assumed atomic if stored separately.

Preferred simple option: store bounded response content as a database BLOB in the same transaction as metadata/event, subject to privacy, size, backup, and performance decisions.

If external immutable files are chosen:

1. Allocate unique response ID and staging locator.
2. Write to a new staging object, never overwrite an accepted object.
3. Flush and close according to platform-supported durability semantics.
4. Re-open/read and verify exact byte length and digest.
5. Atomically rename to immutable final locator where supported.
6. In a DB transaction, validate execution identity and migration mode; insert ACCEPTED content metadata and CONTENT_ACCEPTED event.
7. If DB commit fails, leave an unreferenced object for later quarantine/garbage collection.
8. If object verification fails, do not create accepted metadata.
9. On startup, scan staging/final objects and reconcile orphan/missing references without promoting them silently.

A digest proves byte equality, not source authenticity.

## 7. Operation reservation and dispatch

### Transaction A: reserve one operation

```text
function reserveOperation(cmd):
    begin transaction

    return prior command result if cmd.command_id already committed
    assert repository.migration_state == ACTIVE
    assert cmd.expected_repository_epoch == repository.epoch
    execution = loadExecution(cmd.execution_id)
    assert execution.workflow_id == cmd.workflow_id
    assert execution.projection_version == cmd.expected_projection_version
    assert execution has no conflicting unresolved operation
    content = loadAcceptedContent(cmd.response_id)
    assert content.execution_id == execution.id
    assert content.digest == cmd.response_digest
    assert destinationBindingAllowed(cmd.destination_binding)

    insert Operation(
        operation_id = cmd.operation_id,
        state = RESERVED,
        reservation_epoch = repository.epoch,
        dispatch_attempt_count = 0,
        ...
    )
    append OPERATION_RESERVED event
    update execution projection/version
    store command result

    commit
    return reservation token
```

### Transaction B: claim dispatch attempt

```text
function claimDispatch(operation_id, reservation_token, expected_epoch):
    begin transaction

    op = loadOperation(operation_id)
    assert op.state == RESERVED
    assert op.reservation_epoch == expected_epoch
    assert repository.epoch == expected_epoch
    assert repository.migration_state == ACTIVE
    assert constantTimeEqual(op.reservation_token_hash,
                             hash(reservation_token))
    assert op.dispatch_attempt_count == 0

    append DISPATCH_INTENT_RECORDED
    op.state = DISPATCH_INTENT_RECORDED
    op.dispatch_attempt_count = 1
    op.adapter_claim_state = IN_FLIGHT
    commit

    return oneShotDispatchPermit
```

The commit of Transaction B is the dispatch-claim linearization point. A permit is issued only if this transaction commits while migration state is ACTIVE and the epoch matches. The permit is a one-shot in-process capability; it is never persisted as reusable authority.

### Adapter protocol

After Transaction B commits, the adapter:
1. Receives the one-shot permit for the exact operation and destination binding.
2. Rechecks that the permit has not been consumed locally and that the target UI binding still matches.
3. Marks the permit consumed before invoking the UI action.
4. Invokes the UI adapter at most once.
5. Reports local dispatch return or uncertainty through a later coordinator command.

The UI call is outside the database transaction. A process death after the claim but before, during, or after the UI call leaves an uncertain outcome. Recovery must not redispatch.

## 8. Migration fence and dispatch serialization

Migration and dispatch claim must contend on the same authoritative database transaction boundary.

### Migration request

```text
function requestMigration(cmd):
    begin transaction

    return prior command result if duplicate
    assert repository.migration_state == ACTIVE
    repository.migration_state = QUIESCING
    repository.epoch += 1
    append MIGRATION_REQUESTED event with new epoch
    mark every RESERVED operation with no dispatch intent as CANCELLED_NOT_DISPATCHED
    commit
```

### Linearization rule

There are two valid orderings:

- **Migration request commits first:** subsequent reserve/claim transactions fail because state is QUIESCING or the epoch is stale. A RESERVED operation without a dispatch claim is cancelled and cannot be used to dispatch.
- **Dispatch claim commits first:** that operation has crossed the dispatch-claim boundary. Migration request may commit afterward, but it must observe the IN_FLIGHT claim and must not freeze the inventory or complete cutover until the adapter reports completion/uncertainty or the process-recovery protocol marks it UNKNOWN.

A claim committed before the fence remains a one-shot capability for that already-admitted adapter invocation. The migration epoch change does not retroactively create a second invocation or authorize reuse. The adapter must not queue the permit for later execution; it must consume it immediately in the current call path. If it cannot begin promptly, it records uncertainty and relinquishes the in-flight claim.

Migration quiescence requires:
- no new commands admitted;
- no active repository transaction;
- no outstanding adapter invocation in the in-flight critical section;
- no unclassified dispatch claim;
- every pre-fence claim either completed locally or marked UNKNOWN.

A timeout transitions migration to MIGRATION_BLOCKED. It does not cancel a possibly dispatched operation, assume non-delivery, or trigger retry. After process death, an IN_FLIGHT claim without a terminal adapter observation becomes UNKNOWN.

This protocol orders the local dispatch claim against the migration fence. It cannot make the actual Android UI action atomic with SQLite. A crash at that boundary remains uncertain and must be reconciled, never automatically repeated.

## 9. Destination evidence and reconciliation

A receipt is not trusted merely because it is a JSON object with matching IDs.

Before implementation, define:
- trusted receipt issuer or destination identity anchor;
- issuer authentication and key lifecycle;
- evidence freshness and replay protection;
- exact destination account/conversation/message identity;
- binding to operation ID, execution ID, response ID, and exact content digest;
- clock and expiry policy;
- validation version and revocation behavior;
- failure and offline semantics.

### Reconciliation transaction

```text
function reconcileOperation(cmd):
    begin transaction

    return prior command result if duplicate
    op = loadOperation(cmd.operation_id)
    assert op.workflow_id == cmd.workflow_id
    assert op.execution_id == cmd.execution_id
    assert op.response_id == cmd.response_id
    assert op.response_digest == cmd.response_digest
    assert op.state in {DISPATCH_RETURNED, UNKNOWN}
    receipt = evidenceVerifier.validate(cmd.receipt)
    assert receipt.issuer is trusted by approved policy
    assert receipt binds exact operation/destination/content
    assert receipt is fresh and not replayed
    assert receipt.message identity is unambiguous

    append DELIVERY_CONFIRMED with evidence reference
    update operation and execution projections
    store command result
    commit
```

If no trusted evidence contract exists, this command must remain disabled. The system may record local observations but must not label them DELIVERY_CONFIRMED.

## 10. Recovery semantics

At startup:
- replay immutable events by sequence number;
- verify projection against replay result;
- detect missing/corrupt content objects;
- find operations with committed dispatch intent but no terminal evidence;
- mark them UNKNOWN through a deterministic recovery event;
- never automatically call the UI adapter for these operations;
- enumerate all unresolved executions in a recovery view;
- reject new execution creation if policy disallows unresolved concurrency.

A projection mismatch is a recovery error, not permission to overwrite the event log. Preserve evidence and block side effects pending reconciliation.

## 11. Migration inventory and import transactions

- Migration inventory is frozen under repository fence and stable writer drain.
- Every source item gets a deterministic migration key derived from batch ID, source store, and source item identity.
- Each import batch transaction inserts source record, normalized event(s), and migration ledger item atomically.
- A duplicate batch retry returns the existing ledger result.
- Contradictory legacy status values are retained as legacy facts and quarantined; they do not become proof-bearing delivery events.
- Verification checks source count, object digests, referential integrity, replayed projection, unresolved execution visibility, and quarantine completeness.
- Cutover is one transaction that changes repository authority and increments epoch.
- Legacy stores remain preserved read-only through the approved rollback window.

Rollback must not automatically replay Send operations or rewrite history. If the new repository has accepted operational events after cutover, rollback requires a separate reconciliation/export plan. Silent fallback to stale legacy state is forbidden.

## 12. Error taxonomy

| Error | Meaning | Required behavior |
|---|---|---|
| DUPLICATE_COMMAND | Same command ID already committed | Return original result; no side effect |
| STALE_EPOCH | Repository epoch changed | Reject; caller must reload and reconsider |
| STALE_PROJECTION | Execution version changed | Reject; no automatic blind retry |
| IDENTITY_MISMATCH | IDs/foreign-key bindings disagree | Reject and audit |
| ILLEGAL_TRANSITION | State graph forbids transition | Reject and audit |
| MIGRATION_FENCED | Repository is quiescing/frozen | Reject new mutations/dispatch |
| CONTENT_UNVERIFIED | Object missing or digest mismatch | Quarantine; do not accept |
| EVIDENCE_UNTRUSTED | Receipt issuer/binding/freshness fails | Do not confirm delivery |
| OPERATION_UNCERTAIN | Dispatch result cannot be established | Preserve UNKNOWN; no redispatch |
| STORAGE_FAILURE | Transaction or object write failed | Preserve prior committed state; recover idempotently |
| PROJECTION_MISMATCH | Replay differs from stored projection | Block side effects and require repair/reconciliation |

## 13. Required test contract

### Transactional concurrency
- two commands with same command ID;
- two different commands against same expected projection version;
- stale callback after new execution creation;
- simultaneous migration request and operation reservation;
- migration request after dispatch reservation but before intent;
- migration request after dispatch claim but before adapter invocation;
- duplicate claim of same dispatch permit;
- concurrent content acceptance and reset.

### Crash/failure injection
- before/after every transaction commit;
- during staged content write, flush, rename, metadata commit;
- before/after dispatch intent commit;
- process death during external UI dispatch;
- process death after dispatch return and before evidence;
- process death at every migration checkpoint/import batch.

### Evidence
- missing issuer, unknown issuer, expired receipt, replayed receipt;
- wrong destination account/conversation/message;
- wrong response digest or operation ID;
- ambiguous matching message;
- local click return only;
- clipboard/composer text only;
- legacy SENT only.

### Recovery and migration
- event replay/projection mismatch;
- missing and orphan content;
- partial import/retry;
- source mutation during inventory;
- unresolved execution through reset/new workflow;
- rollback with post-cutover events and uncertain operations.

Tests must use deterministic barriers and injected storage/adapter failures, not timing sleeps. Instrumented and physical-device tests are separately required for Android accessibility and destination UI behavior.

## 14. Owner decisions still required

1. Destination evidence issuer/identity and whether delivery confirmation is in scope at all.
2. Whether multiple unresolved executions may coexist.
3. Whether a user may abandon an uncertain operation and what warning/record is required.
4. Content storage choice: database BLOB or immutable external object.
5. Retention, deletion, backup, encryption, and diagnostics policy.
6. Migration quiescence timeout and behavior if service does not drain.
7. Whether local tamper evidence beyond corruption detection is required.
8. Supported Android versions/devices and required physical-device validation matrix.

## 15. Readiness conclusion

This contract makes the coordinator's transaction boundaries and failure semantics reviewable. It does not resolve destination evidence provenance, product policy, or Android runtime behavior.

**Implementation status: NO-GO.** No code, tests, builds, device experiments, or Hooker changes are authorized by this proposal. It is stored only in SEI-perposal and does not alter canonical SEI policy.


## 16. Cross-artifact consistency amendments

This section is normative for this contract and resolves three ambiguities found during the proposal-set consistency audit.

### 16.1 Canonical operation-state vocabulary

The earlier `PREPARED` label was not created by any public command. Remove it from the operation lifecycle. The first durable operation state created by `reserveOperation` is `RESERVED`.

Use these canonical operation states:
- `RESERVED`
- `DISPATCH_INTENT_RECORDED`
- `DISPATCH_RETURNED`
- `UNKNOWN`
- `DELIVERY_CONFIRMED`
- `DELIVERY_REJECTED`
- `CANCELLED_NOT_DISPATCHED`

Cross-artifact projection vocabulary:
- Journal `SEND_IN_FLIGHT` corresponds to operation `DISPATCH_INTENT_RECORDED` with adapter claim `IN_FLIGHT`.
- Journal `RECONCILIATION_PENDING` corresponds to operation `DISPATCH_RETURNED` when evidence has been captured but not accepted.
- Journal `UNKNOWN` and migration `SUBMISSION_UNCERTAIN` correspond to operation `UNKNOWN`.
- Journal `SENT` is a derived projection of `DELIVERY_CONFIRMED` only; it is never an independently writable operation state.
- Journal `NOT_SENT` is a derived projection of `DELIVERY_REJECTED` only when an approved destination receipt proves rejection/non-acceptance.
- Legacy `LEGACY_SENT_UNVERIFIED` and `LEGACY_COMPLETED_UNVERIFIED` remain separate provenance labels and never map to the canonical confirmed states.

### 16.2 Dispatch-claim idempotency

The prior `claimDispatch` pseudocode omitted the common `command_id` idempotency contract. Its signature must include `command_id`, and the transaction must persist the command result atomically with the dispatch-intent event and operation update.

On a repeated `command_id`:
- return the stored claim outcome;
- do not issue a second one-shot dispatch permit;
- do not call the adapter again.

The one-shot permit is an in-process capability delivered only to the original caller after the successful commit. It is not stored in the command-result table and cannot be reconstructed after process restart. If the original caller loses the result, the operation remains claimed/uncertain; a duplicate command returns `ALREADY_CLAIMED` without a permit.

Updated pseudocode:

```text
function claimDispatch(command_id, operation_id, reservation_token, expected_epoch):
    begin transaction

    prior = findCommandResult(command_id)
    if prior exists:
        commit
        return prior.without_dispatch_permit()

    op = loadOperation(operation_id)
    assert op.state == RESERVED
    assert op.reservation_epoch == expected_epoch
    assert repository.epoch == expected_epoch
    assert repository.migration_state == ACTIVE
    assert constantTimeEqual(op.reservation_token_hash,
                             hash(reservation_token))
    assert op.dispatch_attempt_count == 0

    append DISPATCH_INTENT_RECORDED
    op.state = DISPATCH_INTENT_RECORDED
    op.dispatch_attempt_count = 1
    op.adapter_claim_state = IN_FLIGHT
    storeCommandResult(command_id, ALREADY_CLAIMED)
    commit

    return ALREADY_CLAIMED plus one-shot in-process permit
```

A retry with a different command ID still fails because the operation is no longer `RESERVED` and its dispatch attempt count is one.

### 16.3 Evidence-backed rejection transition

The transition table must permit `DISPATCH_RETURNED → DELIVERY_REJECTED` as well as `UNKNOWN → DELIVERY_REJECTED`, but only when the approved destination evidence contract proves that this exact operation was not accepted. A local click return, missing message, timeout, or absence of visible UI text is not proof of rejection.

The complete evidence-gated terminal transitions are:
- `DISPATCH_RETURNED → DELIVERY_CONFIRMED`
- `UNKNOWN → DELIVERY_CONFIRMED`
- `DISPATCH_RETURNED → DELIVERY_REJECTED`
- `UNKNOWN → DELIVERY_REJECTED`

If the evidence contract cannot prove acceptance or rejection, the operation remains `UNKNOWN`.

These amendments do not resolve the external receipt issuer, product-policy decisions, or implementation gate. They clarify the design contract only.
