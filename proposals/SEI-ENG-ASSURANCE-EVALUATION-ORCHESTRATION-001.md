# Assurance Evaluation Orchestration and Concurrency Control 001

**Record:** SEI-ENG-ASSURANCE-EVALUATION-ORCHESTRATION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** Assurance claim composition, dependency graph, failure containment, lifecycle authority, evidence acquisition, chain of custody, retention, claim evolution and change-impact analysis  
**Repository boundary:** Independent SEI-Proposals only. Canonical SEI remains untouched.

## 1. Problem statement

Assurance evaluations consume versioned claims, requirements, evidence, dependency graphs, policies, evaluators and source snapshots. While an evaluation runs, any input may change. Multiple evaluators may also run concurrently, reassessment may overlap with containment or revocation, and results may arrive out of order.

Without explicit orchestration and concurrency semantics, a system can publish stale evaluations as current, overwrite newer results with late arrivals, combine evidence revisions that never formed a coherent snapshot, miss revocations between execution and publication, accept conflicting reassessments, mistake worker completion for authorized disposition, lose retry history, or report success despite incomplete execution.

This proposal defines deterministic orchestration that separates execution, result acceptance, claim disposition and operational reliance. It is designed first for offline fixture-based testing, not live automation.

## 2. Scope and non-goals

In scope: immutable request/snapshot creation; version pinning and optimistic concurrency; scheduling and dependency readiness; idempotency, retries, cancellation and timeout behavior; concurrent evaluation conflict resolution; stale-result detection; publication barriers; revocation races; reproducible execution bundles; event history; adversarial tests.

Out of scope: changing SEI governance or Owner authority; automatic approval of claims or reliance; production task assignment; production enforcement or revocation; distributed consensus guarantees not supplied by a selected runtime; authenticated multi-agent independence inferred from labels alone.

## 3. Fundamental state separation

Maintain separate state machines:

1. Evaluation request: requested, validated, queued, running, retry-wait, cancelled, timed-out, completed, failed.
2. Evaluation result: provisional, validated, rejected, superseded, disputed, archived.
3. Claim disposition: unchanged, reassessment-required, disputed, held, invalidated, restored, superseded.
4. Reliance authorization: pending, active, suspended, expired, revoked, released.
5. Execution worker: unassigned, leased, executing, heartbeat-lost, lease-expired, completed, quarantined.

No state machine may silently imply another. Completed does not mean accepted. Accepted does not mean claim approved. Claim disposition does not grant reliance authorization. Recorded authorization does not prove enforcement. Worker lease ownership does not confer governance authority.

## 4. Immutable evaluation request

An evaluation request must bind to:
- request ID and idempotency key;
- target claim ID and immutable claim revision;
- evaluation purpose and scope;
- exact evidence revision set;
- dependency graph and inventory revisions;
- requirement and policy versions;
- evaluator, ruleset, schema and fixture versions;
- source/build/configuration snapshot where applicable;
- required assurance dimensions and mandatory gates;
- requester identity and assurance level;
- authorization basis for initiating evaluation;
- creation time, deadline and cancellation policy.

Floating references such as latest, unpinned branches or mutable evidence aliases are not reproducible. Reject them or resolve them into immutable references before execution.

## 5. Snapshot and consistency model

Create a read-consistent evaluation snapshot. It is a manifest of immutable object revisions and temporal boundaries, not proof that all external systems participated in one atomic transaction.

Record snapshot ID, creation time, per-source revision identifiers, source observation times and clock uncertainty, consistency class, unresolved source skew, graph and inventory versions, evidence manifest and digests, policy and evaluator versions, and known changes observed during construction.

Consistency classes:
- ATOMIC: inputs share one transactionally consistent source boundary.
- COORDINATED: sources supplied compatible version tokens or a documented coordination barrier.
- BOUNDED_SKEW: independently collected inputs have explicit maximum observed skew.
- BEST_EFFORT: no reliable cross-source consistency guarantee.
- UNKNOWN: consistency could not be established.

Matching digests do not upgrade consistency class. Integrity and temporal consistency are different properties.

## 6. Optimistic concurrency and version fencing

Pin a version vector containing at least claim revision, evidence manifest revision, dependency graph revision, inventory revision, policy version, evaluator version and source snapshot ID.

At result acceptance, compare the pinned vector with the current authoritative vector for the intended purpose and scope. If a material component changed:
- preserve the completed result as a historical evaluation;
- classify it as stale for current disposition;
- compute change impact;
- schedule reassessment where required;
- do not silently rewrite the request to newer inputs.

A change may be dispositioned as non-material only through an explicit, versioned impact assessment. The orchestrator must not invent relevance rules.

Use monotonic fencing tokens or equivalent generation numbers for mutable coordination records. A worker holding token n cannot commit an authoritative current result after token n+1 has been issued.

## 7. Evaluation execution lifecycle

Suggested transitions:

DRAFT -> VALIDATED -> QUEUED -> LEASED -> RUNNING -> RESULT_STAGED -> ACCEPTANCE_CHECK -> ACCEPTED | STALE | REJECTED | DISPUTED

Exceptional transitions include cancellation, lease expiry, timeout, failure, retry wait and quarantine. Every transition is append-only and records actor, time, prior and new state, reason, fencing token and snapshot reference.

A terminal worker outcome must not erase earlier attempts. Retries create new attempt records under the same idempotent request identity, each with its own execution ID and output digest.

## 8. Scheduling and dependency readiness

Start a request only when its schema and authority basis are valid; mandatory immutable inputs resolve; dependency prerequisites are complete or explicitly unresolved; evaluator version is available and permitted; scope/resource constraints are satisfied; and no applicable hold or revocation blocks execution.

Scheduling must distinguish prerequisite evaluations, optional evidence, alternative sufficient branches, conditional branches, common-mode dependencies, and cyclic or mutually dependent claims. Cycles in relations requiring acyclic justification block readiness. A cycle in historical provenance is not automatically an execution cycle.

Scheduling priority must never override mandatory gates. Fairness, starvation prevention and quotas require explicit policy and measurable tests.

## 9. Idempotency, retries and exactly-once limits

Use an idempotency key scoped to requester, purpose and immutable request payload. Repeating the same request returns or references the existing logical request.

Do not claim exactly-once execution merely because a request ID is unique. Workers can execute more than once after crashes or lost acknowledgements. Design for at-least-once attempts, idempotent result staging, deduplicated acceptance and immutable attempt history.

A retry must not silently change evidence, evaluator, policy or claim revision. A materially changed request is a new request linked to the prior one. Retry policy specifies retryable failure classes, maximum attempts, backoff, deadline behavior and partial-output retention. Integrity failures should quarantine rather than blindly retry.

## 10. Concurrent evaluation conflict model

Two evaluations of the same claim may differ because of distinct evidence snapshots, evaluator versions, policy versions, purposes, scopes, independent implementations or temporal changes.

Do not select a winner by completion timestamp alone. Compare pinned inputs, evaluator, policy, requirement versions, purpose, scope and temporal windows.

For same-input disagreement:
1. preserve both results;
2. mark the relevant disposition DISPUTED;
3. compare execution bundles and evaluator behavior;
4. reproduce where possible;
5. identify common-mode dependencies and evaluator defects;
6. require an authorized resolution path.

For different-input results, do not call the difference a contradiction until input and scope differences are reconciled. Both may be historically correct for their respective snapshots. Supersession requires an explicit transition and basis; it never erases prior records.

## 11. Result acceptance barrier

A staged result may be accepted for consideration only after checking request and attempt identity; worker fencing token and lease validity; output schema; pinned input manifest; evidence integrity and provenance; evaluator identity; required check execution; timeout, exception and partial-output flags; source changes and revocations during the run; duplicate/conflicting records; report serialization and digest; and current change-impact assessment.

Acceptance is a technical disposition of the evaluation artifact, not approval of the claim. Claim lifecycle authority remains separate.

If relevant revocation or material change occurred during execution, the result may remain historically valid for its pinned snapshot but must not be represented as current without explicit reassessment.

## 12. Revocation and containment races

Consider evaluation under authorization A, followed by revocation of A, worker completion, result staging and attempted publication.

Required behavior:
- preserve request and execution history;
- detect revocation using monotonic authority/policy epoch or equivalent;
- block current reliance or publication where authorization is required and no longer valid;
- retain the result as historical evidence if policy permits;
- classify it as blocked, stale or quarantined under defined rules;
- record enforcement state separately.

Revocation after publication does not erase prior publication. It creates a new event and triggers impact analysis, reliance review and any authorized containment. Distributed propagation delay must be visible.

## 13. Cancellation and timeout semantics

Cancellation is a request to stop work, not proof that work stopped. Record requester and authority, request time and reason, worker acknowledgement, termination confirmation, possible external side effects and residual process/lease state.

A timed-out worker may still execute. Use fencing tokens to prevent its late result becoming authoritative. Lease expiry is not proof of process termination.

Partial outputs are incomplete and cannot satisfy mandatory gates unless a defined evaluation contract explicitly permits partial evaluation.

## 14. Publication and authority boundaries

Separate: execution result created; result technically validated; result accepted into evidence record; claim disposition decided; reliance authorization granted or changed; enforcement state verified; Owner adoption or governance decision recorded.

Each action requires its own authority contract and evidence. The orchestration service may automate mechanical validation and bookkeeping only within granted authority. A successful evaluator cannot approve its own use or authorize a production action.

## 15. Reproducibility and execution bundle

Each attempt produces an immutable bundle containing request and snapshot IDs; exact input revision vector; evaluator, ruleset, schema, runtime and dependency versions; worker identity and assurance level; execution times and clock uncertainty; fencing token and lease history; structured trace subject to privacy controls; check-level outcomes and skipped checks; warnings, exceptions, timeouts and partial outputs; raw result and canonical serialization; digest and optional signature; acceptance comparison and disposition; retry lineage and related attempts.

A digest demonstrates byte-level integrity relative to a reference digest. It does not prove execution authenticity, completeness, correctness or authorization.

## 16. Observability and operational metrics

Measure queue wait and execution duration; lease expiry and heartbeat loss; retries by failure class; duplicate request/result rates; stale-result rejection rate; same-input evaluator disagreement rate; snapshot consistency distribution; unresolved dependency wait time; cancellation acknowledgement latency; revocation-to-enforcement propagation time; quarantined output count; orphaned attempts and incomplete bundles.

Do not collapse metrics into one assurance score. Operational health does not prove claim correctness.

## 17. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| EO-01 | Evidence changes while evaluation runs | Preserve pinned result; mark stale for current disposition |
| EO-02 | Claim revision advances before acceptance | Reject current acceptance or require impact disposition |
| EO-03 | Evaluator version changes mid-run | Keep attempt pinned to original evaluator |
| EO-04 | Policy epoch revoked before result staging | Block current reliance; preserve history |
| EO-05 | Worker lease expires and late worker returns | Fencing token rejects late commit |
| EO-06 | Duplicate request with same idempotency key | Return same logical request |
| EO-07 | Same key reused with changed payload | Reject key collision |
| EO-08 | Worker crashes after staging before acknowledgement | Deduplicate acceptance; retain attempt history |
| EO-09 | Retry attempts use different evidence | Reject silent mutation; require new request |
| EO-10 | Two workers stage same request | One idempotent acceptance; preserve both attempts |
| EO-11 | Same pinned inputs produce conflicting results | Mark disputed; do not choose latest timestamp |
| EO-12 | Different snapshots produce different results | Preserve scope/time distinction |
| EO-13 | Dependency cycle blocks prerequisite | Report blocked cycle with path |
| EO-14 | Optional branch unavailable | Continue only if composition permits |
| EO-15 | Mandatory gate skipped due timeout | Cannot pass mandatory gate |
| EO-16 | Cancellation sent but not acknowledged | Report cancellation pending/unknown |
| EO-17 | Timed-out worker continues running | Fencing prevents late commit |
| EO-18 | Revocation between acceptance check and publication | Recheck epoch at commit barrier |
| EO-19 | Revocation after publication | Append event and trigger impact review |
| EO-20 | Partial enforcement acknowledgement | Report partial state |
| EO-21 | Snapshot sources have incompatible revisions | Downgrade consistency or block |
| EO-22 | Snapshot uses floating latest alias | Reject or resolve before execution |
| EO-23 | Clock uncertainty overlaps ordering | Preserve temporal ambiguity |
| EO-24 | Bundle digest valid but worker identity unknown | Integrity does not upgrade authenticity |
| EO-25 | Output schema valid but mandatory check omitted | Reject acceptance |
| EO-26 | Duplicate result arrives after newer accepted result | Preserve duplicate; no rollback |
| EO-27 | New dependency discovered during evaluation | Trigger impact analysis; do not amend snapshot |
| EO-28 | Graph snapshot unavailable | Block/unknown, not empty dependencies |
| EO-29 | Policy change not applicable to historical scope | Preserve prior result with applicability assessment |
| EO-30 | Same claim evaluated for different purposes | Maintain separate purpose-bound dispositions |
| EO-31 | Worker claims completion after cancellation | Quarantine pending execution verification |
| EO-32 | Retry budget exhausted | Terminal failure with complete attempt lineage |
| EO-33 | Orchestrator restarts after queue transition | Recover without duplicate authority |
| EO-34 | Two schedulers issue leases concurrently | Fencing permits one current lease |
| EO-35 | Acceptance service loses connection after commit | Idempotent retry returns committed acceptance |
| EO-36 | Result accepted but claim authority has not decided | Keep claim disposition separate |
| EO-37 | Claim disposition changes during publication | Commit barrier detects changed revision |
| EO-38 | Superseded result is replayed | Reject as current; retain history |
| EO-39 | Independent evaluator shares hidden dependency | Record independence limitation |
| EO-40 | Bundle omits skipped-check list | Reject completeness assertion |
| EO-41 | Worker output includes unauthorized side effect | Quarantine and record uncertainty |
| EO-42 | Queue prioritization starves mandatory reassessment | Detect fairness violation without bypassing gates |
| EO-43 | Snapshot spans a source update | Record bounded skew or reject atomicity claim |
| EO-44 | Authority changes after final pre-commit check | Atomic epoch compare-and-commit or unresolved race |
| EO-45 | Result accepted under obsolete evaluator | Preserve history; mark current assurance stale |
| EO-46 | Conflicting reassessments race to update disposition | Compare-and-swap; retain losing transition as conflict |
| EO-47 | Worker heartbeat resumes after lease reassignment | Old fencing token cannot commit |
| EO-48 | Evaluator returns success while internal check errored | Check-level completeness rejects success |
| EO-49 | Cancelled request resubmitted with new scope | Create linked new request |
| EO-50 | Result accepted but enforcement acknowledgement missing | Do not claim reliance active/enforced |

## 18. Bounded offline v0.1 recommendation

Do not build a production scheduler, distributed lease service, live revocation mechanism or automated reliance controller as part of bounded offline DSA v0.1.

A future fixture-only prototype may validate immutable request schemas; construct synthetic version vectors; simulate queues, leases, fencing tokens and attempts; model idempotent retries and duplicate delivery; compare staged results against pinned snapshots; simulate revocation and disposition races; validate append-only histories; generate synthetic execution bundles; and execute EO-01 through EO-50 deterministically.

It must not connect to production data, create real tasks, change authorization, publish live claims, operate enforcement points or claim distributed guarantees beyond the simulated model.

## 19. Acceptance criteria

A future implementation must demonstrate:
1. Requests and snapshots pin all material input revisions.
2. Snapshot consistency is explicit and not overstated.
3. Workers cannot commit with expired or superseded fencing tokens.
4. Retries are idempotent at request and acceptance boundaries.
5. Attempts remain individually auditable.
6. Stale results are preserved historically but not treated as current.
7. Same-input disagreements enter a dispute path.
8. Different-input results retain temporal and scope distinctions.
9. Revocation is checked at the relevant commit barrier.
10. Cancellation and timeout do not imply process termination.
11. Claim disposition and reliance authority remain separate from execution.
12. Partial, skipped and failed checks remain visible.
13. Acceptance uses compare-and-swap or equivalent version fencing.
14. Completion timestamp alone never resolves conflicts.
15. Tests EO-01 through EO-50 pass or receive explicit scoped dispositions.
16. Fixture results are not represented as production assurance.

## 20. Limitations and unresolved questions

- Strong atomicity across unrelated evidence systems may be unavailable.
- Fencing correctness depends on persistence and consistency guarantees of the coordination store.
- Worker termination may be impossible to prove after network partition.
- A monotonic authority epoch requires a trusted authority source and reliable propagation.
- Deterministic replay may be limited by nondeterministic runtimes, external services or unavailable data.
- Fairness and scheduling objectives require workload-specific policy.
- Identity labels do not establish independent evaluator identity or organizational separation.
- This proposal does not set universal timeout, retry, retention or service-level thresholds.

## 21. Authorization and current status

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
