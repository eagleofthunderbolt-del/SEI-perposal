# Operational Reliance Authorization and Revocation Assurance

**Record:** SEI-ENG-ASSURANCE-OPERATIONAL-RELIANCE-AUTHORIZATION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Executive summary

A technically valid assurance claim does not itself grant permission to rely on that claim operationally. Reliance is a separate, purpose-bound authorization decision. It identifies who may rely, on which claim revision, for which action and resource, within what scope and time interval, under which policy and delegation, and subject to what conditions.

This proposal defines an **Operational Reliance Authorization Record (ORAR)** and a lifecycle for grant, activation, monitoring, restriction, suspension, expiry, revocation and restoration. Authorization is a versioned decision with explicit enforcement acknowledgement, not a boolean attached to technical PASS.

A revocation event being published is not proof every enforcement point has stopped relying. During uncertainty, the system must expose the affected population and apply a pre-authorized fail-safe policy rather than claiming global revocation.

This is a proposal only. It does not grant, change or revoke any actual SEI operational permission.

## 2. Scope and threat model

Threats include technical PASS treated as permission; approval reused for another purpose, actor, resource or environment; permission outliving its claim, evidence, policy or delegation; expired/revoked authorization remaining cached; revocation announced but not enforced everywhere; acknowledgement mistaken for effectiveness; emergency override lacking scope or expiry; scope widened without a new decision; proxy/service-account overreach; stale in-flight requests; missed revocation events; partial restoration represented as complete; mutable history; claim staleness during active reliance; and prohibited role conflicts.

## 3. Non-substitutable concepts

Keep distinct:
1. **Technical claim evaluation:** whether an approved composition rule is satisfied within scope.
2. **Independent review:** whether a qualified reviewer challenged evidence and reasoning.
3. **Approval decision:** an authorized governance disposition.
4. **Reliance authorization:** permission for specified actors to use a specified claim for a specified purpose.
5. **Enforcement configuration:** the rule distributed to an enforcement point.
6. **Enforcement acknowledgement:** evidence a named point accepted/applied a configuration revision.
7. **Enforcement effectiveness:** evidence actual requests are permitted or denied as intended.
8. **Operational outcome:** what happened when a person or system acted.

No state proves another. A valid authorization record does not prove every consumer enforced it.

## 4. Operational Reliance Authorization Record (ORAR)

Each record should contain:

**Identity and decision:** stable authorization ID and immutable revision; decision type GRANT/RESTRICT/SUSPEND/REVOKE/EXPIRE/RESTORE/DENY; issuing authority, authenticated actor and role; delegation ID, epoch, scope and expiry; independent review; rationale and governance basis; conflict and separation-of-duty declarations.

**Authorized scope:** exact claim ID/revision; evidence/evaluation bundle and dependency-graph snapshot; permitted actor identities/classes; permitted actions and resources; system/environment; purpose; data classification and jurisdiction where applicable; exclusions and prohibited uses; conditions/safeguards; validity start/end and clock semantics.

**Lifecycle and enforcement:** predecessor authorization; policy/delegation epochs; activation prerequisites; enforcement-point inventory and expected denominator; configuration revision/digest; per-point acknowledgement; behavioral test references; propagation lag and unconfirmed population; expiry/revocation trigger; restoration evidence/decision; immutable event history and current derived state.

An ORAR records a decision. It does not prove source truth, actor identity absent authentication, or complete enforcement.

## 5. Authorization predicate and scope

A reliance request may be permitted only if all required predicates hold at point of use: authorization is authentic/current; actor authenticated and in scope; action, resource, purpose and environment match; exact claim revision authorized; claim and evidence remain eligible; no hold, dispute, expiry, revocation or invalidation applies; policy/delegation epochs remain valid; mandatory conditions hold; enforcement point has sufficiently current state; required review and approval are complete.

The default is conjunctive. Unknown mandatory predicates are not true.

Authorization binds to the tuple: (claim revision, actor, action, resource, purpose, environment, conditions, validity interval, policy epoch, delegation epoch). Changing any component requires a new authorization or an explicitly pre-approved transition. Authorization for one purpose cannot silently be reused for another.

## 6. Grant and activation lifecycle

Separate decision from activation:
1. Request the proposed reliance tuple and rationale.
2. Assess claim status, evidence freshness, verification adequacy, scope fit and dependencies.
3. Authenticate decision-maker and validate current delegation.
4. Obtain independent challenge where required.
5. Issue immutable GRANT or DENY decision.
6. Distribute versioned enforcement configuration.
7. Reconcile acknowledgements against an independently defined enforcement-point denominator.
8. Test actual permit/deny behavior at required enforcement points.
9. Mark reliance ACTIVE only when activation criteria are met.

A grant not meeting activation criteria remains APPROVED_PENDING_ENFORCEMENT, not ACTIVE.

## 7. Suspension, restriction, revocation and expiry

Triggers include claim FAIL/UNKNOWN/DISPUTED/STALE/INVALIDATED; evidence or verification invalidation; dependency compromise; policy/delegation change or expiry; incident or scope breach; missed freshness deadline; changed purpose/resource/environment; and incomplete enforcement reconciliation.

- **SUSPEND:** temporary stop pending investigation/reassessment.
- **RESTRICT:** narrow permitted scope while preserving explicitly safe use.
- **REVOKE:** terminate authorization.
- **EXPIRE:** end automatically at the predeclared time.
- **DENY:** refuse a new request.

Each transition creates a new immutable event. Expiry must be enforced locally using trusted-time assumptions and conservative clock handling.

## 8. Revocation propagation and bounded consistency

A distributed system cannot claim immediate global revocation merely because one authority service recorded it. Define the expected enforcement-point population and independent denominator; authoritative event sequence or monotonic authorization revision; maximum propagation interval; per-point acknowledgement semantics; behavior for unreachable/stale points; reconciliation for missed events; fail-safe behavior; and evidence of actual deny behavior after revocation.

Until required points are reconciled, state is REVOCATION_PENDING or REVOCATION_PARTIAL, not REVOKED_EFFECTIVE. If a point is unreachable, apply the pre-authorized risk policy: deny reliance, isolate the point, expire short leases, or explicitly retain a bounded residual-risk state if governance permits. Never silently count it as revoked.

## 9. Leases, caches and in-flight requests

Bind cached entries to authorization revision and policy/delegation epochs; set short explicit expiry and maximum stale acceptance interval; require revocation checks or reliable event invalidation; fail safely when refresh cannot complete; record cache invalidation acknowledgements.

Define the authorization linearization point for in-flight requests and whether a request authorized before revocation may complete. Fence requests not yet across that point. Stale retries must reauthorize. Record the decision revision used for each action. Do not claim stronger revocation semantics than the actual distributed design provides.

## 10. Emergency exceptions

An exception specifies authorized emergency role and authenticated identity; narrow action/resource/actor/purpose; rationale and trigger; non-waivable controls; start time and short expiry; notification and independent retrospective review; immutable audit event; compensating controls and monitoring; and criteria for normal reassessment.

It is a distinct bounded decision, not an edit to an existing grant. It cannot bypass a governance-designated non-waivable control.

## 11. Restoration

Restoration is a new authorization decision, not reversal of history. Prerequisites may include independently verified containment; affected dependency/evidence reinventory; fresh observations; rerun invalidated verification; claim reevaluation under current requirements/policy; conflict adjudication; enforcement-point reconciliation; retesting prior failure modes; independent review where required; and a new authorized RESTORE/GRANT revision.

Restoration may be partial and capability-specific. Identify remaining actor, action, resource and purpose restrictions.

## 12. Enforcement evidence and completeness

Track three separate layers:
1. **Decision evidence:** who authorized what and under which authority.
2. **Configuration evidence:** which rule/configuration version was delivered and acknowledged by each point.
3. **Behavioral evidence:** observed request outcomes showing the rule operated as intended.

Do not infer behavioral effectiveness from decision or configuration evidence. A signed digest does not prove correct deployment/runtime behavior. Testing one gateway does not prove every enforcement point is covered.

The expected enforcement-point inventory must not be supplied only by the controller reporting distribution success. Reconcile against independently justified deployment, network/service, identity, configuration-management or infrastructure inventories. Account for autoscaled/ephemeral instances, failover regions, offline clients, administrative bypasses, service accounts, proxies, third parties and legacy/shadow deployments. Unknown or unreconciled points prevent a global-completeness claim.

## 13. Degraded states

Use explicit states: ACTIVE; APPROVED_PENDING_ENFORCEMENT; RESTRICTED; SUSPENSION_PENDING; SUSPENDED; REVOCATION_PENDING; REVOCATION_PARTIAL; REVOKED_EFFECTIVE; EXPIRED; RESTORATION_PENDING; RESTORED_PARTIAL; DENIED; UNKNOWN_ENFORCEMENT_STATE.

When authority, policy, identity, event feed or enforcement inventory is unavailable, do not manufacture ACTIVE. Safe fallback must be approved in advance and specific to the reliance risk.

## 14. Historical and temporal reconstruction

Preserve original request/tuple; decision-time claim/evidence/policy revisions; actor identity and authority evidence; approval/review records; configuration distributions/acknowledgements; observed enforcement results; expiry, suspension and revocation events; restoration decisions; and clock source/uncertainty.

Support **then-view** (what authorization and enforcement state was known at action time) and **now-view** (current understanding after later discovery of missed points, delayed revocation or incorrect acknowledgements). Append corrections; do not rewrite history.

## 15. Bounded offline validation recommendation

If later authorized as a qualified engineering Task, synthetic offline fixtures should validate tuple matching and exact claim-revision binding; separation of PASS, approval, activation and effectiveness; expiry and policy/delegation epoch checks; grant pending until enforcement criteria met; partial revocation and unreachable points; stale-cache/in-flight fencing; duplicate, delayed and out-of-order events; independent enforcement-point denominator reconciliation; emergency exception scope/expiry; partial restoration; immutable history; configuration acknowledgement versus behavioral effectiveness; and unknown enforcement state failing closed.

Use synthetic data only. Do not connect to canonical SEI, live services, external accounts, production data or application runtimes. Such tests validate only the bounded model and harness.

## 16. Adversarial validation catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| ORA-01 | Technical PASS treated as permission | Reject implicit grant |
| ORA-02 | Approval treated as activation | Require enforcement prerequisites |
| ORA-03 | Authorization used for another purpose | Deny tuple mismatch |
| ORA-04 | Different actor uses grant | Deny unless explicitly scoped |
| ORA-05 | Different claim revision | Deny stale revision |
| ORA-06 | Claim becomes UNKNOWN | Apply hold/restriction policy |
| ORA-07 | Evidence invalidated | Propagate impact to reliance |
| ORA-08 | Policy epoch changed | Revalidate authorization |
| ORA-09 | Delegation revoked | Fence transition |
| ORA-10 | Authorization expired | Deny at point of use |
| ORA-11 | Cached grant survives expiry | Reject stale cache |
| ORA-12 | Revocation event duplicated | Idempotent processing |
| ORA-13 | Revocation event delayed | Expose pending state |
| ORA-14 | Enforcement point unreachable | Do not claim global revocation |
| ORA-15 | Missing enforcement point omitted | Completeness failure |
| ORA-16 | Controller supplies own denominator | Require independent reconciliation |
| ORA-17 | Acknowledgement mistaken for behavior | Require effectiveness evidence |
| ORA-18 | Digest valid but wrong config deployed | Detect behavioral mismatch |
| ORA-19 | One gateway tested, all gateways claimed | Limit scope |
| ORA-20 | In-flight request crosses revocation | Apply declared linearization rule |
| ORA-21 | Stale retry reuses prior grant | Reauthorize |
| ORA-22 | Emergency exception has no expiry | Reject |
| ORA-23 | Emergency exception broadens purpose | Reject scope expansion |
| ORA-24 | Exception bypasses non-waivable gate | Reject |
| ORA-25 | Exception lacks required review | Retain review-pending state |
| ORA-26 | Same actor performs prohibited roles | Enforce separation |
| ORA-27 | Reviewer identity only self-attested | Preserve identity limitation |
| ORA-28 | Service account outside actor scope | Deny |
| ORA-29 | Proxy acts with broader scope | Deny/fence delegation |
| ORA-30 | Data classification changes | Trigger reassessment |
| ORA-31 | Environment changes | Require new scope assessment |
| ORA-32 | Jurisdiction changes | Require applicability reassessment |
| ORA-33 | Purpose changes after grant | Suspend or reauthorize |
| ORA-34 | Partial revocation reported complete | Preserve partial state |
| ORA-35 | Restoration reverses history in place | Append new decision |
| ORA-36 | Restoration reuses invalidated evidence | Require fresh evidence |
| ORA-37 | Incident closed without containment proof | Block restoration |
| ORA-38 | Enforcement inventory incomplete | No global effectiveness claim |
| ORA-39 | Consumer misses revocation sequence | Reconcile before ACTIVE |
| ORA-40 | Unknown enforcement state treated healthy | Fail closed |
| ORA-41 | Clock skew delays expiry | Conservative time handling |
| ORA-42 | Old consumer accepts unknown state | Fail safely |
| ORA-43 | Revocation acknowledgement absent | Retain pending/partial state |
| ORA-44 | Consumer acknowledges but still permits | Behavioral test fails |
| ORA-45 | Authorization altered after grant | Immutable revision violation |
| ORA-46 | Claim scope exceeds authorized resource | Deny |
| ORA-47 | Short lease exceeds approved maximum | Reject |
| ORA-48 | Global revocation claimed despite offline client | Expose residual/limit scope |
| ORA-49 | Then-view and now-view conflated | Preserve temporal distinction |
| ORA-50 | Synthetic PASS claimed as production enforcement | Reject overclaim |

## 17. Acceptance criteria

A future prototype must bind every authorization to an immutable claim revision and explicit reliance tuple; separate technical evaluation, review, approval, activation and effectiveness; validate actor/action/resource/purpose/environment/time at point of use; enforce policy and delegation epochs; define cache and in-flight semantics; represent grant/restriction/suspension/revocation/expiry/restoration distinctly; reconcile enforcement points independently; preserve partial/unknown states; distinguish configuration acknowledgement from behavioral effectiveness; process duplicate/delayed/out-of-order events safely; bound emergency exceptions; require fresh evidence and authorized restoration; preserve then/now history; and prevent synthetic validation being represented as deployed enforcement.

## 18. Limitations and unresolved governance questions

This proposal does not determine who may grant operational reliance, permissible purposes, non-waivable controls, acceptable revocation latency, or risk policy for unreachable enforcement points. Those are governance decisions requiring explicit Owner authorization.

The design cannot prove the enforcement-point inventory is complete or runtime behavior matches configuration without independent evidence. Distributed systems may have bounded periods of stale authorization; the acceptable bound and fallback must be chosen by the authorized risk owner.

## 19. Current disposition

- Proposal only; implementation NOT STARTED.
- Tests NOT RUN.
- Owner adoption NOT REQUESTED.
- Active engineering Task NOT ESTABLISHED.
- DSA Candidate only; Phase 2 PAUSED.
- Baseline ASSEMBLED — NOT FROZEN.
- Operational entry BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN.
- Memory Gate C6 Owner decision UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** supplementary operational-reliance design proposal. It grants no actual permission and does not establish deployed enforcement or authorization for engineering execution.
