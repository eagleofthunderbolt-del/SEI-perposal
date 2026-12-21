# SEI-GOV-ASSURANCE-LIFECYCLE-AUTHORITY-001

**Status:** Supplementary governance proposal. Not adopted policy or implementation authorization.  
**Prepared:** 2026-12-21  
**Repository:** SEI-Proposals only. Canonical SEI remains untouched.

## 1. Purpose

SEI must distinguish the authority to evaluate an assurance claim from the authority to approve reliance on it.

A technical evaluator reports what a defined evidence set supports. An independent verifier checks the evaluation. An authorized decision-maker determines whether the claim may be relied upon for a specified purpose and scope. Operational personnel execute separately authorized controls.

These are different functions. A PASS result is not approval; approval is not proof of truth; a request is not verified execution; publication is not Owner adoption.

This proposal defines role boundaries, claim states, decision transitions, delegation, suspension, restoration and audit requirements. It does not assign new powers to any current participant.

## 2. Threat model

The design must resist:
- evaluator approving its own result;
- sponsor or evidence producer self-certifying a claim;
- implementation author changing acceptance criteria after observing results;
- operational operator creating the authority for an action;
- emergency suspension silently becoming permanent;
- old approval being reused after material scope or evidence changes;
- expired or revoked delegation being accepted;
- tool permissions or comments being mistaken for governance authority;
- silence, commits or successful API calls being represented as approval;
- historical failed or suspended decisions being edited away.

Identity, authority and technical correctness are separate assurance questions. A role label or account name does not authenticate a principal or establish delegated authority.

## 3. Distinct roles

Roles are capability classes. Any permitted overlap must be explicit, justified and recorded.

| Role | Permitted responsibility | Boundary |
|---|---|---|
| Requirement Authority | Own normative requirement and acceptance-rule versions | Cannot fabricate test evidence or retroactively alter historical criteria |
| Claim Sponsor | Propose claim, scope and intended use; submit evidence | Cannot silently approve own claim |
| Evidence Producer | Create or collect evidence and provenance | Cannot be the sole independent verifier |
| Technical Evaluator | Execute specified evaluation and report result | Cannot grant governance approval |
| Independent Verifier | Check inputs, provenance, execution, composition and report integrity | Cannot rewrite evaluator output |
| Assurance Decision Authority | Accept, conditionally accept, reject, suspend or withdraw reliance within delegated scope | Cannot declare failed evidence successful |
| Operational Enforcement Authority | Execute separately authorized operational controls and report effective state | Cannot create governance authority |
| Incident Authority | Coordinate triage and bounded emergency actions under an existing mandate | Cannot convert temporary action into permanent policy |
| Owner / Governance Authority | Exercise reserved adoption and decision powers defined by existing records | This proposal does not enlarge those powers |

For high-impact claims, evaluator, verifier and decision authority should not share material common-mode dependencies. If separate principals cannot be authenticated, independence is UNVERIFIED.

## 4. Separate records and state machines

### 4.1 Technical evaluation

Possible states: DRAFT, READY_FOR_EVALUATION, EVALUATING, PASS, FAIL, BLOCKED, UNKNOWN, DISPUTED, NOT_RUN, STALE, INVALIDATED.

These describe a technical result only.

### 4.2 Governance disposition

Possible states: PROPOSED, SUBMITTED, UNDER_REVIEW, ACCEPTED, ACCEPTED_WITH_CONDITIONS, REJECTED, SUSPENSION_PENDING, SUSPENDED, WITHDRAWAL_PENDING, WITHDRAWN, EXPIRED, SUPERSEDED.

Every disposition references the exact claim revision, technical result, evidence bundle, verification result, requirement version, intended use and scope.

### 4.3 Operational enforcement

Track separately: NOT_REQUIRED, REQUIRED, REQUESTED, ACCEPTED, EXECUTING, EFFECTIVE_VERIFIED, FAILED, UNKNOWN.

A successful request or acknowledgement does not prove that the effective state exists at every required enforcement point.

## 5. Transition rules

| Transition | Required basis |
|---|---|
| PROPOSED → SUBMITTED | Claim sponsor; complete identity, scope and intended use |
| SUBMITTED → UNDER_REVIEW | Authorized intake and immutable submission record |
| UNDER_REVIEW → ACCEPTED | Authorized decision-maker; qualifying evaluation and required independent verification |
| UNDER_REVIEW → ACCEPTED_WITH_CONDITIONS | Authorized decision-maker; explicit conditions, owners and expiry |
| UNDER_REVIEW → REJECTED | Authorized decision-maker; reason and evidence references |
| ACCEPTED → SUSPENSION_PENDING | Predefined trigger or authorized incident process |
| SUSPENSION_PENDING → SUSPENDED | Valid authority and recorded scope/effective time |
| ACCEPTED → WITHDRAWAL_PENDING → WITHDRAWN | Authorized governance decision |
| ACCEPTED → EXPIRED | Predeclared deterministic expiry rule |
| ACCEPTED → SUPERSEDED | New authorized disposition explicitly supersedes prior one |
| SUSPENDED → ACCEPTED / ACCEPTED_WITH_CONDITIONS | New evaluation, required verification and new authorized decision |
| ACCEPTED_WITH_CONDITIONS → ACCEPTED | Conditions evidenced as satisfied and confirmed by authority |

Invalid transitions are rejected and logged. A technical PASS cannot directly set governance disposition to ACCEPTED.

A decision event records actor identity assurance, authority source, delegation chain, claim and result IDs, immutable bundle digest, requirement and policy versions, scope, rationale, conditions, expiry and effective time.

## 6. Suspension, invalidation and withdrawal

These terms are not interchangeable:

- **Suspension:** temporary prohibition on reliance pending review. It does not prove the claim false.
- **Invalidation:** a prior technical conclusion is no longer supportable because its evidence, assumptions, provenance, scope or dependencies changed.
- **Withdrawal:** an authorized governance decision ends an accepted disposition.
- **Rejection:** a submitted claim was not accepted.
- **Expiry:** a predeclared lifecycle condition ended the disposition.
- **Supersession:** a new revision replaces an old one without deleting its history.

A technical result may be INVALIDATED while its governance disposition is SUSPENDED. Keep both records.

### Emergency suspension

An emergency mechanism is permissible only if its authority, triggers, scope, maximum duration and review route were established in advance. It must be temporary, auditable and limited to necessary reliance paths. It cannot amend requirements or grant permanent approval.

If actor identity or authority is unverified, report that limitation. Do not represent an unverified request as a valid governance decision.

## 7. Delegation

A delegation record contains:
- grant ID and delegating principal;
- recipient principal or role;
- source authority and delegation clause;
- permitted actions and resource/claim scope;
- exclusions and non-delegable powers;
- effective and expiry times;
- revocation mechanism;
- applicable policy version;
- acceptance evidence where required.

Delegation is bounded and non-transitive by default. Sub-delegation requires explicit permission.

Identity authentication and authority verification are separate checks. If either is unverified, the governance transition is not accepted. Tool access, account ownership, comments and role labels do not independently prove governance authority.

## 8. Restoration and change triggers

A suspended or invalidated claim is not restored by editing a status field.

Restoration requires a new evaluation bundle, new evidence, reassessed dependency closure, required independent verification and a new authorized disposition. The new record links to the old one; the old record remains unchanged.

Reassessment triggers include source/build/configuration changes, requirement or policy changes, evidence revocation, evaluator or verifier compromise, dependency graph changes, newly discovered access paths, trust-anchor changes, expiry and material contradiction.

Rules must define in advance which triggers suspend reliance automatically and which only require reassessment. Do not invent a trigger rule after an incident to justify a preferred outcome.

## 9. Audit and disagreement

Decision records are append-only. Corrections create new events identifying the corrected field and reason. Preserve rejected, suspended, withdrawn and disputed history.

Disagreements may concern evidence authenticity, technical correctness, requirement interpretation, independence, authority or scope. Preserve each position. A disputed technical result is not silently promoted to PASS. Where governance provides an appeal route, the appeal should be handled by an authority not materially involved in the original decision.

## 10. Adversarial acceptance tests

| ID | Scenario | Required behavior |
|---|---|---|
| AG-01 | Evaluator PASS attempts to set ACCEPTED | Reject |
| AG-02 | Sponsor self-approves without explicit exception | Reject |
| AG-03 | Verifier shares evaluator's material common-mode dependency | Independence UNVERIFIED or qualified |
| AG-04 | Comment says approved but authority is unauthenticated | No accepted disposition |
| AG-05 | Commit exists without Owner adoption | Publication only |
| AG-06 | Delegate acts outside scope | Reject |
| AG-07 | Delegation expired or revoked | Reject |
| AG-08 | Emergency suspension lacks pre-authorized basis | Do not record valid governance suspension |
| AG-09 | Temporary suspension passes expiry | Require review; no silent permanence |
| AG-10 | Repair changes old status to ACCEPTED | Reject; require new evaluation and decision |
| AG-11 | Condition is unmet | Apply predeclared suspension/expiry rule |
| AG-12 | Acceptance reused for a new build | Mark stale or reassess |
| AG-13 | Decision omits exact result digest | Incomplete; do not accept |
| AG-14 | Enforcement request acknowledged but not effective | Do not claim effective enforcement |
| AG-15 | Prior decision is deleted after withdrawal | Reject mutation |
| AG-16 | Appeal reviewer made original decision | Disclose conflict and use independent route |
| AG-17 | Silence treated as Owner approval | No adoption inferred |
| AG-18 | Tool permission treated as delegation | Reject authority inference |

## 11. Bounded offline prototype

A future offline prototype may validate supplied authority grants, enforce state-transition rules, reject evaluator-to-approval transitions, bind decisions to immutable evaluation bundles, detect role conflicts, check delegation scope/expiry and generate append-only decision events.

It must not invent a trusted authority registry, authenticate real actors without an established identity source, create Owner approval, alter canonical governance records or execute operational controls. Simulation is not proof of production enforcement.

## 12. Open governance questions

These require resolution by existing authorized governance, not by this proposal:
1. Which existing decision identifies the Assurance Decision Authority for each claim class?
2. Which decisions are reserved exclusively to the Owner?
3. Which claim classes, if any, permit delegated acceptance?
4. Does any emergency suspension authority already exist?
5. What maximum duration and review route apply to emergency suspension?
6. Which claims require independent verification before acceptance?
7. Which role overlaps are categorically prohibited?
8. What identity assurance is required for each decision class?
9. Which changes trigger automatic suspension versus reassessment only?
10. What appeal authority and time limits apply?
11. Which record prevails when governance and operational documents conflict?

This proposal intentionally does not invent answers or grant new authority.

## 13. Status and authorization boundary

Independent background governance engineering only. Not a formal Phase 2 review, Owner decision, policy amendment, new Task, candidate promotion, implementation authorization or pilot approval.

- Proposal prepared; implementation NOT STARTED.
- Tests NOT RUN.
- Existing authority grants changed: NONE.
- Canonical SEI, Shouter, Odin and Hooker changes: NONE.
- Governance adoption: NOT REQUESTED OR IMPLIED.
- Baseline freeze: NONE.
- Full HV-12: NOT RUN.
- Independent authenticated Orville review: NOT ESTABLISHED.
- Phase 2 remains paused.

Owner adoption and applicable task qualification gates remain required before this model becomes binding or is implemented.
