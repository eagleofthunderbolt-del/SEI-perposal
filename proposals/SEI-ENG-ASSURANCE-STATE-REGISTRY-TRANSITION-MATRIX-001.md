# Assurance State Registry and Transition Matrix 001

**Record:** SEI-ENG-ASSURANCE-STATE-REGISTRY-TRANSITION-MATRIX-001  
**Schema proposal:** ASRTM 0.1  
**Date:** 2026-12-21  
**Status:** Integration proposal only; not adopted policy, executable schema or implementation authorization  
**Boundary:** SEI-Proposals only. Canonical SEI, Shouter, Odin, Hooker and connected applications remain untouched.

## 1. Purpose

This registry resolves the integration gap identified by Lifecycle Consistency Audit 001. It maps existing proposal state vocabularies into distinct, explicitly owned dimensions and defines transition constraints without collapsing them into one global status.

The design goals are:
1. preserve the semantics and ownership of existing records;
2. prevent a technical result from being mistaken for approval or permission;
3. make transitions explicit, versioned, authorized and auditable;
4. define conservative handling for unknown, stale, disputed and unrecognized states;
5. bind transitions to causal event records and temporal context;
6. permit partial recovery without falsely asserting whole-system recovery; and
7. support future machine-checkable conformance without claiming current implementation.

This proposal does not define actual SEI policy values, authorize any transition in production, or decide any real claim.

## 2. Source basis and reconciliation

Reviewed source set:
- Assurance Claim Composition and Decision Semantics 001.
- Assurance Lifecycle Authority and Governance 001.
- Assurance Architecture Coherence and Cross-Lifecycle Transition Integrity.
- Operational Reliance Authorization and Enforcement Contract.
- Evidence Freshness and Continuous Validity Assurance.
- Assurance Dependency Graph Integrity and Dependency-Graph Completeness Contract.
- Assurance Change-Impact Analysis 001.
- Assurance Under Partial Failure and Degraded Operation.
- Trust-Anchor Compromise Propagation and Recovery Contract.
- Policy Temporal and Reliance Consistency Contract.
- Assurance Recovery and Requalification Contract.
- Lifecycle Consistency Audit 001.

The registry is a mapping layer. It does not supersede these sources. Where source documents leave an authority, threshold or policy value unresolved, the registry records that field as GOVERNANCE_DEFINED / UNRESOLVED rather than inventing a default.

## 3. Core model: no universal status

Every assurance subject is represented by a vector of independently owned state dimensions. At minimum:

| Dimension | Owning record | Meaning | Example values |
|---|---|---|---|
| Technical evaluation | Evaluation Record | Result of a specified method against pinned inputs | CREATED, RUNNING, PASS, FAIL, BLOCKED, UNKNOWN, NOT_RUN, ABORTED |
| Evidence disposition | Evidence Requalification / Evidence Record | Admissibility and applicability of an evidence item for a proposition | CURRENT_WITHIN_POLICY, STALE, INVALIDATED, DISPUTED, UNKNOWN, UNAVAILABLE, NOT_APPLICABLE |
| Claim lifecycle | Claim Record / Claim Decision | Governance-controlled lifecycle disposition of a claim revision | DRAFT, ACTIVE, DISPUTED, SUSPENDED, INVALIDATED, RESTORATION_PENDING, RESTORED_LIMITED, SUPERSEDED |
| Incident lifecycle | Incident Record | Handling and closure of a failure or compromise event | OPEN, TRIAGED, CONTAINMENT_PENDING, CONTAINED, REMEDIATION_IN_PROGRESS, CLOSURE_PENDING, CLOSED, REOPENED |
| Recovery process | Recovery and Requalification Record | Progress through repair and requalification | REQUESTED, REPAIR_IN_PROGRESS, REPAIR_VERIFICATION_PENDING, EVIDENCE_REQUALIFICATION_PENDING, DEPENDENCY_RECONCILIATION_PENDING, EVALUATION_PENDING, INDEPENDENT_VERIFICATION_PENDING, RESTORATION_DECISION_PENDING, PARTIALLY_RECOVERED, ABORTED, COMPLETED |
| Governance decision | Decision Record | Authorized disposition made by a competent authority | PENDING, APPROVED, DENIED, DEFERRED, REVOKED, EXPIRED, SUPERSEDED |
| Reliance authorization | Reliance Authorization (RA) | Permission for a defined consumer/action/purpose/scope/time | PENDING, ACTIVE, SUSPENDED, REVOKED, EXPIRED, DENIED |
| Restriction/containment | Restriction or Containment Order | Authorized or provisional restriction of reliance | PROPOSED, PROVISIONAL_HOLD, AUTHORIZATION_PENDING, AUTHORIZED, PROPAGATING, PARTIALLY_ENFORCED, ENFORCED, RELEASE_PENDING, RELEASED, FAILED, EXPIRED, UNKNOWN |
| Enforcement point | Enforcement Receipt | Observed application of a specific authorization or restriction | NOT_REQUESTED, REQUESTED, ACKNOWLEDGED, APPLIED, BEHAVIOR_VERIFIED, FAILED, UNREACHABLE, UNKNOWN |
| Policy applicability | Policy Applicability Snapshot | Policy source/version/temporal applicability for the decision | CURRENT, STALE, DISPUTED, UNKNOWN, UNAVAILABLE, NOT_APPLICABLE |
| Dependency graph | Dependency Reconciliation Record | Completeness and temporal validity of relevant dependency population | RECONCILED, INCOMPLETE, DISPUTED, STALE, UNKNOWN, NOT_RUN |

These example values are registry proposals, not a declaration that all source schemas already implement them. Exact enum IDs and source mappings require a later schema reconciliation.

### 3.1 Prohibited collapsing

The following implications are prohibited:
- Evaluation PASS => Claim ACTIVE.
- Evaluation PASS => Governance Decision APPROVED.
- Claim RESTORED => Reliance Authorization ACTIVE.
- Reliance Authorization ACTIVE => Enforcement BEHAVIOR_VERIFIED.
- Incident CLOSED => Claim RESTORED or RA ACTIVE.
- Repair VERIFIED => Evidence CURRENT.
- Evidence digest valid => Evidence authentic, complete or semantically sufficient.
- Dependency graph structurally valid => Dependency population complete.
- No detected impact => No impact exists.
- Restriction expiry => restriction release or permission restoration.

A consumer requiring a composite decision must evaluate the required dimension predicates explicitly and retain each source status.

## 4. Status semantics and precedence

### 4.1 Evaluation result

Preserve the Claim Composition semantics:
- PASS: evidence satisfies the authorized acceptance rule for exact scope and revision.
- FAIL: credible evidence establishes violation of a required condition.
- BLOCKED: a mandatory prerequisite, authority or required capability is unavailable.
- UNKNOWN: evidence cannot establish PASS or FAIL.
- DISPUTED: credible evidence conflicts and conflict remains unresolved.
- NOT_RUN: required evaluation has not occurred.
- STALE: result no longer applies to the current subject/input revision.

These values belong to evaluation/claim-assessment result fields only. They are not RA or incident states.

### 4.2 Evidence disposition

Evidence disposition is proposition-specific. One artifact may remain valid for byte-integrity while invalid for source authenticity or completeness. The registry must support dimension-specific dispositions and preserve the rationale, temporal interval and claim proposition.

### 4.3 Conservative aggregation

For an ALL_REQUIRED composition:
1. any mandatory child FAIL => aggregate FAIL;
2. all mandatory children PASS and scope/freshness/authority predicates satisfied => aggregate PASS;
3. otherwise aggregate cannot PASS and must preserve every unresolved blocker;
4. if multiple unresolved states coexist, report the full blocker set; any single headline status is a derived display label, not a replacement for the vector.

For ANY_SUFFICIENT or THRESHOLD, use only the authorized composition rule and preserve candidate populations, threshold basis, dependencies and unresolved alternatives. Mandatory non-compensable gates remain non-compensable.

### 4.4 Unknown enum values

A consumer encountering an unrecognized state value must:
- preserve the raw value and schema version;
- avoid coercing it to PASS, ACTIVE, CLOSED or NOT_APPLICABLE;
- mark the affected projection UNKNOWN or BLOCKED according to the governing contract;
- reject any transition whose safety predicate cannot be evaluated;
- emit a version-compatibility diagnostic.

No consumer may silently ignore a new state in a mandatory dimension.

## 5. Registry entry contract

Each state definition must contain:

| Field | Requirement |
|---|---|
| state_id | Stable, namespaced identifier |
| schema_version | Registry/schema version |
| owning_object_type | Exactly one primary lifecycle object |
| semantic_definition | Positive definition and explicit non-meaning |
| producer | Component/role permitted to emit the state |
| authority_class | Technical, independent verification, delegated governance, Owner-reserved, or derived |
| entry_predicates | All mandatory conditions |
| permitted_predecessors | Explicit source states |
| permitted_successors | Explicit target states |
| terminality | Whether transition is terminal, reversible only by new revision, or non-terminal |
| temporal_fields | Valid-time, occurred-time, observed-time, recorded-time and expiry where applicable |
| evidence_requirements | Required evidence IDs, versions and provenance |
| invalidation_triggers | Events that make the state stale, disputed or invalid |
| aggregation_behavior | How the state participates in a parent projection |
| consumer_constraints | Prohibited interpretations |
| compatibility_rule | Handling by older/newer consumers |
| audit_requirements | Event and decision references |

Every field is mandatory in a production schema. Where the source proposals do not establish a value, mark it explicitly UNRESOLVED; do not omit it.

## 6. Transition matrix

The table defines high-level allowed transitions. Each transition creates a new immutable event/record revision. It never mutates a historical record in place.

| Transition | From | To | Required predicates | Authority / constraint |
|---|---|---|---|---|
| E-01 | Evaluation CREATED | RUNNING | Inputs, scope, evaluator and policy versions pinned | Authorized evaluator |
| E-02 | Evaluation RUNNING | PASS / FAIL | Complete execution and applicable acceptance rule | Evaluator emits technical result only |
| E-03 | Evaluation RUNNING | BLOCKED / UNKNOWN / ABORTED | Missing prerequisite, uncertainty or execution termination recorded | Evaluator; no inferred PASS |
| E-04 | Evaluation result | STALE | Bound input, scope, policy, requirement or dependency changed | Derived invalidation event |
| C-01 | Claim DRAFT | ACTIVE | Required evaluation, verification and competent disposition exist | Claim disposition authority |
| C-02 | Claim ACTIVE | DISPUTED | Credible contradiction or challenge recorded | Authorized dispute process |
| C-03 | Claim ACTIVE / DISPUTED | SUSPENDED | Authorized or policy-preauthorized hold predicate satisfied | Hold authority limited by adopted policy |
| C-04 | Claim ACTIVE / SUSPENDED / DISPUTED | INVALIDATED | Invalidation criteria and impact basis recorded | Competent claim disposition authority |
| C-05 | Claim INVALIDATED / SUSPENDED | RESTORATION_PENDING | Recovery request, scope and authority accepted | Does not restore claim |
| C-06 | Claim RESTORATION_PENDING | RESTORED_LIMITED | New evaluation PASS, required independent verification and authorized restoration decision | Competent authority; scope cannot exceed evidence |
| C-07 | Claim RESTORATION_PENDING | INVALIDATED / SUSPENDED | Requalification fails or remains blocked under governing rule | Competent authority or derived fail-closed rule |
| C-08 | Any superseded claim revision | SUPERSEDED | New immutable revision and explicit supersession link | No historical erasure |
| I-01 | Incident OPEN | TRIAGED | Event identity, affected scope and initial evidence recorded | Incident authority |
| I-02 | Incident TRIAGED | CONTAINMENT_PENDING | Impact and containment proposal recorded | Does not itself enforce containment |
| I-03 | Incident CONTAINMENT_PENDING | CONTAINED | Required enforcement population reconciled and behavior verified | Authorized containment plus per-point evidence |
| I-04 | Incident CONTAINED | REMEDIATION_IN_PROGRESS | Remediation plan and accountable owner recorded | Incident authority |
| I-05 | Incident REMEDIATION_IN_PROGRESS | CLOSURE_PENDING | Closure criteria, unresolved items and residual risks assembled | Does not restore claim or RA |
| I-06 | Incident CLOSURE_PENDING | CLOSED | Closure decision authorized and evidence-backed | Incident closure authority |
| I-07 | Incident CLOSED | REOPENED | New material evidence or unresolved closure criterion | Append event; preserve prior closure |
| R-01 | Recovery REQUESTED | REPAIR_IN_PROGRESS | Scope, trigger, authority and baseline captured | Recovery coordinator |
| R-02 | REPAIR_IN_PROGRESS | REPAIR_VERIFICATION_PENDING | Repair record complete | Repair operator cannot self-approve required independent verification |
| R-03 | REPAIR_VERIFICATION_PENDING | EVIDENCE_REQUALIFICATION_PENDING | Repair verification passes for its bounded purpose | Does not validate old evidence |
| R-04 | EVIDENCE_REQUALIFICATION_PENDING | DEPENDENCY_RECONCILIATION_PENDING | Evidence items individually dispositioned or explicit blockers recorded | Evidence authority |
| R-05 | DEPENDENCY_RECONCILIATION_PENDING | EVALUATION_PENDING | Required population and scope reconciliation sufficient for requested claim | Unknown mandatory perimeter blocks whole-scope claim |
| R-06 | EVALUATION_PENDING | INDEPENDENT_VERIFICATION_PENDING | New evaluation complete and immutable | Independent reviewer role |
| R-07 | INDEPENDENT_VERIFICATION_PENDING | RESTORATION_DECISION_PENDING | Required independent verification passes | Verification is not restoration authority |
| R-08 | RESTORATION_DECISION_PENDING | COMPLETED / PARTIALLY_RECOVERED / ABORTED | Authorized restoration decision and scope recorded | No reliance permission implied |
| A-01 | RA PENDING | ACTIVE | Valid claim disposition, current policy/delegation, purpose/scope/time and authority predicates | Reliance authorizer |
| A-02 | RA ACTIVE | SUSPENDED | Hold, invalidation, stale authority or material change predicate | Adopted policy; immediate hold only within pre-authorized scope |
| A-03 | RA ACTIVE / SUSPENDED | REVOKED | Authorized revocation decision | Revocation authority |
| A-04 | RA ACTIVE | EXPIRED | Validity interval ends | Expiry does not reactivate or renew |
| A-05 | RA SUSPENDED / REVOKED / EXPIRED | PENDING (new RA revision) | New authorization request and current predicate evaluation | Never mutate old grant into a new purpose/scope |
| X-01 | Restriction PROPOSED | PROVISIONAL_HOLD | Pre-authorized trigger and bounded hold policy | Temporary, not final adjudication |
| X-02 | PROVISIONAL_HOLD | AUTHORIZATION_PENDING | Escalation and authority decision requested | Expiry does not clear underlying RA suspension |
| X-03 | AUTHORIZATION_PENDING | AUTHORIZED | Competent authority decision | Explicit scope and duration |
| X-04 | AUTHORIZED | PROPAGATING | Enforcement targets reconciled and commands issued | Request is not enforcement |
| X-05 | PROPAGATING | ENFORCED | Every required enforcement point behavior-verified | Partial results remain PARTIALLY_ENFORCED |
| X-06 | ENFORCED / PARTIALLY_ENFORCED | RELEASE_PENDING | Release decision authorized and current conditions checked | No automatic release |
| X-07 | RELEASE_PENDING | RELEASED | All required release enforcement points behavior-verified | Does not itself create a new RA |
| X-08 | Any enforcement transition | FAILED / UNKNOWN | Failure, unreachability, incomplete population or unobservable behavior | Preserve exact affected points and uncertainty |

This matrix is intentionally high-level. Concrete legal authority, risk thresholds, timeout values and Owner-reserved decisions remain governance-defined.

## 7. Transition guard and event envelope

Every transition must carry the Architecture Coherence event envelope, at minimum:

- event_id and event_schema_id/version;
- event_type and transition_id;
- subject_type, subject_id and immutable subject_revision;
- producer_principal, session/workload identity and credential reference;
- producer role, delegation reference and delegation epoch;
- authority basis and applicable policy snapshot/version;
- causal parent event IDs and dependency references;
- occurred_at, observed_at and recorded_at timestamps;
- clock source, precision and uncertainty interval;
- effective_from/effective_until where applicable;
- idempotency key and replay/duplicate disposition;
- trace_id and correlation_id;
- scope and environment binding;
- evidence references and provenance;
- payload digest/integrity metadata;
- processing status and acknowledgements, each separately identified.

A digest establishes integrity of the referenced bytes under the assumed hash function, not truth, source authenticity, completeness, authority or successful processing.

### 7.1 Ordering and replay

- Process causal prerequisites before dependent transitions.
- Reject stale subject revisions and expired delegation/policy epochs.
- Duplicate event IDs with identical canonical payloads are idempotent; same ID with different payloads is a conflict.
- Out-of-order events are retained and marked pending until prerequisites resolve; they do not silently overwrite current projections.
- Partial delivery must expose per-consumer acknowledgement and enforcement status.
- A retry must retain the original idempotency identity for the same logical action.
- A correction is a new event linked to the corrected event; historical bytes and decisions remain preserved.

## 8. Authority and role compatibility

Role identity and independence are multidimensional. A role assignment binds authenticated principal, session/credential, workload, delegation, authority epoch and relevant trust anchors. A display name, model label or separate account does not establish independent identity.

| Role | May produce | Must not alone authorize |
|---|---|---|
| Repair operator | Repair Record and execution evidence | Independent repair verification, claim restoration, reliance |
| Evidence collector | Raw observation/acquisition record | Source truth, evidence sufficiency, independent source completeness |
| Evaluator | Technical Evaluation Record | Claim disposition, independent verification, RA |
| Fixture/oracle author | Expected outcomes and fixture provenance | Sole independent verification of own oracle-dependent evaluation |
| Independent verifier | Independent Verification Record | Claim disposition or reliance unless separately and explicitly delegated and role-compatible |
| Claim disposition authority | Claim lifecycle decision | Reliance authorization unless independently authorized |
| Incident authority | Incident lifecycle decision | Automatic claim or RA restoration |
| Reliance authorizer | RA decision | Enforcement effectiveness |
| Enforcement point/operator | Enforcement request/receipt | Authority to create the grant or release |
| Owner-reserved authority | Explicit reserved governance decisions | Any action outside adopted delegation |

Required independence checks must disclose common operators, source datasets, discovery paths, oracles, toolchains, trust anchors, accounts, credentials and runtime failure domains. Prohibited role combinations and residual-risk acceptance thresholds are GOVERNANCE_DEFINED and remain unresolved until adopted.

## 9. Scope and partial recovery rules

A claim projection must bind exact proposition, system boundary, environment, temporal interval and dependency population. A bounded subclaim may be assessed only when:
- its boundary and expected population are independently justified;
- unknown dependencies are shown, with evidence, to be outside the subclaim;
- exclusion is explicitly authorized;
- composition rules preserve mandatory gates and scope containment;
- all included evidence and dependencies are current enough for the claim.

Absence of a graph edge is not evidence of non-dependence. If exclusion cannot be justified, the affected projection remains UNKNOWN or BLOCKED.

Partial recovery is represented per claim, proposition, evidence item and enforcement point. Aggregate dashboards must disclose denominators, unresolved populations and partial states. No global ACTIVE/RESTORED summary may conceal unknown or unreachable components.

## 10. Temporal and policy semantics

Keep distinct:
- source valid time;
- decision effective time;
- publication time;
- acquisition time;
- observation time;
- event occurrence time;
- event recording time;
- evaluation time;
- reliance grant interval;
- enforcement observation time.

Policy applicability must bind the policy source revision and relevant time semantics. A later policy correction changes the now-view and may trigger impact analysis; it does not rewrite the historical then-view. Clock uncertainty crossing a validity or authority boundary makes the affected predicate UNKNOWN unless governing policy defines a safe rule.

## 11. Naming correction and schema identifiers

Resolve Audit F-01:
- Replace ambiguous recovery/claim label RESTORED_FOR_RELIANCE with CLAIM_RESTORED_RELIANCE_ELIGIBLE or CLAIM_RESTORATION_APPROVED.
- Reserve RELIANCE_ACTIVE_VERIFIED for a derived operational projection requiring a current RA and all required enforcement behavior verified.
- A claim state alone must never emit ACTIVE_RELIANCE.

Resolve Audit F-06:
- Use distinct type identifiers: EvidenceRequalificationRecord and EnforcementRestorationReceipt.
- Assign globally unique schema IDs/type URIs. Human abbreviations are display aliases only and must not be used as sole machine discriminators.

This is a proposed forward-compatible naming convention. Existing records are not rewritten; any future migration requires explicit alias mapping and versioned compatibility rules.

## 12. Validation catalogue

| ID | Adversarial case | Expected result |
|---|---|---|
| SR-01 | Evaluation PASS but no claim disposition | Claim does not become ACTIVE |
| SR-02 | Claim restored but no new RA | No operational reliance |
| SR-03 | RA active but one required enforcement point unknown | Not RELIANCE_ACTIVE_VERIFIED |
| SR-04 | Incident closed while claim remains invalidated | Preserve separate states |
| SR-05 | Repair verified but evidence requalification pending | Evidence remains unresolved |
| SR-06 | Unknown mandatory child in ALL_REQUIRED composition | Parent cannot PASS |
| SR-07 | New unrecognized mandatory state arrives | Preserve raw state; affected projection UNKNOWN/BLOCKED |
| SR-08 | Old consumer silently drops unknown state | Conformance failure |
| SR-09 | Same event ID with altered payload | Conflict; reject overwrite |
| SR-10 | Duplicate identical event replay | Idempotent processing |
| SR-11 | Child event arrives before causal prerequisite | Pending; no premature projection |
| SR-12 | Stale subject revision transition | Reject transition |
| SR-13 | Expired delegation epoch | Reject authority predicate |
| SR-14 | Evaluator self-approves independent verification | Independence failure |
| SR-15 | Separate model labels share oracle and operator | Do not assert independence |
| SR-16 | Unknown dependency absent from graph | No inference of non-dependence |
| SR-17 | Bounded subclaim excludes unknown node without evidence | Remain UNKNOWN/BLOCKED |
| SR-18 | Partial enforcement summarized as complete | Conformance failure |
| SR-19 | Hold expiry treated as RA renewal | Reject |
| SR-20 | Incident closure triggers claim restoration | Reject |
| SR-21 | Service health check triggers recovery completion | Reject |
| SR-22 | Evidence hash passes but source identity is unknown | Integrity only; authenticity UNKNOWN |
| SR-23 | Clock uncertainty crosses policy effective boundary | Applicability UNKNOWN |
| SR-24 | New policy revision fails to invalidate dependent evaluation | Invalidation test failure |
| SR-25 | Historical PASS overwritten after later compromise | Historical immutability failure |
| SR-26 | Recovery uses a new environment without equivalence evidence | Scope/transfer BLOCKED or limited |
| SR-27 | Evidence item valid for one proposition but not another | Proposition-specific dispositions |
| SR-28 | Alias correction changes dependency identity | Recompute affected graph and claims |
| SR-29 | New schema value is mapped to PASS by old client | Fail compatibility test |
| SR-30 | Aggregate denominator omits unreachable enforcement point | No complete enforcement claim |
| SR-31 | Claim state RESTORED_LIMITED rendered as global ACTIVE | Display/projection failure |
| SR-32 | New RA reuses old grant for different purpose | Reject scope mismatch |
| SR-33 | Revoked authority emits later approval | Reject stale authority epoch |
| SR-34 | Restriction release is acknowledged but not behavior-verified | Not RELEASED |
| SR-35 | Recovery record omits causal event reference | Invalid transition record |
| SR-36 | Same actor repairs and independently verifies without approved exception | Independence failure |
| SR-37 | A mandatory predicate is NOT_APPLICABLE without authority | Reject N/A disposition |
| SR-38 | Multiple unresolved blockers collapsed into one generic UNKNOWN | Lossy reporting conformance failure |
| SR-39 | A retry creates a second logical authorization | Idempotency failure |
| SR-40 | New dependency discovered after restoration | Append impact event; reassess current claim/reliance |

## 13. Future machine-readable representation

A future implementation may encode registry entries as JSON Schema or another typed schema, but this proposal does not prescribe a runtime language. The schema must:
- validate object type and registry version;
- reject unknown mandatory enum values unless an explicit compatibility extension is adopted;
- require transition predicates and event-envelope fields;
- enforce immutable revisions and causal references;
- separate authority-bearing records from derived projections;
- preserve raw evidence and provenance references;
- support append-only event history and deterministic projection;
- make incomplete populations and partial enforcement first-class;
- produce conformance diagnostics without mutating source records.

No executable validator, code, tests or CI integration is included in this proposal.

## 14. Audit finding disposition

| Audit finding | Proposed resolution | Status |
|---|---|---|
| F-01 restoration naming ambiguity | Separate claim-restoration eligibility from verified active reliance | DESIGNED; adoption pending |
| F-02 no normative state mapping | This registry and transition matrix | PROPOSED; not authoritative |
| F-03 recovery event envelope | Bind all transitions to Architecture Coherence envelope | DESIGNED; implementation absent |
| F-04 recovery role compatibility | Role matrix and multidimensional independence disclosure | PARTIAL; governance constraints unresolved |
| F-05 bounded subclaim exclusion proof | Independent perimeter, non-dependence evidence, authorized exclusion | DESIGNED; proof criteria need future detailed review |
| F-06 ERR/ERRc naming | Unique type IDs and explicit schema IDs | DESIGNED; migration not performed |

## 15. Limitations and unresolved governance

This proposal cannot decide:
- which roles or principals are actually authenticated in the deployed SEI applications;
- which authorities are reserved to the Owner or delegated to other actors beyond adopted records;
- legal, contractual or regulatory applicability;
- production thresholds, timeouts, risk classes or exception criteria;
- actual completeness of SEI's source, policy, dependency or enforcement populations;
- whether any production claim, incident, hold, grant or enforcement point currently occupies a given state.

A future qualified Task would need independent requirement review, schema ownership, compatibility policy, test-oracle separation, migration planning and an authorized implementation boundary.

## 16. Current disposition

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active jointly qualified, selected and assigned engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; packet-level retrieval remains self-attested only.
- SNR full event reconciliation NOT COMPLETED; restart SNR notification NOT PUBLISHED in AI Shared Resources.
- Phase 2 remains PAUSED; Memory Gate C6 Owner decision remains UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** proposed integration registry and transition matrix for bounded preparatory review only.
