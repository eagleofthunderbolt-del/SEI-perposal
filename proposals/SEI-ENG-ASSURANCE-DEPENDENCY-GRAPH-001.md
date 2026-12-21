# Assurance Dependency Graph Integrity 001

**Record:** SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-DIAGNOSTIC-SELF-ASSURANCE-QUALIFICATION-001; SEI-ENG-DIAGNOSTIC-INVENTORY-TRUST-BOUNDARY-001; SEI-ENG-DIAGNOSTIC-ORACLE-INDEPENDENCE-001; SEI-ENG-DIAGNOSTIC-REPORT-INTEGRITY-001; SEI-ENG-DIAGNOSTIC-EVALUATOR-COMPROMISE-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem statement

An assurance report can cite many checks and evidence items while still resting on one fragile assumption. Counting evidence items, tests, reviewers or passing checks does not reveal whether they are genuinely independent.

Examples:
- Three checks all consume the same incomplete inventory.
- Two verifiers import the same vulnerable parser.
- A test oracle is generated from the implementation under test.
- A report cites an evidence digest whose expected value came from the same untrusted evaluator.
- A policy claim is justified by a test that itself assumes the policy claim.
- One compromised trust anchor makes several apparently separate branches unreliable.

SEI needs a dependency model that exposes these relationships, detects circular support, propagates invalidation and prevents duplicated or correlated evidence from being mistaken for independent assurance.

## 2. Design objectives

1. Represent what each assurance claim depends on, including indirect dependencies.
2. Distinguish evidence existence, integrity, provenance, relevance, sufficiency and independence.
3. Detect circular justification and self-support.
4. Identify common-mode dependencies and shared trust anchors.
5. Propagate stale, disputed, revoked or invalid evidence to dependent claims.
6. Preserve contradictory evidence rather than silently selecting the convenient result.
7. Make assurance conclusions explainable and reproducible.
8. Avoid a single numeric score that conceals a critical failed dependency.

## 3. Graph model

Use a typed, directed, versioned graph. Proposed node types:

- **CLAIM:** proposition being evaluated.
- **REQUIREMENT:** normative or acceptance criterion supporting a claim.
- **SOURCE:** immutable source identity, source tree, configuration or policy version.
- **RESOURCE:** code, document, service, dataset or runtime component.
- **ACCESS_PATH:** route by which a resource or capability is reached.
- **ENFORCEMENT:** control intended to constrain or mediate an access path.
- **TEST:** test definition and version.
- **ORACLE:** independently specified expected outcome or invariant.
- **EXECUTION:** one concrete execution with invocation context and result.
- **ARTIFACT:** raw output, report, log, digest or evidence bundle.
- **ACTOR/ROLE:** producer, reviewer, authority, verifier or execution identity.
- **TRUST_ANCHOR:** external identity, key, runner, registry or authority relied upon.
- **LIMITATION:** declared blind spot, exclusion, unknown or threat outside scope.

Proposed edge types:

- **SUPPORTED_BY:** evidence supports a claim.
- **DEPENDS_ON:** a node requires another node for its validity or interpretation.
- **DERIVED_FROM:** an artifact or claim was computed from an input.
- **EXECUTED_BY:** execution was performed by an identified process/actor.
- **AUTHENTICATED_BY:** identity or provenance depends on a trust anchor.
- **VERIFIED_BY:** a verification activity checked a subject.
- **IMPLEMENTS:** implementation is intended to satisfy a requirement.
- **EXERCISES:** test exercises a resource, access path or enforcement.
- **ORACLE_FOR:** oracle defines expected behavior for a test.
- **CONTRADICTS:** evidence conflicts with a claim or another item.
- **INVALIDATES:** a change or finding makes another node stale or invalid.
- **SUPERSEDES:** a newer version replaces an older one without erasing history.
- **SHARES_DEPENDENCY_WITH:** optional derived relationship for reporting; preferably computed rather than stored as primary evidence.

Edges must carry direction, semantics, source, timestamp, graph revision and evidence basis. Avoid ambiguous generic edges such as “related to”.

## 4. Dependency semantics and cycle control

Not every relationship belongs in one acyclic graph. Separate:

1. **Justification/dependency subgraph:** edges such as SUPPORTED_BY, DEPENDS_ON, DERIVED_FROM and ORACLE_FOR. This subgraph must be acyclic for a claim to qualify as independently supported.
2. **Conflict/history subgraph:** CONTRADICTS, INVALIDATES and SUPERSEDES. These edges may form cycles or mutual conflict and must be retained.
3. **Provenance/identity subgraph:** AUTHENTICATED_BY and EXECUTED_BY. Cycles here do not establish trust; they should be surfaced as trust-anchor loops.

A cycle in the justification subgraph is a **circular support defect**. Examples include:
- Claim A supported by test T, while T's oracle is derived from Claim A.
- Evaluator output supports verifier acceptance, while verifier acceptance is the only evidence that evaluator output is trustworthy.
- Two claims each cite the other as their only support.

Cycle detection must operate on the relevant graph revision and claim scope, not only on direct edges. A cycle cannot be excused by adding more nodes around it.

Some engineering systems naturally contain feedback loops. Represent those as operational relationships, not as circular proof. A feedback loop may be described, monitored and tested, but cannot independently justify its own correctness.

## 5. Common-mode dependency analysis

For every claim, calculate its transitive dependency closure and identify:
- shared source inventories;
- shared parsers, libraries and evaluators;
- shared test fixtures or oracle authors;
- shared CI runners, hosts and credentials;
- shared signing keys or identity providers;
- shared policy or configuration sources;
- shared data collection and report-rendering components.

A collection of checks is not independent merely because the check names or processes differ.

Proposed independence dimensions:
- implementation diversity;
- data/source diversity;
- oracle/expected-outcome diversity;
- execution environment diversity;
- identity/authority diversity;
- reviewer/producer separation;
- failure-mode diversity.

Do not collapse these into one independence percentage. Report each dimension as SEPARATE, SHARED, PARTIAL or UNKNOWN, with concrete dependencies and rationale.

A common dependency does not automatically invalidate every result. It limits the claim against failure or compromise of that dependency. The report must state which conclusions remain valid under the identified failure scenario.

## 6. Trust-anchor and blast-radius analysis

Trust anchors must be explicit graph nodes, not hidden metadata.

For each trust anchor, record:
- owner/authority and how that identity is established;
- scope of authority;
- consumers and dependent claims;
- rotation/revocation mechanism;
- compromise and recovery procedure;
- last verification and freshness;
- whether the anchor is external to the evaluated system;
- whether the anchor can modify both the subject and its evidence.

Compute a **dependency blast radius**: the set of claims and evidence paths that rely on a given node. Also identify minimal cut sets: the smallest set of dependencies whose failure would remove all valid support for a claim.

A cut-set result is explanatory, not a probability estimate. Do not assign risk probabilities without a defensible model and data.

If a single trust anchor controls source identity, execution, evidence storage and result publication, explicitly flag the assurance as concentrated. Hashing artifacts under that same compromised authority does not restore independence.

## 7. Evidence and claim lifecycle

Suggested node states:

- REGISTERED
- INTEGRITY_CHECKED
- PROVENANCE_CHECKED
- RELEVANCE_CHECKED
- INDEPENDENCE_ASSESSED
- ACCEPTED
- DISPUTED
- STALE
- REVOKED
- SUPERSEDED
- REJECTED
- NOT_RUN
- UNKNOWN

These states are not a universal linear ladder. For example, an artifact can have valid integrity but unknown provenance; a claim can be disputed while its underlying artifacts remain intact.

Each claim should expose separate dimensions:
- support_status;
- provenance_status;
- integrity_status;
- coverage_status;
- independence_status;
- freshness_status;
- contradiction_status;
- scope and limitations.

Do not compress these into one PASS unless the claim's acceptance rule explicitly defines required conditions and all are satisfied. If a required dimension is UNKNOWN, the result must not silently become PASS.

## 8. Invalidation and freshness propagation

Changes should invalidate only what depends on them, but must invalidate all affected descendants.

Examples:
- Source tree changes invalidate executions bound to the old tree for claims about the new tree.
- Evaluator changes invalidate evaluator-specific execution and verification evidence.
- Oracle changes invalidate tests whose expected outcomes depend on that oracle.
- Trust-anchor revocation invalidates provenance claims that rely exclusively on that anchor.
- A new access path may invalidate a completeness claim over the previously inventoried surface.
- A newly discovered contradiction moves affected claims to DISPUTED until resolved.

Use immutable graph revisions and explicit supersession. Never rewrite a historical run so that it appears to have used a newer source or policy.

Freshness is claim-specific. A source digest may remain valid forever as an identity statement, while a security assurance claim about that source becomes stale when deployment configuration changes.

Re-evaluation should be dependency-driven:
1. identify changed node and its version;
2. traverse relevant dependency edges;
3. mark affected claims and executions STALE or DISPUTED;
4. preserve unaffected branches;
5. rerun only checks whose prerequisites and scope remain valid;
6. publish a new graph revision and retain the prior one.

## 9. Claim evaluation rules

For each claim:
1. Freeze the claim text, scope, requirement version and acceptance rule.
2. Resolve all direct and transitive dependencies.
3. Reject circular justification in the proof subgraph.
4. verify required evidence integrity and provenance independently.
5. Check evidence relevance to the exact claim and source revision.
6. Evaluate coverage and declared exclusions.
7. Assess common-mode dependencies and independence dimensions.
8. Resolve contradictions or retain DISPUTED status.
9. Check freshness and invalidation state.
10. Produce a structured explanation naming satisfied, failed, unknown and excluded dependencies.

The evaluator must not author its own trusted dependency graph and then treat that graph as independent proof. Expected requirements and critical trust anchors must originate from a separately controlled authority or be explicitly classified as self-reported.

## 10. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| DG-01 | Claim A depends on B and B depends on A | Reject circular justification |
| DG-02 | Long indirect cycle through test, oracle and claim | Detect transitive cycle |
| DG-03 | Multiple checks share one incomplete inventory | Report common dependency; no false independence |
| DG-04 | Two verifiers share the same vulnerable parser | Mark implementation diversity SHARED/PARTIAL |
| DG-05 | Trust anchor is revoked | Invalidate dependent provenance claims |
| DG-06 | Source tree changes after execution | Mark affected execution/claim stale for new source |
| DG-07 | New access path discovered | Invalidate affected completeness claim |
| DG-08 | Contradictory independent evidence arrives | Preserve both and mark claim DISPUTED |
| DG-09 | Evidence digest valid but source identity untrusted | Integrity PASS, provenance UNKNOWN |
| DG-10 | Reviewer identity is self-attested only | Independence/authorship NOT ESTABLISHED |
| DG-11 | Report omits a shared CI runner dependency | Graph completeness check detects missing required relation or marks UNKNOWN |
| DG-12 | One trust anchor is used for source, execution and publication | Flag concentrated trust and calculate blast radius |
| DG-13 | A limitation node is disconnected from the relevant claim | Claim cannot imply the limitation was considered |
| DG-14 | Superseded evidence is silently reused | Reject or mark stale according to claim scope |
| DG-15 | Evaluator modifies graph after verifier review | Graph revision/digest mismatch |
| DG-16 | Minimal cut set removes all independent support | Report no remaining independent support path |
| DG-17 | A derived claim omits one upstream dependency | Dependency closure mismatch |
| DG-18 | Feedback/control loop is mislabeled as proof | Reject as circular support |
| DG-19 | One failed branch is hidden by numerous passing branches | Required-condition rule prevents averaging into PASS |
| DG-20 | Graph is too incomplete to establish dependency closure | UNKNOWN/INCOMPLETE, not PASS |

## 11. v0.1 scope recommendation

Do not build a universal graph platform as a prerequisite for the bounded DSA candidate.

A narrow v0.1 graph export can include:
- claim IDs and fixed acceptance rules;
- immutable source, evaluator, manifest, fixture and execution identities;
- evidence and test nodes;
- explicit dependency/provenance edges;
- contradiction, invalidation and supersession edges;
- graph revision and deterministic serialization;
- cycle detection in the justification subgraph;
- transitive dependency closure;
- common-dependency reporting;
- freshness/invalidation propagation;
- limitations and UNKNOWN states.

Out of scope unless separately authorized:
- probabilistic risk scoring;
- automatic policy decisions;
- continuous production telemetry;
- distributed trust orchestration;
- automatic key management or revocation;
- semantic proof of arbitrary claims;
- claims of complete dependency discovery.

The graph is a structured record and analysis aid, not proof by itself. Its completeness and edge correctness require independent checks.

## 12. Acceptance criteria

A future implementation must demonstrate:
1. Typed nodes and semantically precise edges with immutable revisioning.
2. Deterministic serialization and content binding.
3. Cycle detection across the complete relevant justification closure.
4. Separation of proof, conflict/history and provenance relationships.
5. Common-mode dependency disclosure across all transitive paths.
6. Trust-anchor blast-radius and minimal-cut-set reporting.
7. Dependency-driven stale/revoked/disputed propagation.
8. No averaging of required failures into an overall PASS.
9. Claim-specific freshness and explicit UNKNOWN handling.
10. Independent verification of critical graph inputs and edges.
11. Preservation of historical graph revisions and contradictory evidence.
12. Adversarial tests DG-01 through DG-20 pass or receive explicit scoped dispositions.
13. Reports identify graph incompleteness and avoid implying universal completeness.

## 13. Limitations and unresolved questions

- Graph correctness depends on inventory and relationship discovery. An omitted edge can make a dependency appear independent.
- Static dependency extraction cannot reliably discover every dynamic, external or human-mediated dependency.
- A malicious authority can supply a false expected requirement or trust anchor unless its authority is independently established.
- Common-mode detection is only as good as the component and environment inventory.
- Minimal cut sets are structural, not likelihood estimates.
- Large graphs may require bounded scope and deterministic reduction; reduction must preserve critical dependency paths.
- A graph can reveal circularity but cannot determine the truth of an arbitrary claim without valid evidence and an acceptance rule.

## 14. Authorization and current status

This is an independent background engineering proposal. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment or pilot approval.

- Design investigation: completed for this note.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Canonical SEI changes: NONE.
- Shouter/Odin/Hooker changes: NONE.
- Task selection/promotion/assignment: NONE.
- Baseline freeze: NONE.
- Full HV-12: NOT RUN.
- Independent authenticated Orville review: NOT ESTABLISHED.
- Phase 2: remains paused.

Owner adoption and all applicable task qualification gates remain required before implementation.
