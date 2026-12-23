# Hooker Coordinator Threat-to-Control Traceability Matrix 001

**Status:** PROPOSAL — NOT ADOPTED  
**Baseline:** Hooker PR #18 static review at `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Threat model:** `proposals/HOOKER-REPOSITORY-COORDINATOR-THREAT-MODEL-001.md`  
**Scope:** Trace threats to invariants, enforcement points, verification cases, and unresolved dependencies. This is a design traceability artifact, not implementation evidence.

## 1. Traceability rules

- **Invariant** states what must always hold.
- **Enforcement point** identifies the only acceptable place to enforce it.
- **Verification** is a required test, not a claim that the test exists or passed.
- **Status** distinguishes design completeness from runtime implementation.
- A test passing cannot compensate for an undefined trust anchor or Owner policy decision.

Status vocabulary:
- **DESIGNABLE:** control can be specified, but implementation and tests do not exist.
- **DEPENDENCY OPEN:** control requires a missing external evidence source or policy decision.
- **NOT PROVEN:** the inspected baseline does not enforce the invariant.
- **OUT OF SCOPE:** explicitly excluded threat assumption.

## 2. Core invariants

| ID | Invariant |
|---|---|
| INV-01 | Every state mutation is bound to one workflow ID, execution ID, expected projection version, and unique event/command ID. |
| INV-02 | A stale or duplicate command cannot mutate the projection or repeat an external side effect. |
| INV-03 | Every event and operation ID is unique within its defined scope; retries are idempotent. |
| INV-04 | Cross-workflow, cross-execution, cross-response, and cross-operation references are rejected transactionally. |
| INV-05 | DELIVERY_CONFIRMED requires an approved, provenance-qualified receipt bound to the exact operation and content. |
| INV-06 | An unresolved dispatch intent is UNKNOWN after recovery and is never automatically redispatched. |
| INV-07 | Migration fencing and operation reservation serialize through the same authoritative transaction boundary. |
| INV-08 | Migration inventory is frozen, complete, digest-verifiable, resumable, and non-destructive until cutover verification. |
| INV-09 | Response content is immutable after acceptance; metadata cannot reference missing or digest-mismatched content. |
| INV-10 | Reset/new workflow cannot erase or hide unresolved executions or their recovery obligations. |
| INV-11 | All state writes pass through the coordinator's typed command surface; generic mutable save/status APIs are unavailable to callers. |
| INV-12 | Hash chains are described only as corruption detection unless a protected signing/verification authority is added. |
| INV-13 | Sensitive response text is excluded from ordinary events, logs, diagnostics, and migration reports unless explicitly approved. |
| INV-14 | Legacy states/statuses remain legacy-unverified unless separately validated evidence justifies promotion. |

## 3. Threat-to-control matrix

| Threat | Required invariant(s) | Enforcement point | Required verification | Status / gap |
|---|---|---|---|---|
| T-01 Stale callback overwrites newer execution | INV-01, INV-02 | Coordinator transaction checks execution identity and expected projection version before append/update | Deterministic interleaving: read A, create B, attempt stale A commit; B remains current | DESIGNABLE; no coordinator exists in reviewed baseline |
| T-02 Duplicate/replayed callback | INV-02, INV-03 | Unique event/operation constraints and idempotent command transaction | Concurrent duplicate IDs, then replay after process restart; exactly one event and no second automatic dispatch | DESIGNABLE; exactly-once destination delivery still not promised |
| T-03 Cross-execution reference substitution | INV-01, INV-04, INV-05 | Composite foreign keys/transaction checks for workflow, execution, response, operation and evidence bindings | Mutate each binding field independently; all mismatches rejected | DEPENDENCY OPEN for authentic receipt provenance |
| T-04 Duplicate dispatch after uncertain result | INV-02, INV-03, INV-06 | Durable operation state machine and one-shot dispatch reservation | Crash before intent, after intent/before click, during click, after click/before receipt; restart never redispatches same operation | DESIGNABLE; destination uncertainty remains until receipt contract exists |
| T-05 Forged/insufficient delivery evidence | INV-05, INV-14 | Evidence validator and narrow reconcile command; no generic SENT setter | Reject composer text, clipboard, click return, legacy SENT, mismatched/unsigned receipt | DEPENDENCY OPEN; trusted destination identity/receipt source absent |
| T-06 Migration races active writer | INV-07, INV-08 | Repository migration fence, in-flight operation drain, transactionally serialized dispatch reservation | Race migration with every writer and dispatch reservation; either fence wins or migration waits/aborts | DESIGNABLE; quiescence behavior requires Android tests |
| T-07 Process death at migration boundary | INV-03, INV-08 | Durable migration state machine, deterministic item keys, transactional batches | Kill/restart at every state and DB transaction boundary; reconcile counts/digests without duplicates | DESIGNABLE; power-loss durability needs device validation |
| T-08 Orphan response content/dangling reference | INV-04, INV-09 | Staged immutable content object protocol plus transactional metadata acceptance | Inject failures before/after write, fsync, rename, metadata commit; detect orphan and dangling object | DESIGNABLE; BLOB vs external-object choice open |
| T-09 Reset/new workflow destroys recovery pointer | INV-06, INV-10 | Transactional execution index and create/reset policy | Reset/start-new against every nonterminal and uncertain phase; unresolved execution remains discoverable | DEPENDENCY OPEN for concurrent-workflow/product policy |
| T-10 Invalid transition/direct status escalation | INV-05, INV-11, INV-14 | Typed commands and transaction-enforced transition/evidence rules; remove generic setters | Enumerate illegal transitions; fuzz event sequences; reject PENDING→SENT without validated receipt | DESIGNABLE; exact transition graph needs policy approval |
| T-11 Local DB tampering/false audit assurance | INV-12 | Threat-model claims, protected signing authority only if required | Recompute unkeyed hash chain to demonstrate limitation; test protected key only after design approval | DEPENDENCY OPEN; rooted-device compromise excluded |
| T-12 Privacy exposure through logs/backups/diagnostics | INV-13 | Event schema, logging policy, backup configuration, access/retention controls | Synthetic canary scan of logs, diagnostics, crash reports and backups | DEPENDENCY OPEN; retention/backup policy not approved |
| T-13 Coordinator bypass via alternate write path | INV-11 | Encapsulated storage, single repository API, architecture lint/test | Static scan for direct writes; architecture test and instrumentation verify all mutations pass through coordinator | DESIGNABLE; requires repository-wide source audit |
| T-14 Migration-mode bypass at side-effect boundary | INV-07, INV-02, INV-06 | Atomic reservation/fence epoch in same DB transaction; validate reservation immediately before dispatch | Deterministic barrier race at each boundary; exactly one winner, no dispatch after fence | DESIGNABLE; external click cannot be made atomic with DB |

## 4. Enforcement-point contract

The matrix implies these mandatory boundaries:

1. **Command admission:** reject malformed IDs, inactive/unknown executions, migration mode, stale projection versions, and duplicate commands.
2. **Transition transaction:** append event, validate legal transition, update projection, and create operation reservations atomically.
3. **Content acceptance:** verify immutable object digest and exact byte length before accepting response metadata/event.
4. **Dispatch reservation:** atomically bind one operation ID to execution, destination, response digest, and current migration epoch.
5. **External dispatch adapter:** revalidate reservation immediately before UI action; dispatch at most once automatically.
6. **Evidence reconciliation:** validate receipt provenance and all bindings before appending DELIVERY_CONFIRMED.
7. **Migration controller:** fence new commands and dispatch reservations, drain in-flight repository work, freeze inventory, import idempotently, verify, then atomically cut over.
8. **Recovery projection:** replay events; unresolved dispatch intents become UNKNOWN; no automatic redispatch.
9. **Privacy boundary:** keep message text out of event payloads and diagnostic output by default.

## 5. Required test suites and trace coverage

### A. State integrity
Covers INV-01 through INV-04 and INV-11:
- stale version;
- wrong workflow/execution;
- duplicate event/operation;
- concurrent commands;
- invalid transition;
- direct-write architecture guard.

### B. Side-effect safety
Covers INV-02, INV-05, INV-06, INV-07:
- uncertain send crash matrix;
- no automatic redispatch;
- weak evidence rejection;
- mismatched receipt rejection;
- migration-fence/dispatch-reservation races.

### C. Content integrity
Covers INV-04 and INV-09:
- missing object;
- corrupt digest;
- exact-byte preservation;
- orphan cleanup/quarantine;
- wrong response/execution binding.

### D. Migration/recovery
Covers INV-03, INV-07, INV-08, INV-10, INV-14:
- process death at each checkpoint;
- duplicate batch retry;
- quiescence timeout;
- dangling pointers;
- contradictory legacy states;
- reset with unresolved operation;
- cutover and rollback.

### E. Privacy and assurance
Covers INV-12 and INV-13:
- hash-chain limitation demonstration;
- synthetic content canary in logs/exports/backups;
- retention/deletion behavior after policy is approved.

## 6. Gaps the matrix exposes

1. **Receipt trust is a hard blocker, not a missing unit test.** The reviewed target apps expose no established authenticated destination-message receipt. INV-05 cannot be fully implemented from local UI text alone.
2. **Migration fence must own dispatch reservation.** A migration boolean checked only by Activity/service is race-prone. Both decisions must serialize in the same database transaction.
3. **Stale-write protection does not prevent stale UI actions by itself.** The adapter must validate a still-live operation reservation immediately before acting.
4. **Content and metadata form a separate consistency boundary.** If files remain outside SQLite, the staged-object protocol needs explicit orphan and crash recovery.
5. **Reset semantics are product policy.** The technical system can preserve unresolved executions, but cannot decide whether multiple unresolved workflows may coexist.
6. **Local hash chains do not establish trusted authorship.** Do not advertise them as tamper-proof.
7. **Privacy requirements remain underspecified.** Storage choice cannot be finalized before retention, backup, export, and deletion policy.
8. **No control is implemented or tested by this artifact.** The matrix is a review and future acceptance contract.

## 7. Implementation readiness gate

Implementation remains **NO-GO** until:
- Owner/product decisions resolve the open policies in the threat model;
- a trusted destination evidence contract is specified or delivery confirmation is explicitly excluded;
- the coordinator command/transition model is approved;
- migration and privacy requirements are approved;
- formal engineering authorization and applicable SEI gates are satisfied.

This artifact is proposal-only in SEI-perposal. It does not authorize changes to Hooker or canonical SEI. No code, tests, builds, emulator runs, physical-device runs, or live delivery experiments were performed.


## 5. Reset phase-specific conformance oracles — T-09 / INV-10

This revision refines, rather than replaces, the existing generic T-09 / INV-10 invariant. The source finding remains the Reset handler calling `WorkflowStore.clear()`, which clears the sole active workflow snapshot without a durable reconciliation/abandonment transition. No Hooker source is changed by this proposal.

The detailed protocol and test definitions are in `proposals/HOOKER-EXECUTION-JOURNAL-AND-CRASH-RECOVERY-DESIGN-001.md` §11A.

| Test ID | Phase/race | Required durable state and Reset oracle | Source/control mapping | Evidence status |
|---|---|---|---|---|
| H-RESET-01 | Pre-dispatch preparation | Reset may clear allowlisted UI state only after its transaction commits. Execution/reservation/history remain in unresolved index. Explicit abandonment requires proof no dispatch-intent event exists. Pre/post-commit crash, same-ID retry and stale UI callback are tested. | F-05 Reset/start-new recovery-pointer loss; INV-10, INV-11 | DESIGN / NOT EXECUTED |
| H-RESET-02 | Committed dispatch intent, acknowledgement absent | Preserve intent, operation/execution IDs, destination and payload digest; remain possibly dispatched/UNKNOWN. Reset never infers NOT_SENT or authorizes retry. Pre/post-commit crash and idempotent retry are tested. | F-05 and send-intent uncertainty; INV-02, INV-03, INV-06, INV-10 | DESIGN / NOT EXECUTED |
| H-RESET-03 | VERIFYING_SUBMISSION | Preserve exact verification attempt, evidence references, validator version, payload binding and recovery pointer. Stale UI callback is rejected; current recovery callback requires matching version/claim/fence. | F-05; INV-01, INV-02, INV-05, INV-10 | DESIGN / NOT EXECUTED |
| H-RESET-04 | UNKNOWN | Preserve immutable UNKNOWN and all operation/evidence history. No downgrade to FAILED/NOT_SENT and no replacement dispatch. Only valid receipt/reconciliation may append resolution. | F-05 and uncertain-state invariant; INV-06, INV-10, INV-14 | DESIGN / NOT EXECUTED |
| H-RESET-05 | Recovery already in progress | Preserve recovery claim ID, owner, lease, execution version and fencing epoch, or reject Reset atomically. Stale/expired claim callbacks fail; a second reconciler cannot win. | F-05; INV-01, INV-02, INV-10, INV-11 | DESIGN / NOT EXECUTED |

**Reset linearization:** durable commit of `WorkflowResetCommitted`, the new `ui_reset_epoch`, and the preserved unresolved-execution index. A Reset request ID plus canonical digest makes same-request retries idempotent. UI epoch and recovery fencing epoch are distinct; Reset must not invalidate an active recovery claim.

Ordinary Reset never performs abandonment. A separately authorized, reasoned, append-only abandonment command may record operator disposition but does not prove non-delivery or delete unresolved history. Archival/deletion remains a separate Owner-approved retention decision.

**Status:** five explicit phase cases added to test design; no implementation, test execution, device evidence or runtime qualification is claimed.
