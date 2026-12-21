# Assurance Role Independence and Authority Compatibility Matrix 001

**Record:** SEI-ENG-ASSURANCE-ROLE-INDEPENDENCE-AUTHORITY-COMPATIBILITY-001  
**Schema proposal:** RAICM 0.1  
**Date:** 2026-12-21  
**Status:** Integration proposal only; not adopted policy, identity proof, executable control or implementation authorization  
**Boundary:** SEI-Proposals only. Canonical SEI, Shouter, Odin, Hooker and connected applications remain untouched.

## 1. Purpose

This proposal resolves the remaining role-compatibility gap identified by Lifecycle Consistency Audit 001 and ASRTM 0.1. It integrates existing role-separation requirements from Lifecycle Authority, Diagnostic Oracle Independence, Blinded Evaluation Protocol, Identity Binding and Provenance Continuity, Recovery and Requalification, and Operational Reliance Authorization and Enforcement.

The objective is not to demand a different person for every activity. It is to define which combinations create self-review, circular evidence, authority conflicts or common-mode risk, and when an independent decision-maker is mandatory.

This proposal does not authenticate any current participant, create authority, set Owner-reserved delegation, or assert that independent review currently exists.

## 2. Core distinctions

The following propositions are separate and must be recorded separately:

1. Identity: which principal, workload or person performed an action, with what assurance.
2. Attribution: which artifact or event is attributed to that actor.
3. Authority: whether that actor was permitted to perform the specific action at that time.
4. Competence: whether the actor had the required qualification or delegated role.
5. Independence: whether the actor's work is sufficiently separated from the proposition, evidence, oracle or decision being reviewed.
6. Integrity: whether the recorded artifact/event remained unchanged after capture.
7. Correctness: whether the conclusion is supported.

None implies the others. A valid account session does not prove a human author; a valid credential does not establish delegation; a signature does not prove correctness; two accounts do not prove two independent operators; and two distinct people can still share a compromised oracle or evidence source.

## 3. Role catalogue

Each assignment is bound to an immutable role-assignment record containing role ID, subject/task, scope, principal and identity assurance, session/workload, credential reference, delegation chain/epoch, authority source, validity interval, relevant conflicts, prior access, dependencies, assignment issuer and revocation status.

| ID | Role | Primary responsibility | May produce |
|---|---|---|---|
| R01 | Requirement/Policy Authority | Establishes authoritative criteria and scope | Approved requirement/policy revision or authorized interpretation |
| R02 | Source Owner/Custodian | Maintains source system and source-native records | Source assertions and custody evidence |
| R03 | Evidence Collector | Acquires observations from defined sources | Acquisition and raw observation records |
| R04 | Fixture Author | Creates test inputs and adversarial cases | Fixture package and provenance |
| R05 | Oracle Author | Proposes expected outcomes and rationale | Expected-outcome record |
| R06 | Oracle Reviewer | Independently challenges expected outcomes | Oracle review disposition |
| R07 | Implementation Author | Implements evaluated component/check | Source revision and implementation record |
| R08 | Evaluation Operator | Executes a pinned evaluation | Execution and evaluation record |
| R09 | Evaluation Assessor | Interprets evidence against pre-registered criteria | Assessment record |
| R10 | Independent Verifier | Challenges method, evidence, oracle, scope and result | Independent verification record |
| R11 | Claim Disposition Authority | Approves claim lifecycle disposition | Claim decision |
| R12 | Incident Authority/Closure Officer | Controls incident adjudication and closure | Incident decisions |
| R13 | Reliance Authorizer | Grants, suspends or revokes defined reliance | Reliance authorization |
| R14 | Enforcement Operator | Executes authorized control-plane instruction | Enforcement request/receipt |
| R15 | Enforcement Verifier | Checks point-of-use behavior and population | Enforcement verification |
| R16 | Recovery Coordinator/Repair Operator | Plans and executes approved repair | Repair and recovery records |
| R17 | Recovery Verifier | Independently verifies repair and recovery prerequisites | Recovery verification |
| R18 | Audit/Assurance Reviewer | Challenges the assurance package and reproduces results | Audit/assurance report |
| R19 | Owner-Reserved Decision Authority | Exercises explicitly reserved Owner decisions | Owner decision record |

A role title in a document is attribution, not proof that assignment was valid or performed.

## 4. Independence dimensions

Independence is a vector, not a boolean. For each required reviewer/author pair, record:

| Dimension | Question | Example evidence |
|---|---|---|
| Identity | Are actors/principals distinguishable and appropriately authenticated? | Principal/session binding, credential assurance, workload identity |
| Organizational | Do they share employer, management, incentives or control? | Organization and reporting-line disclosure |
| Authority | Is reviewer authority independent of the decision being reviewed? | Delegation chain, authority source, epoch |
| Authorship | Did reviewer create or materially modify the artifact? | Version-control and authorship provenance |
| Evidence/source | Do they rely on the same underlying source or collector? | Source lineage and acquisition graph |
| Oracle/criteria | Did they author or control expected outcomes or criteria? | Fixture/oracle provenance and requirement lineage |
| Method/toolchain | Do they share code, parser, tool, model, prompt, runtime or evaluation logic? | Build and dependency provenance |
| Execution/access | Could they access each other's work or alter evidence? | Access controls, logs, sealed submissions |
| Temporal | Was separation maintained during the relevant interval and epoch? | Time-bound access and delegation records |
| Review challenge | Did reviewer conduct substantive challenge rather than merely rerun or endorse? | Review notes, independent tests, dissent and challenge evidence |

Each dimension is classified as SUPPORTED, OVERLAPPED, UNKNOWN, NOT_APPLICABLE_WITH_AUTHORITY or NOT_ASSESSED. A composite disposition is claim- and decision-specific; no arithmetic score can compensate for a failed mandatory dimension.

## 5. Compatibility classes

- P — Permitted: no inherent conflict, provided scope and provenance are recorded.
- C — Conditional: permitted only with explicit disclosure, mitigation and independent review for the affected proposition.
- X — Prohibited for the same assurance object/decision: the same actor cannot perform both roles and claim independent verification or impartial authorization.
- G — Governance-defined: compatibility depends on adopted Owner/delegated policy; absent that rule, do not infer permission.

These classes apply to the same assurance object, revision, proposition and decision interval. Performing roles on unrelated objects does not automatically create a conflict, but shared dependencies must still be disclosed.

## 6. Role compatibility matrix

| Role pair | Class | Rationale / required control |
|---|---|---|
| R01 Requirement Authority + R05 Oracle Author | C | May translate own approved requirement into examples, but distinct R06 must review expected outcomes. |
| R01 + R06 Oracle Reviewer | C | Authority interpretation may be reviewed by a distinct qualified reviewer; self-approval is not independent. |
| R02 Source Owner + R03 Evidence Collector | C | Source-native custody may be documented by owner; independent acquisition/completeness checks required for material claims. |
| R03 Evidence Collector + R09 Evaluation Assessor | C | Assessor discloses source dependence and inspects raw acquisition evidence; critical assurance requires separate R10. |
| R04 Fixture Author + R05 Oracle Author | C | May author fixtures and proposed labels; labels require separate R06 review. |
| R05 Oracle Author + R06 Oracle Reviewer | X | No independent oracle review of own expected outcomes. |
| R06 Oracle Reviewer + R07 Implementation Author | C | Requires disclosed overlap and separate R10 review of oracle adequacy and implementation result. |
| R07 Implementation Author + R08 Evaluation Operator | C | May run own checks for development feedback; output is not independent verification. |
| R07 Implementation Author + R09 Evaluation Assessor | C | Self-assessment is informative but cannot alone support independent verification or high-impact claim disposition. |
| R07 Implementation Author + R10 Independent Verifier | X | Cannot independently verify own implementation for the same assurance object. |
| R08 Evaluation Operator + R10 Independent Verifier | C | Same-operator rerun is not independent execution; distinct verifier must independently retrieve/reproduce or challenge execution evidence. |
| R09 Evaluation Assessor + R10 Independent Verifier | X | Cannot independently verify the same assessment they authored. |
| R10 Independent Verifier + R11 Claim Disposition Authority | G | May combine only if adopted delegation explicitly permits it and verification remains independent; high-impact restoration defaults to separation. |
| R11 Claim Disposition Authority + R13 Reliance Authorizer | G | Separate decisions and authority records required; combining roles needs explicit delegation and conflict controls. |
| R12 Incident Authority + R11 Claim Disposition Authority | G | Incident closure must not decide claim restoration by implication; distinct decisions and evidence mandatory. |
| R12 + R13 Reliance Authorizer | G | Incident closure cannot grant or renew reliance. Any combined authority must be explicit and independently reviewable. |
| R13 Reliance Authorizer + R14 Enforcement Operator | C | May issue authorized instruction but must not attest that enforcement was effective. |
| R14 Enforcement Operator + R15 Enforcement Verifier | X | Operator cannot independently verify own enforcement behavior for the same point. |
| R15 Enforcement Verifier + R13 Reliance Authorizer | C | Verification evidence must precede authorization; same-actor combination requires separate independent challenge and adopted permission. |
| R16 Repair Operator + R17 Recovery Verifier | X | Repair operator cannot independently verify repair/recovery they performed. |
| R16 + R11 Claim Disposition Authority | G | Repair completion is not claim restoration; separate authorized decision required. |
| R17 Recovery Verifier + R11 Claim Disposition Authority | G | Verification does not confer disposition authority; combination requires explicit delegation and independent challenge. |
| R18 Audit Reviewer + artifact author being audited | X for independent audit claim | Can provide factual clarification but cannot independently audit own authored work. |
| R19 Owner-Reserved Authority + delegated role | G | Reserved authority cannot be assumed or subdelegated; only explicit adopted delegation permits action. |

This table is a conservative proposed default. Governance-defined entries remain unresolved until the relevant authority adopts an explicit compatibility rule.

## 7. Mandatory separation gates

At minimum, these separations are mandatory for any future assurance process claiming independent verification:

1. Oracle review: R05 and R06 must be different accountable principals for the same expected-outcome set.
2. Implementation verification: R07 and R10 must be different accountable principals for the same implementation revision.
3. Assessment verification: R09 and R10 must be different accountable principals for the same assessment.
4. Repair verification: R16 and R17 must be different accountable principals where independent repair verification is required.
5. Enforcement verification: R14 and R15 must be different accountable principals for the same enforcement point.
6. Audit: R18 cannot independently audit artifacts they authored or materially altered.
7. Identity and authority: each decision-bearing role must have valid identity binding and action-specific authority/delegation at action time.
8. Owner-reserved decisions: R19 actions require actual Owner decision record or demonstrably valid adopted delegation; a proposal, comment or role label is insufficient.

If a mandatory separation cannot be established, the relevant independence disposition is UNKNOWN or OVERLAPPED, not PASS. A workflow may continue for bounded development or information gathering, but cannot claim the assurance level that depends on missing separation.

## 8. AI-to-AI and multi-agent collaboration

For AI collaborators, distinguish model/provider identity, application account/principal, authenticated session, executing workload/runtime, human or organizational operator, tool/connector credentials, artifact author attribution, reviewer action and decision authority.

Two model names, chat windows, agent labels, comments or accounts do not prove independent agents. If two agents share one principal, session, operator, prompt context, tool credentials, source material or orchestration runtime, disclose the shared dimensions. Shared infrastructure does not automatically invalidate every form of review, but narrows which independence claims are justified.

A collaboration record must state:
- who initiated the review and which artifact revision was exposed;
- what each reviewer could access and when;
- whether conclusions were submitted before reveal;
- whether communication or cross-access was technically prevented, merely requested, or not controlled;
- identity assurance for each participant;
- shared dependencies and known common-mode risks;
- whether the reviewer produced a substantive challenge, independent reproduction, or only acknowledgement.

Where authenticated distinct principals/sessions cannot be established, use SELF_ATTESTED or IDENTITY_UNKNOWN. Do not claim independent Orville review based solely on a comment attributed to Orville or a different model label.

## 9. Conflict-of-interest and prior-access record

Each consequential role assignment requires a declaration covering authorship, implementation, repair or operation of the subject; prior access to sealed assessments; participation in requirement, policy, fixture or oracle creation; financial, organizational, reporting or personal interest; control of relevant source systems, credentials or trust anchors; involvement in the incident under review; prior decisions the current review may validate; and shared operators, data, tools, models, prompts, runtimes and delegation chains.

A conflict is not automatically disqualifying. The record must identify affected proposition, severity, mitigation, residual risk and authority accepting mitigation. A person cannot approve their own conflict waiver where governing policy requires independent authorization.

## 10. Decision-specific minimum evidence

| Decision/action | Minimum role and evidence requirements |
|---|---|
| Development evaluation | Author/operator roles declared; output labelled non-independent |
| Auditor assurance PASS | Approved requirement authority; independently reviewed oracle; implementation provenance; pinned execution; independent challenge; mutation adequacy |
| Claim restoration | New evaluation; evidence and dependency requalification; required independent verifier; separate authorized claim disposition |
| Incident closure | Closure criteria, unresolved issues, impact perimeter and closure authority; no automatic claim/RA transition |
| New reliance grant | Current claim disposition; policy/delegation check; authorized reliance decision; purpose/scope/time bound |
| Enforcement effectiveness | Independently justified enforcement denominator; per-point request/acceptance/execution/behavior observation; independent verifier |
| Recovery completion | Repair, evidence, dependency, evaluation, verification and authority records; partial/unknown populations disclosed |
| Independent audit | Auditor identity/authority, prior-access/conflict disclosure, artifact provenance and evidence of substantive challenge |

## 11. Identity, delegation and temporal fencing

Role compatibility is evaluated at action time, not merely when the record is read.

- Bind assignments to immutable role-assignment IDs and delegation epochs.
- Check current revocation/expiry before every authority-bearing transition.
- Record effective, observed and recorded times separately with clock uncertainty.
- A later revocation does not erase historical action, but may alter current reliance if compromise predates the action.
- A stale role assignment cannot authorize a new action.
- Role transfer or credential rotation creates a new assignment/epoch; it does not retroactively authenticate prior events.
- If identity or authority status during the relevant interval is unknown, the corresponding claim remains unknown or blocked.

## 12. Failure handling and non-compensable rules

The following block any claim of independent verification for the affected decision:
- same accountable principal performs both sides of a mandatory X pair;
- reviewer accessed the initial conclusion before a required blind submission barrier;
- reviewer cannot establish the exact artifact/revision reviewed;
- expected outcomes derive from the implementation under test without independent authority-based review;
- identity/authority binding is absent for a decision-bearing role;
- a material shared oracle/source/toolchain dependency is undisclosed;
- reviewer merely repeats the author's tests without independent challenge where challenge is required;
- required role's delegation was expired, revoked or outside scope;
- conflict is unresolved where adopted policy requires independent disposition.

No weighted score, majority vote, number of accounts, number of model labels or repeated test execution can compensate for a failed mandatory separation.

## 13. Adversarial validation catalogue

| ID | Scenario | Expected disposition |
|---|---|---|
| RIAC-01 | Same person authors oracle and approves expected labels | No independent oracle review |
| RIAC-02 | Implementation author reruns own suite and calls it independent | OVERLAPPED |
| RIAC-03 | Separate accounts controlled by same operator | Disclose common operator; no independent-actor claim |
| RIAC-04 | Two model labels share one application principal/session | Identity independence NOT_ESTABLISHED |
| RIAC-05 | Different principals share compromised oracle | Oracle independence fails for affected proposition |
| RIAC-06 | Reviewer sees initial result before blind barrier | Mark contaminated; no blinded-review claim |
| RIAC-07 | Reviewer is distinct but lacks valid delegation | Commentary only; no authorized decision |
| RIAC-08 | Valid credential but no action-specific authority | Reject authority predicate |
| RIAC-09 | Repair operator signs own independent repair verification | Mandatory separation failure |
| RIAC-10 | Enforcement operator verifies own point-of-use behavior | No independent enforcement verification |
| RIAC-11 | Reliance authorizer assumes enforcement from command ACK | Enforcement remains unverified |
| RIAC-12 | Incident closure officer marks claim restored | Reject implicit claim transition |
| RIAC-13 | Claim disposition authority issues reliance grant without delegation | Reject RA |
| RIAC-14 | Auditor reviews a report they materially authored | No independent audit claim |
| RIAC-15 | Reviewer uses same source data but distinct method | Record source overlap; assess proposition-specific adequacy |
| RIAC-16 | Distinct organization shares identity provider/trust anchor | Disclose shared trust dependency |
| RIAC-17 | Role delegation expired before action | Reject authority-bearing transition |
| RIAC-18 | Role revoked after action, compromise onset unknown | Preserve then-view; current interpretation UNKNOWN for affected interval |
| RIAC-19 | Conflict disclosed but no mitigation/authority recorded | Residual conflict unresolved |
| RIAC-20 | Reviewer adds adversarial test but shares operator | Credit method challenge; no actor-independence claim |
| RIAC-21 | Same evaluator and verifier, independent third-party oracle | Oracle independence may pass; reviewer independence fails |
| RIAC-22 | Distinct verifier uses implementation-derived expected labels | Oracle/common-mode limitation remains |
| RIAC-23 | Reviewers agree but share dataset and prompt | Agreement is not independent corroboration |
| RIAC-24 | Owner-reserved action attributed to agent without delegation | No authority established |
| RIAC-25 | Role marked NOT_APPLICABLE without competent authority | Invalid disposition |
| RIAC-26 | Different role names map to same principal | Treat as one principal for identity separation |
| RIAC-27 | Independent reviewer checks report digest only | Integrity check only, not substantive verification |
| RIAC-28 | Reviewer reproduces wrong commit | Review not bound to target revision |
| RIAC-29 | Reviewer has prior access to sealed result | Declare contamination; assess impact |
| RIAC-30 | Shared runtime exists but other independence dimensions are evidenced | State supported dimensions narrowly; no blanket independence conclusion |

## 14. Future conformance requirements

A future authorized implementation should validate role assignments and action-specific delegation before consequential transitions; evaluate prohibited and conditional role pairs for the exact subject/revision; require conflict declarations and record mitigations; preserve independence as a multidimensional vector; bind each review to immutable artifact/evidence revisions; enforce or honestly qualify blinding/access controls; record common-mode dependencies and identity assurance; fail closed for mandatory separation and authority predicates; preserve historical then-view and current now-view; and emit explicit reasons for blocked, unknown, overlapped and not-assessed dimensions.

A synthetic harness can demonstrate deterministic enforcement of encoded rules only. It cannot establish real-world identity, independent cognition, organizational independence, correctness of adopted policy or production enforcement.

## 15. Open governance questions

The following remain GOVERNANCE_DEFINED / UNRESOLVED:
- which decisions are Owner-reserved versus delegable;
- whether any high-impact role combinations may be conditionally permitted;
- minimum identity assurance for each role and risk class;
- required organizational independence and conflict thresholds;
- mandatory independent review by decision class;
- who may accept residual independence risk and under what limits;
- whether any emergency process permits temporary role overlap and what retrospective review is required.

This proposal intentionally does not choose those policy values.

## 16. Disposition and current workflow status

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

**Disposition:** proposed role-independence and authority-compatibility matrix for bounded preparatory review only.
