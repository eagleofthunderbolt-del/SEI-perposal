# Assurance Under Partial Failure and Degraded Operation

**Record:** SEI-ENG-ASSURANCE-DEGRADED-OPERATION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Related:** SEI-ENG-ASSURANCE-FAILURE-CONTAINMENT-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001; SEI-ENG-ASSURANCE-EVIDENCE-FRESHNESS-001; SEI-ENG-ASSURANCE-EVIDENCE-ACQUISITION-001; SEI-ENG-ASSURANCE-LIFECYCLE-AUTHORITY-001; SEI-ENG-ASSURANCE-SYSTEM-BOUNDARY-COMPLETENESS-001  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or production changes.

## 1. Executive summary

Assurance systems themselves operate under imperfect conditions. Evidence sources can become unavailable, collectors can fail, evaluators can time out, dependency graphs can be incomplete, trust anchors can be revoked, and recovery can be partial. A robust assurance system must preserve what remains justified without pretending that missing evidence is healthy or reflexively invalidating every unrelated conclusion.

This proposal defines a **Degraded Assurance State (DAS)** model and a **Degraded Operation Assessment Record (DOAR)**. It separates:
- system availability from assurance availability;
- partial evidence from complete evidence;
- unaffected claims from claims whose dependencies failed;
- fail-closed enforcement from service-wide shutdown;
- temporary fallback from silent bypass;
- recovery of a component from restoration of assurance;
- historical conclusions from current reliance decisions.

The central principle is:

**Degradation must narrow the claims the system is willing to make and the actions it is willing to authorize, in proportion to the affected dependency and risk. It must never convert missing evidence into a positive assurance result.**

This is a research proposal only. It does not assert that any live SEI component currently implements these mechanisms.

## 2. Problem statement

A simplistic system may respond to a partial failure in one of two unsafe ways:
1. fail open, allowing actions because evidence or checks are unavailable; or
2. fail globally, discarding all assurance even when some claims are independent and remain supported.

Both are poor designs. The first converts outage into unauthorized confidence. The second destroys useful separation and can encourage operators to bypass controls.

Examples of partial failure:
- one evidence source is unavailable while others remain healthy;
- a collector loses access to one tenant or page;
- an evaluator crashes after producing some results;
- a dependency graph cannot be fully resolved;
- one trust anchor is revoked;
- a policy service is unavailable;
- a monitor feed is delayed or has a cursor gap;
- a report store is read-only;
- an independent reviewer is unavailable;
- a recovery process restores data but not provenance or consistency.

The system needs explicit states, dependency-scoped consequences, safe degraded behavior, and independently verified recovery.

## 3. Definitions

- **Degraded operation:** operation with one or more known limitations affecting evidence acquisition, evaluation, enforcement, reporting or recovery.
- **Degraded Assurance State (DAS):** explicit state describing what assurance capabilities remain available and their limitations.
- **Degraded Operation Assessment Record (DOAR):** immutable record of a particular degraded condition and its impact.
- **Affected claim:** claim whose required evidence, evaluator, trust anchor, policy or dependency is affected.
- **Unaffected claim:** claim for which the failed component is not a material dependency and whose own evidence remains adequate and current.
- **Safe fallback:** pre-authorized behavior that preserves required safety constraints while reducing functionality.
- **Fail-closed:** deny or withhold the specific action or conclusion whose mandatory assurance condition cannot be established.
- **Global fail-closed:** stop all actions regardless of dependency; generally excessive unless required by a shared critical trust failure.
- **Assurance partition:** set of claims and operations sharing a dependency or trust boundary.
- **Recovery candidate:** component that appears restored but has not yet passed assurance recovery checks.
- **Assurance restored:** required recovery evidence and independent checks establish that the affected assurance function is fit to resume within a declared scope.

## 4. Degraded Assurance State model

The state model should be multidimensional rather than a single health light.

### 4.1 Capability dimensions
Track at least:
- evidence acquisition;
- source reachability and authority;
- collection completeness;
- evaluation execution;
- evaluator integrity and version;
- policy and requirement retrieval;
- dependency resolution;
- trust-anchor and identity verification;
- decision authorization;
- enforcement;
- reporting and audit persistence;
- independent review;
- recovery verification.

### 4.2 Per-capability states
- **AVAILABLE:** capability is functioning within its declared contract.
- **DEGRADED:** capability operates with known limitations.
- **UNAVAILABLE:** capability cannot perform its required function.
- **UNTRUSTED:** output or process integrity/authority cannot be established.
- **UNKNOWN:** insufficient evidence to classify.
- **RECOVERING:** component is back but restoration criteria are incomplete.
- **NOT_APPLICABLE:** documented reason the capability is not required for this assessment.

These states must not be collapsed into a single numeric score.

### 4.3 Overall disposition
For a specific claim or operation:
- **SUPPORTED_WITHIN_SCOPE:** all mandatory assurance conditions hold.
- **SUPPORTED_WITH_LIMITATIONS:** authorized bounded limitations exist and are disclosed.
- **BLOCKED:** a mandatory condition cannot be established.
- **UNKNOWN:** evidence is insufficient to determine the disposition.
- **DISPUTED:** material conflicting evidence exists.
- **NOT_ASSESSED:** no valid assessment completed.

Overall project availability and claim assurance disposition are separate outputs.

## 5. Degraded Operation Assessment Record (DOAR)

Each DOAR should include:
- record ID and schema version;
- incident/degradation ID;
- affected component, capability and environment;
- start time, detection time and known time uncertainty;
- source of detection and confidence;
- failure mode and observed symptoms;
- last known good state and supporting evidence;
- expected versus observed population/coverage;
- dependency graph revision;
- affected and unaffected claim inventory;
- mandatory gates and operation classes affected;
- fallback behavior and authority;
- actions denied, restricted or allowed;
- operator/decision authority and conflict declarations;
- evidence and event references;
- recovery criteria and required reviewers;
- expiry/reassessment trigger;
- unresolved uncertainty and residual risk.

A DOAR is append-only. Later discoveries supplement it; they do not erase the initial failure boundary or contemporaneous decision.

## 6. Dependency-scoped degradation

Impact must be computed from an explicit, versioned dependency graph.

For each affected component:
1. identify direct dependents;
2. traverse transitive dependencies;
3. distinguish mandatory from optional dependencies;
4. identify shared trust anchors and common-mode dependencies;
5. map affected claims and operation classes;
6. identify claims that remain independent;
7. record unknown graph edges and discovery limits.

An unknown dependency must not be treated as an absent dependency. If the graph is incomplete, the system must widen the uncertainty boundary or block claims whose safety depends on proving independence.

Do not globally invalidate unaffected claims merely because they share a repository or dashboard. Conversely, do not claim independence based only on separate names or processes.

## 7. Fail-closed boundaries and safe fallback

Fail-closed should apply to the smallest safely separable action or claim, not automatically to the entire product.

Examples:
- If a required authorization policy cannot be retrieved, deny the protected action.
- If an optional report renderer fails after a valid immutable evaluation bundle is persisted, preserve the evaluation and mark presentation unavailable.
- If one external evidence source is unavailable, block claims that require it while retaining independent claims supported by other sources.
- If report persistence fails, do not claim an auditable completed evaluation unless an approved durable fallback exists.
- If the evaluator is untrusted, do not use its output even when evidence acquisition succeeded.

A fallback must be explicitly pre-authorized, bounded, observable and reversible. It must not bypass authentication, mandatory evidence, policy checks or audit requirements.

## 8. Degradation policy matrix

A future implementation should use a predeclared matrix mapping:
- failure mode;
- affected capability;
- affected claim class;
- required assurance gates;
- permitted fallback;
- denied operations;
- maximum fallback duration;
- escalation authority;
- recovery evidence.

No runtime improvisation should silently invent a new degraded mode. Emergency overrides, where permitted by governing policy, must be separately recorded, time-bounded and attributable.

## 9. Partial evaluation and result integrity

Partial results are useful only when their boundaries are explicit.

A partial evaluation must state:
- which checks started, completed, failed or were skipped;
- the denominator and expected check population;
- whether the evaluator completed its own integrity checks;
- whether results are provisional or final;
- which claims can be independently evaluated;
- which mandatory checks remain outstanding;
- whether the report is durable and reproducible.

A partial run must never be serialized as a complete PASS. If evaluation stops halfway, completed sub-results may be retained as partial observations, but the overall claim disposition remains BLOCKED, UNKNOWN or NOT_ASSESSED as appropriate.

## 10. Trust and common-mode failure

Degraded operation can conceal shared failure:
- evidence collector and evaluator use the same compromised library;
- two monitors depend on one event bus;
- policy retrieval and identity verification share one provider;
- independent reviewers receive the same incomplete packet;
- backup and primary stores share credentials or control plane;
- recovery validation uses the same defective collector.

The DOAR must record common dependencies and the independence basis for any corroboration. Multiple green indicators do not constitute independent evidence when they share a failure domain.

If a critical trust anchor is compromised, invalidate or quarantine dependent outputs according to the dependency graph. Preserve unaffected historical records, but do not continue current reliance on outputs whose authenticity is no longer supportable.

## 11. Recovery and restoration of assurance

A service becoming reachable again is not equivalent to assurance being restored.

Recovery sequence:
1. detect and bound the failure interval;
2. preserve logs, cursor positions, last-known-good state and partial outputs;
3. restore the component using authorized procedures;
4. verify identity, version, configuration and trust anchors;
5. reconcile missed events and incomplete source populations;
6. re-run affected collection and evaluation steps;
7. verify report integrity and durable audit persistence;
8. evaluate dependent claims against current requirements and policy;
9. obtain required independent review;
10. authorize resumption within a specific scope;
11. close the degradation record without deleting historical uncertainty.

Recovery criteria must be defined before the failure where practical. A green process heartbeat alone is insufficient.

## 12. Degraded state duration and escalation

Each degraded state should have:
- entry criteria;
- maximum tolerated duration;
- escalation threshold;
- owner/authority;
- notification route;
- permitted operations;
- reassessment cadence;
- exit criteria.

If a degraded state exceeds its limit, escalate according to policy. Do not automatically extend fallback duration because remediation is inconvenient.

If duration cannot be bounded due to missing timestamps or feed gaps, disclose that fact and apply the stricter relevant policy.

## 13. Reporting and user/operator communication

Reports must distinguish:
- system unavailable;
- assurance capability unavailable;
- claim blocked;
- claim unknown;
- partial result;
- fallback active;
- recovery candidate;
- assurance restored.

Avoid ambiguous labels such as "mostly healthy" or "green with warnings" unless accompanied by exact capability and claim dispositions.

Every report should expose:
- affected scope;
- unaffected scope and why it is unaffected;
- missing evidence;
- fallback and restriction;
- start/detection time and uncertainty;
- current recovery stage;
- next required action and authority.

## 14. Bounded offline validation recommendation

If later selected as an authorized engineering Task, a deterministic offline prototype may:
- validate DOAR schema and state transitions;
- simulate independent and shared dependency failures;
- compute affected claim sets over a fixture dependency graph;
- distinguish mandatory from optional dependencies;
- enforce per-operation fail-closed behavior;
- preserve unaffected claim results where independence is demonstrated;
- represent incomplete dependency graphs as UNKNOWN;
- prevent partial evaluations from producing complete PASS;
- simulate feed gaps, evaluator crash and report-store outage;
- model recovery stages and required evidence;
- preserve historical failure records and then/now views;
- produce deterministic degraded-operation reports.

It must not:
- connect to production systems;
- mutate real policy or claims;
- grant emergency access;
- bypass authorization or mandatory gates;
- infer independence from naming or process separation;
- claim real-world resilience from synthetic fixtures;
- execute arbitrary commands supplied by a manifest.

## 15. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| DG-01 | One optional report renderer fails | Preserve durable evaluation; report presentation degraded |
| DG-02 | Mandatory evaluator fails | Affected claim BLOCKED/UNKNOWN |
| DG-03 | Evidence source unavailable | Dependent claims restricted; no positive inference |
| DG-04 | Collector skips one tenant | Scope completeness UNKNOWN for affected tenant |
| DG-05 | Unknown dependency edge | Do not assert independence |
| DG-06 | Two monitors share one event bus | Common-mode dependency disclosed |
| DG-07 | Evaluator returns partial results then crashes | No complete PASS |
| DG-08 | Partial report omits skipped checks | Integrity/denominator validation fails |
| DG-09 | Audit persistence unavailable | No auditable completion claim absent approved fallback |
| DG-10 | Policy service unavailable | Protected action denied |
| DG-11 | Identity provider unavailable | No implicit authenticated identity |
| DG-12 | Trust anchor revoked | Dependent current outputs quarantined/invalidated |
| DG-13 | One claim dependency fails, unrelated claim remains supported | Preserve independent claim with rationale |
| DG-14 | Dependency graph itself is stale | Widen uncertainty or block |
| DG-15 | Shared credential compromises primary and backup | Treat as common failure domain |
| DG-16 | Green heartbeat but collection cursor has gap | Feed remains degraded |
| DG-17 | Event bus resumes without replay reconciliation | Recovery not complete |
| DG-18 | Evaluator version changes during run | Pin version or split/reject evaluation |
| DG-19 | Recovery process reachable but trust configuration unverified | RECOVERING, not AVAILABLE |
| DG-20 | Restored collector uses old credentials | Recovery fails |
| DG-21 | Recovery does not reconcile missed pages | Completeness UNKNOWN |
| DG-22 | Report store returns stale cached result | Detect freshness/version mismatch |
| DG-23 | Emergency fallback has no expiry | Reject fallback authorization |
| DG-24 | Operator silently bypasses mandatory gate | Record/deny unauthorized bypass |
| DG-25 | Fallback exceeds maximum duration | Escalate and restrict |
| DG-26 | Global shutdown applied despite proven independent claims | Flag overbroad containment decision |
| DG-27 | Fail-open action occurs during evaluator outage | Critical test failure |
| DG-28 | Two reviewers share same incomplete source packet | Independence limitation disclosed |
| DG-29 | Partial evaluation denominator is unknown | Overall result UNKNOWN |
| DG-30 | One check times out but is labeled PASS | Reject invalid result |
| DG-31 | Degraded state starts before detection timestamp | Preserve interval uncertainty |
| DG-32 | Clock uncertainty prevents duration calculation | Do not invent duration |
| DG-33 | Historical PASS is overwritten after failure | Preserve immutable then-view |
| DG-34 | Recovery passes using same defective collector | Common-mode recovery test fails |
| DG-35 | Affected claim is not linked to failed dependency | Impact completeness test fails |
| DG-36 | Unaffected claim shares only a non-material component | Retain only with documented independence/materiality |
| DG-37 | Mandatory and optional dependencies are conflated | Policy/schema validation fails |
| DG-38 | Fallback changes behavior but is not reported | Reporting conformance fails |
| DG-39 | Degraded state has no owner or escalation path | Reject state transition |
| DG-40 | Recovery authorization is self-approved contrary to policy | Reject/flag authority violation |
| DG-41 | Service returns but audit trail is missing | Assurance remains degraded |
| DG-42 | Backlog replay duplicates events | Idempotent reconciliation |
| DG-43 | Backlog replay misses events | Recovery blocked |
| DG-44 | One tenant's failure causes cross-tenant data exposure in fallback | Critical isolation failure |
| DG-45 | Recovery changes configuration unexpectedly | Reassess environment equivalence |
| DG-46 | Partial fallback continues after policy revocation | Immediate restriction/invalidation |
| DG-47 | Degraded status is hidden behind global green dashboard | Report must expose per-capability/per-claim states |
| DG-48 | Unknown is coerced to false/healthy | Reject lossy state mapping |
| DG-49 | System closes incident on process health alone | Recovery criteria not satisfied |
| DG-50 | All dependencies appear restored but independent review is mandatory and absent | Assurance restoration blocked |

## 16. Acceptance criteria

A future prototype must:
1. represent capability and claim dispositions separately;
2. preserve AVAILABLE, DEGRADED, UNAVAILABLE, UNTRUSTED, UNKNOWN and RECOVERING distinctly;
3. calculate affected claims from a versioned dependency graph;
4. preserve unknown edges as uncertainty;
5. distinguish mandatory from optional dependencies;
6. enforce fail-closed behavior at the smallest safe operation boundary;
7. reject unauthorized or unbounded fallback;
8. prevent partial evaluations from yielding complete PASS;
9. preserve unaffected claims only when independence is evidenced;
10. detect shared failure domains and common-mode dependencies;
11. require feed reconciliation and trust verification during recovery;
12. preserve immutable historical failure and evaluation records;
13. require applicable independent review before assurance restoration;
14. generate deterministic reports with exact limitations and scope;
15. demonstrate all behavior only against synthetic fixtures and disclose that limitation.

## 17. Limitations and unresolved questions

- Dependency graphs may be incomplete or stale.
- Fine-grained isolation can be difficult where components share infrastructure.
- Some failures affect broad trust boundaries and legitimately require global restriction.
- Safe fallback behavior is domain- and operation-specific and needs authorized policy.
- Recovery may require evidence unavailable during the original failure.
- Independent review can itself be unavailable or compromised.
- Synthetic tests cannot establish production resilience or operational effectiveness.
- A partial result can be useful but must never be mistaken for a complete assurance result.
- The model does not define incident response policy or authorize emergency overrides.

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

**Disposition:** supplementary background proposal only. It defines a bounded way to represent partial failure, degraded assurance, scoped restrictions and recovery verification. It does not assert live SEI resilience, amend governance or authorize engineering execution.
