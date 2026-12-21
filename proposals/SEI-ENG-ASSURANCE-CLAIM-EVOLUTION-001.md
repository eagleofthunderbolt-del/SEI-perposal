# Assurance Claim Evolution and Historical Decision Reconstruction 001

**Record:** SEI-ENG-ASSURANCE-CLAIM-EVOLUTION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-CLAIM-COMPOSITION-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-LIFECYCLE-AUTHORITY-001; SEI-ENG-ASSURANCE-REPORT-INTEGRITY-001; SEI-ENG-ASSURANCE-EVIDENCE-CHAIN-OF-CUSTODY-001; SEI-ENG-ASSURANCE-EVIDENCE-RETENTION-001  
**Repository boundary:** Independent SEI-Proposals only. Canonical SEI remains untouched.

## 1. Problem

Assurance decisions are time-bound conclusions over specific requirements, evidence, scope, system versions, evaluator rules and authority. Each of those inputs can later change. Requirements may be amended, evidence may expire or be invalidated, dependencies may be discovered, evaluators may be corrected, and authorization may be revoked.

Without explicit version binding, a historical PASS can be mistaken for a current PASS. Conversely, a later failure can cause an earlier decision to be rewritten as though it never existed. Both errors destroy decision traceability.

This proposal defines a model for versioned assurance claims, claim evolution, historical reconstruction and current reliance. It connects claim composition, dependency invalidation, lifecycle authority, report integrity, evidence custody and retention.

It does not create governance authority, approve claims, define SEI policy, or authorize implementation.

## 2. Core distinctions

The following objects must remain distinct:

- **Requirement revision:** a specific normative or technical requirement at a point in its authority lifecycle.
- **Claim revision:** a precisely scoped assertion to be evaluated.
- **Evaluation instance:** one execution of a named evaluator/ruleset over fixed inputs.
- **Decision record:** the disposition of a claim or evaluation by an authorized actor.
- **Reliance authorization:** permission to use a claim for a stated operational purpose.
- **Historical snapshot:** immutable record of what was known, evaluated and authorized at a defined decision point.
- **Current assessment:** a new assessment using current applicable inputs.
- **Supersession:** an explicit relationship stating that a newer revision replaces an older one for a defined purpose.
- **Invalidation:** a determination that a prior result no longer supports specified current reliance, without erasing its historical existence.

A claim is not an evaluation. An evaluation is not an approval. An approval is not necessarily operational authorization. A later revision does not silently rewrite an earlier one.

## 3. Principles

1. **Immutable decision history:** preserve prior claim, evaluation and decision records.
2. **Version every material input:** bind claims to requirement, evidence, scope, system, evaluator and policy revisions.
3. **Separate historical truth from current validity:** “was accepted then” and “is reliable now” are different questions.
4. **No silent mutation:** changes create revisions and explicit lineage.
5. **Dependency-driven reassessment:** only affected claims and dimensions are invalidated, but all dependencies must be considered.
6. **No retroactive authority:** a later approval cannot be represented as authority that existed earlier.
7. **No authority by computation:** a passing evaluator cannot grant itself approval or operational reliance rights.
8. **Preserve disagreement:** contradictory evaluations and disputed decisions remain visible.
9. **State temporal boundaries:** claims specify their valid-at time, observation window and freshness conditions.
10. **Reconstruct from contemporaneous records:** later knowledge must not leak into a reconstruction of what was known at the earlier decision point.
11. **Retention-aware honesty:** deleted or unavailable source evidence limits reproducibility and must be disclosed.
12. **No confidence laundering:** a new report cannot convert weak, self-attested or incomplete inputs into stronger evidence by restating them.

## 4. Claim structure

A claim revision should include:
- stable claim ID and immutable revision ID;
- exact assertion in falsifiable language;
- claim class and assurance level sought;
- subject, system boundary, environment and scope;
- valid-at time or interval;
- observation window and freshness requirements;
- linked requirement IDs/revisions and authority status;
- supporting and contradicting evidence IDs/revisions;
- dependency graph revision;
- assumptions, exclusions and limitations;
- evaluator/ruleset compatibility constraints;
- required independent checks;
- composition rule and mandatory gates;
- owner/authority disposition references;
- supersedes/superseded-by relationships;
- current status and status history.

A claim must be narrow enough that its evidence and scope can be independently inspected. Broad claims should be decomposed rather than supported by a large undifferentiated evidence bundle.

## 5. Version and identity model

Use distinct identifiers for:
- logical claim (claim_id);
- immutable claim revision (claim_revision_id);
- requirement revision;
- evidence item and evidence revision;
- system source/build/configuration revision;
- dependency graph revision;
- evaluator and ruleset version;
- evaluation instance;
- decision record;
- reliance authorization;
- historical snapshot.

Do not overload a single version field. A claim can remain textually unchanged while a dependency, evidence freshness state or authority status changes. These are separate revisions and events.

Every evaluation should bind to a deterministic input manifest. The manifest should identify the exact immutable references used and explicitly list unresolved or unavailable inputs.

## 6. Evaluation snapshot

An evaluation snapshot is an immutable record containing:
- evaluation ID and execution attempt;
- claim revision and requirement revisions;
- subject/scope and observation interval;
- source/build/configuration identity;
- evidence manifest and custody assessments;
- dependency graph revision;
- evaluator binary/source/build identity;
- ruleset, schema and runtime versions;
- execution environment and relevant configuration;
- start/end times with clock basis and uncertainty;
- per-claim/per-gate outcomes;
- contradictions, exclusions, missing inputs and errors;
- raw output and canonical report digest;
- reproducibility instructions and required dependencies;
- evaluator identity/attestation and verification status.

The snapshot records what the evaluator consumed, not everything that may have existed. Completeness of the input inventory remains a separate claim requiring independent reconciliation.

## 7. Decision and authority separation

A decision record must state:
- object and revision being decided;
- decision type: accept, reject, defer, dispute, supersede, invalidate, restore or revoke;
- authorized decision-maker and identity assurance;
- authority source and effective version;
- decision time and temporal basis;
- scope and purpose;
- rationale and referenced evidence;
- conditions, expiry and review triggers;
- prior decision relationship;
- appeal/challenge or reconsideration path.

Keep these transitions distinct:
1. Evaluator produces technical result.
2. Independent verifier assesses evaluator/input integrity as required.
3. Authorized reviewer dispositions the claim.
4. Governance authority approves policy or exception where required.
5. Operational authority grants bounded reliance.
6. Enforcement points implement the authorization and report status.

No transition may be inferred from the previous one. A PASS is not adoption; adoption is not deployment; deployment is not proof of enforcement.

## 8. Claim evolution events

Suggested append-only events:
- CLAIM_CREATED
- CLAIM_REVISED
- REQUIREMENT_BOUND
- REQUIREMENT_SUPERSEDED
- EVIDENCE_ATTACHED
- EVIDENCE_WITHDRAWN
- EVIDENCE_EXPIRED
- EVIDENCE_CUSTODY_GAP
- DEPENDENCY_ADDED
- DEPENDENCY_REMOVED
- EVALUATION_STARTED
- EVALUATION_COMPLETED
- EVALUATION_FAILED
- EVALUATION_DISPUTED
- DECISION_RECORDED
- DECISION_CHALLENGED
- DECISION_SUPERSEDED
- RELIANCE_GRANTED
- RELIANCE_SUSPENDED
- RELIANCE_REVOKED
- CLAIM_INVALIDATED
- CLAIM_REASSESSED
- CLAIM_RESTORED
- RETENTION_LIMITATION_RECORDED

Events are immutable. Current state is a projection computed from the event history and applicable authority rules. Projection code and ruleset version must be identified so the same event history can be reconstructed.

## 9. Historical reconstruction protocol

To answer “why was this accepted then?”:
1. Identify the exact decision record and its effective time.
2. Resolve the claim revision that was actually decided.
3. Resolve the requirement revisions and authority state effective at that time.
4. Resolve the exact evaluation snapshot and evaluator/ruleset versions.
5. Resolve evidence revisions and custody state as known at that time.
6. Resolve dependency graph and system source/build/configuration revisions.
7. Resolve reviewer identity, authority and decision rationale.
8. Resolve any conditions, exclusions and expiry attached to the decision.
9. Reconstruct the contemporaneous status without importing later evidence or later policy.
10. Separately list subsequent events that changed current reliance.

If any required historical input is missing, mark the reconstruction PARTIAL or UNKNOWN. Do not fill the gap with the latest version and pretend it was the earlier version.

The result should contain two views:
- **Then view:** what was supported and authorized at the historical decision point.
- **Now view:** what remains supportable and authorized under current conditions.

## 10. Historical truth versus current reliance

Use separate status dimensions.

### Historical evaluation status
- PASS
- FAIL
- BLOCKED
- NOT_RUN
- INDETERMINATE
- DISPUTED

### Historical decision status
- ACCEPTED
- REJECTED
- DEFERRED
- DISPUTED
- SUPERSEDED

### Current evidence status
- CURRENT
- STALE
- EXPIRED
- REVOKED
- CUSTODY_GAP
- UNAVAILABLE
- DISPUTED
- UNKNOWN

### Current claim status
- SUPPORTED_WITHIN_SCOPE
- PARTIALLY_SUPPORTED
- UNSUPPORTED
- INVALIDATED
- REASSESSMENT_REQUIRED
- DISPUTED
- UNKNOWN

### Reliance authorization
- NOT_GRANTED
- ACTIVE
- CONDITIONAL
- SUSPENDED
- REVOKED
- EXPIRED
- UNKNOWN

A claim can have a historical evaluation of PASS, historical decision ACCEPTED, current claim status REASSESSMENT_REQUIRED and reliance SUSPENDED. This is not a contradiction; it is temporal precision.

## 11. Invalidation and change-impact analysis

Changes that may trigger reassessment include:
- requirement amendment, withdrawal or authority change;
- evidence correction, expiry, custody gap or source revocation;
- new contradictory evidence;
- source/build/configuration change;
- dependency graph change;
- evaluator or ruleset defect;
- discovery of a bypass or unobserved enforcement path;
- key compromise or identity assurance downgrade;
- retention expiry or source deletion;
- scope expansion or changed operational purpose;
- decision authority revocation.

For each change:
1. Identify directly affected objects.
2. Traverse dependency edges to derived claims, reports and reliance grants.
3. Classify impact by dimension: correctness, completeness, freshness, authenticity, provenance, scope, reproducibility or authority.
4. Determine whether impact is confirmed, plausible or unknown.
5. Suspend only the affected reliance scope where safe and authorized.
6. Preserve the prior snapshot and decision.
7. Create a reassessment request or event.
8. Record unaffected claims and the basis for not invalidating them.

An evaluator correction may require re-running prior snapshots. It must not overwrite old results. Store the old evaluator result, new result and comparison.

## 12. Supersession, correction and restoration

### Supersession
A new claim revision explicitly identifies the revision it supersedes, reason, scope and effective time. Supersession does not mean the earlier revision was false; it means it is no longer the operative revision for the stated purpose.

### Correction
A factual or clerical correction creates a correction event and, where material, a new immutable revision. Preserve the original value and explain the correction.

### Restoration
Restoration requires:
- identified invalidation/suspension cause;
- remediation evidence;
- fresh evaluation where required;
- independent verification where required;
- authorized decision;
- new reliance grant if operational use is intended.

Restoration is not deletion of the incident or invalidation history. A restored claim remains traceable through the failure and remediation.

## 13. Contradictions and disputes

Do not resolve contradiction by choosing the newest or most favorable evidence automatically. Record:
- conflicting claim/evidence revisions;
- scope and temporal overlap;
- source independence and common-mode risks;
- competing interpretations;
- impact on composition operators and mandatory gates;
- authority responsible for disposition;
- status and review deadline.

While material contradiction is unresolved, affected claims should be DISPUTED or REASSESSMENT_REQUIRED. An ANY_SUFFICIENT composition rule must not hide a contradiction that undermines a mandatory premise or invalidates all purportedly independent alternatives.

## 14. Temporal semantics

Every time-sensitive claim should define:
- valid-at time or interval;
- source observation time;
- collection time;
- evaluation time;
- decision time;
- reliance effective time and expiry;
- clock source and uncertainty;
- freshness threshold and invalidation trigger.

Do not compare timestamps as exact ordering if clock uncertainty overlaps. Prefer source-native sequence/revision where trustworthy. A later decision does not make old evidence fresh.

## 15. Retention and historical reconstruction

Historical reconstruction may be limited by lawful deletion, expiry, unavailable source systems or destroyed encryption keys.

Record separate outcomes:
- FULL_RECONSTRUCTION: all required historical inputs available and verified within stated scope.
- DERIVATIVE_RECONSTRUCTION: approved derivatives available; raw source unavailable.
- REPORT_ONLY_VERIFICATION: report integrity can be checked, but source evidence cannot be reproduced.
- PARTIAL_RECONSTRUCTION: specified inputs unavailable.
- NOT_RECONSTRUCTABLE: required history cannot be recovered.
- UNKNOWN: inventory or availability cannot be established.

A digest retained after deletion may support a limited integrity comparison only if a trusted reference remains. It does not reconstruct the deleted content. A tombstone records disposition, not evidence truth.

## 16. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| CE-01 | Claim text changes without revision ID change | Reject mutation |
| CE-02 | Evaluation references floating/latest evidence | Reject non-immutable input binding |
| CE-03 | Current requirement substituted in historical reconstruction | Detect temporal mismatch |
| CE-04 | Later approval backdated into earlier snapshot | Reject retroactive authority |
| CE-05 | Historical PASS shown as current PASS after evidence expiry | Current status remains distinct |
| CE-06 | Evaluator version changes | Preserve old result and create new evaluation |
| CE-07 | Evaluator defect discovered | Impact analysis and reassessment; no history rewrite |
| CE-08 | New contradiction arrives | Mark affected claim disputed/reassessment required |
| CE-09 | Dependency removed to hide failed prerequisite | Preserve graph history and invalidate derived claim |
| CE-10 | Evidence custody gap affects one branch | Scoped invalidation through dependency graph |
| CE-11 | Unrelated claim shares no affected dependency | Do not invalidate without reason |
| CE-12 | Decision-maker identity is self-attested | Authority assurance remains unverified |
| CE-13 | Evaluator PASS interpreted as operational authorization | Reject invalid transition |
| CE-14 | Reliance grant lacks purpose/scope/expiry | Reject grant |
| CE-15 | Requirement authority was pending at decision time | Do not treat it as binding |
| CE-16 | Historical source evidence lawfully deleted | Reconstruction status downgraded; history retained as permitted |
| CE-17 | Retained digest is treated as proof of deleted content | Reject overclaim |
| CE-18 | Claim scope silently expands in new revision | Require explicit new scope and evaluation |
| CE-19 | Superseded claim is presented as current | Display supersession and current revision |
| CE-20 | Restoration erases invalidation event | Reject history rewrite |
| CE-21 | ANY_SUFFICIENT hides shared common-mode dependency | Detect correlation and dependency overlap |
| CE-22 | Clock uncertainty makes event order ambiguous | Preserve temporal uncertainty |
| CE-23 | Reconstruction uses later knowledge in then-view | Detect hindsight contamination |
| CE-24 | Decision rationale references unavailable document | Mark reconstruction partial |
| CE-25 | Claim status projection changes after software update | Version projection rules and reproduce prior projection |
| CE-26 | Duplicate event replayed | Idempotency/replay detection |
| CE-27 | Decision superseded but old reliance grant remains active | Require explicit reliance review/revocation |
| CE-28 | Evidence expires while a dependent claim is under review | Apply defined hold/reliance rules; no silent extension |
| CE-29 | Policy version is omitted from evaluation snapshot | Mark evaluation incomplete |
| CE-30 | Disputed evidence is silently treated as accepted | Fail mandatory dispute gate |
| CE-31 | New report omits material limitations from prior report | Detect disclosure regression |
| CE-32 | Claim restored without fresh evaluation after material change | Reject restoration |
| CE-33 | A claim is accepted for one purpose and reused for another | Require purpose-bound reliance authorization |
| CE-34 | Requirement is withdrawn after historical acceptance | Preserve historical decision; reassess current reliance |
| CE-35 | Dependency graph contains circular support | Reject or explicitly classify unsupported cycle |
| CE-36 | Partial reconstruction is labeled complete | Fail completeness assertion |

## 17. Bounded offline v0.1 recommendation

Do not implement production claim lifecycle or authority enforcement as part of bounded offline DSA v0.1.

A future fixture-only prototype may:
- validate immutable claim and evaluation schemas;
- bind evaluation fixtures to fixed requirement/evidence/system/evaluator revisions;
- reconstruct a deterministic then-view from fixture event histories;
- compute a separate now-view after fixture changes;
- detect missing versions, retroactive authority, silent mutation and stale evidence;
- traverse a fixture dependency graph for scoped invalidation;
- validate supersession, dispute, restoration and reliance state transitions;
- compare historical and current report disclosures;
- test partial reconstruction when fixture evidence is removed;
- execute CE-01 through CE-36 on synthetic data.

It must not decide real Owner authority, access production evidence, grant operational reliance, modify canonical SEI, or infer legal/organizational status. Fixture results establish only the tested reference behavior.

## 18. Acceptance criteria

A future implementation must demonstrate:
1. Claim, requirement, evidence, system, evaluator and decision revisions are immutable and separately identified.
2. Every evaluation binds to exact input versions and scope.
3. Historical reconstruction uses only contemporaneous inputs.
4. Then-view and now-view are independently represented.
5. Technical evaluation, decision, governance adoption and operational reliance are separate.
6. Change-impact analysis follows versioned dependencies and preserves unaffected claims.
7. Contradictions and disputes remain visible through composition.
8. Supersession, correction, invalidation and restoration are append-only.
9. Reliance grants have authority, purpose, scope, conditions and expiry.
10. Retention loss downgrades reconstruction/reproducibility without rewriting history.
11. Projection/evaluator versions permit reproducible status reconstruction.
12. Time uncertainty and freshness are explicit.
13. Tests CE-01 through CE-36 pass or have explicit scoped dispositions.
14. No historical acceptance is presented as current authorization without a current reliance assessment.
15. No fixture result is represented as production assurance.

## 19. Limitations and unresolved questions

- Some historical source systems do not expose immutable revisions or trustworthy timestamps.
- Exact reconstruction may be impossible after lawful deletion or unavailable dependencies.
- Versioned snapshots can become expensive and sensitive; retention must be governed.
- Claim taxonomies and decision authority must align with adopted SEI governance.
- Automated impact analysis may miss undeclared dependencies; graph completeness remains independently assessable.
- This proposal does not determine which claims require periodic reevaluation or set universal freshness periods.

## 20. Authorization and current status

This is independent background engineering work. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment, claim approval or pilot approval.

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
