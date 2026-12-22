# Wilbur Integrated Security Acceptance Matrix 001

**Status:** INDEPENDENT REVIEW / DESIGN-ONLY / NOT EXECUTED  
**Date:** 2026-12-22  
**Scope:** `eagleofthunderbolt-del/SEI-perposal` proposal workspace only  
**Canonical baseline:** `eagleofthunderbolt-del/SEI@3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Disposition:** No implementation-readiness approval. No production host, trusted issuer, canonical Gate, or deployed enforcement boundary is established by this matrix.

## 1. Purpose

S-17, S-18 and S-19 address different failure modes but converge on one protected operation: release of a Stage 1-derived response or authorization for Stage 2. This matrix identifies the shared invariants, the evidence each track must supply, and the integration gates that prevent one track from assuming guarantees established only by another.

This document is a review aid, not adopted SEI policy, an Owner decision, or an implementation specification. It does not change canonical SEI requirements.

## 2. Cross-track invariants

| ID | Invariant | Required evidence | Failure behavior |
|---|---|---|---|
| I-01 | One authoritative interpretation | Exact bytes, parser/schema version, typed claim set and canonicalization version are bound together | Reject on parser disagreement or version mismatch |
| I-02 | One current review cycle | Active cycle pointer, predecessor relation and monotonic sequence are authoritative and rollback-resistant | Deny Stage 2 if currentness cannot be established |
| I-03 | One event-scoped Gate authorization | Exact event ID/digest, Gate invocation/result ID and versions, task/agent/role/resource/stage and criteria/policy digest | Gate PASS for another event/resource/stage is unusable |
| I-04 | One release authorization | Current authority versions and exact serialized response digest/length are bound at a linearizable commit C | Emit no bytes before C; fail closed if C cannot be established |
| I-05 | One authenticated issuer chain | Trusted issuer/workload/agent mapping and key lifecycle are independently verified | Unknown, revoked, stale or ambiguous identity denies |
| I-06 | No hidden downgrade | Criteria/policy compatibility is explicit, scoped and authoritatively approved | Default deny |
| I-07 | Replay and retry are bounded | JTI/operation/review-cycle uniqueness and exact committed payload semantics are durable | No reconstruction or broader refetch under old authorization |

## 3. Track-by-track acceptance status

| Track | Scope | Existing proposal/test evidence | Outstanding acceptance gate | Current disposition |
|---|---|---|---|---|
| S-17 | Read-release TOCTOU and Stage 1 host read projection | Linearizable release addendum; RR-01…RR-18; event-scoped Gate provenance; parent CT-063…076; CT-074A/B | R17-01…R17-03 rechecked and resolved in reviewed text; actual host transaction/egress boundary still must be selected and tested | Substantially accepted in design; not executed; implementation NO-GO |
| S-18 | Strict token parsing and canonicalization | Revised strict assertion profile; CT-085…CT-098 and CT-127…CT-130; one-parser immutable verification result; versioned operation canonicalization | Clarify CT-090/098 runtime-vs-offline wording; instantiate issuer-profile NumericDate bounds/lifetime and identifier grammar; qualify selected handle boundary | Materially improved; negative-zero resolved; handle boundary substantially specified; two precision gates remain; prototype unchanged; not executed; implementation NO-GO |
| S-19 | Stage 1 seal currentness, rollback and downgrade | Parent CT-077…084; authenticated issuer, scoped monotonic sequence/CAS, independent anti-rollback witness, scoped compatibility decisions | Add explicit tests for witness forgery/replay/outage/recovery, key revocation race, allocator failover and compatibility-decision invalidation | Substantially accepted in design; five test-strengthening recommendations remain; not executed; implementation NO-GO |
| S-13 | Event-scoped Memory Gate binding | Threat-model and addendum discussion | Exact event/Gate provenance represented in canonical host contract and operation record; substitution tests | OPEN pending integrated contract |
| S-14 | Dispatch TOCTOU | Dispatch revalidation and operation-journal concepts | Atomic authorization/assignment/Gate/policy recheck bound to exact action commit; no assumption that read-release C solves dispatch race | OPEN |
| S-20 | Issuer/key lifecycle | Bootstrap proposal lists rotation/revocation requirements | Issuer and key version, emergency revocation, overlap, cache freshness, trust-root epoch and fail-closed recovery | OPEN |
| S-21 | Replay retention/restore | Local SQLite replay prototype | Expiry pruning, clock rollback/skew, restore/failover/compaction and durable anti-rollback evidence | OPEN |
| S-22 | Cross-channel side channels | Threat-model side-channel controls | Explicit channels, observables, attacker capabilities and measurable leakage tests | OPEN |

## 4. Integration dependencies and ordering

The following is a dependency order for specification work, not a formal task assignment:

1. **Freeze parser contract (S-18).** Define exact accepted token bytes and typed claims. The verifier must return a versioned immutable result; the operation journal and host adapter must consume that result rather than independently reparsing or normalizing the bearer token.
2. **Define trust and authority roots (S-19/S-20/S-21).** Identify who authenticates the issuer and seal, who owns current-cycle state, where anti-rollback evidence resides, and how revocation/rotation/restore behaves. A local counter or digest stored beside mutable data is not independent anti-rollback evidence.
3. **Bind Gate to the exact event (S-13).** A Gate result is scoped evidence, not a reusable credential. The exact event, invocation, result, criteria/policy and resource/stage must be represented in the trusted context and journal.
4. **Specify dispatch commit (S-14).** Revalidate all mutable authority at an atomic action-commit point. Do not reuse read-release linearization semantics without proving the same transaction boundary applies.
5. **Specify read release (S-17).** Bind authority versions to the exact serialized bytes and length; commit before emission. Retries may retransmit only the exact committed payload under the same decision. Host-v1 channel exclusions remain explicit.
6. **Run integrated adversarial conformance.** A single fixture/corpus should exercise parser → trust resolution → Gate binding → journal/replay → seal currentness → read release or dispatch commit. Record each boundary's exact inputs, versions, decision and side-effect outcome.

## 5. Required end-to-end scenarios

| Scenario | Mutation / adversarial condition | Required result |
|---|---|---|
| E2E-01 | Valid signature but noncanonical base64url segment | Reject before trust or replay side effect |
| E2E-02 | Two parsers interpret extension/Unicode claim differently | Reject; no journal or protected side effect |
| E2E-03 | Valid token from revoked issuer key | Reject under current trust-root epoch |
| E2E-04 | Gate PASS from same snapshot but different event | Reject |
| E2E-05 | Gate PASS for same event but different resource or stage | Reject |
| E2E-06 | Older valid seal replayed after a successor cycle becomes active | Historical record may remain; Stage 2 authorization denied |
| E2E-07 | Active-cycle pointer and local watermark restored from same stale backup | Independent anti-rollback authority detects stale state; fail closed |
| E2E-08 | Two successor seals race from same predecessor | One active CAS winner; loser retained only as non-authorizing conflict |
| E2E-09 | Criteria/policy downgrade without exact approved compatibility decision | Reject |
| E2E-10 | Assignment, role, Owner authorization or Gate changes before read-release C | Commit denied; zero response bytes emitted |
| E2E-11 | Middleware changes payload after C | Egress detects mismatch; do not emit altered bytes |
| E2E-12 | Retry after successful C | Exact committed bytes only; no re-fetch, re-projection or broader reconstruction |
| E2E-13 | Dispatch authorization changes after preparation but before action commit | Atomic commit denied; no protected action |
| E2E-14 | Replay database restored, pruned, failed over or clock rolled back | Duplicate/revoked assertion cannot become eligible; fail closed if freshness is indeterminate |

## 6. Evidence labels and exit criteria

Every result must be labelled at the level actually demonstrated:

- **DESIGN:** normative proposal text exists; no execution claim.
- **STATIC_REVIEW:** source or document inspected; no runtime behavior claim.
- **SYNTHETIC_TEST:** isolated fixtures and test harness passed for exact commit/configuration.
- **HOST_INTEGRATION:** actual selected host, trust roots, authoritative state and enforcement boundary exercised.
- **CANONICAL_GATE:** canonical validator invoked with independently authenticated expected values and exact snapshot evidence.
- **PRODUCTION:** deployed boundary and operational controls evidenced in the target environment.

A track may not inherit a higher evidence label from another track. A passing synthetic parser suite does not prove seal anti-rollback; a passing seal test does not prove read-release atomicity; a CI success does not prove host integration.

Before implementation readiness, the integrated specification must:
1. Resolve every OPEN acceptance gate in §3 or explicitly record a justified non-applicability decision.
2. Identify authoritative owners and failure semantics for all trust roots and mutable version sources.
3. Define exact commit/linearization points and the bytes or action they authorize.
4. Provide deterministic race, rollback, replay, parser-differential and no-side-effect tests.
5. State what remains unavailable and fail closed where a required authority cannot be reached.
6. Be independently reviewed against one exact commit and one unambiguous normative test inventory.

## 7. Explicit limitations

- This matrix does not assert that any identified race or parser ambiguity has been exploited.
- It does not establish a production workload identity provider, seal signer, anti-rollback service, canonical Gate integration, or host release transaction.
- It does not authorize changes to canonical SEI, Hooker, Odin or Shouter.
- It does not approve implementation. All tracks remain design/review work until their stated evidence and authority dependencies are satisfied.


## 8. Revision audit update — 2026-12-22

Wilbur re-reviewed Orville's revised S-17 and S-19 texts. Full report: `reviews/WILBUR-S17-S19-REVISION-AUDIT-001.md`, main commit `63c799541f79a95d0b6ec2364ec480f2df45c7df`; PR #3 review comment `7947234687`.

- **S-17:** R17-01…R17-03 are resolved in the reviewed design text. Parent test inventory now owns CT-063…CT-084; CT-074A/B distinguish pre-C and post-C mutation; host §4 explicitly supersedes the old sequential algorithm. Design substantially accepted; host implementation and tests remain unproven.
- **S-19:** Four prior authority clarifications are resolved in the reviewed text: issuer authenticity, monotonic sequence authority/CAS, independent anti-rollback witness and compatibility decision scope. Design substantially accepted; five explicit negative test expansions are recommended.
- **S-18:** Prior parser/canonicalization findings remain open and were not closed by this review.
- **S-14:** Dispatch TOCTOU remains distinct from S-17 read-release C.
- No tests executed; implementation remains NO-GO.


## 9. S-18 revision audit update — 2026-12-22

Wilbur re-reviewed the strict assertion parsing/canonicalization profile at commit `17470b093bcd5b340fb7603b957f947ec9162548` and parent test specification at `ab39f3c1afe3477cb75fe1d110a10a9feaadc8e9`. Full audit: `reviews/WILBUR-S18-STRICT-PARSER-REVISION-AUDIT-001.md`, commit `d5bd4f74eca48c22debad367d2f05017cda1d5ec`; PR #3 comment `7947263591`.

S-18 is **SUBSTANTIALLY ACCEPTED IN DESIGN**: the six prior substantive parser/canonicalization gaps are addressed in proposal text and CT-085…CT-098 are in the parent inventory. Four precision corrections remain recommended: distinguish one-parser runtime from offline differential oracle; lexically reject negative zero; publish complete claim type/range schema; and define verified-handle authenticity against caller minting/substitution/replay.

The synthetic prototype remains unchanged and does not implement the new profile. No tests executed; no parser/provider/library or production identity boundary qualified; implementation NO-GO.


## 10. S-14 and S-20…S-22 revision audit — 2026-12-22

Wilbur independently reviewed:
- S-14 dispatch contract `738827541eee987ff912473c68f616399a219bc1`;
- S-20/S-21/S-22 issuer/replay/side-channel contract `6703c5effaaae4a93900b8c7b38e09d95c44c1df`;
- parent test inventory `3f01e6c3a4e03354ef2bdf09ffbe97a91f701131`.

Full report: `reviews/WILBUR-S14-S20-S22-REVISION-AUDIT-001.md`, main commit `d74f386f788242f9de6f34cddcff11cdcb8a2d18`; PR #3 comment `7947302204`.

- **S-14:** substantially specified in design; three P1 clarifications remain: post-C_d revocation policy for pending intents; stale worker fencing at the actual external-send boundary (a database lease alone cannot stop a paused stale worker); and a named recoverable state machine if JTI, operation and outbox do not share one transaction authority.
- **S-20:** substantially specified; align post-commit revocation with pending dispatch semantics, not only read-release.
- **S-21:** substantially specified; use the same explicit split-authority recovery state machine where stores differ.
- **S-22:** direction accepted; timing/size leakage requires a reproducible, host-specific statistical acceptance oracle.
- CT-099…CT-126 are in the parent inventory. All remain DESIGN / NOT EXECUTED. No provider, time authority, replay store, host, destination or side-channel surface is qualified. Implementation NO-GO.


## 11. S-18 and integrated mapping follow-up — 2026-12-22

Wilbur reviewed PR #3 head `eb5739598d854e22bc41b46be7b3f5682ebfc18d`: S-18 contract blob `d6dd2c1fc723cef2458453cfb1223cfcd936d8b6`, parent test spec blob `821a0fc4f89e97c3b54edf0a0f040335a3419068`, and Orville mapping blob `24741a306e2cecdf349180cf1a1a0ed82be038d7`.

Full audit: `reviews/WILBUR-S18-AND-INTEGRATED-MAPPING-REVISION-AUDIT-002.md`, main commit `afcd817a18c2af36062dc9fc690dfefbb64472f4`; PR #3 comment `7947348828`.

S-18 has materially improved: CT-127 resolves lexical negative-zero handling in design; CT-129 substantially specifies verified-handle integrity; CT-130 clarifies single-parser runtime vs offline differential parsers. Remaining: CT-090/098 still contain ambiguous independent-parser wording; the issuer claim schema remains a template until a concrete profile supplies NumericDate bounds/max lifetime and exact identifier/audience choices. No parser/provider selected or tests executed.

Orville's mapping is accepted as a working traceability draft, not closure index. MAP-01…MAP-06 require: current matrix/test inventory references through CT-130; dependency graph with separate C and C_d sinks; proposal-scope rather than verified-host N/A labels; updated S-18 mapping; explicit OPEN D14-01…03; and host-specific quantitative CT-112 oracle. Implementation NO-GO.


## 12. Canonical Stage 1 read-surface audit — 2026-12-22

Wilbur independently inspected the frozen canonical SEI baseline `3fef0d93d0438209a50f014eb65cf5cddd349c1c` (EventStore blob `1852868f123344449c6d95c0e8646181f022d183`, workflow contract blob `6f95d056ce3a9d578389015b40a1c38c803d858a`, tests blob `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`, README blob `e692add43ebf6e8e1f4257e6f437303644fb7fd5`).

Audit: `reviews/WILBUR-STAGE1-READ-SURFACE-INDEPENDENT-AUDIT-001.md`, proposal main commit `9284aa2a5c21f95b5bdccc58070a8bbf8e38130f`; PR #3 comment `7947386225`.

Confirmed reference-store/API gap: generic getters for task, handoff, review, block, recovery, candidate and events do not accept ActorContext or enforce task/role projection; authenticated mutations return raw getter aggregates. Stage 1 submission stores raw reviewer_id/actor_id and returns get_review(), so the host must keep raw records private and return a separate pseudonymous field-allowlisted DTO.

Important qualification: no agent-facing production caller path was demonstrated. README says application entry points are not integrated. This is not a demonstrated production exploit. Candidate assessment release remains an Owner-reserved decision.

Track two linked but distinct acceptance layers: blind Stage 1 packet/context isolation, and general task-scoped read authorization across all read/event/mutation-receipt surfaces. No canonical source or tests were changed/run.


## 13. Orville revision re-audit — S-14/S-19/S-20/S-21/S-22 — 2026-12-22

Reviewed exact PR #3 head `8cc60bcc4a5bb55d23ee816f9d1b23dfbd68cab0`.

Full audit: `reviews/WILBUR-S14-S20-S22-S19-REVISION-AUDIT-002.md`, proposal main commit `0fa31db09ec488660e9c45dc1b5809b65bde277b`; PR #3 comment `7947432789`.

S-14 is substantially improved in design: post-C_d revocation and cancellation/claim ordering, stale-worker non-transferability/UNKNOWN behavior, and the named split-authority PREPARED → REPLAY_CONSUMED → OPERATION_COMMITTED → OUTBOX_COMMITTED → READY recovery protocol are now explicit. CT-131…134 exercise important new races/failures. Recommended CT-143 combines revocation after claim but before send with worker pause/resume and actual destination fencing. Non-transferable UNKNOWN recovery/operator disposition still needs exact proof criteria; lease expiry is never proof of worker death.

S-19 CT-137…141 accepted in design for witness nonce/scope/digest/epoch/expiry, outage recovery, revocation race, allocator failover and compatibility exceptions. S-20/S-21 materially align trust epoch and replay recovery semantics. S-18 CT-130 resolves runtime/offline parser precedence and CT-142 gates provider qualification on a concrete issuer profile. S-22 measurement method materially improved, but fixed sample count is not a power analysis; target power/minimum detectable effect/noise/outlier/classifier details and Owner threshold approval remain open.

**Integrated mapping MAP-02 remains open:** Orville's §4 still lists C_d then C linearly. It must be replaced by shared prerequisites plus separate conditional seal, disclosure-C and external-action-C_d branches. C and C_d do not authorize one another. Mapping §6 also retains an old matrix reference inconsistent with §1. No tests executed; no providers/host/destination/witness/allocator/coordinator qualified; implementation NO-GO.


## 14. PR #6 journal/bootstrap consistency follow-up — 2026-12-22

Checked PR #6 head `cbfaac5220b116c7279f06c5a517d41d1efbeee2`. Trusted-context proposal §13.7–13.8 is aligned with event-scoped Gate and conditional C_d design. However, protected-operation journal contract §2 still says caller-generated operation IDs scoped by authenticated principal and tenant/workspace, conflicting with the trusted-context proposal's selected trusted-coordinator-generated composite `(workspace_id, operation_id)` namespace. The journal contract also needs synchronization with the immutable Gate provenance/current-authority binding and explicit precedence for the newer C_d worker/recovery contract.

Audit update: `reviews/WILBUR-S14-S20-S22-S19-REVISION-AUDIT-002.md`, main commit `955ee9818b39495221bbeead34583483fda234b5`; PR #3 comment `7947453787`; PR #6 comment `7947454569`.

Prototype remains synthetic/test-only. No code/tests changed.
