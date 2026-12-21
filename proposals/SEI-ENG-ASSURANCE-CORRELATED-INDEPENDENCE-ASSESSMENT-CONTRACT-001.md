# Assurance Correlated-Independence Assessment Contract 001

**Record:** SEI-ENG-ASSURANCE-CORRELATED-INDEPENDENCE-ASSESSMENT-001  
**Schema proposal:** CIAC 0.1  
**Date:** 2026-12-21  
**Status:** Integration proposal only; not adopted policy, executable control, active Task or implementation authorization  
**Boundary:** SEI-Proposals only. Canonical SEI, Shouter, Odin, Hooker and connected applications remain untouched.

## 1. Purpose and integration finding

This proposal integrates existing work on common-mode failure, diagnostic oracle independence, evidence acquisition, dependency-graph completeness, role independence, identity/provenance and assurance claim composition.

The integration gap is not another role list or generic dependency graph. It is the missing claim-specific assessment that answers:
- What independent proposition is each evaluator actually corroborating?
- Which source, oracle, collection, transformation, authority, identity, method and infrastructure dependencies are shared?
- Which failure modes would cause apparently separate assessments to fail together?
- What evidence supports each asserted separation?
- Which common dependencies remain unknown?
- How should correlated evidence affect claim composition and disposition?

**Core rule:** distinct actors, accounts, models, tools or reports do not count as independent corroboration for a proposition unless relevant failure-domain separation is evidenced or explicitly qualified.

This contract does not demand absolute independence. It requires the exact dimensions, common causes and limitations to be visible.

## 2. Source proposals reconciled

CIAC 0.1 maps rather than replaces:
- Common-Mode Failure Analysis: failure taxonomy, dependency/failure-domain graph, correlated corroboration and seeded common-mode challenges.
- Diagnostic Oracle Independence: separation of requirement authority, fixture author, oracle reviewer, implementation author and assurance reviewer; oracle record and mutation adequacy.
- Evidence Acquisition: source/collector separation, independent denominator, pagination/snapshot consistency, raw-to-derived lineage and collection trust boundaries.
- Dependency-Graph Completeness Contract: independently justified node/edge denominator, multi-path discovery, semantic edge adequacy and bounded impact closure.
- Role Independence and Authority Compatibility Matrix: role assignments, conflict declarations, independence dimensions and mandatory separation gates.
- Identity Binding and Provenance Continuity: principal/session/delegation binding and artifact provenance continuity.
- Evidence Sufficiency and Claim Composition: claim decomposition, typed composition, correlated evidence and non-compensable mandatory gates.
- Assurance State Registry and Transition Matrix: state ownership, transition boundaries, event envelope and unknown-state handling.

No source proposal is silently superseded. These are proposals, not adopted rules, except to the extent an Owner-adopted source separately establishes authority.

## 3. Assessment object and scope

A Correlated-Independence Assessment Record (CIAR) is bound to:
- one exact claim and atomic subclaim set;
- subject, system boundary and environment;
- governing requirement/policy revisions and authority status;
- immutable evidence bundle and acquisition executions;
- evaluator, assessor, oracle, fixture and reviewer identities/role assignments;
- tool/model/provider/runtime/build versions where observable;
- dependency graph and independently justified expected perimeter;
- evaluation time interval, snapshot semantics and clock uncertainty;
- applicable delegation and trust-anchor epochs;
- assessment contract and schema versions.

A CIAR cannot be reused for a different claim, subject revision, requirement revision, material scope, source snapshot or role assignment without an impact assessment and, where material, a new CIAR.

## 4. Separate the propositions

The record must not collapse these into a single independence boolean:

1. Actor separation: whether accountable principals and relevant operators are distinct and sufficiently authenticated.
2. Authority separation: whether each role had valid action-specific authority and delegation.
3. Authorship separation: whether authors and reviewers are distinct for the exact artifact/revision.
4. Oracle independence: whether expected outcomes derive from approved authority and independently reviewed semantics rather than the implementation under test.
5. Evidence lineage separation: whether multiple observations trace to distinct primary origins rather than copied or transformed versions of one source.
6. Acquisition separation: whether source interfaces, credentials, collectors and execution paths have relevantly distinct failure modes.
7. Method/toolchain separation: whether analysis methods, parsers, libraries, prompts, models and runtime dependencies differ for the targeted failure family.
8. Temporal separation: whether snapshots, clocks, freshness and policy epochs are independently established.
9. Governance separation: whether requirement/policy interpretation and decision authority are independently grounded.
10. Challenge adequacy: whether the reviewer introduced substantive challenges that could falsify the proposition, rather than repeating the same process.

For each dimension, use one of:
- SUPPORTED_WITHIN_SCOPE
- SHARED
- OVERLAPPED
- UNKNOWN
- DISPUTED
- STALE
- NOT_ASSESSED
- NOT_APPLICABLE_WITH_AUTHORITY

Every SUPPORTED_WITHIN_SCOPE disposition must cite evidence and identify the specific failure modes it addresses. A distinct implementation is not automatically independent for a shared specification defect.

## 5. Typed dependency and failure-domain model

### 5.1 Required node classes

At minimum, model relevant instances of:
- CLAIM / SUBCLAIM;
- REQUIREMENT / POLICY / AUTHORITY;
- ACTOR / PRINCIPAL / SESSION / OPERATOR / DELEGATION;
- SOURCE / SOURCE_RECORD / SNAPSHOT;
- COLLECTOR / CREDENTIAL / INTERFACE / QUERY;
- OBSERVATION / TRANSFORMATION / DERIVED_EVIDENCE;
- FIXTURE / ORACLE / ORACLE_REVIEW;
- EVALUATOR / ASSESSOR / REVIEWER / EVALUATION_RUN;
- TOOL / LIBRARY / PARSER / MODEL / PROVIDER / PROMPT_CONTEXT;
- BUILD / RUNTIME / ENVIRONMENT / IDENTITY_PROVIDER;
- TRUST_ANCHOR / AUTHORIZATION_EPOCH;
- DECISION / ENFORCEMENT_POINT / RECOVERY_EVENT.

### 5.2 Required relationship classes

Use typed edges such as:
SUPPORTED_BY, DERIVED_FROM, READS, COLLECTED_BY, TRANSFORMED_BY, ORACLE_FOR, AUTHORED_BY, REVIEWED_BY, AUTHORIZED_BY, EXECUTED_ON, SHARES_FAILURE_DOMAIN_WITH, COMMON_ANCESTOR_OF, SUPERSEDES, INVALIDATES, CONTRADICTS and OBSERVED_DURING.

Every edge includes stable endpoint IDs, edge type, source evidence, validity interval, revision, discovery method, confidence/disposition and provenance. Unknown directionality, identity or time is not silently normalized.

### 5.3 Distinct graphs

Keep separate but linked:
- claim-support graph;
- source/evidence lineage graph;
- actor/authority graph;
- oracle/fixture graph;
- execution/toolchain graph;
- common-cause/failure-domain graph;
- temporal and lifecycle event graph.

A graph's integrity or traversal success does not prove its population complete. Expected node/edge classes and exclusions require independent perimeter justification, consistent with the Dependency-Graph Completeness Contract.

## 6. Failure-family-specific independence

Independence is assessed against named failure families, not as a global property.

| Failure family | Shared dependencies to examine | Example separation evidence |
|---|---|---|
| Normative interpretation | Same requirement text, policy copy, mapping, interpretation author | Independent authority-source retrieval and separately reasoned interpretation |
| Oracle circularity | Same fixture author, expected labels, implementation-derived oracle | Separate oracle author/reviewer, requirement traceability, independent expected outcomes |
| Source falsity | Same source owner, upstream record, mirror, database or trust anchor | Distinct authoritative primary source or source-native corroboration |
| Acquisition omission | Same API, query, filter, pagination, credential, collector library | Independent source perimeter and materially distinct acquisition path |
| Transformation defect | Same parser, canonicalizer, schema, ETL or cache | Independent implementation plus raw-source comparison |
| Identity/authority error | Same IdP, credential issuer, operator, delegation service or stale epoch | Independently verified principal/delegation evidence and trust-anchor assessment |
| Model/method bias | Same model/provider, prompt, context, retrieval corpus or reasoning template | Distinct method with documented shared provider/context limitations |
| Temporal error | Same clock, snapshot, cache or stale policy epoch | Source-native sequence/revision and independently reconciled time boundary |
| Evaluation/report defect | Same harness, test inventory, serializer or report verifier | Independent test inventory, mutation challenge and separate report verification |
| Governance/decision error | Same unapproved policy interpretation or decision authority | Authoritative decision receipt and distinct authorized review |

Distinctness is useful only for the named failure mode. If two collectors use different software but the same API response, they may reduce collector-code risk while leaving source/interface omission risk unchanged.

## 7. Source lineage and corroboration accounting

Every evidence item must carry a provenance chain to its primary origin, including copies, mirrors, exports, transformations, summaries and re-publications.

Rules:
1. Multiple copies of one upstream record are one primary-source lineage.
2. Independent transformations of the same input may corroborate transformation reproducibility, not source truth.
3. Two collectors using the same API, credential, backend or query assumptions are not independent against failures in those shared components.
4. A source attestation does not prove collector completeness; a collector signature does not prove source truth.
5. Evidence items with unknown lineage are not counted as independent corroboration.
6. Correlated observations may still be useful, but composition must model their shared failure domain.
7. Contradictions remain DISPUTED until resolved under applicable authority; majority vote does not erase dissent.
8. Negative claims require an independently justified expected population and bounded observation contract.
9. An absent edge in an incomplete graph is UNKNOWN, not proof of no dependency.
10. No evidence count, evaluator count or aggregate percentage compensates for a failed mandatory gate.

The record should provide both raw evidence count and distinct qualified lineage count, with explicit deduplication rules and unresolved aliases.

## 8. Oracle and mutation controls

Each oracle-backed fixture must bind:
- fixture ID/version and immutable digest;
- exact requirement ID/revision and authority disposition;
- input and expected-output digests;
- expected outcome and rationale;
- intended failure family;
- fixture author, oracle author and oracle reviewer;
- role/identity/authority and conflict declarations;
- known shared dependencies and limitations;
- review and approval event IDs.

The expected outcome must not be generated by invoking the implementation under test. Where the expected result cannot be traced to approved authority or a stable independently reviewed invariant, classify the fixture EXPERIMENTAL_UNVERIFIED; it cannot support an unqualified PASS.

Mutation adequacy is reported by critical failure family, not a single aggregate score. Predeclared critical common-mode mutations must be detected or the corresponding assurance claim is FAIL/BLOCKED. Unclassified survivors, omitted mutation families and unrun critical tests remain explicit. Equivalent-mutant exclusions require independent rationale.

## 9. Assessment protocol

For each CIAR:

1. Pre-register: freeze claim, subclaims, intended assurance level, requirements, source perimeter, failure families, critical gates, composition operators and decision rules.
2. Bind roles: record actor/principal/session/operator, role assignment, authority/delegation epoch, prior access and conflicts.
3. Acquire independently: preserve source identity, query, scope, snapshot/cursor, raw response, collector build/permissions, timestamps and pagination reconciliation.
4. Trace lineage: link every derived observation to primary origin and each transformation; mark unknown lineage.
5. Build expected perimeter: independently justify expected source, node, edge, fixture, oracle and test populations; do not derive the denominator solely from the object under test.
6. Map failure domains: identify shared upstream sources, tools, providers, trust anchors, prompts, operators, credentials, clocks and governance assumptions.
7. Run separate assessments: preserve individual initial conclusions and prohibit peer-result exposure where blinded evaluation is required.
8. Challenge common modes: execute predeclared synthetic seeded defects for critical families; do not run unauthorized production probes.
9. Reconcile: compare source populations, lineages, dependency edges, mutation coverage, discrepancies and dissent.
10. Compose: apply pre-registered typed claim operators. Shared failure domains must not be counted as independent corroboration.
11. Disposition: state supported dimensions, shared/unknown dimensions, claim limitations, blockers and next reassessment triggers.
12. Preserve: create immutable CIAR and event records; any material change triggers impact assessment and possible reassessment.

## 10. Conservative result model

The CIAR reports independent dimensions rather than one score:
- actor_separation
- authority_separation
- authorship_separation
- oracle_independence
- source_lineage_independence
- acquisition_independence
- method_toolchain_independence
- temporal_independence
- governance_independence
- challenge_adequacy
- denominator_completeness
- dependency_graph_completeness
- critical_common_mode_mutations
- residual_shared_dependencies

Each uses the statuses in Section 4 plus evidence references. A claim-level result is separately composed using the adopted/authorized claim rule. CIAC itself defines no new approval threshold.

Minimum disposition rules:
- missing mandatory independence dimension: no unqualified independent-assurance PASS;
- unknown material dependency: independence NOT_ESTABLISHED for affected failure family;
- shared critical trust anchor: corroboration remains correlated for affected trust failure;
- incomplete denominator or graph: completeness and impact closure UNKNOWN/INCOMPLETE;
- circular oracle: fixture cannot support PASS;
- critical seeded common-mode defect survives: corresponding assurance claim FAIL/BLOCKED;
- unresolved contradiction: affected claim DISPUTED;
- identity/authority not established: no authority-bearing decision is inferred;
- no evidence of separation: do not infer independence from role labels.

## 11. Change, compromise and invalidation

A change to source, oracle, fixture, requirement, policy, identity provider, credential, delegation, evaluator, model/provider, prompt context, parser, toolchain, environment, graph perimeter or trust anchor may alter one or more independence dimensions.

The change event must:
1. identify the changed dependency and effective/observed/recorded time;
2. locate affected CIAR nodes and claim dependencies;
3. assess whether the change alters truth, acquisition, provenance, authority, independence or only reproducibility;
4. identify the independently justified impact denominator;
5. selectively mark affected dimensions stale, disputed, unknown or invalidated;
6. preserve unaffected conclusions only with a documented non-dependence rationale;
7. require fresh evidence/review where the prior basis is no longer valid.

A repaired dependency does not automatically restore independence or claim reliance. Recovery requires new evidence and the distinct transitions already described by the lifecycle and recovery proposals.

## 12. Adversarial validation catalogue

| ID | Scenario | Required disposition |
|---|---|---|
| CIAC-01 | Two reviewers read one flawed upstream source | One source lineage; correlated |
| CIAC-02 | Different URLs mirror same source record | Deduplicate primary origin |
| CIAC-03 | Separate collectors share API, credential and query | Acquisition common mode retained |
| CIAC-04 | Different collectors share API but independent credentials | Credential separation only; API failure remains shared |
| CIAC-05 | Two parsers share the same flawed schema assumption | Semantic common mode disclosed |
| CIAC-06 | Independent parser reads raw source directly | Credit only transformation failure family |
| CIAC-07 | Oracle expected output generated by implementation | Circular oracle rejected |
| CIAC-08 | Different oracle author uses same stale requirement copy | Normative common mode retained |
| CIAC-09 | Oracle reviewer is same principal as fixture author | Mandatory separation fails |
| CIAC-10 | Different AI labels share principal/session | Actor independence NOT_ESTABLISHED |
| CIAC-11 | Different principals share one operator and prompt context | Disclose shared operator/context |
| CIAC-12 | Different model providers share same retrieved source corpus | Source lineage remains shared |
| CIAC-13 | Distinct providers but same unapproved requirement mapping | Governance independence fails |
| CIAC-14 | Two signed collectors use same compromised trust anchor | Signatures do not establish independent trust |
| CIAC-15 | Source and collector both attest completeness | Independent denominator still required |
| CIAC-16 | Independent source inventory omits a resource partition | Denominator INCOMPLETE |
| CIAC-17 | Pagination silently omits final page | Seeded boundary mutation must detect |
| CIAC-18 | Source changes between pages | Snapshot consistency PARTIAL/UNKNOWN |
| CIAC-19 | Duplicate copies inflate evidence count | Distinct lineage count unchanged |
| CIAC-20 | Multiple transformations from one source | Transformation reproducibility only |
| CIAC-21 | Same evaluator and reviewer but separate oracle | Oracle may be independent; reviewer separation still fails |
| CIAC-22 | Distinct reviewer reproduces wrong commit | Review not bound to target artifact |
| CIAC-23 | Independent reviewers agree but share a clock source | Temporal failure remains correlated |
| CIAC-24 | Different credentials share compromised identity provider | Identity trust anchor common mode |
| CIAC-25 | Policy epoch changes during evaluation | Snapshot mismatch; stale/reassess |
| CIAC-26 | Unknown dependency edge treated as absent | Independence claim rejected |
| CIAC-27 | Graph traversal complete but denominator incomplete | Impact closure UNKNOWN |
| CIAC-28 | Common parser defect causes all reports to omit one source | Critical common-mode test must fail |
| CIAC-29 | One reviewer disagrees and dissent is suppressed | Record-integrity failure; preserve dissent |
| CIAC-30 | Majority vote overrides a failed mandatory gate | Composite PASS prohibited |
| CIAC-31 | Mutation catalogue omits provider/context failure family | Adequacy incomplete |
| CIAC-32 | Critical seeded shared-oracle defect survives | Claim FAIL/BLOCKED |
| CIAC-33 | A surviving mutation is called equivalent without independent rationale | Survivor remains unresolved |
| CIAC-34 | Trust anchor compromise affects only one subclaim | Scoped invalidation with verified dependency boundary |
| CIAC-35 | Recovery reuses same compromised source | Recovery independence not established |
| CIAC-36 | Distinct tools share cached export | Source lineage and cache common mode disclosed |
| CIAC-37 | Evidence timestamps rely on unsynchronized clocks | Temporal independence UNKNOWN |
| CIAC-38 | Independent inventory is derived from graph under test | Denominator independence rejected |
| CIAC-39 | Role labels differ but assignments resolve to same principal | Treat as same actor for separation |
| CIAC-40 | Unknown provider internals are hidden | Provider dependency UNKNOWN; narrow claim |
| CIAC-41 | Same prompt template but different models | Prompt-method common mode disclosed |
| CIAC-42 | Different prompts but same model/provider and retrieval | Only prompt variation credited |
| CIAC-43 | A report digest verifies but source lineage is absent | Integrity only; no provenance assurance |
| CIAC-44 | One acquisition partition is inaccessible | NOT_OBSERVED, never VERIFIED_ABSENT |
| CIAC-45 | Evidence copies are independently signed after copying | Signatures do not create independent origin |
| CIAC-46 | Source owner also approves its own completeness claim | Independent reconciliation required |
| CIAC-47 | Common trust anchor is rotated without historical interval | Affected identity/authority interval UNKNOWN |
| CIAC-48 | Requirement revision changes after oracle review | Oracle review stale; requalification required |
| CIAC-49 | CIAR is reused after material scope change | Reject reuse; new assessment required |
| CIAC-50 | All dimensions are distinct but claim decomposition is incomplete | Claim completeness remains UNKNOWN |

## 13. Bounded offline validation recommendation

If later selected as an authorized engineering Task, a deterministic offline prototype may:
- validate CIAR and typed graph schemas;
- check evidence lineage references and deduplicate known primary-source ancestry;
- compare evaluator/role assignments and known shared dependencies;
- calculate intersections across declared failure domains;
- reconcile declared expected node/edge/source/fixture/test populations against independent synthetic inventories;
- run seeded common-mode mutations and verify fail-closed dispositions;
- ensure unknown dependencies do not count as absent or independent;
- bind outputs to immutable source, oracle, graph, evaluator and schema versions;
- preserve dissent, discrepancy and change-impact records.

It must not claim to discover all real dependencies, authenticate actual AI identities, inspect opaque model training/provider infrastructure, prove organizational independence, establish source truth or enforce production controls. Manifests must not execute arbitrary code.

## 14. Acceptance criteria for a future qualified prototype

A future authorized prototype must demonstrate:
1. source-lineage deduplication for all declared synthetic copy/mirror/transform cases;
2. correct distinction between actor, authority, oracle, source, acquisition, method and temporal independence;
3. independent expected-denominator reconciliation for each declared population class;
4. detection of all predeclared critical common-mode mutations;
5. fail-closed treatment of unknown material dependencies and incomplete graph populations;
6. preservation of dissent and contradiction;
7. non-compensable mandatory gates in claim composition;
8. selective invalidation and recovery in synthetic dependency graphs;
9. exact revision/time binding and reproducible CIAR serialization;
10. explicit limitations preventing synthetic success from being presented as real-world independence.

No aggregate independence score is accepted as a substitute for these criteria.

## 15. Open governance and technical questions

Remain unresolved until appropriate authority/review:
- risk-class thresholds for mandatory independent source corroboration;
- minimum identity assurance and organizational separation by decision type;
- acceptable shared-provider/model/toolchain exposure;
- which sources are authoritative for each expected population class;
- who may approve the CIAR contract and its claim-specific denominator;
- how to adjudicate irreducible common-mode dependencies;
- whether any emergency process permits reduced independence and what reliance restrictions follow;
- retention/privacy constraints for raw source and access-history evidence.

This proposal makes no legal, regulatory or contractual applicability determination and grants no Owner-reserved authority.

## 16. Status and limitations

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active jointly qualified, selected and assigned engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; packet-level retrieval remains SELF-ATTESTED ONLY.
- SNR full event reconciliation NOT COMPLETED; restart SNR notification NOT PUBLISHED in AI Shared Resources.
- Phase 2 remains PAUSED; Memory Gate C6 Owner decision remains UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** integration proposal for claim-specific correlated-independence assessment and future bounded qualification only.
