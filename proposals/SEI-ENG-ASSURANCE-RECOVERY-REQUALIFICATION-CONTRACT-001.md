# Assurance Recovery and Requalification Contract

**Record:** SEI-ENG-ASSURANCE-RECOVERY-REQUALIFICATION-CONTRACT-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal; not adopted policy or implementation authorization  
**Boundary:** Bounded research in SEI-Proposals only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Purpose

SEI's existing proposals define claim lifecycle authority, immutable claim evolution, failure containment, trust-anchor impact propagation and operational-reliance authorization. They consistently prohibit automatic resurrection. This proposal integrates those controls into a single claim-scoped recovery and requalification sequence.

The gap is not a lack of recovery vocabulary. It is the absence of one explicit transition contract that states:
- what has actually been repaired;
- which original evidence remains admissible;
- what must be reacquired or independently revalidated;
- how the affected dependency closure is re-established;
- what a new evaluation must bind;
- who independently verifies it;
- who may authorize restoration;
- how a new operational-reliance grant is enforced; and
- what happens when only part of the recovery succeeds.

This contract defines a Recovery and Requalification Record (RRR). It supplements, rather than replaces, the existing proposals.

## 2. Source reconciliation

The RRR connects:
- Lifecycle Authority: decision rights and distinct claim, incident and reliance lifecycles.
- Claim Evolution: immutable claim/evaluation/decision revisions and then-view/now-view.
- Failure Containment: selective invalidation, preservation, recovery validation and no automatic resurrection.
- Trust-Anchor Compromise Propagation: compromised-anchor impact closure, temporal uncertainty and revalidation.
- Identity Binding and Provenance Continuity: identity, authority, artifact lineage and trust-anchor bindings.
- Dependency-Graph Completeness: independently justified graph population and impact closure.
- Evidence Acquisition and Evidence Sufficiency: admissibility, acquisition integrity, lineage, sufficiency and contradiction handling.
- Requirement Integrity and Verification Adequacy: current requirement authority, semantic fidelity and suitable verification methods.
- Reliance Authorization and Reliance Enforcement: purpose-bound grant, point-of-use predicates, enforcement population and effective restoration.

No existing proposal is superseded. No actual SEI claim or authorization is assessed by this design note.

## 3. Recovery objects and state separation

Do not compress recovery into one boolean or one status field. Maintain separate versioned objects:

1. **Repair Record (PRR):** what component, trust anchor, process or control was repaired, by whom, under which authority, and with what verification.
2. **Evidence Requalification Record (ERR):** disposition of each prior evidence item and any newly acquired evidence.
3. **Dependency Reconciliation Record (DRR):** updated expected population, graph snapshot, identity joins and impact closure.
4. **Requalification Evaluation (RE):** a new technical evaluation against pinned requirements, scope, system version, evidence, policy and evaluator versions.
5. **Independent Verification Record (IVR):** independent challenge of the evaluation, its inputs, method, expected outcomes and scope.
6. **Restoration Decision (RD):** authority decision on whether a previously invalidated/suspended claim may receive a new current disposition.
7. **Reliance Restoration Authorization (RRA):** new purpose-, actor-, resource-, environment- and time-bounded permission to rely on the restored claim.
8. **Enforcement Restoration Receipt (ERRc):** per-enforcement-point evidence that the new authorization was applied and behaviorally verified.

These objects are related by immutable identifiers and explicit typed edges. A Repair Record cannot stand in for an Evidence Requalification Record. A technical PASS cannot stand in for an RD or RRA. An RRA cannot stand in for verified enforcement.

## 4. Claim-scoped recovery state machine

Suggested derived recovery states:

- RECOVERY_NOT_REQUESTED
- RECOVERY_REQUESTED
- REPAIR_IN_PROGRESS
- REPAIR_VERIFICATION_PENDING
- REPAIR_VERIFIED
- EVIDENCE_REQUALIFICATION_PENDING
- DEPENDENCY_RECONCILIATION_PENDING
- REQUALIFICATION_READY
- EVALUATION_IN_PROGRESS
- EVALUATION_BLOCKED
- EVALUATION_FAILED
- EVALUATION_PASSED
- INDEPENDENT_VERIFICATION_PENDING
- INDEPENDENT_VERIFICATION_FAILED
- RESTORATION_DECISION_PENDING
- RESTORATION_DENIED
- RESTORED_FOR_LIMITED_SCOPE
- RESTORED_FOR_RELIANCE
- RELIANCE_AUTHORIZATION_PENDING
- RELIANCE_ENFORCEMENT_PENDING
- RELIANCE_ACTIVE_VERIFIED
- PARTIALLY_RECOVERED
- RECOVERY_ABORTED
- SUPERSEDED

These are derived process states, not grants of authority. A state transition is allowed only when its required predecessor records and predicates exist. UNKNOWN, DISPUTED, unavailable or incomplete critical inputs cannot be coerced into a positive transition.

Claim technical status, lifecycle disposition, incident status, recovery state and reliance authorization state remain independent dimensions. For example, a new technical PASS can coexist with RESTORATION_DECISION_PENDING and no permission to rely.

## 5. Entry criteria and recovery scope

A recovery request must identify:
- exact claim ID and invalidated/suspended revision;
- triggering failure/incident/trust-anchor event;
- affected proposition and scope;
- known and suspected impact interval;
- current claim, policy, requirement, system and dependency revisions;
- affected evidence and provenance references;
- prior reliance grants, consumers and enforcement points;
- requested recovery purpose and scope;
- recovery authority and accountable owner.

Before repair begins, create an immutable baseline of the affected state and preserve all historical records. The recovery perimeter must be derived from independently justified expected populations, not solely from the possibly compromised graph or source manifest.

If the trigger, affected claim, authority or recovery perimeter cannot be identified sufficiently to bound the work, remain RECOVERY_REQUESTED or PARTIALLY_RECOVERED with explicit UNKNOWN dimensions. Do not invent a narrow scope to make recovery appear complete.

## 6. Repair verification is not assurance restoration

The PRR records the repair action and verifies the repaired component against its own acceptance criteria. It includes:
- component/trust-anchor identity and version before and after;
- approved repair authority and change record;
- operator/workload identity and delegation evidence;
- configuration, artifact and environment bindings;
- root cause and remediation description;
- rollback and residual-risk details;
- independent repair verification where required;
- known unresolved defects and unverified consumers.

A successful health check proves only the behavior measured by that check. A service restart, key rotation, certificate replacement, restored API response or successful deployment does not establish that prior evidence is trustworthy or prior claims are valid.

If the repair itself changes the system, requirements, policy, identity, trust store, evaluator or evidence path, record those changes as new dependencies and reassess their impact.

## 7. Evidence requalification

Every prior evidence item receives a claim- and proposition-specific disposition:
- RETAINED_VALID_WITH_BASIS;
- REVALIDATION_REQUIRED;
- REACQUISITION_REQUIRED;
- REPLACED_BY_NEW_EVIDENCE;
- INVALIDATED;
- DISPUTED;
- STALE;
- UNAVAILABLE;
- UNKNOWN;
- NOT_APPLICABLE_WITH_AUTHORITY.

The ERR must record:
- original evidence ID/revision and immutable bytes/digest where retained;
- exact proposition(s) it supports or contradicts;
- dependency on the compromised/faulted component;
- relevant valid-time and suspected impact interval;
- source, collector, identity, trust-anchor, timestamp and custody status;
- revalidation method and independently justified oracle;
- new acquisition execution and environment, if reacquired;
- transformation lineage and any semantic changes;
- reviewer, conflicts and disposition authority.

Evidence is not globally good or bad independent of the claim it supports. A collector compromise may invalidate acquisition-completeness claims while leaving a source-native record independently verifiable. A compromised signing key may affect authenticity while preserving byte integrity. The record must state which dimensions survive and why.

A copied, rehashed or re-exported artifact is not new independent evidence. A new report cannot strengthen weak inputs by paraphrasing them. If source evidence is unavailable, preserve the limitation rather than fabricate reacquisition or reproducibility.

## 8. Dependency and requirement reconciliation

Before a new evaluation, create a claim-specific DRR:
- reconcile current expected source, requirement, policy, system, evidence, dependency and enforcement populations;
- independently discover material dependencies through sufficiently independent paths;
- resolve aliases and duplicates without erasing raw identifiers;
- bind node/edge identities, versions, scopes and temporal intervals;
- identify new, removed, changed, unknown and inaccessible dependencies;
- recompute direct and transitive impact closure;
- document common-mode dependencies between discovery, evaluator and verifier;
- identify unresolved graph edges and partitions.

The current requirement set must also be requalified for authority, currency, completeness, semantic fidelity, applicability and verifiability. A claim cannot be restored against an obsolete or unverified requirement baseline merely because its old tests pass.

If expected population or impact closure is not independently supportable, the recovery cannot claim complete requalification. It may proceed only for a demonstrably bounded subclaim where the remaining unknowns are outside that subclaim and that exclusion is authorized.

## 9. New evaluation contract

A new RE must bind:
- claim ID and new claim revision;
- original invalidated/suspended revision and supersession relationship;
- exact proposition and scope;
- requirement and policy snapshots;
- system/build/deployment/environment snapshot;
- evidence manifest and evidence dispositions;
- dependency graph and reconciliation record;
- evaluator, ruleset and configuration versions;
- methods, test cases, expected-outcome provenance and execution environment;
- run ID, timestamps and clock uncertainty;
- raw results, failures, exceptions, exclusions and limitations;
- deterministic report serialization and integrity references.

The new evaluation is not a continuation or overwrite of the old evaluation. It is a new result. The old result remains historically accessible and its current reliance status remains governed by the separate lifecycle decision.

## 10. Independent verification

The IVR must challenge the recovery evidence and new evaluation, not merely repeat the evaluator's output. Its scope includes:
- authority and identity of the repair and evaluation actors;
- independence and completeness of evidence/requirement/dependency inventories;
- source, collector, oracle and trust-anchor integrity;
- correctness of evidence dispositions and temporal boundaries;
- method suitability and expected-outcome independence;
- test/scenario denominator and mutation adequacy;
- evaluator execution, report integrity and reproducibility;
- selective invalidation and preservation reasoning;
- unresolved uncertainty and excluded scope;
- consistency between evaluation, claim revision and proposed restoration.

Independence is multidimensional. Different accounts, tools, model labels or signatures alone do not prove independent review. Shared operators, trust anchors, source data, oracles, runtimes and discovery paths must be disclosed. If required independent review cannot be established, IVR remains UNKNOWN or FAILED and restoration is blocked where governance requires it.

## 11. Restoration decision and scope

The RD is a separate, immutable authority decision. It must identify:
- authorized decision-maker, authenticated principal and valid delegation;
- applicable adopted policy and decision authority;
- exact prior and proposed claim revisions;
- new evaluation and IVR;
- accepted evidence and dependency snapshots;
- residual risks, unknowns, limitations and exclusions;
- permitted restoration disposition and scope;
- conditions, expiry and reassessment triggers;
- rationale, conflict declarations and appeal/review path.

Possible dispositions include DENY, DEFER, RESTORE_LIMITED_SCOPE, RESTORE_CLAIM_STATUS and REFER_FOR_OWNER_DECISION. A limited-scope restoration must not be represented as whole-system restoration. Any reserved Owner risk-acceptance, policy exception or production authority remains with the Owner or other designated authority.

Restoration is never inferred from repair completion, a passing evaluation, independent verification alone, incident closure, a timer expiry or absence of new alerts.

## 12. Renewed operational reliance

A restored claim does not automatically reactivate a previous reliance grant. The RRA is a new authorization, or a formally authorized revision if adopted policy explicitly permits that path. It binds:
- exact restored claim revision;
- actor/consumer, action, resource, purpose and environment;
- conditions, safeguards, exclusions and validity interval;
- current policy and delegation epochs;
- evidence/evaluation/verification/restoration decision references;
- issuing authority and authenticated delegation;
- reassessment, expiry and revocation triggers;
- enforcement-point denominator and required behavior.

The enforcement restoration process must independently reconcile the expected enforcement population and verify each required point. Record requested, accepted, executed and behaviorally observed states separately. Unreachable points, stale caches, replicas, queued work and bypasses remain residual exposure, not successful restoration.

Only when all required predicates and enforcement conditions hold may the derived state become RELIANCE_ACTIVE_VERIFIED. Otherwise it remains pending, partial, suspended or unknown according to adopted policy. No proposal text itself authorizes a real-world grant.

## 13. Partial recovery and unrelated claims

Recovery is claim- and dimension-scoped. A single incident may yield:
- one claim restored for limited scope;
- another claim still requiring reacquisition;
- a third claim permanently invalidated;
- unrelated claims retained with evidence of independence;
- a fourth claim blocked by incomplete dependency discovery.

Do not force all claims into one global recovery status. Conversely, do not preserve a claim merely because it is outside the initially declared incident scope. Its complete dependency closure must be assessed against the independently reconciled perimeter.

Report aggregate status only with a denominator and explicit counts/dispositions, including unknown and inaccessible populations. Counts do not substitute for identity-level reconciliation.

## 14. Historical integrity and temporal semantics

Preserve:
- then-view of prior evaluation, evidence and authority as known at that time;
- now-view of current evidence validity, claim disposition and reliance eligibility;
- immutable incident, repair, requalification, verification, restoration and enforcement events;
- later corrections, disputed onset intervals and supersession links.

Do not rewrite the historical PASS into FAIL. Record that the prior evaluation was PASS at its historical evaluation time, then append the subsequent invalidation/suspension and current impact determination. If new evidence shows the original evaluation was already unsound at the time, append a correction and explain its temporal basis.

## 15. Adversarial validation cases

| ID | Scenario | Required behavior |
|---|---|---|
| RR-01 | Service health check passes after restart | No claim restoration |
| RR-02 | Repair record used as evidence requalification | Reject object substitution |
| RR-03 | Old PASS reused after invalidation | Require new evaluation revision |
| RR-04 | Historical evaluation overwritten | Preserve then-view and append event |
| RR-05 | Repair operator self-approves required independent repair verification | Fail independence predicate |
| RR-06 | Trust anchor rotated but consumers/caches not reconciled | No complete repair status |
| RR-07 | Compromise onset remains unknown | Preserve affected interval uncertainty |
| RR-08 | All pre-detection evidence automatically retained | Require item-level impact analysis |
| RR-09 | All pre-detection evidence automatically invalidated | Require item-level impact analysis |
| RR-10 | Collector compromised, source-native record independently verifiable | Retain only supported source proposition |
| RR-11 | Source unavailable, report claims reacquisition | Reject fabricated evidence |
| RR-12 | Rehashed copy presented as independent evidence | Trace common lineage |
| RR-13 | Evidence is intact but semantically irrelevant | Fail claim-fit assessment |
| RR-14 | Evidence freshness expired during recovery | Reacquire or revalidate |
| RR-15 | Requirement baseline changed after original evaluation | Bind current requirements and reassess |
| RR-16 | Requirement inventory completeness is unknown | Block whole-scope restoration |
| RR-17 | Dependency graph is traversed but denominator is incomplete | No impact-closure claim |
| RR-18 | Alias correction changes identity joins | Recompute dependent closure |
| RR-19 | Discovery and verifier share compromised trust anchor | Disclose common mode; no independence claim |
| RR-20 | New dependencies discovered during recovery | Append graph revision and re-evaluate impact |
| RR-21 | Evaluator and verifier use same expected-outcome source | Independence limited or failed |
| RR-22 | Different model labels treated as independent reviewers | Require identity/session and common-mode evidence |
| RR-23 | New evaluation omits exclusions and exceptions | Evaluation incomplete |
| RR-24 | Evaluation report digest valid but provenance absent | Integrity does not establish authenticity |
| RR-25 | Evaluation PASS with IVR UNKNOWN | No restoration where IVR required |
| RR-26 | IVR passes but authority is absent | No restoration decision |
| RR-27 | Restoration decision broadens claim scope | Reject scope expansion without new evidence |
| RR-28 | Limited-scope restoration represented as global | Reject overclaim |
| RR-29 | Incident closure treated as claim restoration | Keep lifecycles separate |
| RR-30 | Repair completion automatically restores old reliance grant | Reject automatic grant resurrection |
| RR-31 | Previous grant reused for a new purpose | Require new authorization |
| RR-32 | Previous grant's policy/delegation epoch is stale | Reject point-of-use authorization |
| RR-33 | Enforcement API acknowledges restore request | Not proof of effective behavior |
| RR-34 | One required enforcement point unreachable | Partial/unknown reliance state |
| RR-35 | Cached deny/allow state differs from authority | Reconcile and fail closed per adopted policy |
| RR-36 | Some claims recovered, others unresolved | Preserve per-claim dispositions |
| RR-37 | Unrelated claim preserved without dependency analysis | Reject unsupported preservation |
| RR-38 | Unknown dependencies hidden in aggregate count | Disclose unknown denominator |
| RR-39 | Recovery verifier lacks access to source artifacts | Verification UNKNOWN |
| RR-40 | Restoration relies on the same actor who caused compromise without conflict review | Record conflict and require independent disposition |
| RR-41 | Trust-anchor replacement lacks adopted authority | Do not establish trusted replacement |
| RR-42 | Recovery evaluation uses a different environment without equivalence evidence | Limit or block transfer |
| RR-43 | Clock uncertainty crosses evidence validity boundary | Temporal applicability UNKNOWN |
| RR-44 | Later compromise evidence changes current interpretation | Append now-view impact without erasing then-view |
| RR-45 | New report paraphrases weak evidence into stronger claim | Reject confidence laundering |
| RR-46 | Repair fixes root but not transitive consumers | No complete recovery |
| RR-47 | Restoration timer expires without decision | No automatic restoration |
| RR-48 | Hold expires while enforcement remains unresolved | No automatic reliance grant |
| RR-49 | Recovery record asserts its own denominator completeness | Require independent denominator evidence |
| RR-50 | RRA exists but enforcement is not verified | Do not mark RELIANCE_ACTIVE_VERIFIED |

## 16. Bounded validation recommendation

If later selected as a qualified engineering Task, implement synthetic claim graphs with multiple failure classes and independently authored expected recovery dispositions. Inject repair-only success, stale evidence, compromised trust anchors, incomplete dependency denominators, alias corrections, unavailable source records, shared oracles, partial enforcement, policy/delegation epoch changes and selective recovery. Validate every transition predicate, immutable event sequence, scope boundary, no-automatic-resurrection rule and partial-state representation.

Synthetic tests can demonstrate only deterministic behavior in the tested harness. They cannot establish actual production recovery, real identity, legal authority, independent cognition, external-source completeness or effective distributed enforcement.

## 17. Governance prerequisites

Adopted governance must specify:
- authority to initiate recovery and approve repairs by risk class;
- evidence standards for repair and requalification;
- mandatory independent-verification thresholds and prohibited role overlaps;
- claim-specific versus system-wide restoration authority;
- which decisions are reserved to the Owner;
- reliance grant and enforcement requirements;
- fail-closed behavior for incomplete recovery and unreachable enforcement points;
- residual-risk acceptance, expiry and escalation;
- temporal correction, record retention and privacy rules.

This proposal does not create those authorities or choose their values.

## 18. Status and limitations

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; Phase 2 PAUSED.
- No canonical SEI, Shouter, Odin, Hooker, application or runtime changes.
- No actual claim, incident, evidence, grant, hold, revocation, restoration or production permission changed.

**Disposition:** cross-proposal recovery and requalification integration for bounded background research only.
