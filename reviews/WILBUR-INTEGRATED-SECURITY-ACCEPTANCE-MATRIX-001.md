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
| S-17 | Read-release TOCTOU and Stage 1 host read projection | Linearizable release addendum; RR-01…RR-18; event-scoped Gate provenance; CT-063…076 described in addendum | R17-01: authoritative test inventory; R17-02: split CT-074 pre-C and post-C mutations; R17-03: host §4 explicitly supersedes old sequential algorithm | Design direction accepted in principle; integration corrections OPEN |
| S-18 | Strict token parsing and canonicalization | Prototype duplicate-key rejection, exact header allowlist, original-segment signature verification, strict timestamp integer checks, token size cap; CT-050/051 digest cases | Canonical base64url round-trip; reject NaN/Infinity; versioned claim schema/extensions; Unicode/surrogate rules; parser resource bounds; cross-component differential corpus | OPEN; static gaps identified |
| S-19 | Stage 1 seal currentness, rollback and downgrade | CT-077…084 adversarial test design; historical validity distinguished from current-cycle eligibility | Authenticated seal issuer and protected current digest; authoritative sequence allocator/CAS; independent anti-rollback authority; explicit compatibility decision semantics | OPEN; authority semantics unspecified |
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
