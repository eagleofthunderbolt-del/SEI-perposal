# Assurance Failure Containment and Recovery 001

**Record:** SEI-ENG-ASSURANCE-FAILURE-CONTAINMENT-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001; SEI-ENG-ASSURANCE-CLAIM-COMPOSITION-001; SEI-ENG-DIAGNOSTIC-REPORT-INTEGRITY-001; SEI-ENG-DIAGNOSTIC-ORACLE-INDEPENDENCE-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

Assurance is not a permanent property of a component. It is a conclusion bound to specific evidence, scope, requirements, dependencies, trust anchors, methods and time.

When one input fails or is revoked, SEI must answer two questions without corrupting history:
1. Which conclusions are no longer justified?
2. Which conclusions remain valid because they do not depend on the failed input?

Naive recovery creates two opposite errors:
- **Under-invalidation:** dependent claims remain green after their support has failed.
- **Over-invalidation:** every claim is discarded, including independently supported claims that remain valid.

A third error is especially dangerous: repairing a component and silently rewriting old results so that the record appears as if the failure never occurred.

This proposal defines a conservative, dependency-aware lifecycle for containment, impact analysis, repair, reassessment and recovery.

## 2. Principles

1. **Contain first, diagnose second:** when a critical trust or integrity failure is detected, prevent further reliance on affected evidence before attempting repair.
2. **Preserve history:** never mutate a historical assurance result into a new result.
3. **Invalidate by dependency:** invalidate claims whose justification depends on the failed object, including transitive dependents.
4. **Preserve unaffected evidence:** retain claims only when their complete dependency closure remains valid and their scope still matches.
5. **No automatic resurrection:** repair of a source does not automatically restore claims previously invalidated by it.
6. **Recovery is a new evaluation:** recovered claims receive new revisions and evidence bindings.
7. **Revoke trust explicitly:** a trust-anchor compromise may invalidate evidence beyond the component where it was discovered.
8. **Partial containment is visible:** if enforcement reaches only some consumers, record the remaining exposure as PARTIALLY_CONTAINED or UNKNOWN.
9. **Fail closed at critical gates:** unresolved critical integrity, identity or authorization failures prevent affected claims from PASS.
10. **Authority is separate:** the evaluator may recommend containment and recomputation, but cannot create or waive governance requirements or authorize production changes.

## 3. Failure classes

Classify a failure before calculating impact. More than one class may apply.

- **EVIDENCE_INTEGRITY:** digest mismatch, malformed bundle, mutation or storage corruption.
- **PROVENANCE:** source identity or origin cannot be trusted.
- **TRUST_ANCHOR:** signing key, identity provider, root certificate, CI identity or other trust root is compromised or revoked.
- **EVALUATOR:** evaluator implementation, runtime, configuration or invocation context is compromised.
- **VERIFIER:** independent verifier or its expected inputs are compromised.
- **REQUIREMENT_AUTHORITY:** requirement source, policy version or decision rule is unauthorized or ambiguous.
- **SCOPE_DISCOVERY:** newly discovered resource, path or boundary makes prior coverage claims incomplete.
- **EXECUTION:** test, check, runner or observation failed, was skipped or did not execute as claimed.
- **SEMANTIC:** evidence is authentic but does not support the proposition attributed to it.
- **FRESHNESS:** evidence no longer applies to the current source, build, deployment, configuration or time window.
- **CONTRADICTION:** credible evidence conflicts with an existing claim.
- **AVAILABILITY:** required evidence or trust service is unavailable, without proof of compromise.

Availability failure must not be mislabeled as evidence of compromise. Conversely, integrity failure must not be treated as a routine availability interruption.

## 4. Separate object states

Do not overload one status field for incidents, evidence and claims.

### 4.1 Incident state

- DETECTED
- TRIAGED
- CONTAINMENT_REQUIRED
- CONTAINMENT_IN_PROGRESS
- PARTIALLY_CONTAINED
- CONTAINED
- INVESTIGATING
- REMEDIATION_IN_PROGRESS
- RECOVERY_VALIDATION
- CLOSED
- REOPENED

CLOSED means the incident's defined closure criteria are satisfied. It does not erase historical impact or prove every affected claim has recovered.

### 4.2 Evidence state

- REGISTERED
- INTEGRITY_VERIFIED
- PROVENANCE_VERIFIED
- ACCEPTED_FOR_CLAIM
- QUARANTINED
- REVOKED
- STALE
- SUPERSEDED
- DISPUTED
- UNAVAILABLE

An evidence item can retain an intact digest yet be REVOKED because its signer or source authority is no longer trusted. Integrity and trust are separate dimensions.

### 4.3 Claim disposition

- PASS
- FAIL
- BLOCKED
- UNKNOWN
- DISPUTED
- NOT_RUN
- STALE
- INVALIDATED
- OUT_OF_SCOPE

**INVALIDATED** means the prior conclusion can no longer be relied upon because a dependency or assumption was withdrawn. It is not necessarily a finding that the proposition is false. A fresh evaluation may later establish PASS or FAIL.

## 5. Dependency-aware impact analysis

For a failed object F:

1. Freeze the incident's observed time, discovery time and known scope.
2. Preserve the exact graph and assurance-case revision used before the incident.
3. Mark F and directly affected evidence/claims as affected.
4. Traverse reverse dependency edges to find every transitive dependent.
5. Distinguish mandatory support, optional support, provenance, execution and common-mode relationships.
6. Evaluate whether each affected edge is actually required by the authorized composition rule.
7. Mark claims INVALIDATED, STALE, DISPUTED or BLOCKED according to the failure semantics.
8. Preserve claims outside the dependency closure, but recheck shared trust anchors, scope and freshness.
9. Produce an impact manifest listing every affected and unaffected claim with rationale.
10. Have a separate verifier recompute the dependency closure and compare it with the evaluator's impact manifest.

A missing dependency edge is itself an assurance defect. If graph completeness is uncertain, the impact boundary is UNKNOWN and containment must be conservative. Do not claim that unaffected claims are safe merely because the graph omitted their dependency.

### 5.1 Dependency semantics

- **MANDATORY_SUPPORT:** failure invalidates the dependent claim.
- **ALTERNATIVE_SUPPORT:** failure removes one support path; claim may remain supported only if another authorized, genuinely sufficient and independent path survives.
- **PROVENANCE_DEPENDENCY:** loss of source authenticity invalidates conclusions relying on that source.
- **COMMON_MODE_DEPENDENCY:** failure may affect multiple nominally separate paths.
- **HISTORICAL_REFERENCE:** preserves lineage but does not necessarily invalidate current claim.
- **INFORMATIONAL:** does not support the claim; failure normally creates an incident record but does not itself invalidate the claim.

The edge type and its decision semantics must be authorized and versioned. An evaluator cannot relabel a mandatory edge as informational to preserve a PASS.

## 6. Trust-anchor failure and blast radius

Trust-anchor failure requires special handling because it can affect evidence that otherwise appears internally consistent.

Examples:
- compromised signing key: quarantine signatures made during the affected key-compromise interval, subject to key-specific incident analysis;
- compromised CI identity: distrust execution attestations issued by that identity for the affected period and scope;
- compromised identity provider: re-evaluate principal identities and authorization decisions derived from it;
- compromised evaluator build pipeline: assess evaluator binaries, provenance records and reports produced through the affected pipeline;
- compromised requirement authority: block decisions depending on the disputed requirement version until authority is re-established.

Do not assume all historical artifacts signed by a later-revoked key are automatically false. Determine compromise interval, key custody evidence, revocation semantics and independent corroboration. If the interval cannot be bounded, mark the affected time range UNKNOWN and use conservative containment.

A trust-anchor incident should record:
- anchor identity and version;
- asserted authority and dependent consumers;
- suspected/confirmed compromise interval;
- revocation event and effective time;
- affected signatures, identities, bundles and claims;
- propagation acknowledgements by enforcement point;
- consumers not reached or not independently verified.

## 7. Containment model

Containment is not merely setting an incident status to CONTAINED.

For each affected consumer or enforcement point, record:
- required containment action;
- responsible authority;
- command/request identity;
- acceptance and execution evidence;
- observed effective state;
- acknowledgement source and identity assurance;
- time and version;
- residual exposure.

Containment status:
- NOT_REQUIRED;
- REQUIRED;
- REQUESTED;
- ACCEPTED;
- EXECUTING;
- EFFECTIVE_VERIFIED;
- FAILED;
- UNKNOWN.

Overall incident containment:
- CONTAINED only when every required enforcement point is EFFECTIVE_VERIFIED or explicitly excluded by an authorized rule;
- PARTIALLY_CONTAINED when at least one required point is verified but another is failed or unknown;
- CONTAINMENT_IN_PROGRESS while actions remain outstanding;
- UNKNOWN when the enforcement inventory itself is incomplete.

A request acknowledgement is not proof of effective containment. A successful API response is not proof that all replicas, caches, workers or downstream consumers enforce the revocation.

This proposal does not authorize SEI to revoke credentials, disable services or alter production systems. Such actions require the relevant Owner or operational authority.

## 8. Recovery lifecycle

Recovery is a new, evidence-producing process:

### Phase A: Stabilize

- preserve incident artifacts and volatile evidence where authorized;
- contain affected reliance paths;
- prevent invalidated results from being presented as current PASS;
- record residual exposure and unobservable consumers.

### Phase B: Establish cause and boundary

- identify root cause and contributing conditions;
- bound affected source revisions, builds, configurations, identities, time intervals and trust anchors;
- document uncertainty where the interval or population cannot be established;
- update the dependency graph without overwriting its historical revision.

### Phase C: Remediate

- implement corrective action under separate authorization;
- preserve patch/build provenance;
- independently review the correction;
- ensure the fix does not merely suppress the detection signal or weaken the acceptance rule.

### Phase D: Validate the repair

- define a new validation plan before execution;
- test the original failure mode and relevant neighboring failure modes;
- test bypass paths, rollback, concurrency, restart and stale-cache behavior where relevant;
- verify the repaired component and its enforcement points independently;
- verify that the trust anchor and expected inputs are restored from a trustworthy root.

### Phase E: Reassess claims

- create a new assurance-case revision;
- collect new evidence;
- recompute dependency closure;
- re-evaluate every invalidated or stale claim;
- preserve claims that remain unaffected with explicit lineage;
- independently verify composition and report completeness.

### Phase F: Close or continue

- close only when closure criteria are met;
- retain unresolved limitations and residual risks;
- keep the incident open or partially contained if material exposure remains;
- do not convert incident closure into production approval or Owner adoption.

## 9. Historical integrity and non-resurrection

Every assurance result is immutable and bound to:
- assurance-case revision;
- source/build/configuration identity;
- requirement and decision-rule versions;
- evaluator/verifier versions;
- evidence manifest and graph revision;
- invocation and trust context;
- execution time and result.

A later repair creates a new result referencing the old one as superseded or recovered-from. It must not alter the old result's status, evidence, timestamps or limitations.

Example lineage:
- Result R1: PASS at revision 12.
- Incident I1: evaluator provenance compromised; R1 and dependent claims INVALIDATED for current reliance.
- Remediation M1: evaluator pipeline rebuilt and independently verified.
- Result R2: new evaluation at revision 19, PASS for the newly declared scope.
- R1 remains historically recorded as the original result, with an explicit incident link and invalidation event. It does not become PASS-again.

A repaired component cannot restore unrelated failed requirements. Each failed claim must be re-evaluated against its own acceptance criteria.

## 10. Partial recovery and unaffected claims

SEI should preserve unaffected assurance, but only with positive justification.

A claim may remain current if:
- it has no mandatory transitive dependency on affected objects;
- it does not share a compromised trust anchor or common-mode dependency;
- its scope, source, requirements and evidence remain current;
- no new contradiction or scope discovery affects it;
- an independent impact verifier confirms the dependency analysis.

If any condition is unknown, the claim is not automatically preserved as PASS. Mark it UNKNOWN, BLOCKED or STALE as appropriate.

Partial recovery report must include:
- claims invalidated;
- claims still valid and why;
- claims not assessed due to incomplete graph;
- claims awaiting re-evaluation;
- alternative support paths that survived;
- common-mode dependencies and residual risk.

## 11. Repeated failure and rollback

A recovery can fail or introduce a new defect. Therefore:
- each remediation attempt has a unique identity and immutable artifact;
- rollback restores a known prior artifact but does not restore trust in compromised evidence;
- a failed recovery validation keeps affected claims invalidated;
- repeated incidents link to prior incidents without collapsing them;
- recurring root causes trigger a separate systemic-corrective-action proposal;
- closure criteria must not be weakened after a failed validation without authorized change control.

Rollback is not proof of recovery. It is an action whose result must itself be verified.

## 12. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| FR-01 | Mandatory evidence digest mismatch | Quarantine evidence and invalidate dependent claims |
| FR-02 | One alternative support path fails, another survives | Re-evaluate authorized alternative path; do not auto-fail or auto-pass |
| FR-03 | Shared trust anchor compromised | Propagate impact to every dependent path |
| FR-04 | Dependency graph omits a real edge | Mark impact completeness UNKNOWN; conservative containment |
| FR-05 | Evaluator marks its own incident contained | Require independent per-enforcement-point evidence |
| FR-06 | Revocation request accepted but not effective | Do not mark CONTAINED |
| FR-07 | One replica does not acknowledge revocation | PARTIALLY_CONTAINED or UNKNOWN |
| FR-08 | Historical PASS is edited after repair | Reject mutation; create a new result |
| FR-09 | Repair occurs without re-running failed claim | Claim remains INVALIDATED |
| FR-10 | Unaffected claim shares compromised CI identity | Reassess; do not preserve solely by direct-edge absence |
| FR-11 | Revoked key has uncertain compromise interval | Quarantine uncertain interval and disclose boundary |
| FR-12 | New source discovery expands impact universe | Reopen impact analysis and invalidate completeness claim |
| FR-13 | Recovery test uses same compromised oracle | Recovery assurance BLOCKED or independence limitation disclosed |
| FR-14 | Patch suppresses test rather than fixes defect | Validation fails |
| FR-15 | Rollback restores code but not trust anchor | Claims remain invalidated |
| FR-16 | Incident closed while required consumer is UNKNOWN | Reject closure |
| FR-17 | A disputed evidence source is silently deleted | Preserve evidence and mark affected claims DISPUTED |
| FR-18 | Old result is presented without incident linkage | Report verifier detects missing invalidation lineage |
| FR-19 | New result uses old evidence outside its validity interval | Mark STALE/BLOCKED |
| FR-20 | Recovery scope is narrower than original assurance scope | Recovered claim must be narrowed; uncovered scope UNKNOWN |
| FR-21 | One child failure is hidden by a parent aggregate | Independent composition verifier detects omission |
| FR-22 | Corrective action changes acceptance threshold | Require authorized requirement/decision-rule revision |
| FR-23 | Recovery validation passes but residual exposure remains | Report conditional/partial recovery, not full containment |
| FR-24 | Repeated failure follows prior closure | Reopen or link new incident; preserve previous history |

## 13. Bounded v0.1 recommendation

Do not implement an automated production incident-response system as part of DSA v0.1.

A bounded offline prototype may:
- ingest immutable evidence and claim dependency records;
- classify incident/evidence/claim states;
- compute reverse dependency closure;
- identify mandatory and alternative support paths;
- flag shared trust-anchor dependencies;
- generate an impact manifest;
- compare evaluator impact output with an independent verifier;
- create a new assurance-case revision for hypothetical recovery;
- verify that historical results remain byte-for-byte unchanged;
- produce explicit unknown and residual-exposure reports.

It must not:
- revoke keys or credentials;
- modify production deployments;
- change access policy;
- automatically mark external enforcement effective;
- close operational incidents based solely on self-attested status;
- restore a prior PASS without a new evaluation.

## 14. Acceptance criteria

A future implementation must demonstrate:
1. Incident, evidence and claim states are separate and schema-validated.
2. Failure classes are typed and preserve uncertainty.
3. Reverse dependency closure includes transitive and common-mode dependencies.
4. Mandatory versus alternative support semantics are explicit and authorized.
5. Missing graph edges or incomplete discovery prevent claims of complete impact analysis.
6. Trust-anchor compromise propagates to all dependent evidence and claims.
7. Containment requires verified effective state for every required enforcement point.
8. Partial/unknown containment remains explicit.
9. Historical results are immutable and cryptographically/integrity-bound.
10. Recovery creates new assurance-case and result revisions.
11. Invalidated claims cannot automatically resurrect after component repair.
12. Unaffected claims survive only after dependency, trust and scope checks.
13. Independent verification checks impact closure and recovery composition.
14. Failed recovery and rollback preserve invalidation.
15. Adversarial tests FR-01 through FR-24 pass or receive explicit scoped dispositions.
16. Incident closure cannot silently imply Owner adoption, deployment authorization or full assurance.

## 15. Limitations and unresolved questions

- Impact analysis is only as complete as the dependency and enforcement inventories.
- Common-mode dependencies may be hidden or undocumented.
- Revocation propagation can be asynchronous and partially observable.
- Trust compromise intervals may be impossible to establish precisely.
- A successful repair test cannot prove absence of all regressions.
- Human judgement and operational authority remain necessary for incident severity and closure.
- The model does not itself provide incident response, key management, deployment control or continuous monitoring.

## 16. Authorization and current status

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
