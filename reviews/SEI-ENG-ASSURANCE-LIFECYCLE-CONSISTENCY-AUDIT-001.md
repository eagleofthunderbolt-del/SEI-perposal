# Assurance Lifecycle Consistency Audit 001

**Record:** SEI-ENG-ASSURANCE-LIFECYCLE-CONSISTENCY-AUDIT-001  
**Date:** 2026-12-21  
**Status:** Bounded cross-document design audit; not an implementation review, policy decision or Owner adoption request  
**Repository boundary:** SEI-Proposals only. Canonical SEI and connected applications remain untouched.

## 1. Audit scope and method

This targeted audit reviewed the retrieved state, authority and transition sections of twelve proposals: Claim Composition; Dependency Graph Integrity; Change Impact; Evidence Freshness; Degraded Operation; Architecture Coherence; Lifecycle Authority; Reliance Authorization and Enforcement; Trust-Anchor Compromise Propagation; Policy Temporal and Reliance Consistency; Dependency-Graph Completeness; and Recovery and Requalification.

The review compared state vocabularies, authority boundaries, transition ordering, failure/unknown semantics, event integrity and temporal behavior. It is a bounded document-level review, not exhaustive verification of every proposal or executable schema.

## 2. Executive result

**Result: SUBSTANTIALLY CONSISTENT AT THE PRINCIPLE LEVEL; INTEGRATION GAPS REMAIN.**

No direct contradiction was found in the central safety invariants:
- technical PASS does not grant approval or operational reliance;
- independent verification, claim disposition, incident closure and reliance authorization are distinct;
- invalidation propagates through dependencies;
- incomplete discovery remains UNKNOWN/INCOMPLETE rather than an empty impact set;
- restrictive states are not cleared by service recovery, incident closure or timer expiry;
- restoration requires new evidence/evaluation and authority;
- historical then-view is preserved while now-view changes;
- partial enforcement cannot be represented as global effectiveness.

The main weakness is missing cross-document normalization: state names and transition envelopes are not yet expressed as one normative, machine-checkable contract.

## 3. Confirmed invariant alignment

| Invariant | Supporting sources | Audit result |
|---|---|---|
| Evaluation is not approval or reliance | Claim Composition; Architecture Coherence; Lifecycle Authority; Reliance Enforcement | CONSISTENT |
| Unknown mandatory child/dependency blocks aggregate PASS | Claim Composition; Dependency Graph; DG Completeness; Architecture Coherence | CONSISTENT |
| Invalidation follows dependency impact, not broad status toggles | Dependency Graph; Change Impact; Failure Containment; Trust-Anchor Propagation | CONSISTENT |
| Evidence freshness and authenticity remain separate | Evidence Freshness; Evidence Acquisition; Trust-Anchor Propagation | CONSISTENT |
| Service recovery does not restore assurance | Degraded Operation; Failure Containment; Reliance Enforcement; Recovery/Requalification | CONSISTENT |
| Incident closure does not restore claims or grants | Lifecycle Authority; Reliance Enforcement; Recovery/Requalification | CONSISTENT |
| Claim restoration does not automatically grant reliance | Lifecycle Authority; Reliance Enforcement; Recovery/Requalification | CONSISTENT |
| Enforcement effectiveness requires point-level reconciliation | Reliance Enforcement; Trust-Anchor Propagation; Recovery/Requalification | CONSISTENT |
| Historical decisions are not rewritten | Claim Evolution; Architecture Coherence; Lifecycle Authority; Policy Temporal/Reliance | CONSISTENT |
| Partial recovery and incomplete populations remain explicit | DG Completeness; Degraded Operation; Recovery/Requalification | CONSISTENT |

## 4. Findings

### F-01 — Restoration state name can be mistaken for an active reliance grant
**Severity: MEDIUM — schema/consumer ambiguity**

The Recovery and Requalification proposal lists RESTORED_FOR_RELIANCE before RELIANCE_AUTHORIZATION_PENDING and RELIANCE_ENFORCEMENT_PENDING. It also correctly says its recovery states are derived process states, not grants of authority, and separately requires a new RRA and verified enforcement. Lifecycle Authority also uses RESTORED_FOR_RELIANCE as a claim lifecycle label.

This is not a substantive policy contradiction, but the same phrase can be read as either a claim disposition eligible to be considered for reliance or an active permission to rely. That ambiguity is dangerous for downstream consumers, reports and enum mappings.

**Recommendation:** reserve RELIANCE_ACTIVE_VERIFIED exclusively for a verified operational authorization/enforcement projection. Rename the claim/recovery milestone to an unambiguous term such as CLAIM_RESTORED_RELIANCE_ELIGIBLE or CLAIM_RESTORATION_APPROVED. Require a distinct RRA state and enforcement projection before any ACTIVE label. Map old labels explicitly during any future schema migration; never infer active permission from the legacy name.

### F-02 — No single normative cross-document state mapping
**Severity: HIGH — integration contract gap**

The proposals use compatible but non-identical state vocabularies:
- Claim Composition: PASS, FAIL, BLOCKED, UNKNOWN, NOT_RUN, STALE and DISPUTED result dimensions.
- Lifecycle Authority: claim lifecycle DRAFT through RESTORATION_PENDING/RESTORED_FOR_RELIANCE; evaluation lifecycle CREATED/RUNNING/COMPLETED/FAILED/ABORTED/VERIFIED/DISPUTED; separate RA lifecycle.
- Evidence Freshness: CURRENT_WITHIN_POLICY, STALE, INVALIDATED, UNKNOWN and related evidence states.
- Change Impact: impact/restriction lifecycle states such as AUTHORIZATION_PENDING, AUTHORIZED, PROPAGATING, ENFORCED, PARTIALLY_ENFORCED, FAILED, EXPIRED, RELEASE_PENDING, RELEASED and UNKNOWN.
- Reliance Enforcement: RA, restriction and per-enforcement-point states.
- Recovery/Requalification: a separate recovery process state machine.

The architecture says these dimensions are non-substitutable, but the reviewed proposals do not provide one authoritative mapping table defining which object owns each enum, which states are terminal, which transitions are legal, and how aggregate projections are computed.

**Recommendation:** define a versioned state registry and transition matrix. For each state, specify owning object, semantic definition, producer, authority, permitted predecessor/successor states, terminality, temporal behavior, aggregation rule, compatibility behavior and fail-closed handling for unknown enum values. Preserve separate namespaces for technical result, evidence disposition, claim lifecycle, incident, recovery process, governance decision, reliance authorization and enforcement point.

### F-03 — Recovery event envelope is less explicit than the architecture-wide event contract
**Severity: MEDIUM — traceability/replay gap**

Architecture Coherence requires a cross-component event envelope with event ID/schema version, producer identity/authority, subject revision, causal references, occurred/observed/recorded times, clock uncertainty, policy/delegation epoch, idempotency key, trace/correlation IDs, payload integrity, scope and processing/acknowledgement history. It also requires duplicate, delayed, out-of-order and partial delivery handling.

The Recovery/Requalification proposal defines immutable records and typed edges but does not explicitly require every PRR, ERR, DRR, RE, IVR, RD, RRA and enforcement receipt to use that complete envelope or define recovery-specific event ordering and replay behavior.

**Recommendation:** normatively bind every recovery object and transition event to the Architecture Coherence envelope. Define causal ordering and idempotency across repair, evidence disposition, graph reconciliation, evaluation, verification, restoration and enforcement. A later event must not skip an unresolved predecessor or silently replace a newer revision.

### F-04 — Role separation is stated, but recovery-specific role compatibility is not mapped
**Severity: MEDIUM — independence assurance gap**

Lifecycle Authority identifies distinct roles including repair/operator, evaluator, oracle/fixture author, independent verifier, claim disposition authority, reliance authorizer and incident closure authority. Recovery/Requalification requires independent verification and authority-controlled restoration, but does not include a recovery-specific role compatibility matrix.

**Recommendation:** define prohibited and conditionally compatible role combinations per recovery decision. Bind each role to authenticated principal, session/credential, delegation epoch and trust domain. Record shared source, oracle, toolchain, operator and trust-anchor dependencies. Different model labels or accounts alone must not satisfy independence.

### F-05 — Bounded recovery with unresolved dependencies needs a formal claim-composition rule
**Severity: MEDIUM — scope/denominator boundary**

DG Completeness correctly says a claim requiring complete dependency closure cannot PASS when a material node/edge denominator or authority basis is incomplete. Recovery/Requalification allows a bounded subclaim to proceed if unresolved unknowns are demonstrably outside that subclaim and exclusion is authorized. Claim Composition permits scoped composition but requires scope containment and explicit conditions.

These principles can coexist, but the recovery proposal does not define the exact proof obligation for establishing that unknown dependencies are outside the restored subclaim.

**Recommendation:** require an independently justified boundary/denominator for the subclaim, explicit non-dependence evidence, scope-composition result and authorized exclusion. Otherwise the restored claim remains UNKNOWN/BLOCKED. “Not currently linked in the graph” is not proof of irrelevance.

### F-06 — Acronym and record naming could cause interface confusion
**Severity: LOW — naming hygiene**

Recovery/Requalification uses ERR for Evidence Requalification Record and ERRc for Enforcement Restoration Receipt. The suffix distinguishes them in prose but is fragile in identifiers, logs and schemas.

**Recommendation:** use unambiguous identifiers such as EvidenceRequalificationRecord and EnforcementRestorationReceipt, with unique type URIs/schema IDs. Do not rely on case or suffix conventions to distinguish record classes.

## 5. Non-findings

The audit did not find evidence supporting these claims:
- that the proposal family is already implemented as one coherent runtime;
- that current SEI production claims or grants are correctly represented by these models;
- that identity, independent reviewer separation or enforcement effectiveness is established;
- that a bounded synthetic test would establish production safety;
- that Owner governance decisions or implementation authority have been granted by proposal publication.

The audit is document-level and cannot prove absence of additional conflicts in unreviewed sources.

## 6. Recommended disposition and sequencing

1. Resolve F-01 naming ambiguity first.
2. Build the state registry/transition matrix in F-02, using existing proposal semantics rather than inventing new authority.
3. Bind all recovery objects to the event envelope in F-03.
4. Add recovery role compatibility constraints from F-04.
5. Formalize bounded-subclaim exclusion proof from F-05.
6. Apply unique schema/type names from F-06.
7. Only then derive synthetic conformance fixtures and cross-document transition tests, if a qualified Task is later authorized.

Do not create another independent lifecycle state machine to solve these issues. The appropriate next artifact, if pursued, is a single integration registry that maps existing states and contracts while preserving their separate ownership.

## 7. Current authorization and operational status

- Audit only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active jointly qualified, selected and assigned engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; packet-level retrieval remains self-attested only.
- SNR full event reconciliation NOT COMPLETED; restart SNR notification NOT PUBLISHED in AI Shared Resources.
- Phase 2 remains PAUSED; Memory Gate C6 Owner decision remains UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** bounded design audit with six findings; no implementation or governance effect.
