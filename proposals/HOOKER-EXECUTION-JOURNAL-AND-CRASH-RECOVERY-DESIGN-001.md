# Hooker Execution Journal and Crash-Recovery Design 001

**Status:** PROPOSAL — NOT ADOPTED  
**Workspace:** `eagleofthunderbolt-del/SEI-perposal`  
**Related review:** `reviews/ORVILLE-HOOKER-PR18-STATIC-REVIEW-001.md`  
**Reviewed implementation baseline:** Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Scope:** Architecture and test contract only. No Hooker implementation is authorized or performed.

## 1. Decision summary

Replace the single mutable `WorkflowSnapshot` as the sole recovery authority with a durable execution journal and a rebuildable current-state projection.

The journal must preserve two distinct facts:

1. **What the application attempted or observed** — workflow lifecycle events.
2. **What is known about external side effects** — especially whether a destination submission is confirmed, rejected, or uncertain.

An append-only journal is necessary for auditability, but it does not prove that an external action succeeded. A recorded `SEND_DISPATCHED` event must recover as `SUBMISSION_UNCERTAIN` unless independent destination evidence resolves it.

Do not retry an uncertain send automatically.

## 2. Why one mutable snapshot is insufficient

The reviewed implementation stores one `WorkflowSnapshot` in SharedPreferences. `save(snapshot)` replaces the prior values; `clear()` deletes the journal. Starting a new workflow generates new workflow/execution IDs and saves a new snapshot without first disposing of unresolved work.

This loses the active recovery pointer when a prior operation is uncertain. Separate response files may remain, but retained records are not a recovery coordinator.

A journal improves this only if it is durable, ordered, transactionally appended, and paired with deterministic projection/reconciliation rules. Merely appending JSON lines to a file is not enough: partial writes, concurrent writers, duplicate callbacks, and content-store transactions still need explicit handling.

## 3. Identity model

Use distinct identifiers:

- `workflow_id`: user-level transfer intent; stable across its lifecycle.
- `execution_id`: one attempt to carry out that intent. A retry after explicit abandonment gets a new execution ID.
- `event_id`: globally unique event identifier.
- `sequence_no`: monotonically increasing per execution, allocated transactionally.
- `operation_id`: stable idempotency key for one external side-effect attempt.
- `response_id`: immutable captured response identifier.
- `evidence_id`: immutable reference to evidence supporting an observation or decision.

Every event must bind to workflow and execution identity. Callbacks with mismatched IDs or stale expected sequence/version must be rejected and retained as rejected-callback diagnostics, not applied to current state.

## 4. Event envelope

Minimum logical event envelope:

```text
event_id
workflow_id
execution_id
sequence_no
event_type
recorded_at
actor_kind
actor_id
operation_id (nullable)
expected_prior_version
payload_schema_version
payload
evidence_refs[]
```

The timestamp is descriptive, not an ordering authority. `sequence_no` and transactional commit order define journal order. Payloads should be typed and schema-versioned. Avoid storing unnecessary conversation text in event payloads; store immutable response content separately and reference it by ID and digest.

A local hash chain may detect accidental modification or truncation, but it is not an authentication mechanism. A process able to rewrite the local database can recompute an unkeyed chain. Do not describe it as tamper-proof.

## 5. Event types and transition contract

Suggested minimum event vocabulary:

| Event | Meaning | Resulting execution condition |
|---|---|---|
| `EXECUTION_CREATED` | New execution allocated | `READY` |
| `SOURCE_CAPTURE_REQUESTED` | Source capture initiated | `SOURCE_CAPTURE_PENDING` |
| `SOURCE_CAPTURE_ACCEPTED` | Provenance checks and persistence succeeded | `SOURCE_CAPTURED` |
| `SOURCE_CAPTURE_REJECTED` | Capture failed validation | `FAILED` or recoverable capture state |
| `DESTINATION_ENTRY_PREPARED` | Exact content and target bound to operation | `DESTINATION_PREPARED` |
| `SEND_DISPATCH_INTENT_RECORDED` | Durable intent committed before click dispatch | `SEND_IN_FLIGHT` |
| `SEND_DISPATCH_RETURNED` | Local API returned; not proof of delivery | remains unresolved |
| `DESTINATION_ACCEPTANCE_OBSERVED` | Candidate destination evidence captured | `RECONCILIATION_PENDING` |
| `DELIVERY_CONFIRMED` | Evidence passed the defined acceptance contract | `SENT` |
| `DELIVERY_REJECTED` | Evidence proves no accepted message for this operation | `NOT_SENT` |
| `SUBMISSION_MARKED_UNCERTAIN` | Outcome cannot be established | `UNKNOWN` |
| `EXECUTION_ABANDONED` | Owner/operator explicitly abandons unresolved execution | `ABANDONED` |
| `EXECUTION_COMPLETED` | All required workflow stages resolved | `COMPLETED` |

The table is a proposed vocabulary, not an adopted policy. A local click return, composer text, clipboard change, or matching visible text alone must not create `DELIVERY_CONFIRMED`.

## 6. Atomic persistence architecture

### Preferred baseline

Use one transactional SQLite database (for example through Room) as the authoritative store for:

- execution metadata;
- append-only events;
- current projection/version;
- response metadata and content digest;
- evidence references;
- idempotency keys and operation state;
- explicit reconciliation/abandonment decisions.

Use database transactions to append an event and update its projection together. Enforce uniqueness on `event_id`, (`execution_id`, `sequence_no`), and the appropriate operation/idempotency key. Use optimistic concurrency (`expected_prior_version`) or serialized per-execution transactions to reject stale writers.

If exact response text remains in external files, use a crash-safe staged protocol: write and fsync an immutable content object first; then commit its metadata and the capture-accepted event in one database transaction; on startup, reconcile orphaned staged objects and dangling references. Never publish a capture-accepted event that points to a missing or digest-mismatched object. A single database containing response BLOBs is simpler transactionally but requires explicit storage-size, backup, and privacy analysis.

SharedPreferences is not an event journal. A home-grown append-only flat file is not the preferred concurrency or transaction boundary.

### Event append transaction

Within one database transaction:

1. Load current execution projection and version.
2. Verify workflow ID, execution ID, expected version, legal transition, and operation identity.
3. Validate typed evidence requirements for this event.
4. Allocate the next sequence number.
5. Insert the immutable event.
6. Update the derived projection and increment version.
7. Commit.

If any check fails, commit neither event nor projection change. Record diagnostic rejection separately without mutating the execution.

## 7. External side-effect protocol

The send boundary needs a write-ahead intent:

1. Prepare immutable operation binding: execution ID, destination package, response ID, exact content digest, and unique operation ID.
2. Commit `SEND_DISPATCH_INTENT_RECORDED` before invoking the UI action.
3. Dispatch at most once for that operation ID.
4. Record the local dispatch return as an observation only.
5. Reconcile using a destination-side identity anchor and evidence contract.
6. Append `DELIVERY_CONFIRMED` only when the contract passes; otherwise preserve `UNKNOWN`.
7. Never automatically repeat the click after process death or uncertain outcome.

There is an unavoidable uncertainty window between committing intent and learning whether the external app accepted the action. A local journal cannot make an external UI side effect atomic with its own database. Exactly-once delivery cannot be claimed unless the destination provides an idempotent operation API or a sufficiently strong independently verifiable receipt. Without that, the safe guarantee is at-most-one automatic dispatch per operation ID plus explicit reconciliation.

## 8. Recovery on process restart

On startup:

1. Load and validate journal schema/integrity.
2. Rebuild or verify projections from committed events.
3. Enumerate all nonterminal executions, not only a single active pointer.
4. For each operation with a committed send intent and no confirmed/rejected outcome, project `UNKNOWN` / `RECONCILIATION_REQUIRED`.
5. Do not redispatch.
6. Present the unresolved execution identity and evidence status to the operator.
7. Require explicit reconciliation or abandonment before creating a new execution for the same workflow intent.

A crash before the send-intent transaction commits means the UI action must not have been dispatched. A crash after intent commit but before outcome recording is uncertain, even if the app probably did not dispatch. This conservative false-uncertainty is preferable to an unsafe duplicate send.

## 9. Reconciliation and abandonment

Reconciliation must append a new event; it must never rewrite history.

A delivery confirmation should reference a typed immutable receipt bound to:

- workflow ID and execution ID;
- operation ID;
- destination package/application identity;
- source response ID and exact content digest;
- destination message identity or other approved acceptance anchor;
- evidence capture time and provenance;
- validator version and result.

A visible text match without message authorship/identity provenance is insufficient.

Abandonment must also be explicit and durable. It records the operator decision, reason, unresolved operation IDs, and the evidence available at that time. Abandonment does not prove the message was not delivered. A later authoritative receipt may append a correction/resolution event under a defined policy; it must not silently mutate the abandoned record.

## 10. Required invariants

1. No execution event can change another execution.
2. No stale callback can mutate a newer execution.
3. Sequence numbers are unique and strictly increasing per execution.
4. A projection is reproducible from committed events.
5. No event is accepted without legal transition and identity validation.
6. No `SENT` projection exists without a valid typed delivery receipt.
7. `SEND_DISPATCH_INTENT_RECORDED` is durable before UI dispatch.
8. A committed send intent without resolution recovers as uncertain.
9. Uncertain operations are never automatically redispatched.
10. New execution creation cannot erase or orphan older unresolved executions.
11. Reset may clear UI preferences, but cannot delete unresolved execution history.
12. Response content and event references must pass digest and referential-integrity checks.
13. Event append and projection update are atomic.
14. A local hash chain is not represented as proof of actor authenticity or tamper resistance.

## 11. Failure-injection and conformance test plan

Tests should cover at least:

- crash before intent transaction;
- crash after intent commit but before UI dispatch;
- crash during/after UI dispatch before result event;
- crash after destination evidence capture but before reconciliation commit;
- duplicate callback with same event/operation ID;
- callback with stale execution ID or prior projection version;
- out-of-order sequence insertion;
- concurrent event append attempts;
- malformed or missing evidence reference;
- response object missing, truncated, or digest-mismatched;
- projection rebuild from event history;
- projection/history mismatch detection;
- start-new-execution while prior execution is unresolved;
- reset while one or more executions are unresolved;
- explicit abandonment followed by stale callback;
- attempted PENDING→SENT without typed receipt;
- valid receipt bound to wrong workflow, execution, package, response, digest, or operation;
- repeated reconciliation request idempotency;
- schema migration with old single-snapshot data;
- storage-full and fsync/commit failure behavior.

Use deterministic fake destination adapters for unit tests. They can test the state protocol, not prove Android UI delivery semantics. Physical-device acceptance tests remain a separate requirement.

## 12. Migration from the current snapshot

Do not silently convert a legacy phase into a stronger claim.

- Import each existing snapshot as a migration event with its original fields and a marker that provenance is legacy/unverified.
- Preserve existing workflow/execution IDs when present.
- If IDs are absent, allocate migration IDs and mark identity confidence as legacy.
- Map `SUBMITTING_DESTINATION`, `VERIFYING_SUBMISSION`, and `UNKNOWN` to unresolved/uncertain state.
- Never infer `SENT` from a legacy status value without a separately validated receipt.
- Preserve response records and bind them by their stored workflow/execution IDs.
- Retain a migration report and source snapshot digest.
- Do not delete the legacy journal until migration verification and backup/rollback criteria are met.

## 13. Open decisions

Owner/product decisions still required before implementation:

1. Exact destination acceptance evidence contract and whether any app-specific message identity anchor is available.
2. Whether response text is stored in SQLite BLOBs or immutable external content objects.
3. Retention, deletion, backup, and privacy policy for conversation content and execution history.
4. Who may reconcile or abandon an execution, and what confirmation is required.
5. Whether multiple concurrent workflows are allowed or only one unresolved execution per workflow intent.
6. Whether a local integrity chain is useful as corruption detection, with explicit acknowledgement that it is not authentication.

## 14. Disposition

**Design recommendation: adopt an append-only execution journal with transactional projections and a separate evidence-backed external-side-effect reconciliation protocol.**

**Implementation status: NO-GO pending Owner decisions, approved evidence contract, migration plan, and required engineering authorization.**

This document is a proposal in SEI-perposal only. It does not change Hooker, canonical SEI, or any adjacent repository policy. No code or tests were run as part of this design work.
