# Hooker Coordinator Owner Decision Register 001

**Status:** DECISION REQUEST — NO DECISIONS RECORDED  
**Authority:** Owner decision required; this register does not adopt policy.  
**Related:** `reviews/ORVILLE-HOOKER-PROPOSAL-SET-DESIGN-CONSISTENCY-AUDIT-001.md`  
**Scope:** Resolve design dependencies before any implementation proposal is reconsidered.

## Decision protocol

For each card, the Owner should record one option, any conditions, decision date, and policy/version reference. Silence, review, mergeability, or CI success is not approval. Recommendations below are engineering defaults only.

## D-01 — Is delivery confirmation in scope?

**Question:** Should Hooker claim that a destination message was delivered?

- A. Yes, but only with a trusted destination receipt satisfying D-02.
- B. No. Record only local dispatch observations and preserve UNKNOWN where destination acceptance cannot be established.
- C. Defer the feature; keep functional transfer disabled.

**Recommendation:** C until a qualifying receipt issuer and identity anchor are demonstrated. B is safer than inventing success if the feature is later narrowed.

**Consequence:** Without A and D-02, `DELIVERY_CONFIRMED`, `DELIVERY_REJECTED`, and SENT/NOT_SENT projections remain disabled except for explicitly qualified evidence sources.

## D-02 — What qualifies as destination evidence?

**Question:** Which destination evidence source is trusted to prove acceptance or rejection?

- A. An authenticated, destination-issued receipt bound to operation ID, account/conversation/message identity, response ID, and exact content digest.
- B. A platform API receipt with equivalent authenticated bindings and documented semantics.
- C. No available evidence source qualifies; retain UNKNOWN.

**Recommendation:** A or B only after source validation, key/identity lifecycle, freshness, replay, revocation, and failure behavior are documented. Otherwise C.

**Consequence:** UI text, clipboard, click return, composer contents, absence of a visible message, and legacy SENT are not sufficient.

## D-03 — May multiple unresolved executions coexist?

- A. No. Block a new execution for the same workflow intent until prior execution is reconciled or explicitly abandoned.
- B. Yes. Maintain a durable indexed set of unresolved executions and require explicit operator selection.
- C. Permit concurrency only across distinct, explicitly identified workflow intents.

**Recommendation:** C, with B's durable unresolved-execution index. It prevents silent overwrite without imposing a global single-execution bottleneck.

## D-04 — Who may reconcile or abandon an execution?

- A. Local human operator after explicit review and confirmation.
- B. Trusted application controller under a narrowly specified evidence policy.
- C. Both, with separate permissions and auditable command identities.

**Recommendation:** C, but automatic reconciliation only with trusted evidence. Abandonment should require explicit human confirmation. No abandonment action should imply non-delivery.

**Required record:** actor/principal, workflow/execution/operation IDs, reason, evidence references, policy version, timestamp, and prior state.

## D-05 — Where should response content be stored?

- A. Bounded database BLOB in the same transaction as metadata/event.
- B. Immutable external object with staged write, digest verification, atomic publication, and orphan reconciliation.
- C. Hybrid, selected by response-size threshold.

**Recommendation:** A for bounded content if size, backup, and encryption requirements permit; otherwise B. Do not choose before D-06.

## D-06 — What are retention, deletion, encryption, and backup rules?

Choose explicit values for:
- content retention period;
- execution/event retention period;
- user-requested deletion behavior and legal holds;
- encryption at rest and key lifecycle;
- Android backup inclusion/exclusion;
- diagnostic/export redaction;
- crash-report and log retention;
- behavior when deletion conflicts with audit-history retention.

**Recommendation:** Exclude response text from ordinary logs/diagnostics and Android cloud backup by default; encrypt retained content; define a bounded content-retention period and separate minimal non-content audit metadata. Exact periods and deletion semantics require Owner/privacy approval.

## D-07 — What happens when migration cannot quiesce?

- A. Abort migration and preserve legacy stores unchanged.
- B. Remain MIGRATION_BLOCKED until explicit operator action.
- C. Force-stop adapters after timeout.

**Recommendation:** B with A's safety guarantee: transition to MIGRATION_BLOCKED, preserve legacy data, and require explicit recovery. Do not force-stop an uncertain UI operation or infer its result.

**Required policy:** timeout duration, operator notification, retry conditions, and whether service restart is permitted.

## D-08 — What Android/device matrix is required?

Define:
- minimum and target Android versions;
- supported OEM/device models;
- accessibility service versions and relevant app variants;
- screen density, font scale, display size, language, and navigation modes;
- test matrix for process death, service reconnect, Activity recreation, permission revocation, and accessibility-tree truncation.

**Recommendation:** Require at least one representative physical device for every supported Android major/OEM family, plus automated unit/instrumentation coverage. Emulator-only acceptance is insufficient for accessibility behavior.

## D-09 — Is local tamper evidence required beyond corruption detection?

- A. No. Hashes detect accidental corruption only; trust comes from platform storage controls.
- B. Yes. Add keyed event authentication using a protected Android Keystore key.
- C. Yes. Add remote signed audit anchoring.

**Recommendation:** A for the first release unless a threat assessment requires more. Do not describe an unkeyed hash chain as tamper-proof. B/C add key compromise, rotation, backup, and offline-recovery complexity.

## 10. Cross-decision dependencies

- D-01 depends on D-02.
- D-05 depends on D-06.
- D-07 depends on the migration protocol and supported Android lifecycle behavior.
- D-08 constrains the required test and release gate.
- D-09 changes the event envelope and recovery model.

## 11. Current decision ledger

| ID | Status | Recorded decision |
|---|---|---|
| D-01 | OPEN | None |
| D-02 | OPEN | None |
| D-03 | OPEN | None |
| D-04 | OPEN | None |
| D-05 | OPEN | None |
| D-06 | OPEN | None |
| D-07 | OPEN | None |
| D-08 | OPEN | None |
| D-09 | OPEN | None |

## 12. Gate

No implementation may begin based on this register. After Owner decisions are recorded:
1. Update the design documents to reflect only adopted choices.
2. Re-run the consistency audit against exact new blob SHAs.
3. Identify remaining external trust dependencies.
4. Obtain a separately authorized, task-specific engineering assignment and satisfy all applicable SEI gates.
5. Only then reconsider implementation readiness.

**Current status: NO-GO.** This register is proposal-only in SEI-perposal. It changes no Hooker, canonical SEI, Odin, or Shouter files.
