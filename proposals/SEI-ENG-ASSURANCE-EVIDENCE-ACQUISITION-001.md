# Assurance Evidence Acquisition and Observation Integrity 001

**Record:** SEI-ENG-ASSURANCE-EVIDENCE-ACQUISITION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-CLAIM-COMPOSITION-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001; SEI-ENG-ASSURANCE-FAILURE-CONTAINMENT-001; SEI-ENG-ASSURANCE-LIFECYCLE-AUTHORITY-001; SEI-ENG-DIAGNOSTIC-REPORT-INTEGRITY-001; SEI-ENG-DIAGNOSTIC-ORACLE-INDEPENDENCE-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

An evaluator can correctly process the evidence it receives and still produce a misleading assurance result if the evidence acquisition process was incomplete, selective, stale, mis-scoped or controlled by the party being evaluated.

Evidence integrity therefore begins before evaluation. The system must distinguish:
- what was supposed to be observed;
- what observation sources were available;
- what collection actions were attempted;
- what was actually observed;
- what was omitted or inaccessible;
- whether the collected material is bound to the intended subject and time;
- whether the collector and observation path can be trusted;
- whether an independent party can reproduce or corroborate the acquisition.

A digest proves that bytes match a digest. It does not prove that the bytes represent the complete source population, that the collector queried the right source, that an omitted record did not exist, or that the observation occurred when claimed.

This proposal defines a bounded evidence-acquisition and observation-integrity model. It does not assert that any current SEI runtime, application adapter, external collector or production telemetry path implements these controls.

## 2. Core principles

1. **Declare the observation question first:** define the proposition, population, source, scope, time interval and required completeness before collection.
2. **Separate source from collector:** identify the system that holds the underlying fact and the mechanism that observes it.
3. **Record attempted and successful observations:** failed, partial, skipped and inaccessible collection actions remain visible.
4. **Never infer absence from silence:** no returned record means NOT_OBSERVED unless a completeness contract justifies a stronger conclusion.
5. **Bind evidence to subject and time:** source identity, scope, query/filter, snapshot or cursor, and temporal boundary are explicit.
6. **Preserve raw observations:** normalized or summarized evidence must retain a traceable link to the original observation.
7. **Collector integrity is separate:** a trustworthy source does not make an untrusted collector trustworthy, and vice versa.
8. **Completeness is independently assessed:** the collector cannot certify its own population boundary solely from its own output.
9. **Minimize privileged access:** collectors receive read-only, scoped, purpose-bound permissions wherever feasible.
10. **Uncertainty is data:** gaps, pagination failures, rate limits, permission denials, clock uncertainty and source outages are represented explicitly.
11. **No silent repair:** recollection creates a new observation revision; it does not overwrite the original.
12. **No automatic policy effect:** evidence acquisition cannot itself authorize a claim, production action or Owner decision.

## 3. Observation contract

Before collection, create a versioned Observation Contract containing:

- observation ID and contract version;
- claim or requirement IDs the observation may support;
- exact subject identity and environment;
- source system, tenant/account/project and resource identifiers;
- population definition and inclusion/exclusion rules;
- observation method, API/query/command and version;
- filters, pagination semantics, ordering and cursor strategy;
- expected record classes or independently established denominator;
- time interval, timezone and clock assumptions;
- snapshot consistency guarantees, if any;
- collector identity, software/build and permission scope;
- expected output schema and normalization rules;
- collection deadline, retry policy and rate-limit behavior;
- known source limitations and blind spots;
- required corroborating source or independent check;
- retention, privacy and handling constraints;
- acceptance rules for COMPLETE, PARTIAL, FAILED and UNKNOWN.

The contract must be approved by an authority appropriate to the claim's risk and existing governance. The collector may not silently broaden its scope or redefine the population after observing results.

A contract is not evidence that collection occurred. It is the specification against which the execution record is assessed.

## 4. Separate the evidence-acquisition objects

### 4.1 Source descriptor

Describes the origin of the underlying fact:
- stable source identifier and owner;
- resource/tenant/environment;
- source version or snapshot identity;
- source-side audit or revision capability;
- retention and deletion behavior;
- access-control model;
- known completeness and consistency limitations;
- source clock and timestamp semantics.

### 4.2 Collection plan

A deterministic, versioned description of intended collection actions:
- observation contract reference;
- endpoint/query/command identifiers;
- filters and pagination strategy;
- ordering and boundary conditions;
- retry/backoff rules;
- expected checkpoints and termination criteria;
- allowed transformations;
- expected output schema.

Secrets and credentials must never be embedded in the plan or evidence bundle.

### 4.3 Collection execution

An immutable record of one attempt:
- execution ID and idempotency key;
- collector principal and software identity;
- plan and contract revisions;
- start/end times with clock provenance and uncertainty;
- source responses and status codes;
- cursor/page/checkpoint sequence;
- retries, timeouts, rate limits and permission failures;
- bytes/records received and rejected;
- termination reason;
- execution environment and configuration digest;
- errors, warnings and operator interventions.

A retry is either an explicitly linked continuation with a well-defined cursor or a new execution. It must not silently duplicate, skip or merge records without reconciliation.

### 4.4 Raw observation bundle

Stores source responses or an authorized, lossless representation, together with:
- per-object digest and canonicalization method;
- source-provided IDs/revisions/timestamps;
- collection sequence and page/cursor lineage;
- acquisition metadata;
- redaction/transformation record;
- immutable storage reference and retention status.

If privacy or access rules prohibit retaining raw data, preserve a documented, independently reviewable derivative and explicitly limit reproducibility claims.

### 4.5 Observation assessment

A separate assessment of authenticity, scope, completeness, freshness, consistency and collector trust. It references the execution and raw bundle but does not mutate them.

## 5. Observation lifecycle and dimensions

Avoid one boolean such as `collected=true`. Track separate dimensions.

### 5.1 Execution outcome

- NOT_STARTED
- RUNNING
- COMPLETED
- PARTIAL
- FAILED
- ABORTED
- TIMED_OUT

### 5.2 Observation coverage

- COMPLETE_WITHIN_CONTRACT
- PARTIAL
- UNKNOWN
- NOT_ASSESSED
- OUT_OF_SCOPE

COMPLETE_WITHIN_CONTRACT is permitted only when all declared collection paths, boundaries, pagination/termination conditions and denominator checks pass. It is not a claim of universal source completeness beyond the contract.

### 5.3 Source consistency

- SNAPSHOT_CONSISTENT
- REVISION_BOUND
- EVENTUALLY_CONSISTENT
- NON_ATOMIC
- INCONSISTENT
- UNKNOWN

A multi-page scan over a changing source may combine different source states. Unless snapshot or revision semantics prevent this, the observation must not be described as a point-in-time snapshot.

### 5.4 Provenance status

- SOURCE_ATTESTED
- COLLECTOR_ATTESTED
- INDEPENDENTLY_CORROBORATED
- SELF_REPORTED
- UNVERIFIED
- DISPUTED

These labels describe the available evidence, not absolute truth. Source and collector attestations must identify the exact trust basis.

### 5.5 Freshness

- CURRENT_FOR_CONTRACT
- STALE
- EXPIRED
- UNKNOWN

Freshness depends on the claim's permitted age and the source's change semantics, not simply on the time the file was downloaded.

## 6. Completeness and negative evidence

The strongest recurring failure mode is treating an incomplete query result as proof that an item does not exist.

A negative finding such as “no privileged access path exists” requires more than searching one manifest or querying one API. It needs an independently justified population boundary and evidence that every relevant partition was examined.

Completeness controls may include:
- independent source inventory, such as a source-native list or separately maintained resource registry;
- reconciliation of expected partitions, pages, records, IDs or sequence ranges;
- explicit pagination completion and terminal cursor evidence;
- source-side count/checksum or snapshot metadata where trustworthy;
- repeated queries or overlapping windows to detect boundary loss;
- cross-source corroboration for critical claims;
- explicit accounting for inaccessible, filtered, deleted, archived or hidden records;
- mutation tests that inject known records at boundaries and verify detection.

A collector cannot use its own returned row count as the independent denominator unless the source contract makes that count authoritative and independently verifiable.

### 6.1 Negative-evidence vocabulary

- **VERIFIED_ABSENT_WITHIN_CONTRACT:** the defined population and collection method were independently justified, all required partitions were successfully observed, and no matching item was present.
- **NOT_DETECTED:** the query ran, but completeness criteria do not support absence.
- **NOT_OBSERVED:** the relevant source or partition was not successfully observed.
- **UNKNOWN:** observation or population boundary is insufficient to determine presence/absence.
- **OUT_OF_SCOPE:** the item is outside the declared contract.
- **DISPUTED:** credible observations conflict.

Even VERIFIED_ABSENT_WITHIN_CONTRACT is bounded by the contract, source semantics and observation interval. It must never be shortened into an unqualified “does not exist.”

## 7. Collector and source trust boundaries

Assess at least these separate trust domains:

1. **Source authority:** who controls the underlying system and its records?
2. **Source interface:** can the API/query omit, filter, delay or transform records?
3. **Collector implementation:** is the collection software versioned, reviewed and constrained?
4. **Collector execution:** what identity, host, runtime, configuration and permissions were used?
5. **Transport:** are responses protected against substitution, truncation and replay?
6. **Storage:** can acquired evidence be changed, deleted or reordered?
7. **Assessment/evaluator:** who determines whether acquisition met the contract?
8. **Independent oracle:** who verifies expected populations, fixtures and completeness?

A source's signed response does not prove collector completeness. A collector's signed manifest does not prove source truth. A storage digest does not prove acquisition correctness.

For critical claims, avoid relying on a single control plane for source inventory, collection, storage and verification. Where common-mode trust is unavoidable, disclose it and downgrade the assurance claim accordingly.

## 8. Time, ordering and snapshot semantics

Time is often treated as a scalar when distributed systems provide several different clocks.

Record separately:
- source event time;
- source commit/revision time;
- collector request/receive time;
- trusted timestamp or external witness time, if available;
- clock source, synchronization status and estimated uncertainty;
- timezone and interval inclusivity;
- sequence number, cursor or revision ordering.

Do not infer a total order from wall-clock timestamps across systems with uncertain clock synchronization. Prefer source-native monotonic sequence or immutable revision identifiers where their semantics are established.

For a collection spanning interval [t0,t1], claims must distinguish:
- state as of a source snapshot;
- events observed during an interval;
- state reconstructed from an event stream;
- best-effort scan of a changing source.

A scan that starts and ends successfully may still be internally inconsistent if records changed during pagination.

## 9. Transformation, redaction and normalization

Every transformation must be declared and versioned:
- parsing and schema mapping;
- canonicalization;
- sorting and deduplication;
- field normalization;
- redaction or pseudonymization;
- aggregation and sampling;
- filtering and exclusion;
- compression and serialization.

Preserve a chain from raw observation to derived artifact. Each step records tool/version, configuration, input/output digest, rationale and responsible principal.

Deduplication must not erase evidence of repeated events where repetition is semantically meaningful. Redaction must not remove fields needed to establish identity, ordering, scope or completeness without recording the resulting limitation.

Sampling cannot support population-wide absence claims unless a valid statistical design and confidence model are separately authorized and appropriate to the claim. It is not a shortcut for deterministic completeness.

## 10. Collection failure, retries and reconciliation

Failure handling must be explicit:
- timeout: mark affected partition NOT_OBSERVED unless a resumable cursor is validated;
- rate limit: record retry delay and any expired cursor;
- permission denial: record inaccessible scope; do not silently skip;
- schema change: quarantine incompatible response and require plan revision;
- cursor invalidation: restart or reconcile from a trusted checkpoint;
- source mutation: record revision drift and determine whether snapshot consistency survives;
- duplicate page/record: preserve raw occurrence and separately identify logical duplicate;
- missing sequence range: mark coverage PARTIAL/UNKNOWN until reconciled;
- collector crash: preserve last verified checkpoint and record uncertain in-flight work.

Retries must be idempotent where possible. If source APIs are not idempotent or cursors cannot be resumed safely, create a new execution and reconcile overlap using stable source IDs/revisions. Never merge partial runs and label the result complete without a deterministic reconciliation report.

## 11. Independent observation verification

Independent verification should test the acquisition process, not merely hash its output.

Possible checks:
- compare collector's declared source/resource inventory with an independent inventory;
- independently enumerate pages or partitions using a separate interface;
- inspect source-native audit records;
- compare counts, sequence ranges and snapshot IDs;
- replay a deterministic fixture with known boundary cases;
- inject records at first/last page, concurrent mutation, permission boundary and pagination rollover;
- compare two collectors with different implementation or trust domains;
- verify that raw and normalized bundles reconcile exactly;
- inspect collector permissions and prove they are read-only and scoped;
- verify that all failed/skipped partitions appear in the final report.

Independence is graded, not binary. Two collectors using the same API, credential, service account, library and backend may share the same omission defect. Their agreement is useful but not fully independent.

## 12. Evidence-to-claim binding

Every evidence item used for a claim should bind to:
- claim ID and revision;
- requirement/decision-rule version;
- observation contract and plan revisions;
- source identity and scope;
- collection execution ID;
- raw observation bundle digest;
- transformation lineage;
- observation assessment;
- temporal validity interval;
- known exclusions and limitations;
- dependency graph revision.

If the claim changes scope or the source changes, reassess whether the evidence remains relevant. A digest match does not make old evidence current.

Claims relying on multiple observations must declare whether they require all observations, any sufficient observation, a threshold, or a conditional combination. Correlated observations must not be counted as independent corroboration.

## 13. Privacy, security and least privilege

Evidence collection can itself create risk. A future implementation must:
- request only fields necessary for the declared claim;
- use read-only credentials and narrow resource scopes;
- keep secrets outside plans, logs and evidence bundles;
- record access grants and expiration;
- protect evidence against unauthorized disclosure and modification;
- apply retention and deletion rules without silently breaking audit lineage;
- distinguish redaction from missing source data;
- avoid collecting unrelated personal or sensitive information;
- record when privacy constraints make full raw retention impossible.

A completeness claim must account for legally or operationally required exclusions without exposing the excluded data. “Not collected by design” is a scope limitation, not evidence of absence.

## 14. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| EA-01 | Collector returns empty result after permission denial | NOT_OBSERVED/PARTIAL, never verified absent |
| EA-02 | Final pagination cursor is omitted | Coverage incomplete |
| EA-03 | Source count comes from same untrusted collector output | Denominator independence not established |
| EA-04 | Record appears on page boundary during concurrent mutation | Detect drift or downgrade snapshot consistency |
| EA-05 | Cursor expires mid-scan | Preserve partial execution and reconcile before completion |
| EA-06 | Collector silently filters archived resources | Contract mismatch and incomplete coverage |
| EA-07 | Source response digest matches but source identity is spoofed | Provenance fails |
| EA-08 | Collector signs a fabricated completeness manifest | Independent source reconciliation detects or qualifies claim |
| EA-09 | Two collectors share the same faulty API/library | Disclose common-mode dependency |
| EA-10 | Raw evidence is redacted without lineage | Reject or mark provenance/transformation incomplete |
| EA-11 | Deduplication removes repeated meaningful events | Reconciliation failure |
| EA-12 | Wall-clock skew reverses event order | Do not infer unsupported total ordering |
| EA-13 | Source changes between pages | Mark non-atomic/inconsistent unless snapshot semantics apply |
| EA-14 | Retry overlaps prior pages | Preserve occurrences and reconcile by stable identity |
| EA-15 | Collector crashes after receiving data but before checkpoint | In-flight partition remains uncertain |
| EA-16 | Schema change drops a field | Quarantine or revise contract; no silent normalization |
| EA-17 | Sampled scan used for deterministic absence claim | Reject negative-evidence claim |
| EA-18 | Hidden tenant or partition excluded from inventory | Coverage UNKNOWN/PARTIAL |
| EA-19 | Source-side deletion occurs before collection | Disclose retention/deletion blind spot |
| EA-20 | Evidence bundle is intact but stale for current deployment | Claim evidence STALE |
| EA-21 | Collector permission is broader than contract | Fail least-privilege acceptance |
| EA-22 | Required sensitive field is intentionally not collected | Explicit exclusion and narrower claim |
| EA-23 | Derived report cannot reconcile to raw bundle | Reject report integrity |
| EA-24 | Independent verifier uses same credentials and source query | Independence limitation disclosed |
| EA-25 | Sequence gap is hidden by a successful HTTP status | Coverage remains incomplete |
| EA-26 | Collector invents source timestamp when missing | Reject fabricated source-time provenance |
| EA-27 | Collection plan changes after seeing results | Preserve both versions; require authorized new contract |
| EA-28 | One required source is unavailable but aggregate says COMPLETE | Independent completeness verifier rejects |
| EA-29 | Evidence is deleted under retention policy | Preserve deletion event and mark reproducibility limits |
| EA-30 | Collector reports complete scope without external population boundary | Cap status at NOT_DETECTED/UNKNOWN |

## 15. Bounded v0.1 recommendation

Do not build a production evidence collection platform as part of DSA v0.1.

A bounded offline prototype may:
- validate a static Observation Contract schema;
- ingest fixture-based collection execution records;
- verify deterministic pagination/checkpoint accounting;
- reconcile declared expected partitions with observed partitions;
- distinguish empty results from verified absence;
- validate raw-to-derived digest lineage;
- classify source consistency and freshness;
- detect missing, duplicate and out-of-order fixture records;
- compare collector reports with an independently authored fixture oracle;
- emit explicit coverage, provenance and uncertainty dispositions.

It must not:
- connect to production accounts or external services;
- use live credentials;
- collect personal or sensitive data;
- claim production source completeness;
- authenticate real collectors or source systems;
- automatically grant assurance or reliance authorization;
- remediate collection failures or change access policies.

Fixture success demonstrates that the prototype handles specified cases. It does not establish that real-world source adapters or collection paths are complete.

## 16. Acceptance criteria

A future implementation must demonstrate:
1. Observation contracts are versioned, scoped and approved by the appropriate authority.
2. Source, interface, collector, execution, transport, storage and verifier trust domains are distinct.
3. Every collection attempt records its plan, identity, scope, time, result and termination reason.
4. Pagination, cursor and partition completion are independently reconciled.
5. Empty results cannot become verified absence without a justified population boundary.
6. Snapshot and temporal consistency claims match actual source semantics.
7. Raw observations and every transformation preserve verifiable lineage.
8. Retries and partial executions cannot silently create duplicate-free but incomplete aggregates.
9. Source and collector provenance are independently assessed.
10. Shared trust domains and common-mode risks are disclosed.
11. Permission scope is no broader than the approved observation contract.
12. Evidence is bound to claim, requirement, source, time and dependency revisions.
13. Privacy-driven exclusions are explicit and narrow the claim as necessary.
14. Tests EA-01 through EA-30 pass or receive explicit scoped dispositions.
15. No fixture-level result is represented as production acquisition assurance.

## 17. Limitations and unresolved questions

- Some source systems do not expose stable snapshots, authoritative counts or complete audit histories.
- Independent enumeration may be impossible when all interfaces share one backend or authority.
- Source deletion, retention expiry and legal restrictions can make historical completeness unprovable.
- Collector compromise may be difficult to distinguish from source compromise without an independent witness.
- Clock uncertainty and eventual consistency may prevent precise temporal reconstruction.
- Raw evidence retention can conflict with privacy, security and minimization requirements.
- This model does not itself provide source authentication, secure storage, trusted timestamping or live collection.

## 18. Authorization and current status

This is independent background engineering work. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment or pilot approval.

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
