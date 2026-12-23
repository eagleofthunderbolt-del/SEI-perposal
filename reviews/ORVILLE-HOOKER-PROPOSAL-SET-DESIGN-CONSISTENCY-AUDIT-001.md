# Hooker Proposal-Set Design Consistency Audit 001

**Status:** STATIC DESIGN AUDIT — PROPOSAL WORKSPACE ONLY  
**Date:** 2026-12-22  
**Scope:** Seven Hooker PR #18 review/design artifacts on this branch. Exact-branch GitHub retrieval and cross-document comparison only. No source implementation, tests, builds, emulator, or device experiments.

## 1. Executive conclusion

The seven-artifact set agrees on its central safety rules: uncertain Send is never automatically retried; local UI observations and legacy SENT are not delivery proof; unresolved executions survive Reset/new-workflow; legacy contradictions are preserved; migration requires a durable repository fence and verified cutover; implementation remains NO-GO.

The set had three concrete API-contract inconsistencies. They were corrected in the coordinator API contract at commit `e9fbaa0a9790852e4cea5ea17c0a44a9b5615851`:

1. `claimDispatch` lacked the mandatory command idempotency key and safe duplicate-result semantics.
2. `PREPARED` appeared in the operation state machine although no public command created it.
3. `DELIVERY_REJECTED` was not allowed from `DISPATCH_RETURNED`, even though reconciliation accepts that state.

The API contract now defines a canonical state crosswalk, command-idempotent dispatch claim behavior, and evidence-gated rejection transitions.

**Disposition: DESIGN BASELINE IMPROVED; IMPLEMENTATION NO-GO.**

## 2. Exact artifacts inspected

| Artifact | Blob SHA at audit retrieval |
|---|---|
| `reviews/ORVILLE-HOOKER-PR18-STATIC-REVIEW-001.md` | `edaece347cb3a32c1cd85810c35c6cc30a9b27db` |
| `proposals/HOOKER-EXECUTION-JOURNAL-AND-CRASH-RECOVERY-DESIGN-001.md` | `57679d4134db3303abe04fb73f49ba08c21bb02e` |
| `proposals/HOOKER-LEGACY-WORKFLOW-MIGRATION-ANALYSIS-001.md` | `063aedf603a77557b2bed85eb716703573005ec8` |
| `proposals/HOOKER-ANDROID-LIFECYCLE-AND-MIGRATION-CUTOVER-REVIEW-001.md` | `5005cfcb8f0cc91fb7739ebbefd052988907e91e` |
| `proposals/HOOKER-REPOSITORY-COORDINATOR-THREAT-MODEL-001.md` | `de36d79fcd91e65eaf733c4f0d1d31257fd9ca2a` |
| `proposals/HOOKER-COORDINATOR-THREAT-TRACEABILITY-MATRIX-001.md` | `896fadb9078b41648c944d6564c19349d411c2b3` |
| `proposals/HOOKER-REPOSITORY-COORDINATOR-API-TRANSACTION-CONTRACT-001.md` | Prior blob `931585181f526620fded6f38a67a244e5e0920ed`; amended in commit `e9fbaa0a9790852e4cea5ea17c0a44a9b5615851` |

## 3. Cross-artifact results

| Concern | Result |
|---|---|
| Workflow/execution/response/operation identity binding | CONSISTENT |
| Append-only journal and rebuildable projection | CONSISTENT |
| Durable dispatch intent; UNKNOWN after uncertain outcome | CONSISTENT |
| No automatic retry of uncertain Send | CONSISTENT |
| Evidence-bound delivery confirmation | CONSISTENT |
| Legacy SENT/COMPLETED remains unverified | CONSISTENT |
| Reset/new workflow preserves unresolved execution | CONSISTENT |
| Durable migration fence, quiescence, frozen inventory, idempotent import | CONSISTENT IN PRINCIPLE |
| Migration versus dispatch claim ordering | CONSISTENT AFTER API CLARIFICATION |
| Dispatch-claim idempotency | GAP FOUND; API AMENDED |
| Operation-state vocabulary | GAP FOUND; API AMENDED |
| Evidence-backed rejection transition | GAP FOUND; API AMENDED |
| Receipt trust, retention/privacy, and product policy | DEPENDENCIES OPEN |

## 4. Findings and corrections

### AUD-01 — Dispatch-claim idempotency was incomplete

The common API contract requires each mutating command to carry a unique `command_id` and return its original committed result on replay. The original `claimDispatch(operation_id, reservation_token, expected_epoch)` had no command ID or stored result.

A retry after a lost response could not safely distinguish a committed claim from an uncommitted one. Reissuing a permit risks a second adapter invocation.

**Correction:** API amendment 16.2 adds `command_id`, persists the claim result atomically with the dispatch-intent event, and specifies that duplicate calls return the stored outcome without a dispatch permit. The one-shot permit is delivered only to the original in-process caller and cannot be reconstructed after restart.

### AUD-02 — Unreachable PREPARED state

The operation state machine listed `PREPARED → RESERVED`, but the public API had no preparation command. `reserveOperation` inserts the operation directly as RESERVED.

**Correction:** API amendment 16.1 removes PREPARED. RESERVED is the first durable operation state created by the public command.

### AUD-03 — DELIVERY_REJECTED transition incomplete

The reconciliation command accepts `DISPATCH_RETURNED` or `UNKNOWN`, but the transition list previously allowed rejection only from UNKNOWN.

**Correction:** API amendment 16.3 permits `DISPATCH_RETURNED → DELIVERY_REJECTED` and `UNKNOWN → DELIVERY_REJECTED` only if the approved destination evidence contract proves non-acceptance. Timeout, absent UI text, or local click return is not proof of rejection; otherwise state remains UNKNOWN.

### AUD-04 — State vocabulary differed by layer

The journal uses execution projections (`SEND_IN_FLIGHT`, `RECONCILIATION_PENDING`, `UNKNOWN`, `SENT`, `NOT_SENT`); the API uses operation states; migration uses legacy labels such as `SUBMISSION_UNCERTAIN` and `LEGACY_SENT_UNVERIFIED`.

These are different layers, not necessarily contradictions, but the mapping had been implicit.

**Correction:** API amendment 16.1 defines the crosswalk:
- `SEND_IN_FLIGHT` ↔ `DISPATCH_INTENT_RECORDED` plus adapter claim IN_FLIGHT.
- `RECONCILIATION_PENDING` ↔ `DISPATCH_RETURNED`.
- `UNKNOWN` / `SUBMISSION_UNCERTAIN` ↔ operation UNKNOWN.
- `SENT` derives only from DELIVERY_CONFIRMED.
- `NOT_SENT` derives only from evidence-backed DELIVERY_REJECTED.
- Legacy success labels remain separate and unverified.

## 5. Migration and Android lifecycle

The migration and Android lifecycle documents agree that the legacy workflow snapshot and response files are independent persistence systems. Crashes can leave orphan response files, stale snapshot references, contradictory status/phase values, or records surviving Reset. Field-for-field conversion is therefore unsafe.

The coordinator contract now defines this ordering:
- If migration fencing commits first, new reservations/claims fail; unclaimed RESERVED operations are cancelled as not dispatched.
- If dispatch claim commits first, migration observes the in-flight claim and waits for adapter completion or uncertainty classification before freezing inventory.
- Process death without terminal adapter observation makes the operation UNKNOWN.
- Migration timeout blocks cutover; it does not infer non-delivery or trigger retry.

This matches the Android review's conclusion that Activity recreation, service disconnection, or process death do not prove quiescence. A repository-level service handshake is required.

## 6. Threat/test traceability

The 14 threat scenarios map to 14 invariants at a useful design level: stale/cross-execution callbacks, duplicate commands, uncertain Send, evidence provenance, migration races, content consistency, Reset/new-workflow recovery, typed transitions, privacy, and alternate write paths.

The matrix is a proposed verification contract, not evidence that tests exist or passed. In particular, action-path accessibility traversal completeness and acquired-node ownership remain separate PR #18 findings. Diagnostic serializer tests do not cover the action collector.

## 7. Dependencies still open

1. Trusted destination receipt issuer, identity anchor, key lifecycle, and message identity.
2. Whether delivery confirmation remains in scope without a qualifying receipt source.
3. Whether multiple unresolved executions may coexist.
4. Who may reconcile or abandon uncertain operations and required confirmation.
5. Content storage choice and response-size limits.
6. Retention, deletion, encryption, backup, export, and diagnostics policy.
7. Migration timeout and service-drain failure policy.
8. Supported Android versions/devices and physical-device acceptance matrix.
9. Whether local tamper evidence beyond corruption detection is required.

This audit does not invent Owner decisions or external trust anchors.

## 8. Readiness and limits

- Design consistency: improved; three concrete API gaps amended.
- Static source findings remain tied to Hooker PR #18 exact head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`.
- Implementation: **NO-GO**.
- No tests/build/device experiments were performed for this audit.
- No Hooker, canonical SEI, Odin, or Shouter files changed.
- These artifacts are proposals in SEI-perposal, not adopted Hooker or SEI policy.
- No independent Wilbur review is represented.

Next safe step: prepare a bounded Owner-decision register for the nine open dependencies, without authorizing implementation.


## 9. Follow-up: Owner decision register created

The next-step recommendation above has now been carried out. The bounded decision register is available at:

`owner-intent/HOOKER-COORDINATOR-OWNER-DECISION-REGISTER-001.md`

Current blob SHA: `2b68b5f95210aa92c3e88b48a07fca53af7dfc16`.

It records nine decision cards (D-01 through D-09), options, engineering recommendations, dependencies, and an explicit NO-GO gate. All nine remain OPEN; no Owner decision is inferred or recorded.

## 10. PR status recheck

At the follow-up check, PR #5 remained open, draft, and unmerged. The exact head was `3e376ec79371a58adf32cc95ba2423f33146c26d`; the base SHA was `a4985ff8e53b4b3814db7d4bfb85d8aef26c66b6`. GitHub reported mergeable at this check, which is only a repository mergeability signal and does not constitute Owner adoption or permission to merge. No submitted reviews or inline review threads were present in the queried review endpoints.

The audit remains static design analysis only. No implementation or tests were run.


## 11. Destination evidence feasibility follow-up

A source-bounded assessment has been added:

`reviews/ORVILLE-HOOKER-DESTINATION-EVIDENCE-FEASIBILITY-ASSESSMENT-001.md`

It is tied to Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`. The assessment confirms that the inspected click return, composer clearing, visible text, accessibility metadata, screenshots, notifications, clipboard, and Hooker's own journal are not independently sufficient to prove destination acceptance. It defines the minimum operation-bound receipt contract and keeps delivery-state implementation NO-GO until a destination-controlled issuer and trust model are identified.

The source review found that event dispatch routes submission phases to `reconcileSubmission()`; the separate `verifySubmission()` method is not called in the inspected service file. Both methods fail closed when user-message identity cannot be proven. The response store's status update method remains permissive and is not evidence-gated; the existing test's direct `PENDING → SENT` update is a storage test, not receipt validation.

Assessment commit: `1dd7e9a7ace941003d923c76be2f722a33e3aba7`.

## 12. Follow-up scope

No tests, builds, device experiments, live sends, or external endpoint probing were performed. No adjacent repository or canonical SEI files were changed. No independent Wilbur review is represented. The evidence assessment is proposal-only and does not authorize implementation.


## 13. Scope clarification and current branch recheck

Sections 1–8 record the original seven-artifact audit snapshot and remain historical findings, not a claim that the later branch contains only seven artifacts. Sections 9–12 document subsequent additions. The destination-evidence assessment is a separate follow-up review and is not included in the original seven-artifact consistency comparison.

At the current follow-up retrieval on 2026-12-22:
- Destination-evidence assessment blob: `8f4d82c3871bf1f5d7ae05ca8a929815c7570862`.
- Coordinator API contract blob: `166603f03d4913aeb52158159743213a45a15b03`.
- Owner decision register blob: `2b68b5f95210aa92c3e88b48a07fca53af7dfc16`.
- PR #5 head: `cf46035d2deb4d8ac99bf7f931e5bb9d63e591a6`; open, draft, unmerged; GitHub reports mergeable.
- Queried PR conversation comments, submitted reviews, and inline review threads were empty at this check.

The PR description's artifact inventory must include the destination-evidence assessment. This is a documentation correction only. The assessment remains proposal-only; no destination receipt issuer or trust root has been qualified. No implementation, tests, builds, device experiments, live sends, or adjacent-repository changes are authorized or claimed.
