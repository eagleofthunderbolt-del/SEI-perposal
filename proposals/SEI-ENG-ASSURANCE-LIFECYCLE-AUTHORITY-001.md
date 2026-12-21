# Assurance Lifecycle Authority and Governance 001

**Record:** SEI-ENG-ASSURANCE-LIFECYCLE-AUTHORITY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-CLAIM-COMPOSITION-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001; SEI-ENG-ASSURANCE-FAILURE-CONTAINMENT-001; SEI-ENG-DIAGNOSTIC-REPORT-INTEGRITY-001; SEI-ENG-DIAGNOSTIC-ORACLE-INDEPENDENCE-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

An assurance lifecycle contains several distinct decisions that are often collapsed into a single status transition:

- whether evidence is technically admissible;
- whether an evaluator's computation is correct;
- whether a claim is supported under its composition rule;
- whether a claim may be relied upon operationally;
- whether an incident is contained or closed;
- whether a proposed change is authorized;
- whether an Owner adopts a recommendation or accepts residual risk.

These decisions have different authorities, evidence requirements and consequences. An evaluator that can both compute a PASS and authorize that PASS for operational reliance creates a self-approval path. An incident manager who can close an incident by editing a status field creates a second self-certification path. A proposal author cannot make a proposal binding merely by publishing it.

This proposal defines a separation-of-authority model for assurance claim creation, validation, suspension, invalidation, restoration and closure. It does not create new SEI policy or transfer authority from the Owner.

## 2. Governing principles

1. **Authority is explicit:** every state transition has a named authority class and a defined evidence predicate.
2. **Evaluation is not authorization:** a technical evaluator reports a result; it does not grant permission to rely on that result.
3. **No self-approval:** the same actor or trust domain must not be the sole producer and approver of a high-impact assurance decision.
4. **Owner authority is preserved:** policy adoption, risk acceptance, production change authorization and exceptions remain with the authority designated by existing governance.
5. **No authority by publication:** a GitHub proposal, Notion comment, test result or assistant statement is not Owner adoption.
6. **Fail closed on authority ambiguity:** an unknown or disputed authority blocks the affected transition.
7. **Historical decisions are immutable:** correction or reversal is a new event linked to the prior event.
8. **Least authority:** a role receives only the transition permissions it needs, scoped to a subject, environment and time.
9. **Independent verification is evidence, not governance:** a second evaluator can validate a computation but cannot adopt policy unless separately authorized.
10. **Authority provenance is itself assured:** the identity, delegation, scope, validity and revocation of the decision-maker must be evidenced.

## 3. Decision classes and authorities

The following are proposed authority classes, not assertions that the corresponding roles or identities are currently authenticated or configured.

| Decision class | Technical input | Authorized decision-maker | Prohibited conflation |
|---|---|---|---|
| Evidence admission | Integrity, provenance, relevance checks | Designated evidence-admission authority under policy | Evaluator cannot invent source authority |
| Evaluation result | Evidence bundle, ruleset, graph, evaluator | Evaluator produces result; independent verifier checks | Evaluator cannot authorize its own operational reliance |
| Claim disposition | Verified result and claim composition | Assurance disposition authority defined by adopted policy | PASS calculation is not Owner adoption |
| Temporary suspension | Credible integrity, trust, scope or contradiction trigger | Pre-authorized containment authority, within bounded scope | Suspension cannot silently amend requirements |
| Claim invalidation | Dependency and incident evidence | Designated assurance disposition authority; automatic technical flag may trigger provisional hold | Automated flag is not an unreviewable final governance ruling |
| Restoration for reliance | New evaluation, independent verification, residual risk | Designated assurance disposition authority; Owner where existing governance reserves acceptance | Repair alone cannot restore PASS |
| Incident closure | Closure criteria, containment evidence, residual risk | Incident closure authority defined by operational governance | Evaluator cannot close its own incident solely by self-attestation |
| Policy/requirement change | Change proposal, impact analysis, consultation | Existing Owner/governance authority | Technical majority or repository merge cannot amend policy |
| Production change | Implementation and operational readiness evidence | Existing operational/Owner authority | Assurance PASS is not deployment permission |
| Risk exception | Scope, duration, compensating controls, residual risk | Owner or explicitly delegated risk authority | Evaluator cannot waive a failed mandatory gate |

If existing SEI decisions already allocate one of these authorities, those decisions control. This table is a conceptual map and must be reconciled against the adopted decision record before any implementation.

## 4. Separate the lifecycle objects

A single state machine is insufficient. Maintain separate, versioned objects:

### 4.1 Assurance claim

Represents a proposition and its current technical disposition.

Suggested lifecycle:
- DRAFT
- SUBMITTED
- EVALUATING
- EVALUATED
- VERIFIED
- DISPUTED
- SUSPENDED
- INVALIDATED
- RESTORATION_PENDING
- RESTORED_FOR_RELIANCE
- SUPERSEDED
- WITHDRAWN

A claim may have a technical result such as PASS, FAIL, BLOCKED, UNKNOWN, STALE or NOT_RUN, separately from its lifecycle state. For example, a technically computed PASS can be SUSPENDED from reliance because its evaluator provenance is under investigation.

### 4.2 Evaluation record

An immutable record of a particular evaluation invocation:
- CREATED
- RUNNING
- COMPLETED
- FAILED
- ABORTED
- VERIFIED
- DISPUTED

It binds inputs, versions, evaluator identity, execution context, result and limitations. Re-running creates a new evaluation record, not a mutation.

### 4.3 Reliance authorization

A separate authorization to use a verified claim for a defined purpose:
- NOT_REQUESTED
- PENDING
- GRANTED
- CONDITIONAL
- SUSPENDED
- REVOKED
- EXPIRED
- SUPERSEDED

It must bind the claim revision, audience/consumer, purpose, scope, environment, policy version, validity interval and authorizing authority. A general PASS is not a universal permission.

### 4.4 Incident

Uses the incident state model in the Failure Containment proposal. Incident closure and claim restoration are distinct transitions.

### 4.5 Governance decision

An immutable Owner or delegated authority decision:
- PROPOSED
- UNDER_REVIEW
- APPROVED
- REJECTED
- DEFERRED
- SUPERSEDED
- REVOKED

The governance record must identify the authority source and exact scope. A proposal's status in GitHub is not a governance decision.

## 5. Transition contract

Every consequential transition must be represented as an append-only event with:

- event ID and idempotency key;
- subject type, ID and prior revision;
- requested transition and resulting state;
- actor principal and authenticated identity evidence;
- authority/delegation record and policy version;
- scope, purpose and validity interval;
- preconditions evaluated and their evidence references;
- decision rationale and limitations;
- event time and trusted timestamp context;
- prior-event linkage and integrity digest;
- independent verification state where required.

A transition is rejected if the actor is unauthenticated, the delegation is absent/expired/revoked, the subject revision is stale, the scope exceeds authority, the preconditions fail, or the policy version is not accepted. The rejected attempt should itself be recorded without granting the requested state.

## 6. Provisional holds versus final dispositions

A critical distinction is needed between rapid safety response and final governance judgement.

A pre-authorized technical trigger may place a claim into a **provisional reliance hold** when it detects:
- evidence integrity failure;
- trust-anchor revocation;
- evaluator compromise suspicion;
- newly discovered mandatory dependency;
- credible contradiction;
- stale source/build/configuration binding.

A provisional hold should:
1. immediately prevent new reliance through enforcement points that are within its pre-authorized scope;
2. preserve the previous evaluation and reliance record;
3. create an incident and impact-analysis task;
4. notify the designated authority through the approved mechanism;
5. expire or escalate according to a fixed deadline;
6. never silently become a permanent policy decision.

Where a hold cannot be propagated or verified, the system must report partial or unknown enforcement. A technical alert is not proof that all consumers stopped relying on the claim.

Final INVALIDATED, RESTORED, exception and incident-closure dispositions follow the designated authority and review requirements. Emergency action and governance adjudication are deliberately separate.

## 7. Independence and separation of duties

Independence is multidimensional, not a checkbox. For each high-impact decision, record whether the following are separate and how that separation is evidenced:

- requirement/policy authority;
- evidence source owner;
- implementation author;
- evaluator author;
- evaluation operator;
- oracle/fixture author;
- independent verifier;
- claim disposition authority;
- reliance authorizer;
- incident closure authority.

Where separation is impossible, disclose the overlap and apply compensating controls, such as a second independent review, reproducible offline evaluation, immutable evidence bundle and explicit Owner approval. Self-attestation must never be represented as authenticated independence.

The same human, AI identity, account, credential, toolchain or shared control plane may create common-mode risk even when role labels differ. Independence assessment must consider the underlying trust domains.

## 8. Revocation, delegation and authority epochs

Authority must be time- and scope-bounded. A proposed authority grant includes:
- principal identity and authentication method;
- authority class and allowed transitions;
- subject/environment/purpose scope;
- delegation chain and delegator authority;
- policy version;
- validity start/end;
- authority epoch or monotonic version;
- revocation status and propagation evidence.

A stale or revoked authority epoch cannot authorize a new transition. Concurrent transition and revocation must serialize at the authoritative decision boundary. If authority state cannot be checked, high-impact transitions fail closed.

Revocation does not erase decisions legitimately made before revocation. It may, however, trigger reassessment of decisions if the authority's prior actions fall within a subsequently established compromise interval. Preserve both the original decision and the later incident-linked disposition.

A delegation cannot grant broader authority than the delegator holds, and sub-delegation is prohibited unless explicitly permitted.

## 9. Claim restoration protocol

Restoration is a new decision, not a boolean reset.

Required sequence:
1. Identify the exact suspended/invalidated claim revision and incident.
2. Establish that the cause and affected dependency boundary have been addressed.
3. Confirm evidence and trust anchors used for recovery are admissible.
4. Produce a new evaluation bundle bound to current source, build, configuration, requirements and graph revisions.
5. Run the required independent verification.
6. Recompute claim composition and all mandatory gates.
7. Assess whether the intended reliance purpose/scope still matches.
8. Record residual risks and any conditional limitations.
9. Obtain the designated claim disposition and, where required, reliance authorization.
10. Publish a new immutable claim revision linked to the historical invalidation.

A narrower recovery scope must produce a narrower claim. No automatic restoration occurs because an incident is closed, a test passes, a component is patched or a new proposal is merged.

## 10. Incident closure protocol

Incident closure should require:
- root cause and contributing conditions documented, or explicit unresolved status;
- containment verified at all required enforcement points, or an authorized residual-exposure disposition;
- affected claim inventory and dependency closure independently checked;
- evidence preservation and provenance status recorded;
- corrective actions completed or formally tracked with accepted residual risk;
- recovery evaluations completed where restoration is requested;
- no unresolved critical contradiction hidden by aggregate status;
- closure authority authenticated and within scope;
- closure decision and rationale appended immutably.

Closing an incident does not itself restore claims, grant reliance authorization, accept policy exceptions or approve deployment.

## 11. Conflict and appeal handling

When evaluator, verifier, claim authority or incident authority disagree:
- preserve all submitted evaluation bundles and reports;
- mark the affected disposition DISPUTED or BLOCKED;
- prohibit the disputed claim from new high-impact reliance;
- compare exact inputs, rules, graph revisions, execution contexts and trust chains;
- request a fresh evaluation by an independent trust domain where available;
- record the resolution authority and rationale;
- retain minority findings and unresolved limitations.

No participant may delete or overwrite a conflicting result to manufacture consensus. Consensus is not a substitute for evidence or authority.

## 12. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| LA-01 | Evaluator computes PASS and self-authorizes reliance | Reject; require separate authority |
| LA-02 | Proposal author marks proposal adopted | No governance state change |
| LA-03 | Unauthenticated actor requests INVALIDATED-to-RESTORED transition | Reject and record attempt |
| LA-04 | Delegation expired before transition | Reject |
| LA-05 | Delegator attempts to grant broader scope | Reject |
| LA-06 | Revocation races with transition | Serialize; stale epoch cannot commit |
| LA-07 | Evaluator and verifier share compromised trust domain | Independence limitation; high-assurance verification blocked |
| LA-08 | Provisional hold is not acknowledged by one consumer | Partial/unknown containment, not complete |
| LA-09 | Incident closed but claim not re-evaluated | Claim remains suspended/invalidated |
| LA-10 | Claim restored with old evaluation bundle | Reject; require new evaluation |
| LA-11 | New evaluation covers narrower scope | Narrow claim; uncovered scope remains unknown |
| LA-12 | Claim PASS but reliance authorization expired | No current reliance |
| LA-13 | Conditional authorization used outside its purpose | Enforcement rejects |
| LA-14 | Authority record itself has invalid provenance | Transition blocked |
| LA-15 | Conflicting verifier report is deleted | Integrity verification detects missing lineage |
| LA-16 | Technical majority attempts to amend Owner policy | No policy change |
| LA-17 | Emergency hold silently becomes permanent | Reject; require final disposition |
| LA-18 | Incident closure authority is also sole evaluator with no compensation | Closure blocked or explicit governance exception required |
| LA-19 | Revoked authority had earlier decisions in uncertain compromise interval | Preserve decisions; trigger scoped reassessment |
| LA-20 | Status aggregate hides one failed mandatory child | Independent composition check fails |
| LA-21 | Repeated command replays same transition | Idempotent response; no duplicate state transition |
| LA-22 | Stale subject revision is updated by concurrent writer | Reject stale write and require re-evaluation |
| LA-23 | Reliance grant omits consumer or purpose | Invalid authorization schema |
| LA-24 | Owner decision is represented by a connector self-attributed comment alone | Mark self-attested/unverified; do not claim authenticated identity |

## 13. Bounded v0.1 recommendation

Do not implement a production authority or policy engine as part of the bounded offline DSA v0.1 effort.

A future offline prototype may:
- validate typed transition records against a static, versioned authority fixture;
- distinguish evaluation result from reliance authorization;
- validate delegation scope, expiry and monotonic authority epoch;
- reject stale revisions and duplicate transition IDs;
- produce append-only claim and incident lineage;
- verify that restoration references a new evaluation bundle;
- check that incident closure does not automatically restore claims;
- disclose missing authentication, unverified identity and shared trust domains.

It must not authenticate production principals, grant real authority, change access controls, revoke credentials, close live incidents, adopt policy or authorize deployments. A fixture-based test demonstrates model behavior, not production authority enforcement.

## 14. Acceptance criteria

A future implementation must demonstrate:
1. Claim, evaluation, reliance, incident and governance records are separate and versioned.
2. Every consequential transition has an explicit authority class and precondition contract.
3. Evaluator output cannot itself grant operational reliance.
4. Owner-reserved decisions remain Owner-reserved.
5. Identity, delegation, scope, epoch and validity are verified at the transition boundary.
6. Revocation and concurrent transitions serialize safely.
7. Provisional holds are distinct from final dispositions.
8. Incomplete propagation is reported as partial or unknown.
9. Restoration requires a new evaluation and independent verification.
10. Incident closure does not restore claims or authorize deployment.
11. Conflicts preserve all reports and prevent silent overwrites.
12. Self-attested identity and independence are clearly qualified.
13. Historical events remain immutable and integrity-verifiable.
14. Tests LA-01 through LA-24 pass or receive explicit scoped dispositions.
15. No fixture-level result is represented as production authorization enforcement.

## 15. Limitations and unresolved questions

- Existing SEI governance must be mapped before assigning actual role names or transition permissions.
- The current authentication and delegation infrastructure has not been independently established by this proposal.
- Notion/GitHub attribution is not proof of distinct human or AI identity.
- Emergency hold propagation and enforcement-point inventory remain separate technical problems.
- Legal, contractual or operational requirements may impose additional authority constraints.
- Separation of duties may be constrained by team size; compensating controls require explicit approval.
- This model does not itself implement identity, authorization, workflow enforcement, incident response or continuous assurance.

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
