# Assurance Change-Impact Analysis and Dependency-Aware Reassessment 001

**Record:** SEI-ENG-ASSURANCE-CHANGE-IMPACT-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** Assurance claim composition, dependency graph, failure containment, lifecycle authority, claim evolution, evidence acquisition, chain of custody and retention proposals  
**Repository boundary:** Independent SEI-Proposals only. Canonical SEI remains untouched.

## 1. Problem and objective

An assurance claim depends on a network of requirements, system components, enforcement points, observations, evidence, evaluators, decisions and authorizations. A change to one node may affect many downstream claims. A naive system either fails to propagate material changes or invalidates everything, including unrelated claims.

This proposal defines a conservative and explainable change-impact process. It identifies affected assurance objects, classifies impact, determines reassessment scope, preserves historical results and prevents stale reliance. It connects the assurance dependency graph with claim evolution, failure containment and lifecycle authority.

The objective is not to automate governance judgment. It is to make technical consequences visible, bounded and reproducible, while leaving authority and adoption with the appropriate Owner.

## 2. Core distinctions

Keep these concepts distinct:

- Change event: newly observed or authorized change to an input, system, evidence item, dependency, evaluator, policy or authority.
- Affected object: object directly changed or dependent on a changed object.
- Impact candidate: object that may be affected but whose dependency or consequence is not yet established.
- Confirmed impact: demonstrated effect on a defined claim dimension.
- Impact assessment: versioned analysis of the change and downstream consequences.
- Reassessment: new evaluation of an affected claim under specified inputs.
- Containment: bounded restriction on reliance or processing while impact is unresolved.
- Invalidation: disposition that a prior result no longer supports specified current use.
- Historical preservation: retention of the old evaluation and decision as immutable history.
- Reinstatement: new authorized transition after remediation and reassessment.

A changed dependency does not automatically mean every dependent claim is false. It means the previous support relation must be re-examined. Conversely, an incomplete dependency graph cannot justify a claim that no other claims are affected.

## 3. Design principles

1. Preserve history: never overwrite prior evaluations, decisions or dependency snapshots.
2. Version all inputs: every impact analysis binds to exact source, graph, policy, evaluator and inventory revisions.
3. Fail visibly on unknown dependencies: incomplete discovery yields UNKNOWN or INCOMPLETE, not an empty impact set.
4. Separate dimensions: correctness, completeness, freshness, authenticity, provenance, scope, reproducibility, confidentiality, availability and authority can be affected differently.
5. Contain narrowly: restrict the smallest justified scope, but do not under-contain a demonstrated common dependency or trust-anchor compromise.
6. No automatic approval: impact tooling may recommend actions, never grant Owner or operational authority.
7. No silent graph edits: added, removed or reclassified dependencies are versioned events with rationale and provenance.
8. Preserve unaffected claims: record why an adjacent claim is unaffected, including the graph and evidence used.
9. Account for uncertainty: distinguish confirmed, plausible, unknown and disproven impact.
10. Reconcile independently: impact completeness cannot be proven solely by traversing the same graph whose completeness is in question.
11. Avoid confidence laundering: a successful impact-analysis run is not proof that all dependencies were discovered.
12. Respect temporal semantics: determine whether the change existed before, during or after the evaluation and authorization interval.

## 4. Change-event model

A change event should contain:
- immutable event ID and event type;
- subject object ID and revision;
- prior and new revision references, if available;
- source of change and provenance;
- observed time, effective time and clock uncertainty;
- actor/principal identity and assurance level;
- authority/policy basis where the change is normative or operational;
- scope, environment and tenant affected;
- event authenticity and integrity assessment;
- detection method and collection limitations;
- known related changes and incident references;
- initial impact classification;
- status: observed, verified, disputed, rejected or unknown.

Do not infer effective time from detection time. A vulnerability discovered today may have existed for months. A policy approved today may take effect later. Preserve both facts.

## 5. Change taxonomy

Classify changes across at least five families:

**Requirements and governance**
- requirement added, amended, withdrawn or superseded;
- authority or adoption status changed;
- policy version, exception or interpretation changed;
- decision-maker authority granted, suspended or revoked;
- operational purpose or permitted reliance scope changed.

**System and enforcement**
- source code, build, dependency or configuration changed;
- entry point, API, adapter, job or storage path added or removed;
- authorization policy, principal mapping or epoch changed;
- enforcement point deployed, bypassed, degraded or retired;
- runtime, platform, network or deployment identity changed.

**Evidence and provenance**
- new evidence, correction, contradiction or withdrawal;
- custody gap, transfer failure, signature/key compromise;
- source identity or collector trust changed;
- evidence expired, deleted, archived or became unavailable;
- evidence transformation, redaction or digest algorithm changed.

**Evaluation and reporting**
- evaluator, schema, ruleset or fixture changed;
- evaluator defect discovered;
- test oracle or requirement interpretation changed;
- report serializer or status projection changed;
- reproducibility dependency unavailable.

**Dependency and discovery**
- new edge discovered;
- edge removed, reclassified or found incorrect;
- inventory perimeter changed;
- previously unknown common-mode dependency identified;
- dependency graph found stale, incomplete or contradictory.

One event may belong to multiple families. Preserve the original event and attach multiple impact assessments rather than duplicating or mutating it.

## 6. Dependency graph requirements

A graph used for impact analysis should distinguish:
- logical object identity from immutable revision;
- direct dependency from transitive reachability;
- support edges from provenance, containment, contradiction and supersession edges;
- mandatory dependencies from optional/contextual dependencies;
- AND, OR, threshold and conditional composition;
- shared infrastructure and common-mode dependencies;
- time-bounded relationships;
- known, inferred and unverified edges;
- graph discovery source and completeness limitations.

Every edge should have an immutable ID/revision, source and target object/revision, relation type, direction, semantics, validity interval, discovery source, supporting evidence, identity assurance and review history.

Graph traversal must respect edge semantics. A provenance edge may affect authenticity or reproducibility without directly invalidating correctness. A contradiction edge may force a dispute. A mandatory dependency may propagate a failed gate. A supersession edge changes current selection but does not erase historical lineage.

## 7. Impact propagation process

1. Register the change and preserve the immutable source event.
2. Pin the analysis basis: graph revision, inventory revision, ruleset, policy versions and source snapshot.
3. Classify the changed object, revision, scope, time interval and change family.
4. Discover direct dependents using typed graph edges and independent inventories.
5. Traverse transitive dependencies only where relation semantics permit propagation.
6. Recalculate composition, mandatory gates, alternatives, thresholds, conditional branches and common-mode correlation.
7. Assess dimensions separately: correctness, coverage, freshness, provenance, authenticity, scope, reproducibility, availability, confidentiality and authority.
8. Assess temporal overlap between the change and historical evaluations or active reliance intervals.
9. Identify graph gaps by comparing traversal results with independent discovery sources.
10. Recommend the narrowest justified containment boundary.
11. Create reassessment work items with pinned claim revisions, required evidence and acceptance criteria.
12. Obtain authorized disposition for reliance suspension, invalidation, exception or restoration.
13. Verify enforcement execution and record each enforcement point's acknowledgement.
14. Close with residual risks, unknown dependencies and follow-up obligations.

The output must include traversed paths and the rule used at each propagation step. A flat list of affected claims is insufficient for independent review.

## 8. Impact classification

For each object and assurance dimension, use:

- CONFIRMED: evidence demonstrates a material effect.
- PLAUSIBLE: a credible dependency or causal path exists, but effect is not yet demonstrated.
- UNKNOWN: discovery, provenance, timing or graph completeness is insufficient.
- NO_IDENTIFIED_IMPACT: assessed sources show no applicable path within the declared perimeter.
- DISPUTED: credible assessments conflict.
- NOT_ASSESSED: no assessment has been performed.

NO_IDENTIFIED_IMPACT is not proof of no impact. It must include the assessed perimeter, graph and inventory revisions, plus blind spots.

Avoid a single scalar severity score. If prioritization is needed, preserve independent dimensions such as consequence, exposure, confidence, scope, urgency and reversibility. Mandatory gates cannot be compensated by a favorable average.

## 9. Containment and reliance handling

Impact analysis may recommend but cannot independently authorize containment. An authorized containment record should define:
- affected claim/revision and reliance authorization;
- scope, purpose and enforcement points;
- reason and supporting impact assessment;
- start time and expiry/review trigger;
- permitted and prohibited operations;
- fail-closed behavior and exceptions;
- affected downstream claims and dependent workflows;
- enforcement acknowledgements and verification evidence;
- release authority and restoration criteria.

Suggested states: NOT_REQUIRED, PROPOSED, AUTHORIZATION_PENDING, AUTHORIZED, PROPAGATING, ENFORCED, PARTIALLY_ENFORCED, FAILED, EXPIRED, RELEASE_PENDING, RELEASED and UNKNOWN.

A control-plane decision is not proof that every enforcement point applied it. Partial enforcement must be reported per point. Where an affected point cannot be verified, do not claim global containment.

## 10. Reassessment planning

Each reassessment work item should specify:
- claim ID and immutable claim revision;
- prior evaluation and decision references;
- change event and impact assessment;
- impacted dimensions and affected dependency paths;
- exact new inputs required;
- required evaluator/ruleset and version;
- independent review requirements;
- known-outcome or mutation tests where relevant;
- acceptance criteria and mandatory gates;
- reliance state pending reassessment;
- accountable producer and independent checker, if assigned under applicable workflow;
- authority required for disposition;
- completion evidence and residual limitations.

Do not create a new task, assign a participant or promote a candidate merely because impact analysis identifies work. Those transitions remain governed by the approved workflow and Owner authority.

## 11. Independent completeness checks

The impact process must not assume its graph is complete. Compare the graph against independent sources, as applicable:
- source and build manifests;
- static call/dependency analysis;
- public interface and entry-point inventory;
- authorization and storage-access call graphs;
- deployment/configuration inventory;
- background jobs, event subscriptions and scheduled tasks;
- runtime telemetry and observed access paths;
- evidence and report lineage;
- policy/requirement traceability maps;
- external integration and recipient inventories.

Each source has blind spots. Runtime telemetry may miss dormant paths; static analysis may miss dynamic dispatch; deployment inventories may omit external host adapters. Record disagreements and unobserved areas. A complete traversal of an incomplete graph remains incomplete.

## 12. Immutable impact bundle

An impact bundle should contain:
- change-event reference and verified source material;
- graph and independent inventory revisions;
- analysis ruleset and tool/build identities;
- scope and temporal boundaries;
- direct and transitive paths;
- per-object/per-dimension classifications;
- composition and common-mode analysis;
- graph completeness assessment and reconciliation differences;
- containment recommendation and authorized decision, if any;
- reassessment work items;
- unaffected-object rationale;
- contradictions, exclusions and unknowns;
- raw output, canonical serialization and digest;
- reproducibility instructions;
- reviewer/disposition records and identity assurance.

The bundle must distinguish generated analysis from human or governance decisions. Its digest protects byte integrity only; it does not prove the source event or impact conclusions are true.

## 13. Failure and uncertainty semantics

Fail visibly when:
- graph snapshot cannot be pinned;
- graph contains cycles in a relation requiring acyclic justification;
- source event provenance is disputed;
- independent inventories disagree;
- an object revision cannot be resolved;
- evaluator or ruleset version is missing;
- composition semantics are undefined;
- time intervals cannot be ordered reliably;
- containment acknowledgement is missing;
- an external enforcement point is unobservable.

Use BLOCKED, PARTIAL, UNKNOWN or DISPUTED as appropriate. Never silently substitute latest revisions, omit unreachable nodes or treat a failed query as an empty result.

## 14. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| CI-01 | Direct mandatory dependency changes | Propagate impact to dependent claim dimension |
| CI-02 | Optional dependency changes | Recompute only relevant branch; preserve other support |
| CI-03 | Shared trust anchor compromised | Expand impact to all dependent trust paths |
| CI-04 | Provenance edge changes but content unchanged | Affect provenance/authenticity, not automatically correctness |
| CI-05 | Contradiction edge added | Mark affected claim disputed or reassessment-required |
| CI-06 | Dependency graph is stale | Mark impact completeness UNKNOWN |
| CI-07 | New entry point exists outside graph | Independent inventory detects gap |
| CI-08 | Failed dependency removed from graph | Preserve graph history and flag unexplained removal |
| CI-09 | Two alternative supports share common-mode source | Do not treat alternatives as independent |
| CI-10 | Threshold composition loses one input | Recompute threshold and mandatory gates |
| CI-11 | Alternative remains but mandatory premise fails | Claim remains unsupported or blocked |
| CI-12 | Change effective time predates detection | Reassess overlapping historical interval |
| CI-13 | Change approved now but effective later | Do not invalidate earlier interval prematurely |
| CI-14 | Clock uncertainty overlaps event ordering | Preserve ambiguous ordering |
| CI-15 | Evaluator defect found | Preserve prior result; run new evaluator version |
| CI-16 | Policy authority revoked | Reassess decisions and reliance |
| CI-17 | Requirement superseded | Preserve old claim history; assess current revision |
| CI-18 | Evidence expires | Affect freshness/reproducibility as specified |
| CI-19 | Evidence deleted but digest remains | Do not claim source reconstructability |
| CI-20 | Custody fork affects one evidence branch | Propagate through that branch, considering shared dependencies |
| CI-21 | Impact engine query times out | UNKNOWN/BLOCKED, not empty impact set |
| CI-22 | Graph edge has no provenance | Treat edge as unverified |
| CI-23 | One enforcement point does not acknowledge containment | PARTIALLY_ENFORCED or FAILED |
| CI-24 | Containment authorized but not deployed | Do not report ENFORCED |
| CI-25 | One dependent claim is disputed | Preserve dispute; do not auto-resolve by timestamp |
| CI-26 | Unrelated claim shares no path in declared complete perimeter | Preserve with recorded no-impact basis |
| CI-27 | Declared perimeter omits external host adapter | Global no-impact claim prohibited |
| CI-28 | Traversal treats provenance edge as mandatory support | Detect relation-semantics error |
| CI-29 | Duplicate change event replayed | Idempotent event handling |
| CI-30 | Change event later withdrawn | Append withdrawal/correction and reassess |
| CI-31 | Impact ruleset changes | Preserve old bundle and generate a new analysis |
| CI-32 | New dependency discovered after closure | Reopen analysis and preserve prior closure snapshot |
| CI-33 | Reassessment uses floating/latest evidence | Reject non-pinned input |
| CI-34 | Containment release lacks authorized approval | Keep containment active or status unknown |
| CI-35 | Restoration occurs without fresh evaluation | Reject restoration |
| CI-36 | No-impact conclusion omits graph blind spots | Fail completeness assertion |
| CI-37 | Change affects confidentiality but not correctness | Preserve dimension-specific result |
| CI-38 | Change affects one deployment environment | Do not generalize to other environments |
| CI-39 | Affected claim reused for a new purpose | Require purpose-bound reliance assessment |
| CI-40 | Bundle digest matches but source event is unauthenticated | Integrity PASS does not upgrade source authenticity |

## 15. Bounded offline v0.1 recommendation

Do not implement production change monitoring, automated containment or operational reassessment in bounded offline DSA v0.1.

A future fixture-only prototype may:
- validate versioned change-event schemas;
- traverse synthetic typed dependency graphs;
- implement deterministic propagation for a small declared relation set;
- evaluate fixture composition rules and mandatory gates;
- classify impact separately by assurance dimension;
- compare graph traversal with independent synthetic inventories;
- detect missing, orphaned, cyclic and unprovenanced edges;
- generate immutable impact bundles;
- model containment state transitions without contacting real enforcement points;
- create fixture reassessment plans;
- execute CI-01 through CI-40 using synthetic objects and events.

It must not monitor production systems, access real user evidence, suspend live authorization, create workflow tasks, change canonical SEI or claim production discovery completeness. Fixture results establish only the tested reference behavior.

## 16. Acceptance criteria

A future implementation must demonstrate:
1. Change events are immutable, versioned and temporally qualified.
2. Impact analyses pin graph, inventory, evaluator, policy and source revisions.
3. Typed edge semantics govern propagation.
4. Composition operators and mandatory gates are recalculated correctly.
5. Impact is classified independently across relevant assurance dimensions.
6. Historical evaluations remain immutable.
7. Unknown graph completeness prevents global no-impact assertions.
8. Independent inventories detect deliberately omitted dependencies in fixtures.
9. Common-mode dependencies and trust-anchor blast radius are represented.
10. Containment decisions are separate from enforcement acknowledgements.
11. Partial enforcement is visible per enforcement point.
12. Reassessment work items bind to exact claims, changes and required inputs.
13. Unaffected claims retain explicit rationale.
14. Change withdrawal, correction and late dependency discovery preserve history.
15. Tests CI-01 through CI-40 pass or receive explicit scoped dispositions.
16. No fixture result is represented as production assurance, monitoring or authorization.

## 17. Limitations and unresolved questions

- No dependency discovery method proves global completeness by itself.
- External host adapters and third-party services may be outside repository visibility.
- Causal impact can be difficult to distinguish from temporal correlation.
- Some changes affect operational risk without changing a technical claim's truth value.
- Containment latency and distributed enforcement guarantees depend on each integration.
- Impact rules require alignment with adopted SEI governance and workflow.
- This proposal does not set universal severity thresholds, service-level objectives or automatic suspension policy.

## 18. Authorization and current status

This is independent background engineering work. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment, operational containment order or pilot approval.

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

Owner adoption, applicable governance decisions and task qualification gates remain required before implementation.
