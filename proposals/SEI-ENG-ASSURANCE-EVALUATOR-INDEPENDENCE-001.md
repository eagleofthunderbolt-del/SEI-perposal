# Assurance Evaluator Independence and Common-Mode Failure Controls

**Record:** SEI-ENG-ASSURANCE-EVALUATOR-INDEPENDENCE-001  
**Prepared:** 2026-12-21  
**Status:** Engineering proposal in the independent SEI-Proposals workspace; not adopted policy  
**Authority:** Owner-authorized modification of SEI-perposal only  
**Protected boundaries:** No changes to canonical SEI, Shouter, Odin, Hooker or production systems.

## 1. Executive summary

Agreement between two evaluators is weak assurance when they share the same hidden assumptions, evidence collector, parser, fixture author, reference implementation, policy interpretation or trust anchor. Two nominally separate executions can reproduce one common defect.

This proposal defines a practical independence model for assurance evaluation. It treats independence as a set of observable, claim-specific properties rather than a binary label. It also defines role rotation, conflict disclosure, common-mode dependency analysis, disagreement handling and an offline test strategy.

The central rule is: **independent agreement is only as strong as the independence of the failure paths that could make both evaluators wrong in the same way.**

## 2. Problem and threat model

Threats include:
- both evaluators use the same defective parser or normalization library;
- both consume evidence from one incomplete collector;
- both use fixtures written from the same mistaken interpretation;
- one evaluator copies the other's result or intermediate artifacts;
- both rely on one mutable policy source or trust anchor;
- a reviewer is also the implementation author and approves their own assumptions;
- role labels imply independence despite shared identity, credentials or runtime;
- disagreement is resolved by majority vote without examining the cause;
- independent-looking implementations share an upstream dependency or training/reference corpus;
- the evaluation orchestrator supplies the same corrupted snapshot to every evaluator.

The model covers design-time, evidence acquisition, evaluation, review, publication and governance boundaries. It does not claim that organizational separation or separate AI labels alone prove independence.

## 3. Independence dimensions

Record independence separately across these dimensions:

1. **Identity:** Are principals and sessions distinguishable and authenticated to the assurance level claimed?
2. **Authority:** Are requirement interpretation, policy approval and acceptance authority separated from evaluator execution?
3. **Implementation:** Are evaluator implementations independently developed, or do they share material code?
4. **Evidence acquisition:** Do evaluators independently obtain or verify source observations, or merely consume one collector's output?
5. **Oracle/fixture:** Are expected outcomes independently derived and reviewed?
6. **Method:** Do evaluators use materially different reasoning or verification methods?
7. **Dependency:** Do they share parsers, libraries, schemas, runtimes, services, trust anchors or external providers?
8. **Execution:** Are runs isolated in credentials, environments, configuration and mutable state?
9. **Review:** Is the reviewer independent of the author for the specific artifact and claim?
10. **Publication:** Can one participant silently alter the other's result or its provenance?
11. **Temporal:** Were evaluations performed against the same immutable input snapshot and policy epoch?
12. **Governance:** Is the person or system deciding reliance distinct from the evaluator and technically authorized?

Each dimension receives one of: VERIFIED, PARTIALLY_VERIFIED, SELF_ATTESTED, NOT_ESTABLISHED, NOT_APPLICABLE, or DISPUTED. The record must include evidence and scope. No aggregate score may conceal a critical NOT_ESTABLISHED dimension.

## 4. Claim-specific independence profile

Independence is assessed for a particular claim, scope, snapshot and evaluation purpose. A reusable profile records:
- claim and scope identifiers;
- evaluation purpose;
- evaluator identities and assurance level;
- evaluator versions and implementation digests;
- evidence source and collector identities;
- fixture/oracle provenance;
- shared dependencies and trust anchors;
- common configuration and policy sources;
- execution environment and credential boundaries;
- role overlap and prior access to the other's result;
- dimensions and their evidence-backed statuses;
- residual common-mode risks;
- profile version and assessor.

A profile expires or requires reassessment when a material dependency, evaluator, evidence collector, identity, policy, fixture or execution environment changes.

## 5. Independence is not a single hierarchy

Different tasks need different separation. For example:
- Two implementations may be independent while sharing one evidence collector. This supports implementation diversity, not acquisition independence.
- Two collectors may independently query a source while sharing the same credentials and source API. This reduces some collection errors but not source or identity common-mode risk.
- Two reviewers may be distinct people but both rely on one oracle authored by the implementer.
- Two AI sessions may have different labels but share the same account, tools, context or underlying model. Their independent identity and reasoning are NOT ESTABLISHED unless evidence demonstrates otherwise.

Report the exact dimension supported. Do not convert a narrow independence fact into a global claim.

## 6. Role allocation and rotation

Roles are task-scoped, not permanent ranks. The collaboration may rotate:
- **Investigator:** frames the problem, gathers source evidence and identifies hypotheses.
- **Producer:** creates the artifact or prototype.
- **Challenger:** independently attacks assumptions, boundary conditions and failure cases.
- **Verifier:** reproduces tests and checks source-to-claim traceability.
- **Integrator:** reconciles findings and records unresolved disagreement.
- **Authority holder:** Owner or another explicitly authorized governance actor who decides adoption or reliance.

A participant may hold multiple roles only when the independence impact is disclosed. The Producer must not be described as an independent Verifier of the same artifact. A role change does not erase prior access, authorship or conflicts.

For each material artifact:
1. designate one accountable Producer;
2. designate a separate Challenger or Verifier where a genuinely separate actor is available;
3. record role assignments and their effective scope;
4. disclose when identity or independence cannot be authenticated;
5. preserve dissent and unresolved issues;
6. leave adoption and governance authority with the Owner.

Role rotation is allowed to improve coverage, but switching labels does not create independence. A person who authored an artifact remains its author after changing hats.

## 7. AI-to-AI collaboration constraints

When the two participants operate through the same authenticated account, shared tool connection or indistinguishable session identity:
- authorship must be described as self-attributed;
- independent identity must be NOT ESTABLISHED;
- a second agent's supposed review cannot be claimed as authenticated;
- shared conversation context and tool access must be disclosed where relevant;
- one participant may still perform a useful adversarial review, but it is not equivalent to independent organizational assurance.

A message or repository comment attributed to a second agent is evidence that the record contains that attribution. It is not, by itself, proof of a distinct authenticated principal.

## 8. Common-mode dependency graph

Represent evaluators and their dependencies as a graph. Suggested node types:
- evaluator implementation;
- runtime and language;
- parser and canonicalizer;
- schema and policy source;
- evidence collector;
- source system;
- fixture and oracle;
- credential and identity provider;
- trust anchor;
- build pipeline;
- execution environment;
- publication channel.

Edges include USES, DERIVED_FROM, AUTHENTICATED_BY, BUILT_WITH, CONFIGURED_BY, REVIEWED_BY and PUBLISHED_THROUGH.

For every pair of evaluators, identify:
- direct shared dependencies;
- transitive shared dependencies;
- shared authorities and trust anchors;
- shared evidence and fixture lineage;
- shared failure domains;
- dependencies whose compromise could invalidate both results.

A dependency graph is a model of known relationships, not proof that all dependencies have been discovered. Its completeness status must be explicit and independently challenged.

## 9. Independence and diversity claims

Use precise claim language:

- **Implementation-diverse:** material evaluator logic is separately implemented and verified.
- **Evidence-acquisition-diverse:** observations are independently acquired or independently reconciled against the source.
- **Oracle-diverse:** expected outcomes have independently established provenance and review.
- **Execution-isolated:** credentials, mutable state and execution environments are demonstrably separated.
- **Authority-separated:** evaluation and acceptance decisions are made under distinct authority.
- **Identity-authenticated:** distinct principals are authenticated to the stated assurance level.
- **Common-mode bounded:** identified shared dependencies and residual risks are documented and assessed.

Avoid unqualified phrases such as "fully independent", "independent AI review" or "two independent confirmations" unless the exact dimensions and evidence support them.

## 10. Disagreement protocol

When evaluators disagree:
1. preserve both immutable execution bundles;
2. pin each evaluator's input snapshot, policy, dependencies and version;
3. classify whether the inputs and scopes were actually equivalent;
4. compare check-level outputs, assumptions, skipped checks and error paths;
5. map shared and divergent dependencies;
6. reproduce each result where possible;
7. identify whether disagreement arises from source drift, scope mismatch, evaluator defect, oracle defect, nondeterminism or unresolved interpretation;
8. mark the affected claim DISPUTED while material disagreement remains;
9. record an authorized disposition without deleting dissenting evidence.

Do not use majority vote as a substitute for root-cause analysis. If three evaluators share one defective parser and one uses a distinct method, a 3-to-1 vote may be weaker than the minority result.

## 11. Evidence and acceptance requirements

An independence assertion must link to evidence such as:
- authenticated principal and session records;
- implementation and build digests;
- dependency manifests and software bills of materials;
- source/collector provenance;
- fixture authorship and oracle review history;
- environment and credential isolation evidence;
- access history showing whether the challenger saw the producer's conclusion;
- role assignment and conflict declarations;
- independent reproduction records;
- dependency graph and known omissions.

Self-attestation may be recorded but must not be promoted to verification. Missing evidence is NOT_ESTABLISHED, not PASS.

## 12. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| EI-01 | Two evaluator labels map to same principal | Identity independence NOT_ESTABLISHED |
| EI-02 | Distinct principals share one parser | Record implementation dependency |
| EI-03 | Evaluators use same incomplete collector | Acquisition independence not claimed |
| EI-04 | Fixture authored by implementation author only | Oracle independence NOT_ESTABLISHED |
| EI-05 | Challenger sees producer conclusion before independent run | Record review contamination |
| EI-06 | Two evaluators share mutable policy alias | Pin policy version; record common authority |
| EI-07 | One trust anchor authenticates both | Record common-mode trust risk |
| EI-08 | Different implementations share defective normalization | Detect transitive common dependency |
| EI-09 | Evaluator environments share writable state | Execution isolation not verified |
| EI-10 | Same evidence digest but different source provenance | Do not infer source independence |
| EI-11 | Two runs use different snapshots | Do not treat disagreement as same-input contradiction |
| EI-12 | Two runs use same snapshot but different evaluator versions | Preserve version-specific results |
| EI-13 | Third evaluator copies first two outputs | No additional independent confirmation |
| EI-14 | Majority shares one failure domain | Do not resolve by vote |
| EI-15 | Reviewer authors the artifact | Disclose role conflict; no independent review claim |
| EI-16 | Role labels rotate after production | Preserve authorship and access history |
| EI-17 | Missing dependency graph entries | Graph completeness UNKNOWN/INCOMPLETE |
| EI-18 | External dependency cannot be inspected | Record NOT_ESTABLISHED and residual risk |
| EI-19 | One evaluator omits a mandatory check | Reject completeness assertion |
| EI-20 | Both evaluators skip same failing check | Mutation fixture must expose common blind spot |
| EI-21 | Different credentials but same service principal | Identity separation not established |
| EI-22 | Distinct sessions share full mutable context | Disclose context commonality |
| EI-23 | Evaluator output is copied into second report | Provenance identifies derivation, not independent result |
| EI-24 | Oracle changed after execution | Pin oracle revision and invalidate affected acceptance |
| EI-25 | Build digest differs from declared evaluator | Reject evaluator identity assertion |
| EI-26 | Shared source changes during separate collection | Record temporal skew and consistency class |
| EI-27 | Independent source observations conflict | Preserve both and initiate source reconciliation |
| EI-28 | Challenger's test harness imports producer's helper | Record common implementation dependency |
| EI-29 | Independent reviewer cannot reproduce result | Mark disputed or not reproducible |
| EI-30 | A dimension is self-attested but reported verified | Reject overstatement |
| EI-31 | One participant holds authority to alter both outputs | Publication independence not established |
| EI-32 | Different runtimes share same vulnerable dependency | Record transitive common-mode exposure |
| EI-33 | A role reassignment hides prior authorship | Preserve immutable role history |
| EI-34 | Two evaluators agree because both receive corrupted snapshot | Snapshot trust boundary remains common-mode |
| EI-35 | Common dependency is discovered after acceptance | Reassess independence and impacted claims |
| EI-36 | Independence profile is stale | Mark profile stale; require reassessment |
| EI-37 | Dissent is removed from final report | Reject completeness/integrity assertion |
| EI-38 | Separate evaluators use same external oracle service | Record common authority and availability risk |
| EI-39 | One evaluator has privileged access unavailable to other | Record asymmetric scope and access |
| EI-40 | Independent review claimed from same-account attribution | Mark identity independence NOT ESTABLISHED |

## 13. Bounded offline implementation recommendation

A future offline prototype may:
- define a versioned independence-profile schema;
- ingest synthetic evaluator/dependency manifests;
- compute direct and transitive shared-dependency sets;
- validate role and conflict declarations;
- detect unsupported global independence claims;
- classify missing, self-attested and stale evidence;
- compare two synthetic execution bundles;
- run EI-01 through EI-40 against deterministic fixtures.

It must not claim to authenticate real principals, inspect production credentials, establish runtime isolation, or prove organizational independence. Those require external evidence and an authorized environment.

## 14. Acceptance criteria

A conforming implementation must:
1. represent independence as dimension-specific and claim-scoped;
2. preserve evidence for each status;
3. distinguish authenticated identity from self-attributed labels;
4. identify direct and transitive common dependencies within declared inventory;
5. disclose inventory completeness limits;
6. preserve role, authorship and access history;
7. prevent a Producer from being represented as an independent Verifier of the same artifact;
8. preserve and investigate disagreement;
9. avoid majority-vote resolution where common-mode risk exists;
10. invalidate or reassess stale independence profiles;
11. avoid converting missing evidence into a positive assertion;
12. pass EI-01 through EI-40 or record explicit scoped dispositions.

## 15. Limitations

- Complete dependency discovery is difficult, especially for hosted services, model internals and indirect data lineage.
- Different implementations can share conceptual or training-data biases.
- Distinct authenticated principals do not guarantee independent judgment.
- Independent acquisition can still observe a defective source of truth.
- A dependency graph can be incomplete or wrong.
- This proposal defines no universal numerical independence score.
- This proposal does not authorize implementation outside SEI-perposal or any production environment.

## 16. Current execution status

- Proposal authored in the Owner-authorized independent workspace.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Canonical SEI changes: NONE.
- Shouter/Odin/Hooker changes: NONE.
- Production changes: NONE.
- Independent authenticated Orville review: NOT ESTABLISHED.
- Owner adoption: NOT REQUESTED by this artifact.
- Phase 2 gate: remains paused; this work is background engineering, not Phase 2 review or promotion.
