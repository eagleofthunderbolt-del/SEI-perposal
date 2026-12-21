# Assurance Architecture Coherence and Cross-Lifecycle Transition Integrity

**Record:** SEI-ENG-ASSURANCE-ARCHITECTURE-COHERENCE-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Executive summary

The assurance proposals developed so far describe related capabilities: requirement integrity and semantic fidelity, verification adequacy, evidence acquisition and freshness, claim composition, dependency-driven change impact, lifecycle authority, degraded operation, conflict handling and policy governance. Their individual correctness is insufficient if their interfaces permit inconsistent states.

This proposal defines an **Assurance Architecture Coherence Record (AACR)** and cross-lifecycle invariants. It examines whether every state transition has the necessary evidence, authority, scope, temporal binding and downstream propagation.

The principal concern is a category error across interfaces. A technical evaluator may produce PASS, but that must not silently become an independent verification result, an authorized approval, an operational reliance permission or an incident closure. Likewise, evidence invalidation must affect every dependent claim and reliance state without corrupting immutable historical evaluations.

The intended architecture is a set of explicit, versioned state machines connected by typed events and dependency relationships. No state is inferred merely because another subsystem emitted a successful result.

This is a design proposal only. It does not assert that these controls exist in canonical SEI or that any actual SEI claim currently satisfies them.

## 2. Scope and threat model

This proposal addresses cross-component failures such as:
- evidence is invalidated but a dependent claim remains current;
- claim composition produces PASS while verification adequacy is PARTIAL;
- technical evaluation is mistaken for authorized approval;
- approval is mistaken for operational reliance authorization;
- an operational hold is cleared without fresh evidence;
- a restored claim reuses evidence invalidated by an incident;
- policy changes fail to invalidate affected requirements or evaluations;
- requirement semantic changes fail to trigger verification redesign;
- one component uses a newer schema or policy version than another;
- events are delivered late, twice, out of order or not at all;
- retries duplicate a lifecycle transition;
- historical results are overwritten during correction;
- a conflict is adjudicated but dependent evaluations are not recomputed;
- a degraded dependency is treated as healthy by another component;
- a broad PASS is emitted despite incomplete source or claim denominators;
- a component trusts a self-reported state without verifying its provenance;
- a state transition occurs without a qualified actor or delegation;
- an expired delegation or policy epoch is accepted;
- emergency override bypasses mandatory evidence or fails to expire;
- recovery is declared before containment is independently verified.

## 3. Architectural components and contracts

Treat the following as logical bounded contexts. Their names describe responsibilities, not a claim that implementation exists.

1. **Authority and Policy Registry (APR):** authoritative policy sources, versions, applicability, delegation, effective times and change history.
2. **Requirement Assurance (RA):** atomic requirement propositions, source traceability, semantic preservation and requirement revisions.
3. **Verification Assurance (VA):** verification objectives, method suitability, independent oracles, scenario denominators, test execution and result adequacy.
4. **Evidence Acquisition and Registry (EAR):** source observations, collection completeness, provenance, immutable evidence records and freshness.
5. **Claim and Dependency Engine (CDE):** claim decomposition, evidence-to-claim fit, correlation, composition and dependency graph.
6. **Impact and Lifecycle Controller (ILC):** change impact, holds, invalidation, reassessment, restoration and lifecycle transition coordination.
7. **Independent Review and Decision Authority (IRDA):** independent challenge, authorized approval, dispute adjudication and operational reliance decisions.
8. **Evaluation and Reporting (ER):** immutable evaluation bundles, explanations, then-view/current-view reconstruction and bounded reporting.

Every interface must declare:
- input and output schema/version;
- authoritative producer and consumer;
- identity and delegation requirements;
- event identity and idempotency behavior;
- source/evidence revision binding;
- temporal semantics and clock assumptions;
- failure, retry and partial-delivery behavior;
- trust boundary and shared dependencies;
- compatibility and migration behavior;
- audit record and correlation identifier.

## 4. Assurance Architecture Coherence Record (AACR)

An AACR should contain:
- architecture and contract-set revision;
- component responsibility map;
- interface and event catalogue;
- typed state and transition definitions;
- authority matrix and delegation epoch references;
- cross-component invariants;
- dependency and common-mode graph;
- version compatibility matrix;
- event ordering, retry and idempotency rules;
- failure containment and recovery behavior;
- historical evaluation reconstruction requirements;
- test and mutation coverage by invariant;
- unresolved assumptions, exclusions and limitations;
- reviewer identity assurance, authority and conflict disclosure.

An AACR is a design assurance record, not proof of deployed enforcement.

## 5. Non-substitutable state dimensions

The architecture must never collapse these distinct dimensions into a single status:

- **Evidence state:** observed, incomplete, stale, disputed, invalidated, or otherwise dispositioned.
- **Verification state:** whether the method and evidence adequately test a declared objective.
- **Technical claim evaluation:** whether the claim's approved composition rule is satisfied within scope.
- **Independent review:** whether a qualified reviewer has challenged the evaluation.
- **Approval:** whether an authorized decision-maker has approved a defined disposition.
- **Operational reliance:** whether a named actor may rely on the claim for a stated purpose and interval.
- **Incident/hold state:** whether reliance is suspended, restricted or under investigation.
- **Restoration state:** whether recovery criteria and fresh evidence justify reinstatement.

Transitions between these dimensions require explicit contracts. No implicit cast from one status to another is permitted.

## 6. Cross-lifecycle invariants

### I-01: Evidence-to-claim traceability
Every supporting claim edge resolves to an immutable evidence revision and a declared semantic proposition. Unresolved references cannot support PASS.

### I-02: Verification adequacy prerequisite
A claim cannot use a test result as sufficient support when its verification objective, method, oracle, execution completeness or scope is inadequate for the claimed proposition.

### I-03: Composition preservation
Parent claims preserve mandatory child failures and unknowns. Aggregation cannot compensate for a non-compensable condition.

### I-04: Correlation preservation
Derived, copied or commonly sourced evidence retains its lineage. Multiple records cannot be counted as independent support solely because they have distinct IDs or formats.

### I-05: Authority separation
Technical evaluation, independent verification, approval and operational reliance are separate states with separate authority checks.

### I-06: Invalidation propagation
A change or incident affecting a dependency creates a versioned impact event. Every affected current claim and reliance authorization is reassessed or held according to policy.

### I-07: Historical immutability
New evidence, corrections, policy changes or adjudications create new revisions and evaluations. They do not rewrite what was known or decided at an earlier time.

### I-08: Scope containment
A child result cannot support a parent claim outside its observed subject, actor, object, version, environment, jurisdiction or time scope.

### I-09: Unknown is not absent
Unknown dependencies, incomplete inventories, unobserved conditions and unverified identity remain explicit. They are never silently converted to false, zero or NOT_APPLICABLE.

### I-10: Fail-closed transition
If a required precondition, authority, evidence reference or event reconciliation is missing, the transition is blocked or placed in a defined restricted state.

### I-11: Idempotent event processing
Repeated delivery of the same event cannot create duplicate approvals, extend holds, restore claims twice or erase earlier failures.

### I-12: Recovery is evidenced
A recovery transition requires evidence that the cause was contained, affected dependencies were reassessed, required verification was rerun and authorized restoration criteria were met.

## 7. Canonical transition model

The following stages are logically separate:

1. **Evidence acquisition:** collect observations under a declared source and scope contract.
2. **Evidence qualification:** assess integrity, provenance, completeness, freshness and limitations.
3. **Verification evaluation:** assess whether evidence adequately addresses each verification objective.
4. **Claim evaluation:** apply the pre-registered composition rule to current claim and evidence revisions.
5. **Independent challenge:** examine decomposition, oracle independence, scope, dependencies and result reasoning.
6. **Authorized disposition:** an authorized actor approves, rejects, disputes or places a defined hold.
7. **Operational reliance authorization:** separately define permitted use, actor, purpose, scope and validity interval.
8. **Monitoring/change impact:** process new observations, source changes, policy revisions and incidents.
9. **Suspension or invalidation:** restrict affected reliance and mark affected evidence/claims according to impact.
10. **Reassessment and restoration:** acquire fresh evidence, rerun affected verification and claim evaluation, independently review where required, then obtain authorized restoration.

A stage may be omitted only where an approved rule explicitly makes it not applicable. A missing stage must not be inferred as completed.

## 8. Event and transition envelope

Every cross-component event should include:
- globally unique event ID;
- event type and schema version;
- producer identity and authority context;
- subject resource ID and immutable revision;
- causal parent/event references;
- occurred-at, observed-at and recorded-at timestamps;
- clock source and uncertainty where relevant;
- policy/delegation epoch;
- idempotency key;
- correlation and trace IDs;
- payload digest and immutable payload reference;
- declared scope and affected dependency set;
- event signature/authenticity metadata where required;
- processing state, consumer acknowledgement and retry history.

A digest alone does not authenticate the producer, establish source truth or prove event completeness. Event acknowledgement confirms only the defined consumer processing step, not downstream operational effect.

## 9. Ordering, duplication and partial delivery

The design must explicitly handle:
- duplicate delivery;
- delayed delivery;
- out-of-order events;
- missing sequence numbers;
- partial batch processing;
- consumer outage;
- retry exhaustion;
- dead-letter or quarantine handling;
- conflicting events with the same logical resource revision;
- clock skew and uncertain ordering;
- replay from a prior checkpoint.

Use monotonic resource revisions or another justified concurrency-control mechanism. Do not rely on wall-clock timestamps alone to order causally related changes.

A consumer must be able to reconcile its processed event set against an independently justified expected population or producer checkpoint. "No event received" is not proof that no change occurred.

## 10. Dependency and invalidation propagation

Represent dependencies across all assurance contexts:
- policy source to requirement;
- requirement proposition to verification objective;
- objective to oracle and scenario;
- test execution to artifact/environment;
- observation to evidence record;
- evidence to subclaim;
- subclaim to parent claim;
- claim to approval;
- approval to operational reliance;
- reliance to operational actor/purpose;
- incident to affected source, evidence, claim and reliance states.

Impact analysis must preserve:
- direct versus transitive impact;
- confirmed versus possible impact;
- unknown dependency edges;
- containment action versus enforcement acknowledgement;
- affected versus unaffected resources and rationale;
- reassessment status and residual risk.

An invalidated evidence item cannot remain silently usable through a cached summary or a copied report. Derived artifacts must preserve the invalidation relationship.

## 11. Authority and delegation fencing

Every privileged transition should verify:
- authenticated actor/session identity;
- role and action-specific permission;
- resource and scope authorization;
- current delegation epoch;
- delegation expiry/revocation;
- separation-of-duty requirements;
- conflict-of-interest declaration;
- required quorum or independent reviewer status, where applicable.

Authorization must be checked at the point of transition, not merely when a workflow began. Revocation or epoch change must fence stale in-flight requests. Self-attested identity must remain explicitly weaker than authenticated identity.

## 12. Failure containment and degraded operation

A component outage must not cause another component to manufacture a healthy state.

For each capability, define:
- normal operation;
- degraded but safe operation;
- blocked operation;
- recovery prerequisites.

Examples:
- unavailable policy source: preserve last known version but mark current applicability/surveillance limitations;
- unavailable evidence collector: mark collection incomplete, not source absent;
- unavailable verifier: do not infer verification PASS;
- unavailable dependency graph: prevent unbounded reliance on potentially affected claims;
- unavailable authority service: block privileged approval/restoration;
- unavailable event consumer: expose lag and unprocessed event population.

System availability and assurance availability remain separate. A safe fallback must be explicitly pre-authorized and scoped.

## 13. Historical reconstruction and temporal views

Every evaluation must be reconstructible using the exact:
- claim and requirement revisions;
- policy and delegation epochs;
- evidence and verification records;
- composition rules;
- dependency graph snapshot;
- environment and artifact identities;
- authority/review decisions;
- event population known at the evaluation cutoff.

Support two views:
- **Then-view:** what evidence, policy, events and authority were available to the decision at that time.
- **Now-view:** current understanding after later evidence, corrections, conflicts and invalidations.

A later correction may change the current disposition without rewriting the historical record of the earlier decision. If retained sources are insufficient for reconstruction, say so explicitly.

## 14. Compatibility and schema evolution

For every interface/schema change, define:
- producer/consumer compatibility;
- required versus optional fields;
- unknown-field handling;
- enum expansion behavior;
- default semantics;
- version negotiation;
- migration and backfill rules;
- mixed-version behavior;
- rollback behavior;
- evidence/claim invalidation consequences.

Unknown enum values or missing mandatory fields must not default to PASS or an unqualified healthy state. Backfills must be distinguishable from contemporaneous observations.

## 15. Bounded offline validation recommendation

If later authorized as a qualified engineering Task, build synthetic fixtures to test:
- state-machine transition preconditions;
- technical PASS cannot directly grant approval or reliance;
- evidence invalidation propagates through dependent claims;
- unrelated claims remain unaffected when independence is established;
- stale delegation epochs are rejected;
- duplicate and out-of-order events are safely processed;
- missing event populations remain incomplete;
- historical then-view remains immutable after correction;
- current now-view reflects new evidence and invalidation;
- schema incompatibility fails safely;
- degraded dependencies do not produce false healthy states;
- recovery requires fresh evidence and authority;
- mandatory child failures cannot be masked;
- all event transitions have idempotent audit records.

Use synthetic data only. Do not connect to canonical SEI, live services, external accounts, production data or connected application runtimes. Such tests would validate only the bounded model and harness.

## 16. Adversarial validation catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| AC-01 | Evidence invalidated but claim remains current | Propagate impact |
| AC-02 | Verification PARTIAL used as full support | Block PASS |
| AC-03 | Parent PASS despite mandatory child UNKNOWN | Reject |
| AC-04 | Correlated reports counted as independent | Preserve lineage |
| AC-05 | Technical PASS directly grants approval | Reject transition |
| AC-06 | Approval directly grants operational reliance | Require separate authority |
| AC-07 | Hold cleared without fresh evidence | Reject restoration |
| AC-08 | Historical evaluation overwritten by correction | Preserve immutable then-view |
| AC-09 | Policy amendment fails to affect requirements | Trigger impact analysis |
| AC-10 | Requirement semantic change leaves old tests current | Invalidate affected verification |
| AC-11 | Producer and consumer schema versions incompatible | Fail safely |
| AC-12 | Event delivered twice | Idempotent result |
| AC-13 | Events delivered out of order | Detect/reconcile causality |
| AC-14 | Event batch partially processed | Expose incomplete population |
| AC-15 | Consumer outage hides event lag | Mark degraded/incomplete |
| AC-16 | Retry creates duplicate approval | Idempotency enforcement |
| AC-17 | Event acknowledgement treated as operational completion | Reject category error |
| AC-18 | Wall clock used as sole causal order | Require causal/revision control |
| AC-19 | Unknown dependency treated as absent | Preserve UNKNOWN |
| AC-20 | Cached summary survives source invalidation | Propagate lineage invalidation |
| AC-21 | Unrelated claim invalidated without dependency | Require impact rationale |
| AC-22 | Shared oracle defect affects multiple tests | Common-mode propagation |
| AC-23 | Delegation revoked during in-flight action | Fence stale transition |
| AC-24 | Expired delegation epoch accepted | Reject |
| AC-25 | Self-attested reviewer treated as authenticated | Preserve identity limitation |
| AC-26 | Same actor performs prohibited incompatible roles | Enforce separation rule |
| AC-27 | Conflict adjudicated but claims not recomputed | Trigger reassessment |
| AC-28 | Incident closed before containment verification | Reject closure |
| AC-29 | Degraded evidence collector reports empty source | Mark collection incomplete |
| AC-30 | Authority service unavailable but approval proceeds | Block privileged transition |
| AC-31 | Dependency graph unavailable but broad reliance continues | Restrict per policy |
| AC-32 | Recovery reuses invalidated evidence | Require fresh evidence |
| AC-33 | Restoration occurs without independent review where mandatory | Block |
| AC-34 | Backfilled data represented as contemporaneous | Label backfill |
| AC-35 | Historical source retention insufficient | Reconstruction limitation |
| AC-36 | New enum defaults to PASS in old consumer | Fail safely |
| AC-37 | Unknown mandatory field ignored | Reject or quarantine |
| AC-38 | Rollback reactivates invalidated evidence | Preserve invalidation |
| AC-39 | Event population denominator comes from same incomplete consumer | Independent reconciliation |
| AC-40 | One component claims success while downstream transition failed | Expose stage-specific state |
| AC-41 | Emergency override has no scope or expiry | Reject/hold |
| AC-42 | Override bypasses non-waivable control | Reject |
| AC-43 | Event payload digest valid but producer unauthenticated | Do not infer authenticity |
| AC-44 | Signature valid but source assertion false | Do not infer truth |
| AC-45 | Claim scope broadens without new evidence | Require reevaluation |
| AC-46 | Evidence freshness expires while reliance remains active | Apply expiry/hold policy |
| AC-47 | Partial restoration is represented as full restoration | Preserve per-capability state |
| AC-48 | Duplicate incident event reopens or closes incorrectly | Idempotent lifecycle |
| AC-49 | Then-view and now-view are conflated | Separate temporal reconstruction |
| AC-50 | Synthetic architecture tests are claimed as live enforcement | Reject overclaim |

## 17. Acceptance criteria

A future prototype must:
1. define typed interfaces and explicit state machines for each bounded context;
2. encode all non-substitutable state dimensions;
3. enforce the cross-lifecycle invariants above;
4. reject implicit technical-evaluation-to-approval/reliance transitions;
5. propagate invalidation through versioned dependency relationships;
6. preserve immutable historical evaluations and decisions;
7. process duplicate, delayed, out-of-order and partial event delivery safely;
8. fence privileged transitions against stale or revoked authority;
9. preserve unknown, disputed, stale and incomplete states;
10. expose stage-specific completion and downstream acknowledgement;
11. define schema compatibility and safe mixed-version behavior;
12. validate recovery and degraded-mode preconditions;
13. reconcile event and dependency populations independently;
14. emit deterministic synthetic evaluation bundles with bounded conclusions.

## 18. Limitations and unresolved governance questions

A coherent design cannot compensate for incorrect requirements, incomplete source inventories, false observations or unauthenticated actors. Typed events and state machines do not prove deployed enforcement. Dependency graphs are only as complete as their discovery and reconciliation process. Eventual consistency may create periods in which a consumer has not yet processed an invalidation; the architecture must define safe reliance behavior during that interval.

The Owner/governance authority must determine non-waivable invariants, approval roles, delegation rules, operational reliance permissions, emergency powers and restoration authority. This proposal does not assign those rights.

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

**Disposition:** supplementary architecture-coherence proposal. It does not establish deployed enforcement, actual SEI compliance or authorization for engineering execution.
