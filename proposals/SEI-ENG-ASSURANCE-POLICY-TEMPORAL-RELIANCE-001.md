# Policy Temporal Applicability and Reliance Continuity Contract

**Record:** SEI-ENG-ASSURANCE-POLICY-TEMPORAL-RELIANCE-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Boundary:** Preparatory design only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Purpose and scope

This proposal integrates policy lifecycle/effective-time rules, source completeness and discovery, historical claim reconstruction, evidence freshness, and operational reliance authorization. It addresses one narrow but consequential question: when later information changes what is known about the policy set applicable to a claim, what happens to historical evaluation and current operational reliance?

The contract does not determine which external policies apply to SEI, authorize retroactive policy effect, create emergency powers, or grant permission to suspend/revoke production access. Those decisions remain governed by already-adopted authority.

## 2. Source principles reconciled

- Policy Governance 001: policy changes are prospective by default; retroactivity requires explicit authority, scope, period, rationale and treatment of prior decisions. Preserve original evaluations.
- Policy Source Completeness 001: evaluations bind to exact authority-map, inventory, source snapshots, policy versions and effective intervals; material unresolved gaps block PASS for dependent claims.
- Policy Discovery Independence 001: non-atomic or inconsistent discovery snapshots remain PARTIAL/UNKNOWN; newly discovered sources create impact events, not silent historical rewrites.
- Claim Evolution 001: preserve then-view and now-view; missing historical inputs produce PARTIAL/UNKNOWN; restoration requires new evidence/evaluation/review and a new reliance grant where needed.
- Evidence Freshness 001: material source/policy changes and discovery of omitted mandatory dependencies can expire a freshness lease; a past PASS does not establish current validity.
- Operational Reliance Authorization 001: authorization predicates are conjunctive at point of use; unknown mandatory predicates are not true; policy/delegation epochs and current enforcement state must remain valid.
- Reliance Enforcement Contract 001: expiry, restriction, release and restoration are distinct events; unresolved enforcement cannot be represented as successful containment or release.

These principles are mutually consistent. The integration gap is the lack of a single deterministic policy-event-to-reliance transition contract.

## 3. Temporal dimensions that must not be collapsed

Every policy assertion and evaluation should distinguish:

- **Valid time:** when the policy is asserted to have normative effect.
- **Decision time:** when an authorized actor adopted, interpreted or corrected it.
- **Publication time:** when the immutable artifact became available to recipients.
- **Observation/acquisition time:** when a collector actually observed and acquired it.
- **Recorded time:** when the system recorded the event.
- **Evaluation cutoff:** the information boundary used by a particular evaluation.
- **Reliance interval:** when a particular authorization permits a defined operation.

Do not infer one timestamp from another. Preserve source-native revision identifiers and clock uncertainty. If uncertainty overlaps a material effective-time boundary and no adopted rule resolves it, applicability is UNKNOWN.

## 4. Policy-set snapshot and evaluation binding

An evaluation must bind to an immutable Policy Applicability Snapshot (PAS) containing:

1. authority-map and policy-source inventory versions;
2. independently justified source perimeter and discovery run identifiers;
3. exact source revisions/content digests and acquisition provenance;
4. policy-set membership, authority and lifecycle state;
5. valid-time interval and temporal interpretation rule;
6. precedence, conflict, exception and waiver resolutions;
7. unresolved sources, inaccessible sources, exclusions and discovery limitations;
8. snapshot consistency and clock uncertainty;
9. evaluator/ruleset version and evaluation cutoff;
10. traceability to affected requirements, claims and reliance authorizations.

A digest proves only byte identity relative to the digest input. It does not prove source authority, completeness, applicability or truth.

## 5. Policy-event classes and required treatment

| Event | Historical evaluation | Current claim/evaluation | Existing reliance |
|---|---|---|---|
| Prospective adopted change, known effective time in future | Preserve then-view | Reassess by effective time or earlier if required | Remains only if current authorization predicates still hold; schedule impact before effective time |
| Prospective change becomes effective | Preserve then-view | Reassess against new policy snapshot | Suspend/restrict/renew only under adopted trigger and authority; no silent carry-forward across changed mandatory predicates |
| Newly discovered source with clearly historical valid time | Preserve original snapshot and what was knowable then | Create distinct retrospective assessment and impact event | Evaluate materiality urgently; unknown applicability or material impact blocks unsupported continued reliance |
| Authorized retroactive correction | Preserve original then-view | Create corrected retrospective evaluation with explicit authority/scope/period | Apply authorized decision to affected current and past reliance; never silently rewrite prior records |
| Source correction without authorized retroactive effect | Preserve original then-view | Assess correction under valid-time rule; distinguish factual correction from normative retroactivity | Do not assume past authorization invalid; reassess current predicates and scope |
| Source inaccessible, incomplete or discovery non-atomic | Preserve limitations | Completeness/applicability PARTIAL or UNKNOWN | Block new reliance; existing reliance follows pre-authorized fail-safe/hold rules, otherwise mark UNKNOWN and escalate; no invented global suspension authority |
| Conflicting policies or disputed authority | Preserve prior resolution and dispute event | Material affected claim BLOCKED/UNKNOWN/DISPUTED | No new grant; existing reliance follows adopted dispute trigger or pre-authorized provisional hold, otherwise authority decision required |
| Source removed, retired or superseded | Preserve exact former version | Resolve successor and transition semantics | No automatic continuation if a mandatory dependency or authorization epoch changed |

## 6. Deterministic impact and reliance decision procedure

For each policy/source event:

1. **Authenticate the event:** identify source, revision, acquisition path, authority evidence, timestamps and trust limitations.
2. **Resolve temporal meaning:** establish valid-time interval, decision time, publication/acquisition time, retroactivity authority and clock uncertainty.
3. **Reconcile the policy perimeter:** compare independent expected source denominator with discovered/acquired population; retain inaccessible and unresolved entries explicitly.
4. **Build the affected set:** traverse policy-to-requirement-to-evidence-rule/evaluator-to-claim-to-reliance dependencies; record graph completeness and common-mode limitations.
5. **Classify materiality per claim:** `NO_MATERIAL_IMPACT_WITH_RATIONALE`, `REASSESS_REQUIRED`, `REVALIDATION_REQUIRED`, `INVALIDATED`, or `UNKNOWN_IMPACT`.
6. **Preserve historical evaluation:** do not mutate original policy snapshot, evaluation, decision or report.
7. **Recompute current claim status:** use the current applicable policy snapshot and current evidence; retain UNKNOWN when mandatory applicability/completeness predicates are unresolved.
8. **Evaluate reliance separately:** check the exact authorization tuple, current policy/delegation epochs, claim/evidence status, time bounds, holds and enforcement state.
9. **Apply only authorized transition:** automatic provisional hold only where an adopted rule pre-authorizes trigger, scope, actor, duration and escalation; otherwise impact is a recommendation for the designated authority.
10. **Verify enforcement:** reconcile all required enforcement points against an independently justified denominator; do not report restriction or release as effective based only on request/acknowledgement.
11. **Record then-view and now-view:** show what was known and authorized at the historical decision/action time, and what is currently known and permitted.
12. **Require new grant after restoration:** claim restoration does not reactivate an old reliance grant unless adopted policy explicitly provides a bounded revalidation path.

## 7. Fail-safe rule for uncertainty

Uncertainty must be classified by what is unknown and whether it is material:

- **Unknown but demonstrated immaterial:** continued reliance may remain eligible only with documented dependency analysis and all other authorization predicates satisfied.
- **Unknown and potentially material:** no new grant or renewal. Existing reliance is `REASSESSMENT_REQUIRED`/`UNKNOWN`; restrict or suspend only under an applicable adopted rule or explicit authority decision. If a pre-authorized safe hold applies, execute it and verify per enforcement point.
- **Unknown enforcement state:** do not claim the restriction or grant is effective. Report partial/unknown exposure and follow the adopted safe-state behavior for the operation.
- **Unknown historical information boundary:** historical reconstruction is PARTIAL/UNKNOWN; do not substitute current policy and call it historical fact.

This proposal intentionally does not claim that every unknown automatically authorizes a global shutdown. Fail-closed behavior must be scoped and pre-authorized; otherwise the system must accurately report uncertainty and escalate to the authority that can decide.

## 8. Retroactive correction protocol

A retroactive policy correction is valid only when the governing authority explicitly records:

- authority and delegation evidence;
- exact corrected policy revision and prior revision;
- affected subjects, claims, decisions and time interval;
- reason and evidence for retroactivity;
- whether correction changes normative meaning, factual interpretation or source metadata;
- treatment of completed actions and prior reliance decisions;
- required reassessments, notifications, remediation and appeal/dispute route;
- effective decision time and publication/recipient-retrieval evidence.

The system must preserve both: (a) the original then-view, representing what was adopted/known/used at the time, and (b) the authorized retrospective now-view, explaining the correction and its impact. Never edit the original report to make the correction appear contemporaneous.

## 9. Required state dimensions

Do not compress the result into one PASS/FAIL field. Maintain at least:

- `policy_authority_status`: VALID / INVALID / DISPUTED / UNKNOWN;
- `policy_perimeter_status`: COMPLETE_WITHIN_DECLARED_SCOPE / INCOMPLETE / PARTIAL / UNKNOWN;
- `policy_snapshot_consistency`: PINNED / NON_ATOMIC / UNKNOWN;
- `temporal_applicability_status`: APPLICABLE / NOT_YET_EFFECTIVE / EXPIRED / RETROACTIVE_BY_AUTHORITY / UNCERTAIN;
- `policy_resolution_status`: RESOLVED / CONFLICTED / UNRESOLVED / NOT_APPLICABLE;
- `historical_evaluation_status`: immutable recorded result;
- `current_claim_status`: SUPPORTED_WITHIN_SCOPE / REASSESSMENT_REQUIRED / INVALIDATED / DISPUTED / UNKNOWN;
- `reliance_authorization_status`: NOT_GRANTED / APPROVED_PENDING_ENFORCEMENT / ACTIVE / CONDITIONAL / SUSPENDED / REVOKED / EXPIRED / UNKNOWN;
- `enforcement_status`: VERIFIED / PARTIAL / FAILED / UNKNOWN / NOT_IN_SCOPE;
- `impact_completeness_status`: COMPLETE_WITHIN_DECLARED_SCOPE / INCOMPLETE / UNKNOWN.

Mandatory material uncertainty cannot be compensated by successful checks in unrelated dimensions.

## 10. Adversarial validation cases

| ID | Scenario | Required result |
|---|---|---|
| PT-01 | Prospective policy effective after evaluation | Preserve old then-view; schedule current reassessment |
| PT-02 | New policy effective before renewal | No silent renewal under stale policy epoch |
| PT-03 | Source discovered later with historical valid time | New impact event; preserve historical snapshot |
| PT-04 | Retroactive correction lacks explicit authority | Reject retroactive treatment |
| PT-05 | Authorized retroactive correction changes mandatory requirement | Separate retrospective assessment and impact decisions |
| PT-06 | Current policy is substituted into historical reconstruction | Reject reconstruction |
| PT-07 | Policy source acquisition spans a source update | Snapshot consistency PARTIAL/UNKNOWN |
| PT-08 | Clock uncertainty crosses effective boundary | Applicability UNKNOWN unless adopted rule resolves |
| PT-09 | Mandatory source class absent from independent denominator | Completeness not COMPLETE |
| PT-10 | Source inaccessible but marked absent | Reject false negative; mark UNKNOWN/INACCESSIBLE |
| PT-11 | Two sources conflict on normative effect | Material claim BLOCKED/UNKNOWN/DISPUTED |
| PT-12 | Policy is disputed but old grant remains active | Apply adopted trigger; no silent reliance |
| PT-13 | Newly discovered source is demonstrably immaterial | Preserve reliance only with scoped rationale |
| PT-14 | Materiality cannot be established because graph incomplete | UNKNOWN_IMPACT; no new grant/renewal |
| PT-15 | Policy change affects only unrelated claim | No unjustified global invalidation |
| PT-16 | Dependency graph omits a known policy edge | Impact completeness fails |
| PT-17 | Policy is superseded but successor transition unspecified | Do not assume seamless continuation |
| PT-18 | Retired policy is needed for historical decision | Retain and resolve exact old version |
| PT-19 | Policy adoption time is confused with publication time | Reject inferred effective time |
| PT-20 | Retroactive correction rewrites old report | Reject mutation; append correction and reassessment |
| PT-21 | Evidence freshness lease survives mandatory policy change | Lease invalidated or reassessed per bound trigger |
| PT-22 | New policy source discovered after active grant | Create impact event; assess current reliance promptly |
| PT-23 | Unknown policy applicability but all other checks pass | No PASS by compensation |
| PT-24 | Automatic hold triggered without pre-authorized rule | No authority claim; escalate for decision |
| PT-25 | Pre-authorized hold scope exceeds delegated authority | Reject excess scope |
| PT-26 | Hold expiry occurs while policy dispute unresolved | No silent release; adopted fail-safe applies |
| PT-27 | Policy change and revocation arrive out of order | Monotonic epochs/revisions prevent stale grant resurrection |
| PT-28 | Enforcement acknowledgements omit one required consumer | Enforcement PARTIAL/UNKNOWN |
| PT-29 | Policy correction affects completed actions | Preserve history; create explicit retrospective disposition |
| PT-30 | Claim restored after policy remediation | New evaluation/review; new RA where operational use intended |
| PT-31 | Same policy bytes have different authority contexts | Do not equate content identity with authority |
| PT-32 | New source shares discovery path/oracle with inventory | Record common-mode limitation; no false independence claim |
| PT-33 | A source change is detected but not acquired | Acquisition incomplete; impact UNKNOWN |
| PT-34 | Time-zone/DST ambiguity changes effective boundary | Temporal applicability uncertain |
| PT-35 | Source sequence proves order but collector clock is skewed | Use sequence with limitations; preserve clock uncertainty |
| PT-36 | Policy-set resolution ignores active waiver | Reject incomplete policy snapshot |
| PT-37 | Waiver expired before reliance interval | Authorization predicate fails |
| PT-38 | Retroactive effect is authorized only for a subset | Apply only to exact scope/interval |
| PT-39 | Then-view and now-view are presented as one result | Reject ambiguous report |
| PT-40 | Synthetic model behavior is claimed as production policy enforcement | Reject overclaim |

## 11. Acceptance criteria for a future authorized prototype

1. Every evaluation binds an immutable, versioned policy applicability snapshot.
2. Valid time, decision time, publication time, acquisition time and evaluation cutoff remain distinct.
3. Independent source-perimeter and acquisition limitations are explicit.
4. Policy event classes deterministically produce impact events and scoped dispositions.
5. Historical evaluations are immutable and reconstructable without current-policy substitution.
6. Material unresolved policy uncertainty prevents dependent PASS and new reliance grant/renewal.
7. Existing reliance transitions occur only under pre-authorized rules or explicit authority decisions.
8. Prospective policy changes do not silently rewrite past decisions.
9. Retroactive corrections require explicit authority and create separate retrospective assessments.
10. Policy and delegation epochs fence stale authorizations.
11. Enforcement status is independently reconciled per required enforcement point.
12. Claim restoration does not silently restore reliance.
13. Then-view and now-view are both available and clearly distinguished.
14. All exclusions, unknowns, graph gaps and common-mode limitations remain visible.

Synthetic tests can validate only the modeled transition logic within the tested harness. They do not prove external policy completeness, legal applicability, authenticated authority, real distributed enforcement or production behavior.

## 12. Governance questions reserved

Owner/adopted governance must determine the authoritative policy-source perimeter; who may interpret or correct sources; when retroactivity is permitted; which source classes are mandatory; which uncertainties trigger automatic provisional holds; safe-state behavior by operation; notification and appeal requirements; and who may authorize release/restoration.

This proposal assigns none of those powers and is not legal advice or a determination of actual SEI obligations.

## 13. Current disposition

- Proposal only; implementation NOT STARTED.
- Tests NOT RUN.
- Owner adoption NOT REQUESTED.
- Active engineering Task NOT ESTABLISHED.
- DSA Candidate only; Phase 2 PAUSED.
- Baseline ASSEMBLED — NOT FROZEN.
- Operational entry BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN.
- Memory Gate C6 Owner decision UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** bounded temporal-policy/reliance integration proposal. No actual SEI policy applicability, legal obligation, claim status or operational authorization is asserted.