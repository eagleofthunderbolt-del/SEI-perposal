# Evidence Sufficiency and Assurance Claim Composition

**Record:** SEI-ENG-ASSURANCE-EVIDENCE-SUFFICIENCY-COMPOSITION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Executive summary

A collection of individually valid evidence items does not automatically establish a higher-level assurance claim. Evidence may be correlated, incomplete, out of scope, stale, derived from a shared oracle, or dependent on the same unverified source. A large evidence bundle can therefore create an appearance of corroboration without adding independent support.

This proposal defines an **Evidence Sufficiency and Claim Composition Record (ESCCR)**. It specifies how a claim is decomposed into subclaims, how evidence is mapped to those subclaims, how dependencies and common-mode risks are represented, and how composition rules prevent unsupported aggregation.

The central rule is:

**Evidence volume is not evidence sufficiency, and multiple records are not multiple independent reasons.**

Composition must preserve mandatory conditions, uncertainty, contradiction, scope and dependency relationships. A higher-level PASS is permitted only when every required subclaim is adequately supported under an approved composition rule.

No actual SEI assurance claim is evaluated or declared satisfied by this proposal.

## 2. Scope and threat model

The protocol addresses:
- multiple evidence items share the same source, collector, oracle, fixture or failure domain;
- one evidence item is counted repeatedly through copied reports or derived summaries;
- evidence supports a different scope, version, actor or environment than the claim;
- a parent claim is marked PASS while a mandatory child is UNKNOWN or FAILED;
- weighted averages conceal a critical failed gate;
- several weak or correlated items are treated as independent corroboration;
- contradictory evidence is averaged or silently discarded;
- a broad claim is inferred from a narrow test;
- a subclaim is omitted from the decomposition denominator;
- a circular graph allows claims to support themselves;
- stale evidence remains in a current evaluation;
- evidence is reused after its source or dependency was invalidated;
- a claim is strengthened without new evidence;
- an evidence summary is mistaken for the underlying observation;
- an external reviewer is treated as independent despite shared lineage;
- partial evidence is reported as complete assurance;
- unknown dependencies are treated as absent;
- a composition rule is changed after results are observed;
- the same fact is represented as several apparently distinct evidence types.

## 3. Core concepts and separation of concerns

Keep these concepts distinct:

1. **Claim:** a precisely scoped proposition to be assessed.
2. **Subclaim:** a necessary or sufficient component of a parent claim under an explicit logical relationship.
3. **Evidence item:** a versioned observation, record, test result, inspection or other support.
4. **Evidence lineage:** the origin and transformation history of an evidence item.
5. **Dependency:** a source, process, identity, oracle, environment or other condition on which evidence or a claim relies.
6. **Composition rule:** an approved logical rule for deriving a parent disposition from child dispositions.
7. **Evaluation:** an immutable application of a specific rule to specific claim/evidence versions.
8. **Decision:** an authorized human or governance disposition distinct from technical evaluation.
9. **Operational reliance:** permission to rely on a claim for a defined operational purpose, distinct from a technical PASS.

A hash, signature, reviewer count or test count must not be used as a substitute for these distinctions.

## 4. Evidence Sufficiency and Claim Composition Record (ESCCR)

Each ESCCR should contain:

### Claim binding
- stable claim ID and immutable revision;
- exact claim text and structured scope;
- subject, actor, object, system boundary and environment;
- applicable time interval and evaluation time;
- parent/child claim relationships;
- claim owner and authorized disposition role.

### Decomposition
- decomposition method and version;
- expected subclaim denominator;
- each subclaim's necessity/sufficiency relation;
- mandatory, optional, alternative and conditional status;
- source requirement and semantic proposition references;
- rationale for excluded or not-applicable subclaims;
- unresolved decomposition ambiguity and dissent.

### Evidence binding
- evidence ID, revision, source and digest;
- observation method, collector and execution context;
- evidence class and claim dimension supported;
- exact scope/version/time covered;
- raw-source reference and transformation lineage;
- limitations, exclusions and uncertainty;
- dependencies and common-mode relationships;
- freshness and invalidation state.

### Composition and review
- composition operator and rule version;
- pre-registered acceptance criteria;
- conflict and contradiction disposition;
- per-subclaim support assessment;
- independence/correlation analysis;
- evaluation result and explanation;
- independent challenge and reviewer authority;
- immutable history of corrections and supersession.

A completed record does not prove that the underlying evidence is truthful or sufficient. It makes the reasoning inspectable.

## 5. Claim decomposition and completeness

Claims should be decomposed before examining whether the available evidence makes them easy to satisfy.

For each parent claim:
- identify all necessary conditions;
- identify alternative sufficient paths, if genuinely allowed;
- preserve conjunction, disjunction, thresholds and conditionals;
- identify scope, temporal and actor constraints;
- link each subclaim to the governing requirement or approved rationale;
- define which subclaims are mandatory and non-compensable;
- account for excluded propositions and unresolved interpretation.

The expected decomposition denominator must not be generated solely by the same evidence collector or evaluator that later reports coverage. Reconcile it against the approved requirement set, semantic traceability records and independent review.

If the decomposition itself is incomplete or disputed, the parent claim cannot receive COMPLETE assurance.

## 6. Composition operators

Use explicit typed operators rather than generic scoring:

- **ALL_REQUIRED:** every mandatory child must satisfy its criterion. Any FAILED child makes the parent FAILED; any unresolved mandatory child prevents PASS.
- **ANY_SUFFICIENT:** at least one independently authorized alternative path is sufficient. The alternatives and their conditions must be pre-defined.
- **THRESHOLD:** a defined number or proportion of eligible children must pass. Thresholds must be justified and cannot override mandatory gates.
- **CONDITIONAL:** evaluate a child only when a specified predicate holds; predicate evidence and its own assurance must be included.
- **SEQUENCE:** ordered stages must occur in the required order, with evidence of each transition.
- **NOT_APPLICABLE:** permitted only with explicit scope and authority rationale; never a synonym for unobserved.
- **NO_COMPOSITION:** child results remain separate where no justified parent inference exists.

A composition operator must be selected and versioned before results are known. Operators cannot be changed post hoc to obtain a preferred outcome.

## 7. Evidence independence and correlation

Independence is multidimensional. For each pair or group of evidence items, assess shared:
- authoritative source or underlying fact;
- source acquisition path;
- collector, parser or transformation;
- implementation or system under test;
- test fixture and expected-outcome oracle;
- identity provider and authorization context;
- reviewer, organization or reporting line;
- runtime, environment and external dependency;
- time window and observation event;
- failure mode or trust anchor.

Represent dependencies explicitly. Do not assign a single universal independence score that hides which dimension is shared.

Evidence items with common lineage may still provide useful repeated observations, temporal coverage or different views. They must not be described as independent corroboration on the dimensions where they share dependencies.

A summary derived from an underlying report is not a new independent observation. A second export of the same record is not a second source.

## 8. Correlation-aware composition

For each claim dimension, distinguish:
- independent corroboration;
- repeated observation of the same source;
- transformed/derived evidence;
- common-source evidence;
- common-oracle evidence;
- shared-environment evidence;
- evidence with unknown lineage.

Composition should avoid double-counting. Where independence cannot be established, retain the shared dependency or mark it UNKNOWN. Do not assume independence merely because identifiers, file formats, tools or reviewers differ.

No statistical independence calculation is proposed as a universal shortcut. Any probabilistic aggregation requires a justified model, calibrated assumptions, relevant population and approved decision rule. In the absence of these, use transparent logical composition and disclose correlation limitations.

## 9. Evidence-to-claim fit

For every evidence-to-subclaim edge, test:
- semantic relevance;
- scope and actor match;
- object/data match;
- system boundary match;
- temporal validity;
- method suitability;
- evidence integrity and provenance;
- observation completeness;
- known limitations;
- authority and interpretation basis.

Classify the edge as:
- SUPPORTS;
- PARTIALLY_SUPPORTS;
- CONTRADICTS;
- CONTEXT_ONLY;
- DERIVED_FROM;
- DOES_NOT_SUPPORT;
- UNKNOWN_FIT;
- INVALIDATED.

An evidence item may support one subclaim and contradict another. Never force one global label onto all claims.

## 10. Contradictions and conflicting evidence

Contradictory evidence must remain visible. Do not average incompatible assertions or select the more convenient source without an authorized adjudication.

For each conflict:
- preserve both original assertions;
- compare source authority, scope, time, provenance and method;
- assess whether the items truly address the same proposition;
- identify common dependencies and possible shared error;
- record adjudication authority and rationale;
- freeze or qualify affected claims where required;
- propagate the disposition to dependent evaluations.

If the conflict cannot be resolved, the affected subclaim remains DISPUTED or UNKNOWN. A parent ALL_REQUIRED claim cannot PASS while a mandatory child remains unresolved.

## 11. Dependency graph, cycles and invalidation

Model claim, subclaim, evidence, source, oracle, collector, environment, policy and decision dependencies as typed graph nodes and edges.

The graph must:
- reject circular justification paths;
- distinguish support edges from provenance and conflict edges;
- detect shared trust anchors and common-mode dependencies;
- propagate invalidation to affected descendants;
- preserve unaffected claims where dependency analysis supports that conclusion;
- record graph completeness limitations;
- retain historical graph snapshots for prior evaluations.

Unknown dependencies must remain UNKNOWN, not silently be treated as independent or absent.

## 12. Scope and temporal composition

Evidence supports only the scope and period actually observed. A set of evidence items from different periods or environments cannot automatically be combined into a continuous assurance claim.

Require explicit rules for:
- temporal overlap or permitted aggregation windows;
- continuity assumptions between observations;
- version compatibility;
- environment equivalence;
- actor and identity continuity;
- changing external dependencies;
- evidence freshness and expiry;
- event-driven invalidation.

A current parent claim must not rely on stale child evidence unless an approved rule explicitly permits that use and its limitation is disclosed.

## 13. Evaluation states and fail-closed behavior

Suggested per-claim states:
- PASS;
- FAIL;
- BLOCKED;
- PARTIAL;
- UNKNOWN;
- DISPUTED;
- STALE;
- INVALIDATED;
- NOT_RUN;
- NOT_APPLICABLE.

The evaluation must retain per-child states and reasons. A parent result cannot hide them.

For ALL_REQUIRED:
- any mandatory FAILED child => parent FAIL;
- any mandatory UNKNOWN, DISPUTED, STALE, INVALIDATED, BLOCKED or NOT_RUN child => parent cannot PASS;
- all mandatory children PASS and all composition preconditions met => parent may be technically PASS within declared scope;
- any unresolved decomposition or denominator gap => parent cannot be COMPLETE.

Technical PASS remains distinct from approval and operational reliance.

## 14. Independent review and pre-registration

Before evaluation, preserve:
- claim revision and decomposition;
- composition operator and rule version;
- evidence acceptance criteria;
- independence dimensions to be assessed;
- conflict handling rules;
- scope and temporal boundaries;
- expected subclaim denominator.

An independent reviewer should challenge the claim decomposition, evidence fit, shared dependencies and composition rule. Record identity assurance, authority, role overlap and conflicts. A self-attested reviewer identity is not authenticated independent review.

Post-result changes create a new evaluation revision. Preserve the initial assessment and its original inputs.

## 15. Bounded offline prototype recommendation

If later authorized as a qualified engineering Task, build synthetic offline fixtures that:
- validate ESCCR schema and immutable revisions;
- represent claims, subclaims, evidence and typed dependencies;
- validate ALL_REQUIRED, ANY_SUFFICIENT, THRESHOLD, CONDITIONAL and SEQUENCE operators;
- detect missing denominator entries and orphan claims/evidence;
- identify circular support paths;
- represent common-mode dependencies without treating unknown as independent;
- prevent duplicate/derived evidence double-counting;
- preserve contradictory evidence and disputed outcomes;
- propagate freshness and invalidation changes;
- generate per-child explanations and deterministic reports;
- test mandatory gate non-compensation and post-hoc rule mutation.

Do not evaluate actual SEI compliance, ingest confidential source material or connect to live services. Synthetic fixtures validate only the bounded composition logic.

## 16. Adversarial validation catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| ESC-01 | Parent claim omits a required subclaim | Denominator failure |
| ESC-02 | Decomposition created from available evidence only | Reject completeness claim |
| ESC-03 | Mandatory child FAILED under ALL_REQUIRED | Parent FAIL |
| ESC-04 | Mandatory child UNKNOWN under ALL_REQUIRED | Parent cannot PASS |
| ESC-05 | Mandatory child NOT_RUN | Parent cannot PASS |
| ESC-06 | Optional child failure under justified rule | Apply declared operator only |
| ESC-07 | ANY_SUFFICIENT alternative not pre-authorized | Reject alternative |
| ESC-08 | Threshold changed after results | Reject post-hoc change |
| ESC-09 | Weighted score offsets critical failure | Reject compensation |
| ESC-10 | Same report copied into multiple files | One lineage, no new corroboration |
| ESC-11 | Summary counted separately from source report | Derived evidence not independent |
| ESC-12 | Two collectors share same parser defect | Common-mode dependency |
| ESC-13 | Two tests share same oracle | Oracle correlation disclosed |
| ESC-14 | Different reviewer relies on same flawed summary | Independence limitation |
| ESC-15 | Same source observed repeatedly | Repetition, not independent source |
| ESC-16 | Evidence IDs differ but payload is identical | Duplicate/lineage detection |
| ESC-17 | Unknown dependency treated as independent | Reject |
| ESC-18 | Evidence supports different system version | Scope/version mismatch |
| ESC-19 | Evidence from different time periods combined as continuous | Continuity not established |
| ESC-20 | Evidence scope narrower than parent claim | Partial support |
| ESC-21 | Evidence actor differs from claim actor | Fit failure |
| ESC-22 | Evidence addresses different data/object | Fit failure |
| ESC-23 | Test result derived from mock | Limit claim scope |
| ESC-24 | Evidence digest valid but source false | Do not infer truth |
| ESC-25 | Contradictory evidence averaged | Reject |
| ESC-26 | Conflict silently omitted | Integrity failure |
| ESC-27 | Conflict unresolved but parent PASS | Reject |
| ESC-28 | Circular subclaim dependency | Cycle rejection |
| ESC-29 | Claim supports its own evidence | Circular justification |
| ESC-30 | Shared trust anchor compromised | Propagate affected invalidation |
| ESC-31 | One dependency invalidated | Selective descendant reassessment |
| ESC-32 | Unaffected evidence invalidated indiscriminately | Require dependency rationale |
| ESC-33 | Stale child evidence used for current parent | STALE/blocked |
| ESC-34 | Requirement revision changes | Re-evaluate affected claims |
| ESC-35 | Composition rule version omitted | Evaluation not reproducible |
| ESC-36 | Evaluation input set changes after run | New immutable evaluation |
| ESC-37 | Parent claim scope broadened | New decomposition and evidence |
| ESC-38 | NOT_APPLICABLE used for unobserved item | Reject |
| ESC-39 | Excluded subclaim lacks authority rationale | Incomplete |
| ESC-40 | Derived evidence counted as separate source | Reject double count |
| ESC-41 | Statistical independence assumed from distinct tools | Reject unsupported assumption |
| ESC-42 | Correlation model lacks calibration | No probabilistic sufficiency claim |
| ESC-43 | Evidence population pagination incomplete | Denominator incomplete |
| ESC-44 | One evidence item both supports and contradicts different claims | Preserve edge-specific outcomes |
| ESC-45 | Independent challenge occurs only after outcome reveal | Preserve initial and revised assessments |
| ESC-46 | Reviewer identity self-attested | Identity limitation retained |
| ESC-47 | Reviewer lacks authority | No authorized disposition |
| ESC-48 | Parent PASS interpreted as operational authorization | Reject category error |
| ESC-49 | Synthetic harness PASS generalized to real system | Reject overclaim |
| ESC-50 | Many weak items outvote one mandatory failure | Non-compensable gate enforced |

## 17. Acceptance criteria

A future prototype must:
1. bind every evaluation to an immutable claim and decomposition revision;
2. reconcile the expected subclaim denominator independently;
3. implement typed composition operators deterministically;
4. preserve mandatory gates and prevent score-based compensation;
5. represent evidence lineage and multidimensional dependencies;
6. prevent copied or derived records from being counted as independent sources;
7. retain unknown correlation and dependency states;
8. validate evidence fit by semantics, scope, time and version;
9. preserve contradictions and disputed dispositions;
10. detect circular justification paths;
11. propagate invalidation selectively through typed dependencies;
12. retain per-child results and reasons in parent outputs;
13. separate technical evaluation, approval and operational reliance;
14. preserve immutable pre-registered rules and historical evaluations;
15. limit claims to the evidence and scope actually assessed.

## 18. Limitations and unresolved governance questions

This protocol cannot determine whether a claim decomposition is normatively correct without authoritative requirements and competent interpretation. A graph can accurately represent a mistaken dependency model. Independence is often partial and difficult to establish. Statistical aggregation requires justified assumptions and is not supplied by the mere existence of multiple evidence records.

The organization must identify who may approve claim decomposition, composition rules, evidence sufficiency and operational reliance. This proposal does not invent those decision rights.

## 19. Current disposition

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

**Disposition:** supplementary background proposal for evidence sufficiency and claim composition. It does not evaluate actual SEI claims, establish compliance or authorize engineering execution.
