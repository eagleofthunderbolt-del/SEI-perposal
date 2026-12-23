# Hooker Repository Coordinator Threat Model 001

**Status:** PROPOSAL — NOT ADOPTED  
**Reviewed baseline:** Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Related designs:** execution journal, legacy migration, Android lifecycle/cutover reviews in this proposal workspace  
**Scope:** Threat model for a future repository coordinator and transactional execution journal. Static analysis only; no implementation, tests, build, or device experiment performed.

## 1. Security and reliability objective

The coordinator is intended to be the single authority for workflow state transitions, durable operation intent, migration state, and evidence-backed reconciliation.

It must prevent:
- stale or cross-execution callbacks from mutating current state;
- duplicate event/operation application;
- a new workflow from erasing unresolved execution history;
- migration from racing active writers;
- an uncertain external Send operation from being automatically repeated;
- a status value or UI observation from being upgraded into proof of delivery;
- partially persisted response content from being treated as accepted capture.

The coordinator is not an identity provider for the external AI applications and cannot make their UI side effects atomic with the local database.

## 2. Assets

| Asset | Security/reliability property |
|---|---|
| Workflow and execution identity | Correct ownership and isolation |
| Append-only event history | Durable, ordered, non-silent history |
| Current execution projection | Reproducible, versioned state |
| Operation IDs and dispatch intent | At-most-one automatic dispatch |
| Response content and digests | Exact-byte integrity and referential consistency |
| Destination evidence/receipt | Provenance and correct operation binding |
| Migration inventory and checkpoints | Complete, repeatable, non-destructive cutover |
| Unresolved execution pointers | No accidental loss of recovery obligations |
| Operator reconciliation decisions | Explicit attribution and auditability |
| Privacy-sensitive response text | Access control, retention, and minimized exposure |

## 3. Trust boundaries and actors

1. **MainActivity:** user interface and command source. Its callbacks are not trusted to bypass repository validation.
2. **Accessibility service:** asynchronous observation/action source. Events may be delayed, duplicated, interrupted, or based on stale snapshots.
3. **Repository coordinator:** trusted in-app state-transition boundary, subject to process restart and local storage failure.
4. **SQLite/Room database:** transactional persistence boundary; local device storage is not a remote tamper-proof authority.
5. **Response content store:** database BLOB or immutable file object store. If separate, it introduces a cross-store consistency boundary.
6. **External destination application:** independently controlled UI and message state. Local click success is not destination acceptance.
7. **Migration controller:** privileged mode that must fence normal writers and side effects.
8. **Operator:** may explicitly reconcile or abandon; permissions and confirmation policy remain Owner decisions.
9. **Android OS lifecycle/storage:** can interrupt process/service/activity and constrain UI operations.

No cryptographic identity of the external AI user/message is established by this design. A trusted destination evidence adapter remains an unresolved dependency.

## 4. Adversary and failure assumptions

The design should tolerate accidental and adversarially useful conditions:
- duplicate, delayed, reordered, or stale callbacks;
- two in-process callers racing;
- callback continuation after a new execution starts;
- Activity recreation while service remains connected;
- service interruption or process death at any persistence/side-effect boundary;
- storage-full, failed transaction, truncated content object, or corrupted metadata;
- malformed or mismatched IDs and evidence references;
- exported or externally triggered UI intents where present;
- a local app process able to modify its own unprotected local database.

This threat model does not claim resistance to a rooted/compromised device, malicious OS, arbitrary code execution inside the app process, or a compromised destination app. A local unkeyed hash chain is not protection against an attacker who can rewrite the database and recompute the chain.

## 5. Threat register

### T-01 — Stale callback overwrites a newer execution
**Scenario:** Service reads execution A. MainActivity creates execution B. Service later commits a modified copy of A.  
**Impact:** wrong execution becomes active; B may be hidden or overwritten; recovery obligations can be lost.  
**Required controls:** every command carries workflow ID, execution ID, expected projection version, and operation/event ID. Transaction checks all identities and expected version before append. Reject stale command without modifying projection.  
**Verification:** deterministic interleaving test: read A → create B → attempt stale A commit; assert B remains current and A receives a rejected-callback diagnostic.  
**Residual risk:** stale callback may still perform an external UI action if the side-effect adapter does not revalidate immediately before dispatch. State validation alone is insufficient.

### T-02 — Duplicate or replayed callback
**Scenario:** Android emits repeated accessibility events, a caller retries a repository command, or an operation is replayed after restart.  
**Impact:** duplicate event, repeated capture, or duplicate Send.  
**Required controls:** unique event IDs; unique operation IDs; unique constraints; transactionally idempotent command handling; side-effect dispatch state that cannot be reopened by a duplicate callback.  
**Verification:** submit same event and operation IDs concurrently and after restart; assert one committed event and at most one automatic dispatch attempt.  
**Residual risk:** exactly-once delivery is not guaranteed by local idempotency if the destination itself has no idempotency API.

### T-03 — Cross-execution or cross-workflow reference substitution
**Scenario:** a response ID, evidence receipt, or callback is bound to another workflow/execution or to an old response revision.  
**Impact:** wrong content sent or wrong evidence confirms an operation.  
**Required controls:** composite foreign keys or equivalent transactional checks; bind every receipt to workflow ID, execution ID, operation ID, destination package, response ID, exact digest, and evidence validator version. Reject mismatches.  
**Verification:** mutate each binding field independently and assert rejection.  
**Residual risk:** a maliciously fabricated receipt can pass structural binding unless its provenance is independently authenticated.

### T-04 — Duplicate dispatch after uncertain result
**Scenario:** send intent commits; process dies before dispatch result/receipt is stored; restart or user retries.  
**Impact:** duplicate destination message.  
**Required controls:** write-ahead dispatch intent; one-shot operation state; unresolved intent recovers as UNKNOWN; no automatic redispatch; new execution blocked until explicit reconciliation/abandonment policy permits it.  
**Verification:** crash injection before intent, after intent/before click, during click, and after click/before result; assert no restart path dispatches the same operation again.  
**Residual risk:** an operator may manually send a duplicate outside Hooker. UI must clearly communicate uncertainty.

### T-05 — Forged or insufficient delivery evidence
**Scenario:** composer text, clipboard change, visible matching text, local click return, or legacy SENT status is treated as delivery proof.  
**Impact:** false SENT state; downstream destination capture or completion incorrectly accepted.  
**Required controls:** typed destination receipt with authenticated/provenance-qualified message identity and exact operation/content binding. Prohibit direct status mutation APIs.  
**Verification:** reject each weak signal and every mismatched receipt; accept only a receipt satisfying the approved evidence contract.  
**Residual risk:** no such destination identity anchor has been established for the reviewed target apps. Until then delivery confirmation remains NO-GO.

### T-06 — Migration races an active writer
**Scenario:** inventory begins while MainActivity or accessibility callback changes a snapshot or response file.  
**Impact:** inconsistent inventory, omitted record, duplicated import, or false reconciliation.  
**Required controls:** durable migration mode; stop admitting workflow commands; repository-level in-flight operation drain; transaction/write barrier; frozen manifest; abort on timeout or concurrent mutation.  
**Verification:** race migration request with every writer; assert either a stable frozen inventory or a clean abort with legacy data unchanged.  
**Residual risk:** an in-memory lock alone does not coordinate multiple processes and is lost on process death.

### T-07 — Process death at migration boundary
**Scenario:** process dies after request, freeze, partial import, verification, or before cutover.  
**Impact:** partially imported or split-brain state; data loss or duplicate import.  
**Required controls:** durable migration state machine; deterministic batch/item keys; transactional import; resumable checkpoints; idempotent retries; legacy inputs retained read-only until verified cutover.  
**Verification:** kill/restart at every transition and transaction boundary; verify counts/digests and no duplicate logical records.  
**Residual risk:** power-loss/filesystem behavior requires device-specific validation.

### T-08 — Orphaned response content or dangling reference
**Scenario:** response object writes successfully but DB metadata does not, or DB capture event commits while object is missing/corrupt.  
**Impact:** unusable response, false capture acceptance, or silent loss.  
**Required controls:** immutable staged content object; verify digest before DB acceptance; transactional metadata/event commit; startup reconciliation of orphan objects and dangling references; never expose accepted capture without object integrity.  
**Verification:** inject failures before/after fsync, rename, metadata commit, and object verification.  
**Residual risk:** external file storage has more failure states than a single DB BLOB; privacy/size tradeoff remains open.

### T-09 — Reset or new workflow destroys recovery pointer
**Scenario:** user presses Reset or starts another workflow while one or more executions are unresolved.  
**Impact:** old operation becomes invisible and may later be repeated.  
**Required controls:** reset clears only presentation/preferences; event history and unresolved execution index are durable; new execution creation checks unresolved work under a transaction and applies explicit policy.  
**Verification:** reset and start-new attempts against each nonterminal/uncertain phase; assert unresolved execution remains discoverable and no silent replacement occurs.  
**Residual risk:** product policy for multiple concurrent workflows is not decided.

### T-10 — Invalid state transition or direct status escalation
**Scenario:** generic save/update API permits arbitrary phase/status change, including PENDING→SENT or UNKNOWN→READY.  
**Impact:** invalid state accepted and recovery logic bypassed.  
**Required controls:** remove generic mutable save/status methods from caller surface; expose typed commands; enforce transition graph and evidence requirements in transaction; database constraints where possible.  
**Verification:** enumerate all illegal transitions and assert rejection; fuzz invalid event sequences.  
**Residual risk:** transition graph and terminal/reopen semantics require Owner/product decisions.

### T-11 — Local database tampering or false audit assurance
**Scenario:** local process/device actor edits events and recomputes an unkeyed hash chain.  
**Impact:** fabricated local history appears internally consistent.  
**Required controls:** accurately label hash chain as corruption detection only; do not claim authentication or tamper-proofing. If stronger assurance is required, use a separately protected signing key/remote verifier and define trust/availability model.  
**Verification:** demonstrate unkeyed chain can be recomputed; test key protection only after a concrete platform threat model is approved.  
**Residual risk:** rooted-device compromise and same-process compromise remain outside current scope.

### T-12 — Privacy exposure through diagnostics, backups, or logs
**Scenario:** response text or sensitive IDs leak through logs, diagnostics export, backups, crash reports, or migration reports.  
**Impact:** conversation disclosure.  
**Required controls:** event payloads contain references/digests, not response text; minimize logs; define backup exclusion/encryption, retention/deletion, export redaction, and access controls before implementation.  
**Verification:** scan logs/exports/crash reports and backup artifacts with synthetic canary text.  
**Residual risk:** data-retention and backup policy not yet approved.

### T-13 — Coordinator bypass through alternate write path
**Scenario:** Activity, accessibility service, diagnostic action, or future component writes directly to SharedPreferences/files/database rather than typed coordinator commands.  
**Impact:** controls are bypassed; state diverges.  
**Required controls:** one repository API; private storage implementation; static search/lint rule forbidding direct writes outside repository; code review and tests enumerate all write paths.  
**Verification:** source scan and build-time architecture test; instrumented tests assert all writes pass through coordinator.  
**Residual risk:** reflection/native code or compromised process can bypass in-app architecture.

### T-14 — Migration mode bypass at side-effect boundary
**Scenario:** callback reads migration inactive, migration starts, callback then clicks Send.  
**Impact:** external side effect during supposedly frozen inventory/cutover.  
**Required controls:** operation reservation and migration fence must serialize in the same repository transaction. A dispatch reservation committed before migration begins is treated as in-flight; migration waits or aborts. Immediately before dispatch, validate reservation token and epoch.  
**Verification:** race barrier against dispatch at every instruction boundary; assert either dispatch reservation wins and migration waits, or migration fence wins and dispatch is denied.  
**Residual risk:** there is still an external uncertainty window after dispatch; migration must not interpret local fence as delivery result.

## 6. Coordinator API contract

Avoid public methods such as `save(snapshot)`, `setStatus(id, SENT)`, or generic `updateExecution(fields)`.

Proposed narrow commands:

- `createExecution(workflowIntent, expectedNoUnresolvedPolicy)`
- `appendEvent(executionId, expectedVersion, eventId, typedPayload)`
- `reserveOperation(executionId, expectedVersion, operationId, destinationBinding)`
- `recordDispatchReturn(operationId, dispatchObservation)`
- `recordDestinationEvidence(operationId, immutableEvidenceRef)`
- `reconcileDelivery(operationId, validatedReceipt)`
- `markUncertain(operationId, reasonCode)`
- `abandonExecution(executionId, actor, reason, evidenceRefs)`
- `requestMigration(batchId)`
- `freezeMigrationInventory(batchId, expectedRepositoryEpoch)`
- `commitMigrationBatch(batchId, deterministicItems)`
- `completeMigration(batchId, verificationReport)`

Each command must enforce identity, version, legal transition, idempotency, and migration-mode checks inside the authoritative transaction. This is an interface sketch, not an implementation specification sufficient to code without decisions.

## 7. Priority controls

| Priority | Control | Rationale |
|---|---|---|
| P0 | No automatic redispatch of unresolved operation | Prevent duplicate side effect |
| P0 | Typed evidence gate for DELIVERY_CONFIRMED | Prevent false success |
| P0 | Transactional identity/version/transition validation | Prevent stale/cross-execution mutation |
| P0 | Migration fence shares transaction boundary with dispatch reservation | Prevent side effect during cutover |
| P1 | Durable idempotent migration journal and frozen inventory | Prevent partial/duplicate import |
| P1 | Single coordinator write path | Prevent bypass |
| P1 | Immutable content object protocol and referential validation | Prevent orphan/dangling content |
| P1 | Preserve unresolved execution history through reset/new workflow | Preserve recovery obligation |
| P2 | Protected audit signing / remote verification | Only if threat model requires stronger local tamper resistance |
| P2 | Diagnostics/privacy hardening | Required before real user content is retained/exported |

## 8. Required conformance suite

At minimum, tests must combine rather than isolate race dimensions:
- stale callback + new execution + reset;
- duplicate event + process restart;
- migration fence + operation reservation + dispatch;
- response-object write + process death + retry;
- mismatched receipt + stale execution version;
- concurrent migration retries + partial import;
- service reconnect + Activity recreation + unresolved send;
- illegal status transition + valid-looking but unproven receipt;
- privacy canary through diagnostics and crash paths.

For concurrency tests, use deterministic barriers/latches rather than timing sleeps. For storage tests, inject failure at every transaction and filesystem boundary. Unit tests do not prove Android UI delivery semantics; instrumented and physical-device tests remain separate.

## 9. Unresolved decisions / implementation blockers

1. Destination message identity/evidence contract is not established.
2. Operator authority and confirmation requirements for reconciliation/abandonment are undefined.
3. Multiple concurrent workflow policy is undefined.
4. Response content storage, retention, deletion, backup and privacy policy are unresolved.
5. Migration quiescence timeout and behavior when service cannot drain are unresolved.
6. Whether local tamper evidence beyond corruption detection is required is unresolved.
7. Formal engineering authorization and implementation gates remain separate prerequisites.

## 10. Disposition

**Threat-model conclusion:** a repository coordinator is necessary but not sufficient. It must own every state write and coordinate migration fencing with external-side-effect reservation. Delivery proof remains a separate trust boundary and the largest unresolved dependency.

**Implementation status: NO-GO.** This artifact is proposal-only in SEI-perposal. It does not authorize changes to Hooker or canonical SEI. No tests or runtime experiments were performed.
