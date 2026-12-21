# Policy Temporal and Reliance Consistency Contract

**Record:** SEI-ENG-ASSURANCE-POLICY-TEMPORAL-RELIANCE-CONSISTENCY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal; not adopted policy or an active Task  
**Boundary:** Bounded research in SEI-Proposals only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Purpose

This note reconciles the policy-governance, policy-source-completeness, independent policy-discovery, claim-evolution, operational-reliance and reliance-enforcement proposals.

The unresolved integration question is:

**When policy applicability, policy-set completeness, or policy history changes, how must current reliance be reassessed without rewriting historical decisions or inventing containment authority?**

The proposal defines a temporal contract and an explicit bridge from policy-source events to claim reassessment and reliance review. It grants no actual authority and changes no operational permission.

## 2. Source proposals and established design commitments

This integration is based on these existing SEI-Proposals artifacts:

- `SEI-ENG-ASSURANCE-POLICY-GOVERNANCE-001`: immutable policy versions and lifecycle events; adoption, publication and effective time are distinct; prospective change is the default; retroactivity requires explicit authority and scope; evaluations bind to a complete applicable policy set.
- `SEI-ENG-ASSURANCE-POLICY-SOURCE-COMPLETENESS-001`: a supplied manifest cannot prove its own completeness; the expected source perimeter needs an independent basis; unresolved material source gaps block dependent PASS claims; newly discovered sources create impact events rather than silently rewriting old evaluations.
- `SEI-ENG-ASSURANCE-POLICY-DISCOVERY-INDEPENDENCE-001`: discovery independence and denominator completeness are bounded claims; common-mode omissions remain possible; newly discovered sources trigger impact assessment of policies, requirements, claims, evaluations and operational decisions.
- `SEI-ENG-ASSURANCE-CLAIM-EVOLUTION-001`: then-view and now-view are distinct; no retroactive authority; current reliance is a separate state; policy versions belong in immutable evaluation snapshots; changes traverse dependencies to affected reliance grants.
- `SEI-ENG-ASSURANCE-OPERATIONAL-RELIANCE-AUTHORIZATION-001`: an authorization binds to claim revision, actor, action, resource, purpose, environment, conditions, validity, policy epoch and delegation epoch; policy applicability UNKNOWN/BLOCKED cannot be treated as granted; enforcement completeness and effectiveness are separate.
- `SEI-ENG-ASSURANCE-RELIANCE-ENFORCEMENT-CONTRACT-001`: holds require adopted pre-authorization or an authorized decision; technical impact analysis alone cannot authorize containment; a restrictive state takes precedence while valid; hold expiry does not restore permission.

These are proposal-level design commitments, not deployed controls or adopted SEI policy.

## 3. Five temporal dimensions that must not be collapsed

Every material policy-source assertion and policy decision should preserve at least:

1. **Normative effective time:** when the policy or obligation is legally/governance-effective for its declared scope.
2. **Publication/availability time:** when the authoritative source was published or made available through the relevant channel.
3. **Discovery/observation time:** when the assurance process first acquired or identified the source and its relevant version.
4. **Decision/evaluation time:** when the policy set was evaluated and a claim or reliance decision was made.
5. **Enforcement/action time:** when an operational consumer made a reliance decision or performed the governed action.

Record clock source, uncertainty, source-native sequence/revision, scope and provenance for each timestamp. Do not infer normative effective time from a Git commit, page edit, upload, retrieval or discovery timestamp.

Where clock uncertainty overlaps a material effective boundary and no adopted rule resolves it, temporal applicability is UNKNOWN.

## 4. Distinguish late discovery from retroactive effect

These cases are not interchangeable:

- **Prospective policy change:** a new version becomes effective at a declared future/current time. Earlier then-view remains governed by the earlier applicable version; current evaluations use the new version from its effective boundary.
- **Late discovery of an already-effective source:** the source may have governed earlier actions even though the assurance process did not know of it. Preserve the earlier decision as actually made, record the newly discovered source and discovery time, then assess its actual effective scope and impact on historical decisions and current reliance.
- **Authorized retroactive correction:** an authority with explicit power records the retroactive effect, affected scope/period, rationale and treatment of prior decisions. Preserve the original decision and contemporaneous knowledge. Add a separate current legal/governance interpretation and reassessment event. Never backdate a later approval or pretend the earlier evaluator consumed the correction.
- **Uncertain effective time or authority:** do not guess. Mark policy applicability and affected evaluations UNKNOWN, DISPUTED or BLOCKED according to the governing semantics; route for authorized interpretation.

A source's late discovery does not itself make its effect retroactive. Conversely, an earlier effective date does not justify rewriting what the earlier decision-maker knew.

## 5. Required event bridge

A newly discovered, corrected, withdrawn, superseded or disputed policy source should create an immutable `POLICY_SOURCE_CHANGE_OBSERVED` event containing:

- source identity, source class, custodian and provenance;
- exact source revision/content reference and acquisition record;
- normative effective interval, publication time, discovery time and uncertainty;
- authority/applicability disposition and the evidence supporting it;
- expected source-perimeter and denominator version;
- policy-set revisions potentially affected;
- whether the event is a new source, late discovery, correction, supersession, withdrawal, conflict or access/retrieval failure.

The event must initiate, but not prejudge, a scoped impact assessment. The assessment binds the source event to policy sets, requirements, claims, evaluation snapshots, decisions and active reliance authorizations through versioned dependencies.

If the dependency graph or source perimeter is incomplete, record UNKNOWN impact. Do not treat absence of a discovered edge as proof of no impact.

## 6. Reliance response matrix

| Finding | New evaluation / claim disposition | Existing reliance treatment |
|---|---|---|
| Confirmed prospective policy change, fully resolved | Evaluate against the new policy set from its effective boundary | Review grants whose policy epoch or conditions are affected; no retroactive rewrite |
| Late-discovered source, applicability confirmed for current scope | Create new policy-set revision and reassess affected claims | Mark affected grants REVIEW_REQUIRED; apply only pre-authorized interim controls or obtain authorized decision |
| Material source-perimeter gap or policy-set completeness UNKNOWN | Dependent evaluation BLOCKED/UNKNOWN; no completeness PASS | New grants blocked; active grants enter REVIEW_REQUIRED/UNKNOWN_RELIANCE pending scoped authority disposition |
| Material policy conflict or authority dispute | Affected claim/policy disposition DISPUTED or BLOCKED | Apply adopted dispute trigger; do not silently continue or invent an automatic global revocation |
| Explicitly authorized retroactive correction | Preserve historical evaluation; add corrected temporal interpretation and distinct reassessment | Review affected past and current reliance; any restriction, suspension or revocation requires the relevant adopted trigger/authority |
| Source confirmed out of scope with documented authority basis | Record bounded exclusion and rationale | No impact only where scope and dependency analysis support that conclusion |
| Source inaccessible or acquisition incomplete | Source status UNKNOWN/INACCESSIBLE; denominator remains unresolved | Do not infer absence; block new reliance where material and apply pre-authorized interim policy to existing reliance |

`REVIEW_REQUIRED` and `UNKNOWN_RELIANCE` are proposed review/projection states, not substitutes for the existing ORAR decision states. They must not be represented as an authorized suspension unless the relevant authority or pre-authorization exists.

## 7. New reliance versus already-active reliance

The design must distinguish two control questions:

**New grant or renewal.** If a mandatory policy-set completeness, authority or applicability predicate is UNKNOWN, the request cannot become ACTIVE. It remains BLOCKED/PENDING or DENIED according to the adopted decision rules.

**Existing active grant.** A later material discovery does not erase the grant or automatically revoke it. It creates a scoped review obligation. The current projection must disclose the uncertainty and affected population. A pre-authorized trigger may place the grant into SUSPENSION_PENDING or another defined restrictive state. Otherwise the system must escalate to the authorized decision-maker and apply only already-adopted interim risk controls. It must not silently report the grant as unaffected or claim authority to suspend it.

A grant whose own required policy epoch is expired, superseded or invalid under an explicit adopted transition cannot continue merely because no review event was processed. Point-of-use authorization must evaluate the applicable current policy/delegation epoch and fail closed for unknown mandatory predicates, within the scope of adopted enforcement rules.

## 8. Monotonicity and non-retroactivity rules

1. A later permissive technical PASS does not clear a valid restrictive state.
2. Discovery or correction does not itself create containment authority.
3. Expiry of a review timer or provisional hold does not grant reliance.
4. A later policy adoption cannot be backdated into an earlier decision.
5. An explicitly retroactive normative correction changes the current interpretation of the earlier period but does not mutate the historical record of what was evaluated or known.
6. A new policy epoch cannot silently widen an existing authorization tuple.
7. A partial impact assessment cannot be projected as a complete unaffected population.
8. Restoration requires a fresh, authorized decision and, where required, a new reliance grant and enforcement verification.

## 9. Then-view and now-view contract

For every material historical reliance action, support two separate reconstructions:

- **Then-view:** the source versions, policy authority/applicability, completeness status, claim/evaluation snapshot, decision, authorization and enforcement state known and effective at the action time, including contemporaneous uncertainty.
- **Now-view:** current understanding after later discovery, correction, authority clarification, source-perimeter change, dependency analysis and enforcement reconciliation.

The now-view must identify whether the new information changes the current assessment, the interpretation of the earlier period, or both. It must not overwrite the then-view. If historical inputs are missing, mark reconstruction PARTIAL/UNKNOWN.

## 10. State and projection requirements

Keep separate dimensions for:

- source acquisition: OBSERVED / INACCESSIBLE / NOT_QUERIED / FAILED / UNKNOWN;
- authority: ESTABLISHED / UNRESOLVED / DISPUTED / UNKNOWN;
- applicability: APPLICABLE / NOT_APPLICABLE / NOT_YET_EFFECTIVE / EXPIRED / UNCERTAIN;
- policy-set completeness: COMPLETE_WITHIN_DECLARED_SCOPE / INCOMPLETE / UNKNOWN / DISPUTED;
- evaluation: PASS / FAIL / BLOCKED / UNKNOWN / NOT_RUN;
- claim: SUPPORTED_WITHIN_SCOPE / REASSESSMENT_REQUIRED / DISPUTED / INVALIDATED / UNKNOWN;
- reliance: existing ORAR lifecycle state plus an explicit review-needed indicator;
- enforcement: per-point state and independently reconciled denominator.

Do not compress these into one green/red status. A historical PASS may coexist with a current policy-completeness UNKNOWN and an active-grant review obligation.

## 11. Adversarial validation cases

| ID | Scenario | Required behavior |
|---|---|---|
| PTR-01 | Git commit time treated as normative effective time | Reject inference |
| PTR-02 | Late-discovered source was effective before discovery | Preserve then-view; create impact event and now-view |
| PTR-03 | Late discovery mislabelled as retroactive policy change | Separate discovery from normative effect |
| PTR-04 | Retroactive correction lacks explicit authority/scope | Reject retroactive effect |
| PTR-05 | Authorized retroactive correction overwrites old evaluation | Reject history mutation |
| PTR-06 | Current policy version substituted into historical reconstruction | Detect hindsight contamination |
| PTR-07 | Material source denominator is incomplete | Policy-set completeness UNKNOWN/INCOMPLETE |
| PTR-08 | New grant requested while mandatory policy applicability is UNKNOWN | Do not activate grant |
| PTR-09 | Existing grant affected by late discovery | Create scoped review obligation; apply only authorized interim control |
| PTR-10 | Impact graph is incomplete but reports no affected grants | Reject no-impact conclusion |
| PTR-11 | Two source-discovery paths share the same incomplete register | Do not claim independence |
| PTR-12 | Policy conflict is hidden by selecting newest source | Preserve conflict; block dependent PASS |
| PTR-13 | Policy epoch changes while cached grant remains active | Enforce epoch/lease fencing |
| PTR-14 | Review timer expires and grant silently resumes | Reject implicit restoration |
| PTR-15 | Technical PASS clears an authorized hold | Reject transition |
| PTR-16 | Impact assessment itself issues containment | Reject unauthorized action |
| PTR-17 | Source later proven out of scope with authority-backed rationale | Permit bounded non-impact disposition |
| PTR-18 | Acquisition fails but source is treated absent | Preserve UNKNOWN/incomplete |
| PTR-19 | Then-view imports later source discovery | Detect temporal contamination |
| PTR-20 | Now-view omits newly discovered source | Fail current-state completeness |
| PTR-21 | Partial affected-grant population is represented as global | Reject global claim |
| PTR-22 | Retroactive effect and contemporaneous knowledge conflated | Preserve separate fields |
| PTR-23 | Policy correction affects only one scope but all grants are revoked | Reject unsupported overbroad transition |
| PTR-24 | Policy correction affects an active grant but no review is created | Fail event-bridge completeness |
| PTR-25 | New policy epoch silently widens purpose or resource | Require new authorization tuple |
| PTR-26 | Enforcement point cannot obtain current policy epoch | Apply adopted fail-closed behavior; state UNKNOWN if effectiveness unverified |
| PTR-27 | Source timestamp uncertainty overlaps effective boundary | Applicability UNKNOWN absent adopted resolution |
| PTR-28 | Restoration reuses old authorization without current reassessment | Reject restoration |
| PTR-29 | Policy-set completeness PASS compensates for missing mandatory source class | Reject aggregation |
| PTR-30 | Historical decision is described as currently authorized | Require separate current reliance assessment |

## 12. Bounded validation recommendation

If later authorized as a qualified Task, validate only the deterministic temporal/event projection using synthetic fixtures. Include source effective/publication/discovery times, clock uncertainty, source-perimeter revisions, policy-set snapshots, historical evaluations, ORAR events and enforcement-point observations. Test all PTR cases and compare then-view/now-view outputs.

Synthetic tests can demonstrate only the specified model behavior in the tested harness. They cannot establish actual policy authority, legal applicability, live source completeness, deployed enforcement, identity assurance or production revocation effectiveness.

Do not connect to live private workspaces or production systems; do not implement against canonical SEI; do not create or alter actual permissions.

## 13. Governance decisions still required

The proposals do not establish:
- who determines authoritative policy-source domains and custodians;
- which completeness gaps are material for each reliance class;
- which late-discovery or policy-conflict triggers permit automatic pre-authorized holds;
- who may issue, approve, release or appeal a restriction;
- acceptable residual risk and fail-closed behavior for each operation;
- whether and under what authority a correction may have retroactive effect;
- how much historical reassessment is required after a retroactive correction.

These require explicit adopted governance. This proposal deliberately does not invent the answers.

## 14. Status and limitations

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; Phase 2 PAUSED.
- No canonical SEI, Shouter, Odin, Hooker, application or runtime changes.
- No actual reliance authorization, hold, suspension, revocation or restoration created.

**Disposition:** cross-proposal temporal integration clarification for bounded background research only.
