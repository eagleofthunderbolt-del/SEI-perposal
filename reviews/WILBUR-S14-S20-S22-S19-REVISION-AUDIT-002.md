# Wilbur Independent Revision Audit — Dispatch, Trust, Seal and Mapping 002

**Date:** 2026-12-22  
**Reviewed PR #3 head:** `8cc60bcc4a5bb55d23ee816f9d1b23dfbd68cab0`  
**Evidence level:** STATIC DESIGN REVIEW  
**Disposition:** S-14 substantially improved; S-19 additional cases accepted in design; S-20/S-21 substantially specified; S-22 measurement protocol improved but not qualified; integrated mapping still contains a material dependency-order defect.  
**Execution:** No tests executed; implementation NO-GO.

## 1. Exact artifacts reviewed

| Artifact | Blob at reviewed head |
|---|---|
| Dispatch-intent linearization contract | `655838d6d268aae1feaab6eb34af6a736553d1ab` |
| Issuer/replay/side-channel contract | `d7934fc845b7217ccb7b4e7fe1cb981f39d77742` |
| Stage 1 seal rollback contract | `350791f7e04b33f0586892425a6090ed076d3c56` |
| Strict assertion parsing contract | `d6dd2c1fc723cef2458453cfb1223cfcd936d8b6` |
| Unified conformance specification | `e5eceb65d7061d77dad0abbbdaa1875e95a97874` |
| Orville integrated acceptance mapping | `3b9af9fb35289395bf3dac37b403a1b49acbf020` |

## 2. S-14 — dispatch intent, revocation, worker fencing and recovery

### D14-01 post-C_d revocation: SUBSTANTIALLY RESOLVED IN DESIGN

The dispatch contract now distinguishes:
- revocation before C_d;
- cancellation/revocation racing worker claim after C_d;
- revocation after worker claim but before confirmed send;
- revocation after possible transmission.

Before claim, cancellation and worker claim race through one CAS; exactly one wins. After claim, the contract does not pretend a database lease is a send fence. It requires destination-enforced fencing or a proven single-writer boundary; otherwise it conservatively marks the intent UNKNOWN/non-transferable and prohibits a replacement sender. S-20 §2.3 aligns emergency trust revocation with this model.

CT-131 covers issuer key, assignment, Owner authorization and policy revocation after C_d but before worker claim. This is a material improvement.

**Remaining test precision (P1):** CT-131 stops at the pre-claim race. CT-132 covers a paused stale worker and replacement attempt, but does not explicitly combine emergency revocation after claim and before network send with the send-boundary fence. Add CT-143: commit C_d; claim with worker A; commit each revocation class; pause/resume A at the send boundary; concurrently attempt cancellation/replacement; require destination fence or proven single-writer denial, otherwise UNKNOWN/no-retry and no replacement sender. Record the precise order of revocation, claim, cancellation and send.

### D14-02 stale worker fencing: SUBSTANTIALLY RESOLVED IN DESIGN; DESTINATION QUALIFICATION OPEN

The contract correctly says a DB lease/CAS does not prevent a paused worker from resuming after lease replacement. A non-transferable claim with UNKNOWN/no replacement sender when liveness is uncertain is conservative and closes the unsafe automatic-takeover path in the design.

CT-132 is a good adversarial schedule. It must not be interpreted as proof that a real destination enforces a fencing token. A future implementation needs either:
- a real destination contract that rejects stale fencing epochs and duplicate idempotency keys, with integration evidence; or
- a demonstrably isolated single-writer send boundary that prevents stale process resumption/transmission.

**Remaining precision (P2):** Define safe operator/recovery disposition for a non-transferable UNKNOWN claim. The contract must say what evidence can prove the old sender is permanently unable to send, whether/when a claim may be retired, and what independent authority authorizes any subsequent send. Without that proof, UNKNOWN remains terminal for automatic dispatch. Add explicit crash/worker-death/restart and operator-reconciliation cases; never make a timeout or lease expiry sufficient proof of death.

### D14-03 split-authority recovery: SUBSTANTIALLY RESOLVED IN DESIGN

The named monotonic protocol PREPARED → REPLAY_CONSUMED → OPERATION_COMMITTED → OUTBOX_COMMITTED → READY is a useful, auditable structure. Only READY is dispatchable; ABORTED/RECOVERY_REQUIRED are not. S-21 adopts the same protocol, avoiding divergent replay/operation/outbox semantics. CT-133 and CT-134 add crash/partition and invalid-READY tests.

This remains design only. The selected participant stores, durable acknowledgements, coordinator authority, fencing and recovery ownership are not implemented or qualified. Do not call it atomic until failure-injection evidence demonstrates the invariant across every participant boundary.

**S-14 disposition:** Substantially specified in design. The three former P1 concerns are materially addressed by the revised contract; CT-143 and recovery/operator semantics are recommended before implementation readiness. No dispatch host/destination has been qualified. NO-GO.

## 3. S-20/S-21 — trust lifecycle and replay recovery

S-20 now explicitly compares the verification trust epoch with the current authoritative epoch at protected operation commit, and gives committed-but-unclaimed dispatch intents an ordered cancellation/claim rule. It also treats stale trust metadata, outage, clock uncertainty and trust-root rollback as fail-closed conditions.

S-21 adopts the same split-authority recovery state machine as S-14. This removes the earlier ambiguity about separate replay and operation stores.

**Disposition:** Substantially specified in design. The real issuer, trust-root/revocation authority, trusted time, replay store, restore watermark and recovery coordinator remain unselected/unqualified. CT-099…110 and CT-131…134 remain design cases, not executed evidence.

## 4. S-22 — side-channel measurement protocol

The revised contract is materially stronger: it predeclares attacker position, rate/concurrency, interleaved observations, response classes, effect-size confidence intervals, AUC, Holm correction, and treats insufficient power as INCONCLUSIVE. It also expressly avoids unsupported claims of mathematical constant-time network behavior. Owner approval of residual leakage is required.

The proposed baseline is at least 1,000 observations per class across five interleaved runs, standardized effect-size 95% CI within ±0.1, and cross-validated AUC upper confidence bound no greater than 0.55 after Holm correction.

**Remaining precision (P2):** A fixed sample count is not itself a power justification. Before a host-specific CT-135/136 can PASS, predeclare the target power, minimum detectable effect, variance/noise assumptions, exclusions/outlier handling, classifier validation split and the number/family of observables covered by Holm correction. If these assumptions are not met, INCONCLUSIVE. Keep the numeric thresholds explicitly proposed until Owner approves residual-leakage criteria and the actual host/attacker model is fixed.

**Disposition:** Measurement method direction accepted in design; no selected host has been measured or qualified.

## 5. S-19 — seal witness and allocator negative cases

The revised seal contract binds witness responses to a fresh request nonce, authority identity, task/workspace/cycle scope, expected seal digest, monotonic epoch/counter and expiry. It requires fail-closed behavior during witness outage and authenticated monotonic reconciliation after recovery. It also requires single-authority monotonic allocator failover and checks sealer revocation before activation.

CT-137…141 cover forged/replayed/wrong-scope witness, outage/recovery rollback, key revocation race, allocator failover/concurrency and invalid compatibility exceptions.

**Disposition:** The five requested negative-test categories are now materially represented and are accepted in design. Actual witness, allocator, key authority and backup/restore domain remain unqualified; no tests executed.

## 6. S-18 follow-up

The parent inventory now has CT-127…130 plus CT-142. CT-130 is made normative precedence over CT-090/098 and expressly preserves one trusted runtime parser; independent parsers are offline differential-test oracles only. CT-142 blocks provider qualification until a concrete issuer profile fixes NumericDate bounds/lifetime, nbf policy, aud representation, identifier grammar/length bounds and extension registry.

**Disposition:** The prior S-18 precision findings are addressed in design. Provider qualification remains blocked pending the actual versioned profile and issuer-produced fixtures. No parser/provider selected; no tests executed.

## 7. Orville integrated mapping — material correction still missing

### MAP-02 remains OPEN: dependency order still serializes independent sinks

The mapping's §4 still lists:
1. strict parser;
2. issuer/key and trusted time;
3. replay/seal authorities;
4. Gate provenance;
5. dispatch-intent C_d;
6. read-release C;
7. integrated tests.

This preserves a linear order in which C_d appears before C. It contradicts the intended dependency graph and the mapping's own statements that C and C_d are independent protected sinks. The current section must be replaced with:
- **Shared prerequisites:** assertion/parser profile, issuer/key/time/replay trust, authoritative assignment/policy versions and exact event-scoped Gate evidence where applicable.
- **Conditional seal branch:** Stage 1 seal/current-cycle/anti-rollback only where the workflow transition requires Stage 2 eligibility.
- **Disclosure branch:** read projection → exact response serialization → read-release C → first byte.
- **External-action branch:** action construction → dispatch revalidation → C_d/outbox → fenced worker/destination receipt.

C does not authorize dispatch; C_d does not authorize disclosure. The seal is not a universal precondition for every read or dispatch.

The mapping §6 also still requests review against the old matrix commit `ae92c42f30da412610d237de156c0fea6f4fabf1`, despite §1 naming a later matrix commit. Harmonize these references and point the mapping to the latest integrated matrix and test inventory.

### MAP-07 — mapping status text is internally stale

The table maps S-14 to CT-117…134 but labels it “independent review pending”; the final disposition still says “D14-01…03 … re-review pending.” That is understandable as a request for Wilbur's latest review, but it should no longer present the three original design clarifications as unaddressed. Update the status to “revised design submitted for independent re-review; CT-131…134 added; implementation/destination qualification open.” Likewise, S-18's CT-142 profile gate is now explicitly represented.

**Disposition:** N/A channel labels are corrected and TG-A…TG-G remain separate, which is accepted. MAP-02 and stale review references remain open; the mapping is not yet an accurate integrated dependency graph.

## 8. Evidence boundary and final disposition

All conclusions above are static document review at the exact PR #3 head. CT-001…142 have not been executed by this review. No parser/provider, issuer, key authority, trusted clock, replay/seal witness, transaction coordinator, production host, external destination or side-channel measurement environment has been qualified. No production exploit or production absence is claimed. No canonical SEI, Hooker, Odin or Shouter source was changed.

| Track | Wilbur disposition |
|---|---|
| S-14 | Substantially specified in design; CT-143 and non-transferable UNKNOWN recovery/operator semantics recommended; destination/host qualification open |
| S-17 | Substantially accepted in design previously; actual host C/egress boundary untested |
| S-18 | Prior precision findings addressed in design; CT-142 issuer-profile/provider gate open |
| S-19 | Additional witness/allocator/compatibility negative cases accepted in design; authorities unqualified |
| S-20 | Substantially specified in design; issuer/key/revocation authority unqualified |
| S-21 | Substantially specified in design; replay/restore coordinator unqualified |
| S-22 | Measurement protocol improved; host-specific power/attacker model and Owner threshold approval open |
| Integrated mapping | MAP-02 and stale matrix references OPEN |

**Final disposition: MATERIAL DESIGN PROGRESS / INDEPENDENT REVIEW RECORDED / TESTS NOT EXECUTED / IMPLEMENTATION NO-GO.**


## 9. Cross-PR #6 journal/bootstrap consistency check

I also checked PR #6 head `cbfaac5220b116c7279f06c5a517d41d1efbeee2`, including:
- trusted-context proposal blob `67afdd972b7b1a100b1cc261b6891c2cd2daf162`;
- protected-operation journal contract blob `0fcb38f80e0256f8bc48b3d15c07838a3ea2a3a3`;
- operation-journal prototype blob `c257f932e61987a682e385b385bb883d4963933c`;
- authorization-gate prototype blob `279555a5926105bc18a38eb1765377380ad78113`.

The updated trusted-context proposal §13.7–13.8 is materially consistent with the newer S-13/S-14 design: it binds exact event-scoped Gate provenance, trusted task/agent/role/resource/stage, criteria/policy and snapshot; it requires a conditional/serializable C_d commit; and it explicitly says the SQLite prototype does not implement these controls.

**MAP-08 (P1 cross-document consistency):** The protected-operation journal contract §2 still normatively says operation IDs are caller-generated and scoped by authenticated principal and tenant/workspace. The trusted-context/bootstrap design previously selected a trusted-coordinator-generated ID in the composite `(workspace_id, operation_id)` namespace. The journal contract also does not yet incorporate the newer event-scoped Gate binding or C_d current-authority compare set. It needs an explicit supersession statement or a synchronized revision so implementers cannot choose the older conflicting contract as the governing design. Recommended: make the journal's operation-ID authority/namespace agree with the bootstrap proposal, bind Gate provenance and authority versions to the immutable operation record, and state that dispatch readiness/worker fencing are governed by the newer C_d contract rather than the prototype's local `AUTHORIZED → DISPATCH_INTENT` CAS.

The prototype itself remains clearly synthetic/test-only: `authorize_verified()` accepts binding values as method arguments; `record_dispatch_intent()` CASes only local operation state/version; `get_operation()` returns raw binding data; no external dispatch occurs. These are known prototype boundaries, not newly discovered production vulnerabilities. No code or tests were changed/run.
