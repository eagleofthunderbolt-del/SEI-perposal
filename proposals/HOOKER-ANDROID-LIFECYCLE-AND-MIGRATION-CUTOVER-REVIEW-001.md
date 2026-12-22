# Android Process Lifecycle and Migration Cutover Review 001

**Status:** PROPOSAL — NOT ADOPTED  
**Reviewed baseline:** Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Related:** `proposals/HOOKER-EXECUTION-JOURNAL-AND-CRASH-RECOVERY-DESIGN-001.md`; `proposals/HOOKER-LEGACY-WORKFLOW-MIGRATION-ANALYSIS-001.md`  
**Scope:** Static Android lifecycle and storage-boundary review. No Hooker code, build, device test, or data migration performed.

## 1. Executive assessment

The reviewed app targets API 35 (minimum API 26). The workflow store uses synchronous `SharedPreferences.commit()`; the accessibility service reads and writes this store during accessibility callbacks. Response records are stored independently as files.

The central risk is not that Android process death necessarily discards a successful `commit()`. The deeper problem is the absence of a coordinated snapshot/quiescence boundary across:
- MainActivity workflow creation/reset;
- accessibility-service state transitions;
- independent response-file creation/status updates;
- external UI side effects whose outcome may be unknown after interruption.

A safe migration cannot assume that stopping or recreating one Activity freezes the accessibility service. Nor can it assume that process death is a reliable lock or quiescence mechanism.

**Recommendation:** introduce a single serialized repository boundary and explicit migration mode in a future approved implementation. The migration cutover must be a transactional protocol, not an Activity lifecycle callback.

## 2. Static source facts

At the reviewed PR #18 head:

- `app/build.gradle.kts` declares `targetSdk = 35`, `minSdk = 26`.
- `HookerAccessibilityService.onAccessibilityEvent()` loads a snapshot, inspects UI, and calls state-saving methods from the service callback path.
- `MainActivity` creates and resets workflows through `WorkflowStore`.
- `WorkflowStore.save()` writes all snapshot fields via SharedPreferences editor and synchronous `commit()`.
- `WorkflowStore.clear()` clears the preference store.
- `ResponseMemoryStore` persists response records separately as files, using temp-file write/fsync/rename logic.
- There is no transaction spanning SharedPreferences and response files.
- No migration lock, repository-wide serialized command queue, service quiescence handshake, or durable migration phase is present in the inspected source.

These are source observations, not measured Android runtime behavior.

## 3. Lifecycle distinctions

### Activity lifecycle

An Activity can be paused, stopped, recreated, or destroyed while the process and accessibility service continue to exist. Activity lifecycle callbacks are not a system-wide transaction boundary.

Therefore:
- `onPause()` or `onStop()` must not be treated as proof that workflow writers have stopped.
- Recreating MainActivity does not prove the accessibility service has quiesced.
- A UI reset button must not clear shared execution history while the service may still hold a stale snapshot.

### Process lifecycle

Android may kill an app process under memory pressure or other system conditions. A committed SharedPreferences update is intended to be durable, but the app must still handle missing, corrupt, stale, or partially coordinated data across its separate stores.

The process may be restarted later; in-memory locks, pending callbacks, and volatile service references do not survive that boundary.

A crash after external Send dispatch but before outcome persistence leaves the external result uncertain. Local storage durability cannot resolve that uncertainty.

### Accessibility service lifecycle

The accessibility service has its own connection/interruption/destruction callbacks. It can be interrupted or disconnected independently of Activity UI state. The service's volatile active-instance pointer is process-local and is not a durable liveness or ownership record.

A migration protocol must explicitly stop new workflow commands and wait for active repository operations to drain. It must not assume that an Activity transition or service callback alone creates a global barrier.

## 4. Concurrency and stale-snapshot hazard

The current service loads a `WorkflowSnapshot`, performs UI work, and later writes a modified copy. MainActivity may create or reset a workflow during that interval.

Without optimistic version checks, a stale callback can overwrite newer state. Example:

1. Service reads execution A at phase P.
2. MainActivity starts execution B and saves it.
3. Service finishes processing its old snapshot A and saves a copy.
4. The old callback overwrites the store, potentially restoring A's identity/phase fields.

This is a source-level race scenario derived from independent read/modify/write paths; no runtime reproduction was performed.

A future repository API should require:
- workflow ID and execution ID;
- expected projection version;
- operation/event ID;
- legal transition validation;
- one serialized transactional append/update;
- rejection of stale writes.

Do not rely on a process-local Mutex alone if multiple Android processes or external components may be introduced later. The database transaction should remain the authority.

## 5. Proposed migration cutover protocol

Use a durable state machine in the new database:

`NOT_STARTED → REQUESTED → QUIESCING → SNAPSHOT_FROZEN → INVENTORIED → IMPORTING → VERIFIED → CUTOVER_COMPLETE`

Any failure transitions to a durable `MIGRATION_BLOCKED` or `MIGRATION_FAILED` record with diagnostics. Never delete legacy state as part of a failed transition.

### Phase A: Request migration

- Persist a migration request and unique batch ID.
- Reject new workflow starts and reset/clear commands.
- Keep diagnostics available, but disable workflow side effects.
- Do not clear any existing execution pointer.

### Phase B: Quiesce writers

- Route all workflow commands through a single repository/coordinator.
- Stop admitting new workflow mutations.
- Allow already-started repository transactions to finish.
- Ensure accessibility callbacks observe migration mode and do not start new side effects.
- Track in-flight operation count in the repository, not only in an Activity field.
- Wait for the count to reach zero under a bounded timeout.
- If quiescence cannot be established, abort migration without touching legacy data.

An accessibility callback that began before migration mode must re-check repository mode immediately before every side effect and every state commit. A stale in-memory snapshot is never sufficient authority.

### Phase C: Freeze a consistent legacy inventory

- Obtain a repository-level write barrier.
- Read SharedPreferences snapshot and response-file inventory while writes are blocked.
- Compute raw digests and record the complete inventory manifest.
- Include temp files as quarantined inventory items.
- Verify no legacy writer can mutate inputs during the snapshot window.
- Persist the frozen inventory manifest in the new database.

A simple copy performed while writers remain active is not a consistent snapshot.

### Phase D: Import transactionally

- Import snapshot and response metadata as legacy-unverified facts.
- Preserve raw original values and content digests.
- Record dangling pointers, detached records, identity mismatches, and contradictory statuses.
- Do not convert legacy `SENT` or `COMPLETED` into evidence-backed success.
- Use deterministic migration keys and uniqueness constraints.
- Commit import batches transactionally and idempotently.

### Phase E: Verify before cutover

- Compare source inventory counts and raw digests against imported source references.
- Verify every response pointer resolves or has a conflict record.
- Verify all quarantined files have reasons.
- Rebuild projections from imported events and compare with stored projections.
- Verify no unresolved execution disappeared.
- Produce a human-readable report.
- If any check fails, remain in legacy/read-only mode and preserve both stores.

### Phase F: Cut over

- Atomically set the new repository as the sole writer and reader for workflow state.
- Keep legacy data read-only for the approved rollback period.
- Do not dual-write operational state to both stores; that recreates split-brain consistency.
- If rollback is required, disable the new writer under a barrier and use only the preserved legacy view. Do not silently replay uncertain sends.

## 6. External side-effect fence

Migration and recovery must never infer whether a Send click happened from process lifecycle.

Before dispatch:
1. Verify migration mode is inactive.
2. Verify workflow/execution identity and expected projection version.
3. Commit durable operation intent.
4. Re-check that operation is still dispatchable.
5. Dispatch once.

If migration is requested after intent commit, the operation is treated as in-flight. The coordinator waits for the local dispatch call to return, but the result remains uncertain until independently reconciled.

If process death occurs after intent commit, startup recovery marks the operation uncertain. It must not click Send again.

A migration cutover must never convert an unresolved operation into a retryable operation merely because the service disconnected.

## 7. Android-specific engineering considerations

- Use a transactional database such as Room/SQLite for the authoritative journal and projection.
- Use database transactions and unique constraints for event ordering, idempotency, and stale-writer rejection.
- If response files remain external, use immutable content objects and a staged write protocol; otherwise consider SQLite BLOB storage with explicit size, privacy, backup, and retention analysis.
- Use application-scoped repository/coordinator objects for in-process access, but keep durable database constraints as the cross-restart authority.
- Avoid blocking the main thread with long inventory, digest, or import operations. Run bounded migration work off the UI thread.
- Make migration progress resumable and idempotent.
- Treat Android process restart, service reconnection, Activity recreation, storage-full errors, and database migration exceptions as explicit failure-injection scenarios.
- Verify actual Android API behavior on supported OS/device versions before relying on lifecycle or filesystem assumptions.

## 8. Required tests

### Repository concurrency
- stale service snapshot attempts to overwrite a newer execution;
- MainActivity start/reset races with service callback;
- two callbacks append concurrently;
- migration request races with send preparation;
- in-flight operation blocks cutover;
- quiescence timeout leaves legacy data unchanged.

### Process lifecycle
- process death before migration request commit;
- process death after request but before quiescence;
- process death after frozen inventory;
- process death during each import batch;
- process death after verification but before cutover;
- service reconnects while migration is active;
- Activity recreated during migration;
- storage-full and commit failure at every stage.

### Side effects
- crash before send intent commit;
- crash after intent commit before click;
- crash during/after click;
- crash after candidate receipt capture but before reconciliation;
- migration request during unresolved submission;
- startup recovery never redispatches unresolved operation.

### Integrity
- legacy response file changes during attempted inventory;
- dangling snapshot pointer;
- temp file appears during inventory;
- database projection rebuild mismatch;
- duplicate migration retry;
- rollback with unresolved executions.

## 9. Acceptance criteria

1. A durable migration state is visible after process restart.
2. New workflow mutations are rejected once quiescing begins.
3. No stale callback can commit against a superseded projection.
4. All repository writers are drained before inventory freeze.
5. Inventory is stable and digest-verifiable.
6. Every legacy record is imported, quarantined, or explicitly accounted for.
7. Migration retry is idempotent.
8. Failed migration leaves legacy sources intact.
9. No uncertain external operation is automatically repeated.
10. Cutover switches one authoritative writer atomically.
11. Rollback cannot erase event history or create duplicate side effects.
12. Lifecycle tests run across supported Android versions/devices.

## 10. Limitations and disposition

This is a static design review. It does not establish actual device-specific process-kill timing, filesystem durability under power loss, service restart scheduling, or accessibility UI behavior. Those require implementation-level tests and physical-device validation.

**Recommendation:** do not implement migration by stopping the Activity, restarting the service, or copying files opportunistically. Build a repository-level quiescence protocol and transactional cutover.

**Implementation status: NO-GO.** Owner decisions, approved data-retention policy, evidence contract, and formal engineering authorization remain prerequisites. This proposal changes no Hooker or canonical SEI files.
