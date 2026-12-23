# Hooker Legacy Workflow and Response-Memory Migration Analysis 001

**Status:** PROPOSAL — NOT ADOPTED  
**Related design:** `proposals/HOOKER-EXECUTION-JOURNAL-AND-CRASH-RECOVERY-DESIGN-001.md`  
**Reviewed baseline:** Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Scope:** Static migration analysis and conformance requirements. No Hooker code or data changed.

## 1. Executive conclusion

Migration cannot be implemented as a field-for-field conversion of `WorkflowSnapshot` into journal events. The legacy implementation has two independent persistence systems:

- `WorkflowStore`: one mutable SharedPreferences snapshot.
- `ResponseMemoryStore`: independent per-response binary files, each containing response content, workflow/execution identifiers, digest, and a mutable transfer status.

Each store has its own persistence boundary. There is no transaction spanning workflow snapshot updates and response-file writes. Migration must therefore reconcile the two stores and preserve contradictions as explicit unresolved facts.

**Recommendation: one-time, read-only inventory and staged migration into a new transactional database; never overwrite or delete legacy data during the first migration pass.**

## 2. Source facts at reviewed baseline

### WorkflowStore

- Stores a single `WorkflowSnapshot` in SharedPreferences named `workflow_journal`.
- `save()` writes all snapshot fields using one synchronous `commit()`.
- `clear()` clears the entire preference file.
- The snapshot includes phase, source/destination package, scroll state, viewport, clipboard-before-copy hash, failure reason, workflow ID, execution ID, source response ID and destination response ID.
- It does not preserve previous snapshots or transition history.

### ResponseMemoryStore

- Stores one `.hkr` binary file per response.
- Each record includes response ID, workflow ID, execution ID, source app, capture timestamp, exact text, UTF-8 byte length, SHA-256 digest, and `TransferStatus`.
- Writes a temporary file, fsyncs it, and renames it into place.
- `updateTransferStatus()` rewrites the same record.
- `list()` returns every response record in capture order, not only pending records.
- The store has no workflow-level transaction, no immutable status history, and no delivery-receipt field.
- The SHA-256 validates content integrity against the stored digest; it does not prove capture origin or delivery.

These observations are static source facts. No migration code, tests, or device experiments were run.

## 3. Cross-store failure windows

The migration must explicitly handle each split-write window:

| Sequence | Crash point | Possible legacy state | Migration treatment |
|---|---|---|---|
| A | Snapshot saved before source capture | Workflow exists; no source response file | Preserve as source-capture pending/unknown based on phase; do not invent content |
| B | Response file written before snapshot references its ID | Orphan response file with matching workflow/execution IDs | Import response as discovered evidence; do not assume workflow accepted it |
| C | Snapshot references response ID but file is missing | Dangling response reference | Record integrity/referential conflict; do not mark capture accepted |
| D | Response status rewritten before workflow phase update | Response status and snapshot phase disagree | Preserve both observations; status alone cannot resolve delivery |
| E | Workflow snapshot cleared while response files remain | Responses survive without active workflow pointer | Inventory by IDs; retain as detached legacy records |
| F | New workflow overwrites old snapshot | Older response records remain, prior execution history unavailable | Do not infer the old execution's final phase from absence |
| G | Crash during temp-file write | Temp file may remain; target may not exist | Quarantine temp file; never import it as a valid record |
| H | Crash around rename/directory metadata persistence | Target visibility/durability uncertain | Verify full record format, ID, length and digest; report any failure |

A successful file-level write or SharedPreferences commit does not establish cross-store consistency.

## 4. Legacy phase mapping

All imports must retain the original enum value, original raw fields, migration timestamp, source snapshot digest where available, and a `legacy_unverified` provenance marker.

| Legacy phase | Conservative imported condition | Reason |
|---|---|---|
| `IDLE` | `LEGACY_IDLE` | No active execution implied |
| `FINDING_SOURCE_LATEST` | `SOURCE_CAPTURE_UNRESOLVED` | Source identity/completion not proven |
| `SOURCE_COPY_REQUESTED` | `SOURCE_CAPTURE_UNRESOLVED` | Request is not proof of copy/capture |
| `CAPTURING_SOURCE` | `SOURCE_CAPTURE_UNRESOLVED` | May have crossed a split-write boundary |
| `WAITING_DESTINATION_COMPOSER` | `SOURCE_CAPTURE_REQUIRES_RECONCILIATION` | Phase suggests progress but source record must be checked |
| `VERIFYING_DESTINATION_ENTRY` | `DESTINATION_ENTRY_UNRESOLVED` | Visible entry is not delivery |
| `SUBMITTING_DESTINATION` | `SUBMISSION_UNCERTAIN` | Send may or may not have occurred |
| `VERIFYING_SUBMISSION` | `SUBMISSION_UNCERTAIN` | No receipt field in legacy snapshot |
| `FINDING_DESTINATION_REPLY` | `DELIVERY_UNVERIFIED` | Workflow phase is not a receipt |
| `DESTINATION_COPY_REQUESTED` | `DELIVERY_UNVERIFIED` | Copy request is not proof of accepted destination message |
| `CAPTURING_DESTINATION` | `DELIVERY_UNVERIFIED` | Destination response capture does not independently prove source delivery |
| `COMPLETED` | `LEGACY_COMPLETED_UNVERIFIED` | Preserve claimed phase, but do not upgrade to evidence-backed completion |
| `FAILED` | `LEGACY_FAILED` | Preserve failure reason and fields |
| `UNKNOWN` | `SUBMISSION_OR_CAPTURE_UNRESOLVED` | Retain uncertainty |

A legacy `COMPLETED` snapshot may be displayed as “legacy workflow marked completed; delivery evidence not independently verified.” It must not create a new `DELIVERY_CONFIRMED` event.

## 5. Legacy transfer-status mapping

| Legacy status | Imported status | Rule |
|---|---|---|
| `PENDING` | `LEGACY_PENDING` | Preserve as stored; determine relation to workflow separately |
| `SENT` | `LEGACY_SENT_UNVERIFIED` | Never map to confirmed delivery without a valid independent receipt |
| `FAILED` | `LEGACY_FAILED` | Preserve status; do not infer why unless evidence exists |
| `UNKNOWN` | `UNKNOWN` | Preserve uncertainty |

The legacy store permits arbitrary status rewrites and has no transition log. Consequently, even a stored `SENT` value cannot establish who set it, when it changed, or what evidence supported it.

## 6. Identity and response reconciliation algorithm

Perform a read-only inventory first.

### Step 1: Freeze migration inputs

- Read the current SharedPreferences snapshot.
- Enumerate all `.hkr` target files.
- Enumerate temporary files separately.
- Record file names, byte lengths, and cryptographic digests of raw bytes.
- Do not mutate, rename, or delete legacy inputs.

The app must prevent concurrent workflow mutation during the final import cutover, or use a versioned snapshot plus a verified quiescence barrier. A one-time read without quiescence can race with an active writer.

### Step 2: Validate each response file

For each target file:

- Validate magic and format version.
- Validate bounded field lengths and enum ordinal.
- Validate canonical response ID matches filename.
- Recompute UTF-8 byte length and SHA-256.
- Preserve exact decoded text bytes/encoding semantics; do not normalize text.
- Validate workflow ID and execution ID are present.
- Record parser/integrity failures as quarantined migration items, not imported response records.

A valid digest proves only that the record content matches its stored digest.

### Step 3: Group by workflow and execution identity

Group valid records by the stored `workflowId` and `executionId`.

- Exact ID matches to the snapshot are candidate links, not proof that the snapshot and response were committed atomically.
- Records with IDs different from the current snapshot are detached historical records.
- Blank or malformed identifiers must be quarantined or assigned a migration-only container identity without rewriting their original fields.
- Never attach a response to a workflow solely because timestamps or source-app labels appear similar.

### Step 4: Reconcile snapshot references

For `sourceResponseId` and `destinationResponseId`:

- If the file exists and IDs match, import the reference as a legacy link.
- If missing, record a dangling reference.
- If the file exists but workflow/execution IDs differ, record a cross-identity conflict.
- If multiple response files match a workflow/execution pair but the snapshot points to one, preserve all records and the explicit pointer; do not guess which record is authoritative.
- If no snapshot exists, import records as detached legacy responses.

### Step 5: Resolve status contradictions conservatively

Examples:

- Snapshot says `SUBMITTING_DESTINATION`; source response says `SENT`: import submission as uncertain and status as legacy-sent-unverified.
- Snapshot says `COMPLETED`; source response says `PENDING`: preserve both; mark conflict for review.
- Snapshot says `FAILED`; response says `SENT`: preserve both; do not silently choose one.
- Snapshot references a response with `UNKNOWN`: retain unresolved state.
- Destination response exists but source delivery has no valid receipt: destination response cannot upgrade source delivery to confirmed.

No precedence rule should erase a contradictory record. The projection should expose conflict flags and require explicit reconciliation.

## 7. New database import model

Recommended tables/entities:

- `migration_batches`: batch ID, source snapshot digest, input inventory digest, migration code/schema version, start/end, completion status.
- `legacy_workflow_snapshots`: raw legacy fields, raw phase, source digest, imported timestamp.
- `legacy_response_records`: legacy record ID, raw file digest, original status, original identity fields, validation outcome.
- `executions`: normalized workflow/execution identity and current projection.
- `events`: append-only migration and subsequent operational events.
- `responses`: immutable content reference, digest, byte length, provenance classification.
- `evidence_refs`: typed evidence links and validator metadata.
- `migration_conflicts`: missing files, dangling pointers, identity mismatch, status contradiction, corrupt/truncated files, detached records.
- `migration_decisions`: explicit operator resolutions, actor, reason, timestamp, and evidence.

Every migrated item must retain a reference to its legacy source. Do not mutate old response records merely to make their status conform to the new model.

## 8. Idempotency and rollback

Migration must be safely repeatable:

- Assign a deterministic migration item key from batch/source identity and raw source digest.
- Enforce uniqueness so retries do not duplicate imported events or response records.
- Re-running after partial failure must resume or report the prior batch, not create a second logical execution.
- Import each coherent unit transactionally.
- Mark a batch complete only after counts, references, digests, and conflict totals reconcile.
- Keep legacy stores intact until a separately approved retention and rollback period ends.
- Rollback should disable the new projection and return to the preserved legacy view; it must not reverse or delete imported audit history.

A new database migration is not complete merely because it opens successfully. It must pass referential-integrity and count/digest reconciliation.

## 9. Migration acceptance criteria

1. Every legacy snapshot is accounted for exactly once.
2. Every valid response file is accounted for exactly once.
3. Every invalid/temp file is listed in quarantine with a reason.
4. Every snapshot response pointer resolves or has an explicit dangling-reference conflict.
5. Every cross-store identity mismatch is retained as a conflict.
6. No legacy `SENT` status becomes confirmed delivery without a separately validated receipt.
7. No legacy `COMPLETED` phase becomes evidence-backed completion automatically.
8. Every `SUBMITTING_DESTINATION`, `VERIFYING_SUBMISSION`, and `UNKNOWN` state remains unresolved until explicit reconciliation.
9. Re-running migration is idempotent.
10. Migration interruption at every transaction boundary can resume without duplicates or data loss.
11. Raw legacy inputs remain unchanged through initial migration and verification.
12. A human-readable migration report includes totals, conflicts, quarantines, and unresolved executions.

## 10. Required migration tests

Use generated fixtures derived from the actual legacy schemas, without copying user conversation content into test fixtures.

- no snapshot and no responses;
- snapshot only for each legacy phase;
- one valid source response with matching IDs;
- source response written but snapshot pointer absent;
- snapshot pointer with missing response file;
- mismatched workflow ID;
- mismatched execution ID;
- multiple response files for same workflow/execution;
- detached response records from older overwritten snapshots;
- each legacy transfer status;
- `SENT` plus submitting snapshot;
- `COMPLETED` plus pending response;
- corrupt magic/version/enum/length/digest;
- truncated file;
- stale temp file;
- duplicate migration run;
- interruption before and after each database transaction;
- concurrent writer/quiescence failure;
- rollback after partial and complete import;
- preservation of exact response bytes and digest.

## 11. Open decisions and implementation gate

Before implementation, Owner decisions are needed for:

1. Retention and deletion policy for legacy response text and imported copies.
2. Whether response content belongs in SQLite BLOBs or immutable content objects.
3. How the app obtains a safe quiescence barrier while legacy workflows may be active.
4. Who can resolve migration conflicts and what evidence is sufficient.
5. Whether legacy completed workflows remain visible indefinitely or are archived under a retention policy.
6. Whether migration can be shipped behind a read-only shadow mode before cutover.

**Implementation disposition: NO-GO.** This document is a proposal in SEI-perposal only. It does not authorize changes to Hooker or canonical SEI and does not establish Owner adoption.
