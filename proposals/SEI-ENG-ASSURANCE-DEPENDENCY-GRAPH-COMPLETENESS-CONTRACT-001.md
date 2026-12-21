# Assurance Dependency-Graph Completeness Contract

**Record:** SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-COMPLETENESS-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal; not adopted policy or an active Task  
**Boundary:** Bounded research in SEI-Proposals only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Purpose and finding

The existing dependency-graph proposal defines typed nodes and edges, circular-support detection, transitive dependency closure, common-mode analysis and invalidation propagation. Change-Impact requires independent completeness checks and explicitly warns that a complete traversal of an incomplete graph remains incomplete. System-Boundary Completeness, Evidence Acquisition, Requirement Integrity, Policy Discovery Independence, Evidence Sufficiency and Architecture Coherence each provide complementary denominator and trust-boundary controls.

The cross-proposal review finds no direct contradiction. The remaining integration gap is that these controls do not yet define one explicit, versioned **Dependency-Graph Completeness Record (DGCR)** that binds:
- the claim-specific expected node and relationship populations;
- independent discovery methods and their common-mode dependencies;
- observed graph nodes and edges;
- reconciliation of missing, unexpected, inaccessible, ambiguous and unverified relationships;
- the scope in which graph closure may legitimately be claimed;
- the independent oracle and mutation evidence used to challenge completeness.

A graph that is internally consistent, acyclic and fully traversable may still omit a critical node or edge. This proposal addresses that gap. It does not claim that any existing SEI graph is complete.

## 2. Source proposals reconciled

This proposal supplements, and does not supersede:
- `SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001`: typed/versioned graph, proof/dependency subgraph cycle controls, transitive closure, common-mode analysis and dependency-driven invalidation.
- `SEI-ENG-ASSURANCE-CHANGE-IMPACT-001`: independent impact completeness checks; a complete traversal of an incomplete graph is incomplete.
- `SEI-ENG-ASSURANCE-SYSTEM-BOUNDARY-COMPLETENESS-001`: declared, observed, required and effective boundaries; claim-specific perimeter denominator.
- `SEI-ENG-ASSURANCE-EVIDENCE-ACQUISITION-001`: observation contracts, independent expected populations, pagination and acquisition completeness.
- `SEI-ENG-ASSURANCE-REQUIREMENT-INTEGRITY-001`: authoritative requirement-source denominator and semantic traceability.
- `SEI-ENG-ASSURANCE-POLICY-DISCOVERY-INDEPENDENCE-001`: independent source perimeter, path/oracle independence and common-mode dependencies.
- `SEI-ENG-ASSURANCE-EVIDENCE-SUFFICIENCY-COMPOSITION-001`: independent claim-decomposition denominator and non-compensable missing subclaims.
- `SEI-ENG-ASSURANCE-ARCHITECTURE-COHERENCE-001`: explicit unknown dependencies, event reconciliation and transition completeness.

## 3. Core distinctions

Do not collapse these separate propositions:

1. **Graph integrity:** the serialized graph snapshot has not changed relative to its digest.
2. **Graph validity:** node/edge schemas, references, types and constraints are structurally valid.
3. **Graph consistency:** applicable invariants hold, including prohibited cycles in justification paths.
4. **Graph population completeness:** all expected in-scope nodes and relationships have been accounted for within a declared perimeter.
5. **Graph semantic adequacy:** recorded edges correctly represent the relevant causal, evidential, authority and operational relationships.
6. **Graph temporal currency:** the graph is valid for the specified observation time and event sequence.
7. **Impact closure:** the affected-object set is complete for a particular change and scope, given the qualified graph and independent reconciliation.

A PASS on one dimension cannot compensate for UNKNOWN or FAIL on another mandatory dimension. In particular, a valid digest, successful cycle check or complete traversal does not prove population completeness or semantic adequacy.

## 4. Dependency-Graph Completeness Record (DGCR)

A DGCR is immutable and versioned, claim- and time-scope specific. It contains:

### 4.1 Assessment identity and scope
- exact claim, purpose, subject, actor, resource, system boundary and environment;
- graph schema/version, graph snapshot ID and content digest;
- observation start/end, snapshot consistency and temporal uncertainty;
- applicable requirement, policy, evidence, evaluation and authorization revisions;
- explicit exclusions and the authority/rationale for each exclusion.

### 4.2 Expected node-class denominator
Declare expected node classes and the basis for expecting them. Depending on the claim, classes may include:
- claims, subclaims and requirements;
- source records, observations, collectors and acquisition executions;
- evidence artifacts, transformations and custody records;
- tests, objectives, fixtures, oracles, evaluators and reviewers;
- policies, authority/delegation records and exceptions;
- identities, principals, services, interfaces, deployment components and external dependencies;
- decisions, reliance grants, holds, enforcement points and lifecycle events;
- limitations, exclusions, unknowns and disputes.

The list is claim-specific, not a universal mandatory catalogue. A class may be NOT_APPLICABLE only with explicit scope and authority rationale.

### 4.3 Expected relationship-class denominator
Declare which relationship types are expected to be discovered and reconciled, including where applicable:
- SUPPORTED_BY, DEPENDS_ON, DERIVED_FROM, ORACLE_FOR;
- IMPLEMENTS, VERIFIED_BY, INTERPRETS, AUTHORIZED_BY;
- ACQUIRED_FROM, TRANSFORMED_FROM, CUSTODIED_BY;
- DEPLOYED_TO, CALLS, READS, WRITES, AUTHENTICATES_WITH;
- AFFECTS, INVALIDATES, SUPERSEDES, REVOKES, CONSTRAINS;
- CONSUMED_BY, ENFORCED_AT, ACKNOWLEDGED_BY, EFFECTIVE_AT;
- SHARES_FAILURE_DOMAIN_WITH and COMMON_ANCESTOR_OF.

Each edge must have source/target identities, type, scope, validity interval, provenance, discovery method, confidence/disposition and applicable version references. A relationship may be directional or symmetric only as defined by its schema. Unknown directionality is not silently normalized.

### 4.4 Independent denominator authority
The expected node and edge populations must not be generated solely by the graph producer, evaluator or same inventory being assessed.

Record:
- authority and delegation basis for the expected perimeter;
- source inventories and discovery paths;
- principal/access scopes and common upstream dependencies;
- oracle/expected-outcome author and lineage;
- independent reviewer identity assurance and conflicts;
- limitations where independent paths are unavailable.

If no independent authority basis exists for a material expected population, completeness is UNKNOWN. A bounded observed graph may still be reported without claiming complete closure.

## 5. Node and edge reconciliation

Reconcile expected and observed populations separately. Use explicit dispositions, not a single count:

- EXPECTED_AND_OBSERVED;
- EXPECTED_BUT_MISSING;
- OBSERVED_UNEXPECTED;
- INACCESSIBLE_OR_UNOBSERVABLE;
- DUPLICATE_OR_ALIAS;
- AMBIGUOUS_IDENTITY;
- AMBIGUOUS_RELATIONSHIP;
- DISPUTED;
- EXCLUDED_WITH_AUTHORITY;
- NOT_APPLICABLE_WITH_RATIONALE;
- UNKNOWN.

Do not infer that a missing edge does not exist merely because no discovery path returned it. Negative relationship claims require a bounded observation contract, independent expected population, adequate access and explicit limits. For example, “no dependency edge found” is not equivalent to “no dependency exists.”

Reconcile identity aliases before counting. Preserve raw identifiers and alias-resolution provenance. Do not silently merge distinct nodes because names or labels match.

## 6. Multi-path edge discovery and semantic challenge

Use different evidence families where applicable:
- static source/configuration and declared dependency references;
- runtime traces, call paths, event flows and observed data access;
- deployment, infrastructure, identity and network inventories;
- build/package manifests and software composition records;
- policy, requirement, authority and decision traceability;
- source-native event sequences and consumer processing checkpoints;
- independent subject-matter challenge and seeded omission tests.

Each method has blind spots. Distinct tools are not independent if they share the same source, principal, upstream index, query filter, cached export, deployment inventory or assumptions. Record common-mode ancestry and do not count correlated paths as independent corroboration.

Semantic adequacy requires checking whether a recorded edge means what the schema claims. A syntactically valid DEPENDS_ON edge can still be false, stale, reversed or missing its condition. Validate critical edge families with independently authored expected relationships and adversarial mutations.

## 7. Completeness states and non-compensable gates

Record independent statuses:
- node_population: COMPLETE_WITHIN_SCOPE / INCOMPLETE / UNKNOWN / DISPUTED;
- edge_population: COMPLETE_WITHIN_SCOPE / INCOMPLETE / UNKNOWN / DISPUTED;
- denominator_authority: ESTABLISHED / INCOMPLETE / UNKNOWN / DISPUTED;
- discovery_independence: SUBSTANTIATED_WITH_LIMITS / COMMON_MODE / UNKNOWN;
- identity_resolution: RECONCILED / AMBIGUOUS / INCOMPLETE;
- semantic_adequacy: ADEQUATE_WITHIN_SCOPE / INADEQUATE / UNKNOWN;
- temporal_consistency: PINNED / PARTIAL / UNKNOWN;
- structural_validity: PASS / FAIL / NOT_RUN;
- cycle_status: CLEAR_WITHIN_RELEVANT_SUBGRAPH / CYCLE_FOUND / UNKNOWN;
- impact_closure: COMPLETE_WITHIN_SCOPE / INCOMPLETE / UNKNOWN / NOT_ASSESSED.

A claim requiring complete dependency closure cannot PASS if a material node/edge denominator, authority basis, critical discovery path, semantic edge family or temporal snapshot is incomplete or UNKNOWN. Successful structural validation, acyclicity and traversal are not substitutes.

A scoped claim may still be supportable if an exclusion is explicitly authorized, the claim is narrowed accordingly, and the excluded region cannot affect the proposition under the stated assumptions. The narrowing must be visible in the claim itself, not buried in a report footnote.

## 8. Impact-closure contract

For each change event:
1. Pin the graph and independent inventory revisions used.
2. Identify the changed object, version, scope and effective interval.
3. Traverse all relevant typed dependency directions, including reverse dependents.
4. Compute the candidate affected closure with path explanations.
5. Reconcile candidate closure against independent inventories, source-native relationships and event/consumer records.
6. Account for inaccessible or undiscovered partitions.
7. Classify impact by claim dimension and confidence.
8. Preserve unknown edges and unresolved candidate dependents.
9. Issue a bounded disposition: COMPLETE_WITHIN_SCOPE, INCOMPLETE, UNKNOWN or DISPUTED.
10. Trigger reassessment/reliance review only through the authorized lifecycle and governance paths.

If the graph completeness assessment is not adequate, an empty affected set is not evidence of no impact. Do not issue a global “unaffected” result. A bounded positive finding (“these known dependents are affected”) may still be reported while completeness remains UNKNOWN, provided its limitations are explicit.

## 9. Graph change, drift and temporal snapshots

Graph revisions are append-only. A new node or edge creates a new graph snapshot or a linked delta with:
- source event and discovery provenance;
- valid-time and observed-time;
- prior and new graph revisions;
- reason for addition, correction, removal or disputed status;
- claims and impact assessments requiring reassessment.

Do not erase a relationship because it is no longer current. Mark its validity interval, supersession or revocation and preserve historical graph snapshots. Distinguish:
- then-view: graph and dependencies known/recorded at the historical decision time;
- now-view: current graph after later discovery/correction.

A later-discovered edge may change current impact and interpretation of historical reliance without changing what the earlier evaluator actually consumed.

## 10. Adversarial validation cases

| ID | Scenario | Required behavior |
|---|---|---|
| DGC-01 | Graph digest valid but a required node is omitted | Integrity PASS; completeness INCOMPLETE |
| DGC-02 | Graph is acyclic but a required edge is missing | Do not claim closure |
| DGC-03 | Traversal visits every node in an incomplete graph | Reject completeness inference |
| DGC-04 | Expected denominator generated from graph under test | Reject independent denominator claim |
| DGC-05 | Two inventories share same incomplete source register | Record common mode; no independence claim |
| DGC-06 | Edge exists in runtime trace but not static manifest | Reconcile discrepancy; preserve observed edge |
| DGC-07 | Static edge exists but runtime observation is absent | Distinguish declared from observed; do not infer runtime absence |
| DGC-08 | Dynamic dispatch creates an unobserved relationship | Edge/semantic coverage UNKNOWN |
| DGC-09 | Duplicate aliases inflate node count | Resolve identity with provenance |
| DGC-10 | Distinct nodes merged by matching labels | Reject unsupported merge |
| DGC-11 | Edge direction reversed | Semantic adequacy FAIL |
| DGC-12 | Edge type is syntactically valid but semantically wrong | Semantic adequacy FAIL/UNKNOWN |
| DGC-13 | Required relationship class omitted from denominator | Denominator INCOMPLETE |
| DGC-14 | External dependency inaccessible on all paths | UNKNOWN, not absent |
| DGC-15 | Source changes during paginated acquisition | Snapshot PARTIAL/UNKNOWN |
| DGC-16 | New edge discovered after prior evaluation | Append graph revision and impact event |
| DGC-17 | Historical then-view uses newly discovered edge | Detect hindsight contamination |
| DGC-18 | Now-view ignores newly discovered edge | Current graph stale/incomplete |
| DGC-19 | Unknown edge is silently treated as no edge | Reject negative conclusion |
| DGC-20 | Exclusion lacks authority or rationale | Exclusion cannot close denominator |
| DGC-21 | One critical node class missing, all other classes complete | Overall mandatory completeness not PASS |
| DGC-22 | Independent oracle authored from graph output | Reject oracle independence |
| DGC-23 | Seeded omission tests omit only easy edge families | Mutation adequacy insufficient |
| DGC-24 | Common ancestor omitted from graph | Independence and closure UNKNOWN |
| DGC-25 | Impact traversal misses reverse dependent edge | Impact closure INCOMPLETE |
| DGC-26 | Graph has cycle in proof-justification subgraph | Reject independent proof path |
| DGC-27 | Operational feedback loop is mistaken for proof cycle | Keep operational and justification graphs distinct |
| DGC-28 | Graph schema silently drops unknown edge type | Preserve unknown type; fail schema/coverage review |
| DGC-29 | Graph producer reports its own expected population as complete | Require independent reconciliation |
| DGC-30 | Inaccessible partition is counted as empty | Preserve INACCESSIBLE/UNKNOWN |
| DGC-31 | Affected set is empty while graph completeness is UNKNOWN | No no-impact claim |
| DGC-32 | Partial positive affected set is reported as globally complete | Reject overclaim |
| DGC-33 | A new graph edge silently changes old evaluation snapshot | Preserve immutable historical snapshot |
| DGC-34 | Stale graph is used for current reliance decision | Block or qualify current reliance |
| DGC-35 | Complete node population but incomplete edge population | Overall graph completeness not PASS |
| DGC-36 | Complete edge count but node identity is ambiguous | Identity reconciliation incomplete |
| DGC-37 | A relationship has no time interval or scope | Temporal/scope adequacy UNKNOWN |
| DGC-38 | A dependency is marked NOT_APPLICABLE without authority | Reject disposition |
| DGC-39 | Graph completeness passes but system boundary is unverified | Limit claim to demonstrated boundary |
| DGC-40 | A policy/requirement source change is not represented in graph delta | Event reconciliation gap; impact UNKNOWN |
| DGC-41 | Consumer event acknowledgements omit an enforcement point | Population incomplete; no global effectiveness |
| DGC-42 | Evidence lineage edge omitted while copies are counted independently | Correct correlation and sufficiency assessment |
| DGC-43 | Evaluator's own dependency is omitted | Independent challenge must detect or retain UNKNOWN |
| DGC-44 | One discovery path is unavailable | Report bounded limitation; no false multi-path claim |
| DGC-45 | An edge is removed without preserving prior validity | Reject history mutation |
| DGC-46 | Expected denominator changes after run | New DGCR and assessment required |
| DGC-47 | Graph is complete only for one claim scope but reused for broader claim | Reject scope widening |
| DGC-48 | Graph has no unknown edges because unknowns are not representable | Reject completeness schema |
| DGC-49 | Impact closure is declared complete from graph traversal alone | Require independent reconciliation |
| DGC-50 | A global completeness PASS is issued without authority-backed perimeter | Reject global claim |

## 11. Bounded validation recommendation

If later authorized as a qualified engineering Task, build synthetic graph fixtures with independent expected node/edge populations, explicit discovery-path lineage, seeded omissions, aliases, inaccessible partitions, semantic edge mutations, temporal changes and impact events. Validate DGCR reconciliation and impact-closure behavior. Keep the fixture oracle independent of the graph builder and evaluator under test.

Synthetic validation demonstrates only deterministic behavior of the tested model and fixture set. It cannot prove live graph completeness, real-world independence, production system-boundary coverage, source truth, identity authenticity or enforcement effectiveness.

## 12. Governance and implementation prerequisites

The following require explicit authority or a later qualified Task:
- who approves the claim-specific expected node/edge denominator;
- which discovery sources are authoritative for each node/edge class;
- required independence and reviewer qualification by risk class;
- what exclusions are permitted;
- which unknowns block a claim versus permit a narrower claim;
- retention and correction rules for historical graph snapshots;
- acceptance thresholds for bounded completeness and residual unknowns.

No implementation or tests are authorized by this proposal. It does not alter canonical SEI or authorize live discovery against private or production systems.

## 13. Status and limitations

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; Phase 2 PAUSED.
- No canonical SEI, Shouter, Odin, Hooker, application or runtime changes.
- No actual assurance claim, operational reliance authorization, hold, suspension or revocation created.

**Disposition:** cross-proposal graph-completeness integration clarification for bounded background research only.
