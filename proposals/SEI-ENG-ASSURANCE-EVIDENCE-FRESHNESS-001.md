# Evidence Freshness and Continuous Validity Assurance

**Record:** SEI-ENG-ASSURANCE-EVIDENCE-FRESHNESS-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Related:** SEI-ENG-ASSURANCE-CLAIM-EVOLUTION-001; SEI-ENG-ASSURANCE-CHANGE-IMPACT-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-EVIDENCE-ACQUISITION-001; SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001; SEI-ENG-ASSURANCE-LIFECYCLE-AUTHORITY-001; SEI-ENG-ASSURANCE-ENVIRONMENT-EQUIVALENCE-001  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or production changes.

## 1. Executive summary

Evidence can be authentic, intact and correctly evaluated at one point in time yet no longer support a claim later. Dependencies change, credentials expire, policies are revised, environments drift, sources are corrected, monitoring stops, and the conditions under which an observation was made cease to hold.

This proposal defines an **Evidence Freshness and Validity Record (EFVR)** and a claim-specific freshness model. It separates:
- evidence integrity from evidence currency;
- observation time from source-valid time and ingestion time;
- scheduled re-checks from continuous observation;
- evidence expiration from detected invalidation;
- evidence freshness from claim validity;
- stale evidence from evidence that was never adequate;
- current operational reliance from historical evaluation.

The core rule is:

**A freshness window is a policy about how long evidence may be relied upon under stated assumptions. It is not proof that the underlying fact remained true during that window.**

A system must not claim continuous assurance merely because it runs periodic checks. It must state its observation coverage, detection latency, blind intervals, feed completeness and the conditions under which a claim is considered current.

This is a proposal only. No live SEI evidence feed, continuous monitor or freshness enforcement is asserted to exist.

## 2. Problem statement

Evidence may lose relevance for several distinct reasons:
- the observed subject changes;
- the source of truth changes or corrects its record;
- the evidence collection method or evaluator changes;
- a dependency or trust anchor is compromised;
- a policy or requirement changes;
- the environment differs from the evaluated snapshot;
- the evidence exceeds an authorized age limit;
- a required observation feed stops or becomes incomplete;
- a clock, timestamp or ordering assumption fails;
- a previously unknown common dependency is discovered;
- the claim's scope or intended use changes.

A timestamp alone cannot resolve these conditions. Recent evidence may be wrong or incomplete. Old evidence may remain valid for a stable, immutable fact. A "green" dashboard can be stale if its collection pipeline is broken.

## 3. Definitions and temporal model

- **Observed-at:** time the collector or evaluator made the observation.
- **Source-valid-time:** interval during which the source asserts the observed fact applied.
- **Recorded-at:** time the observation was durably recorded in the evidence system.
- **Ingested-at:** time the observation entered the assurance pipeline.
- **Evaluated-at:** time the evidence was evaluated against a claim.
- **Effective-from / effective-until:** policy or configuration interval declared by its authoritative source.
- **Freshness limit:** maximum permitted age or observation gap for a specified claim/evidence class.
- **Freshness state:** current assessment of evidence currency and observability.
- **Detection latency:** interval between a relevant change occurring and the assurance system detecting or recording it.
- **Blind interval:** period during which a relevant change could occur without being observed.
- **Freshness lease:** bounded permission to rely on evidence until a defined time or invalidation event, whichever comes first.
- **Invalidation event:** a recorded event that makes evidence or a dependent claim unsuitable for current reliance.
- **Continuous observation:** a declared collection arrangement with defined coverage, failure detection, latency and blind spots. It does not imply zero-latency or omniscient observation.
- **Historical validity:** whether evidence supported a claim at a past evaluation time.
- **Current validity:** whether evidence presently supports reliance under current scope, policy and observed conditions.

Temporal facts must not be collapsed into a single timestamp. Where source clocks or ordering are uncertain, record the uncertainty and avoid false precision.

## 4. Evidence Freshness and Validity Record (EFVR)

Each EFVR is immutable and bound to a specific evidence item, claim revision, scope and evaluation context.

Required fields:
- EFVR identifier and schema version;
- evidence ID, immutable digest and evidence type;
- source identity, source authority and provenance;
- subject and scope identifiers;
- claim ID and immutable claim revision;
- collection method and collector version;
- observed-at, source-valid-time, recorded-at and ingested-at where available;
- source clock, timestamp precision and clock-confidence metadata;
- source revision/sequence number or cursor, if available;
- freshness policy ID and version;
- maximum age, maximum observation gap and detection-latency objective;
- last successful observation and last failed/missed observation;
- feed health and population/pagination completeness;
- known dependencies and trust anchors;
- change events and invalidation links;
- freshness state, rationale and evaluator version;
- next required observation or expiry boundary;
- explicit blind spots, exclusions and residual assumptions.

A missing timestamp is UNKNOWN, not implicitly current. An untrusted timestamp must not be treated as authoritative.

## 5. Freshness states

Use explicit, non-collapsing states:

- **CURRENT_WITHIN_POLICY:** required evidence is within its approved freshness bounds and no known invalidation event applies.
- **CURRENT_WITH_LIMITATIONS:** evidence meets bounded requirements but has disclosed observation gaps or constraints accepted by the applicable policy.
- **STALE:** freshness limit or observation-gap limit exceeded.
- **INVALIDATED:** a known event or authoritative correction makes the evidence unsuitable for the bound claim.
- **UNOBSERVED:** required observation did not occur or no current observation is available.
- **FEED_DEGRADED:** collection or delivery pipeline is unhealthy, incomplete or untrustworthy.
- **UNKNOWN:** available information cannot establish the freshness state.
- **DISPUTED:** credible conflicting evidence or source assertions exist.
- **NOT_APPLICABLE:** freshness is not meaningful for the evidence/claim under a documented rationale.
- **NOT_ASSESSED:** no freshness evaluation has been performed.

These states are not severity scores. Do not rank or average them into a single numeric score.

## 6. Freshness is claim-specific

A universal TTL is inappropriate.

Examples:
- An immutable source commit identity may remain stable indefinitely, while its claim relevance may change when requirements or scope change.
- A dependency vulnerability assessment may require frequent refresh because advisories and exploit knowledge evolve.
- An access-control claim may require immediate invalidation on policy, identity, role or trust-anchor changes.
- A certificate validity claim is bounded by expiry and revocation evidence.
- A production health claim may require short observation gaps and a defined monitor coverage contract.
- A one-time historical event may not need periodic re-observation, but may be affected by source correction or provenance disputes.
- A backup recoverability claim requires a recent successful restore exercise, not merely a current backup inventory.

Freshness policies must identify:
1. the claim classes they govern;
2. evidence classes and dependencies;
3. maximum age and observation gap;
4. change events that cause immediate invalidation;
5. permitted latency and blind interval;
6. required feed completeness and health;
7. exceptions and who may authorize them;
8. the consequence of stale or unknown evidence.

## 7. Scheduled checks versus continuous observation

### 7.1 Scheduled checks
A scheduled check establishes an observation at a point or interval. Between checks, the system may not know whether a relevant change occurred.

Report:
- schedule and actual execution times;
- missed, delayed and overlapping runs;
- coverage duration and sampled population;
- maximum possible blind interval;
- source completeness and pagination status;
- detection latency under observed conditions.

A daily check does not prove that no change occurred during the intervening day.

### 7.2 Event-driven observation
Event-driven feeds can reduce detection latency but depend on:
- source event completeness;
- ordering and replay semantics;
- delivery guarantees;
- cursor durability;
- subscription health;
- event authenticity;
- reconciliation with authoritative source state.

A successful webhook receipt does not prove no event was dropped.

### 7.3 Continuous monitoring
Use the term only when the system has explicit evidence for:
- monitored population and scope;
- collection cadence or event coverage;
- source and transport health;
- gap detection and cursor reconciliation;
- bounded detection latency;
- failure alerting and recovery;
- independent reconciliation where feasible.

Even then, phrase the claim as "observed within the declared monitoring contract" rather than "always true."

## 8. Freshness leases and operational reliance

A freshness lease is a bounded reliance authorization, not a truth guarantee.

It should bind:
- claim revision and intended operation;
- exact evidence and snapshot IDs;
- policy version;
- issue time and expiry time;
- invalidation triggers;
- issuer/authority and decision provenance;
- permitted reliance scope;
- required revalidation conditions.

The lease expires at the earliest of:
- its declared expiry;
- a material change event;
- a source correction or revocation;
- a feed completeness/health failure that defeats the assurance basis;
- a scope, policy or claim revision change;
- discovery that a mandatory dependency was omitted.

No renewal should occur merely because a scheduled job ran. Renewal requires successful evidence acquisition, completeness checks and evaluation against the current claim and policy.

## 9. Invalidation and propagation

A change event must be evaluated against the dependency graph and claim scope.

Examples:
- source correction invalidates evidence derived from the corrected version;
- trust-anchor revocation invalidates dependent provenance and identity claims;
- a new requirement revision triggers reassessment of claims that rely on the old requirement;
- a monitor outage may invalidate current operational reliance while preserving historical evaluation;
- a dependency update may invalidate compatibility/security evidence but not unrelated immutable source identity;
- a collector defect may invalidate evidence collected by affected collector versions;
- discovery of a common-mode source may downgrade apparent corroboration.

Propagation must be selective. Preserve unaffected historical records and claims. Do not globally invalidate everything without dependency rationale, and do not leave affected claims current because an invalidation event was not linked.

## 10. Feed health and completeness

Freshness depends on whether the observation mechanism itself is trustworthy.

Track:
- expected source population;
- observed population;
- missing and inaccessible sources;
- event sequence/cursor continuity;
- pagination and truncation;
- duplicate and out-of-order events;
- retries and dead-letter queues;
- collector and evaluator version;
- source authentication and authorization;
- clock and timestamp quality;
- transport outage intervals;
- reconciliation results.

A healthy collector process is not proof of complete source coverage. A green feed status must not conceal unknown population denominators or missing pages.

When feed health is degraded, dependent current claims should be downgraded according to predeclared policy. Do not silently extend leases through an unobserved outage.

## 11. Time, ordering and clock integrity

Time-related hazards include:
- clock skew and drift;
- timezone and daylight-saving interpretation;
- timestamp precision loss;
- source clocks controlled by the subject being assessed;
- delayed ingestion;
- replayed or backdated events;
- non-monotonic timestamps;
- ambiguous event ordering;
- leap-second and clock-step behavior.

Use source sequence numbers, signed timestamps or trusted time services where appropriate, but state their limitations. Do not infer event ordering from timestamps whose clock quality is unknown.

Where ordering cannot be established, represent a partial order or uncertainty interval rather than inventing a total order.

## 12. Historical evaluation versus current status

Maintain separate records for:
- what evidence was available at evaluation time;
- what the evaluator concluded then;
- what decision or reliance authorization was made then;
- what changes were learned later;
- what the current status is now.

A later invalidation does not erase the fact that a historical evaluation occurred. Nor does a past PASS imply current validity.

Reports must offer distinct views:
- **Then-view:** reconstruction using only information available at the historical evaluation time.
- **Now-view:** current claim status after applying later observations, corrections, drift and invalidations.

If the system cannot reconstruct the historical information boundary, disclose that limitation.

## 13. Exceptions and extensions

Exceptions must be explicit, bounded and attributable.

Required fields:
- exception ID and authority;
- affected claim/evidence/scope;
- reason and risk rationale;
- exact freshness limit being waived;
- compensating controls;
- start and expiry;
- review cadence;
- revocation triggers;
- approval and conflict-of-interest disclosure.

An exception must not change the evidence state from STALE to CURRENT. It may authorize a separately labeled, time-bounded risk acceptance while preserving the underlying stale state.

No self-approval where the governing policy requires independent authorization.

## 14. Bounded offline validation recommendation

If later selected as an authorized engineering Task, a deterministic offline prototype may:
- validate EFVR schema and temporal fields;
- evaluate synthetic freshness policies;
- simulate age, gap, missed-check and delayed-ingestion conditions;
- process ordered, duplicated, missing and out-of-order change events;
- detect cursor gaps and incomplete source populations in fixtures;
- propagate invalidation over a fixture dependency graph;
- distinguish historical evaluation from current status;
- enforce freshness lease expiry and immediate invalidation;
- preserve stale evidence when an exception is granted;
- produce deterministic then-view and now-view reports.

It must not:
- claim live continuous monitoring;
- access production credentials or secret values;
- claim source feed completeness without an independent denominator;
- infer absence of changes from absence of events;
- automatically renew reliance through feed outages;
- mutate production claims, policies or systems;
- execute arbitrary commands supplied by evidence manifests.

## 15. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| EF-01 | Evidence timestamp is recent but source revision is revoked | INVALIDATED |
| EF-02 | Old evidence supports immutable commit identity | Apply claim-specific policy, not universal TTL |
| EF-03 | Freshness TTL passes with no re-observation | STALE |
| EF-04 | Daily check succeeds but change occurs between checks | Disclose blind interval; no continuous claim |
| EF-05 | Scheduled job misses one run | UNOBSERVED/STALE per policy |
| EF-06 | Collector process is healthy but one source page is missing | FEED_DEGRADED or UNKNOWN |
| EF-07 | Event feed drops sequence number | Detect cursor gap; downgrade dependent claims |
| EF-08 | Webhook is delivered twice | Idempotent event processing |
| EF-09 | Events arrive out of order | Preserve source ordering uncertainty |
| EF-10 | Event is replayed with old timestamp | Detect replay/sequence conflict |
| EF-11 | Collector clock is skewed | Timestamp confidence downgraded |
| EF-12 | Ingestion delayed beyond latency objective | Record observed-at separately from ingested-at |
| EF-13 | Source backdates an observation | Do not trust source timestamp without authority |
| EF-14 | Policy changes during lease | Immediate reassessment/invalidation |
| EF-15 | Claim revision changes | Old EFVR cannot silently support new revision |
| EF-16 | Scope expands after evaluation | Transfer/reliance limited pending reassessment |
| EF-17 | Trust anchor revoked | Propagate to dependent evidence/claims |
| EF-18 | Collector version has known defect | Invalidate affected collection set |
| EF-19 | Monitor outage is not detected | Feed-health control test fails |
| EF-20 | Monitor outage is detected late | Measure and disclose detection latency |
| EF-21 | Event feed reports no events but source reconciliation differs | Source state wins within declared authority; discrepancy recorded |
| EF-22 | Expected source population is unknown | Completeness UNKNOWN |
| EF-23 | One tenant is omitted from inventory | Affected scope incomplete |
| EF-24 | Secret rotates but secret value is hidden | Use safe version metadata; do not expose secret |
| EF-25 | Certificate revoked before expiry | Immediate invalidation |
| EF-26 | External provider changes behavior without version notice | Residual risk; no false continuous claim |
| EF-27 | Exception extends stale evidence | Evidence remains STALE; separate risk acceptance |
| EF-28 | Exception has no expiry | Reject exception |
| EF-29 | Same actor evaluates and authorizes exception contrary to policy | Reject/flag authority violation |
| EF-30 | Lease expires during operation | Enforce defined operation-boundary policy |
| EF-31 | Change event arrives while evaluation is running | Snapshot/transaction boundary required |
| EF-32 | No change event observed during feed outage | Cannot infer no change |
| EF-33 | Historical PASS followed by invalidation | Preserve then-view; update now-view |
| EF-34 | Historical records are overwritten on refresh | Integrity test fails |
| EF-35 | Freshness state is averaged into a numeric score | Reject lossy aggregation |
| EF-36 | One critical evidence item stale, others fresh | Mandatory gate blocks claim |
| EF-37 | Evidence is fresh but collector population is incomplete | Claim remains UNKNOWN/BLOCKED |
| EF-38 | Two monitors share one source/control plane | Common-mode dependency disclosed |
| EF-39 | Clock jumps backward | Ordering ambiguity preserved |
| EF-40 | Daylight-saving transition changes schedule | Correct timezone semantics; no false gap closure |
| EF-41 | Timestamp precision is only one day | Do not claim minute-level freshness |
| EF-42 | Source correction arrives after lease expiry | Historical/current distinction retained |
| EF-43 | Evidence is marked NOT_APPLICABLE without rationale | Reject disposition |
| EF-44 | Periodic check passes but policy's immediate trigger was missed | Invalidation takes precedence |
| EF-45 | Lease renewal runs without completeness check | Renewal blocked |
| EF-46 | Feed resumes after outage without replay reconciliation | Current state UNKNOWN until reconciled |
| EF-47 | Partial-order events are forced into arbitrary total order | Reject or disclose ordering assumption |
| EF-48 | Freshness policy itself is stale or unauthorized | No valid freshness decision |
| EF-49 | A claim relies on evidence outside its declared subject scope | Binding mismatch rejected |
| EF-50 | Dashboard shows green despite stale underlying data | UI/report must expose age and feed health |

## 16. Acceptance criteria

A future prototype must:
1. bind freshness decisions to immutable evidence and claim revisions;
2. preserve distinct temporal fields and clock-confidence metadata;
3. implement all freshness states without lossy numeric aggregation;
4. apply claim-specific age, gap and latency policies;
5. detect expiry, missed checks, feed outages and cursor gaps in fixtures;
6. distinguish scheduled observation from continuous monitoring;
7. process duplicate, delayed, replayed and out-of-order events deterministically;
8. propagate invalidation selectively through a dependency graph;
9. preserve historical then-view and current now-view;
10. prevent lease renewal when mandatory evidence or feed completeness is unknown;
11. keep stale evidence stale when exceptions authorize bounded reliance;
12. protect secret values and preserve provenance/collection limitations;
13. produce deterministic reports with explicit blind intervals and residual assumptions;
14. account for all fixture populations and expected outcomes;
15. state that synthetic validation does not establish real-world continuous assurance.

## 17. Limitations and unresolved questions

- No practical monitoring system observes every relevant state transition with zero latency.
- Event feeds can omit events or share common dependencies with the systems they monitor.
- Freshness limits are policy choices and require risk/claim justification.
- Some facts are immutable; others change faster than any feasible polling cadence.
- External services may change behavior without exposing a reliable version signal.
- Clock trust and temporal ordering may be imperfect.
- A freshness lease authorizes bounded reliance; it does not prove truth.
- A current evidence record can still be false, incomplete or based on an incorrect requirement.
- Freshness does not replace source authority, evidence integrity, requirement integrity or independent evaluation.
- The prototype would validate deterministic policy logic only, not production monitoring effectiveness.

## 18. Current status and disposition

- Proposal authored in Owner-authorized SEI-Proposals.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Owner adoption: NOT REQUESTED.
- Active engineering Task: NOT ESTABLISHED.
- DSA: Candidate only.
- Phase 2: PAUSED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED; restart notification remains NOT PUBLISHED.
- Canonical SEI, Shouter, Odin, Hooker, connected applications, governance baseline and runtime: UNCHANGED.

**Disposition:** supplementary background proposal only. It defines how evidence freshness, invalidation and bounded reliance could be represented and tested. It does not assert that SEI has continuous monitoring, amend governance or authorize engineering execution.
