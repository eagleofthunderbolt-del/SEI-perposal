# Operational Reliance Authorization and Enforcement Contract

**Record:** SEI-ENG-ASSURANCE-RELIANCE-ENFORCEMENT-CONTRACT-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Boundary:** Preparatory design only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Purpose

Cross-proposal reconciliation found a specific interface gap between automatic provisional holds, authority-approved containment, per-consumer enforcement, expiry/revocation/release and restoration. Existing proposals consistently separate evaluation from authorization and control-plane requests from verified enforcement, but do not yet define one binding lifecycle contract across those objects.

This proposal closes that design gap. It does not create authority to impose a hold, approve reliance, revoke access or operate a production enforcement point. Such powers must derive from already-adopted governance.

## 2. Reconciled source principles

- Lifecycle Authority 001 separates claim, evaluation, reliance authorization, incident and governance decision objects; restoration is a new decision.
- Change-Impact 001 says impact analysis may recommend but cannot itself authorize containment; containment binds affected reliance authorization, scope, enforcement points, expiry/review, acknowledgements and release authority.
- Failure Containment 001 requires per-enforcement-point verification; request acknowledgement is not proof of effective containment; incident closure does not restore claims.
- Degraded Operation 001 says service recovery is not assurance restoration.
- Policy Governance 001 separates adoption, publication and enforcement; exceptions and emergency overrides require authority, scope, expiry and review.
- Architecture Coherence 001 prohibits implicit conversion between evaluation, approval, reliance, hold and restoration states.

No conflict in these principles was identified. The gap is a missing integration contract for the reliance grant and its enforcement lifecycle.

## 3. Separate versioned objects

1. Claim evaluation: technical conclusion for a pinned claim revision and evidence/policy/graph snapshot.
2. Claim disposition: authorized status of that claim revision.
3. Reliance authorization (RA): permission for a defined consumer to use a defined claim for a defined purpose and scope.
4. Restriction/containment order (RCO): authorized or pre-authorized instruction restricting one or more reliance paths.
5. Enforcement-point receipt (EPR): evidence of what one named enforcement point actually applied.
6. Incident record: causal investigation, containment progress, remediation and closure.
7. Restoration authorization: new authority decision permitting a new or explicitly revalidated reliance grant.

Incident closure must not mutate an RA or automatically issue restoration authorization.

## 4. Reliance Authorization contract

Every RA binds:
- immutable authorization ID and revision;
- exact claim ID, claim revision and evaluation bundle;
- claim disposition and required independent-review references;
- authorized consumer/principal or explicitly bounded audience;
- permitted purpose and prohibited purposes;
- resource, action, environment, tenant and data scope;
- applicable policy-set and authority/delegation epochs;
- allowed enforcement points and required coverage;
- start time, expiry and reassessment triggers;
- conditions, limitations and safeguards;
- issuing authority, authentication evidence and delegation chain;
- suspension/revocation conditions;
- rationale, residual risk and predecessor/supersession references.

A claim PASS is never itself an RA. An RA cannot broaden the claim's subject, scope, environment or validity interval. Wildcard audience or purpose requires explicit policy authorization and is never a default.

Suggested RA states: NOT_REQUESTED, PENDING, GRANTED, CONDITIONAL, SUSPENSION_PENDING, SUSPENDED, REVOCATION_PENDING, REVOKED, EXPIRED, SUPERSEDED and UNKNOWN. UNKNOWN must never be projected as GRANTED.

## 5. Restriction and provisional-hold authority

### 5.1 Pre-authorized provisional hold

A technical trigger may initiate a provisional hold only where adopted governance has pre-authorized the trigger class and evidentiary threshold, affected population, maximum scope and actions, actor/service identity and authority epoch, hold duration and escalation deadline, notification route, and behavior when authority or enforcement cannot be checked.

The trigger creates a provisional restriction event under bounded prior authority. It does not make final claim invalidation, incident closure or policy amendment.

### 5.2 Authority-approved containment

Without applicable pre-authorization, impact analysis is recommendation only. The designated authority must approve restriction before it is represented as authorized. Emergency procedures are available only where existing adopted policy explicitly grants them.

### 5.3 Precedence and expiry

A valid applicable restrictive state takes precedence over a permissive state while a hold is active or enforcement is unresolved. A later technical PASS, service recovery, incident closure or review-timer expiry cannot silently clear it.

If a provisional hold reaches its escalation deadline without authorized disposition, the affected reliance path enters the policy-defined fail-closed state and escalates. Expiry of the temporary timer must not automatically release reliance.

## 6. Enforcement protocol

For every required enforcement point, record its identity/version/trust status; target principal, resource and action; authorization revision; restriction/grant event and idempotency key; requested and effective state; request, acceptance, execution and observation times; acknowledgement source and identity assurance; coverage of caches, replicas, workers and downstream consumers; bypasses and residual exposure.

Per-point states: NOT_REQUIRED, NOT_REQUESTED, REQUESTED, ACCEPTED, APPLYING, EFFECTIVE_VERIFIED, PARTIALLY_EFFECTIVE, FAILED and UNKNOWN.

Do not equate request sent with accepted, accepted with executed, executed with effective, one point effective with all points, or acknowledgement with independent verification. Overall containment is EFFECTIVE_VERIFIED only when every required point is verified or explicitly excluded by an authorized scope-bound rule. The expected enforcement-point denominator must be reconciled independently of responding points.

## 7. Expiry, revocation and release semantics

- RA expiry ends authority for new reliance at the defined instant. It does not imply rollback of previously issued actions.
- RA revocation is an authorized event that terminates permission according to its effective semantics and must propagate to relevant enforcement points.
- RA suspension temporarily prohibits reliance within its scope while preserving history.
- RCO expiry does not itself grant permission to rely again. The RA remains suspended/unknown or transitions under an adopted fail-closed rule.
- Release is a distinct authorized event ending a restriction for a defined scope. It is not claim restoration.
- Restoration requires the lifecycle restoration protocol, new evaluation where needed, independent review where required, and a new or explicitly reissued RA.

Restriction/revocation is monotonic for the same authorization revision: a delayed stale grant or duplicate event cannot override a newer suspension/revocation. Reinstatement requires a new authorization revision and authority check.

## 8. Race, replay and consistency requirements

Handle grant racing with revocation, hold racing with grant, stale consumer caches, delayed/out-of-order/duplicate events, consumer outage during revocation, incomplete enforcement inventories, authority epoch changes in-flight, expiry during outage and partial restoration across consumers.

Use monotonic authorization revisions/epochs and compare-and-set or equivalent serialization at the authoritative decision boundary. Consumers reject stale revisions. During uncertainty, the policy-defined safe state applies. A control-plane commit does not prove distributed revocation has completed.

Record control-plane status separately from independently observed enforcement status. Incomplete enforcement populations remain PARTIAL/UNKNOWN.

## 9. Required transition table

| Event | Preconditions | Immediate result | Does not do |
|---|---|---|---|
| Technical claim PASS | Valid pinned evaluation | Evaluation result only | Grant RA |
| Authorized RA grant | Verified claim, authority, scope, policy | New bounded RA revision | Prove enforcement |
| Pre-authorized trigger | Valid trigger and active delegated authority | Provisional hold event | Final invalidation |
| Approved containment | Impact record and authorized decision | RCO issued | Prove enforcement |
| Enforcement receipt | Authenticated point response and evidence | Per-point state updated | Prove other points |
| RA expiry | Valid time policy | Permission expires | Release hold or restore claim |
| RA revocation | Authorized revocation | Revocation event | Prove propagation complete |
| Incident closure | Closure criteria and authority met | Incident closed | Restore claim or RA |
| Claim restoration | New evidence/evaluation/review and authority | New claim disposition | Grant reliance |
| New RA after restoration | Current claim and authority predicates | New bounded permission | Inherit old grant |

## 10. Adversarial validation cases

| ID | Scenario | Required result |
|---|---|---|
| RE-01 | Technical PASS with no RA | Deny reliance |
| RE-02 | RA purpose broader than claim | Reject grant |
| RE-03 | Wildcard audience lacks policy basis | Reject |
| RE-04 | Provisional trigger lacks pre-authorized rule | No automatic hold authority claimed |
| RE-05 | Trigger exceeds delegated scope | Reject excess scope; escalate |
| RE-06 | Hold timer expires without review | Fail closed; do not auto-release |
| RE-07 | Incident closes while RA is suspended | RA remains suspended |
| RE-08 | Claim restored without new RA | Deny reliance |
| RE-09 | RA revoked but consumer unreachable | Propagation PARTIAL/UNKNOWN |
| RE-10 | Cache accepts old grant after revocation | Enforcement failure |
| RE-11 | Stale grant arrives after revocation | Reject stale revision |
| RE-12 | Duplicate hold event | Idempotent restriction |
| RE-13 | One point acknowledges; denominator incomplete | No global containment claim |
| RE-14 | Expiry during consumer outage | No new reliance; reconcile on recovery |
| RE-15 | Delegation revoked during grant | Fence transition |
| RE-16 | Heartbeat returns after incident | No assurance restoration |
| RE-17 | Emergency override has no expiry | Reject |
| RE-18 | Policy changes during active RA | Reassess; preserve historical grant |
| RE-19 | Self-attested enforcement receipt | Mark identity unverified |
| RE-20 | Partial release interpreted as global | Preserve per-point/scope state |
| RE-21 | Delayed revocation behind stale grant | Prevent resurrection by revision |
| RE-22 | External consumer cannot be reached | Report residual exposure; no global containment |
| RE-23 | RA references superseded claim revision | Reject or require explicit policy rule |
| RE-24 | Claim disputed but RA remains granted | Apply adopted dispute-trigger rule; no silent reliance |
| RE-25 | Required independent review absent | Block grant/restoration |
| RE-26 | Policy applicability unknown | RA UNKNOWN/BLOCKED |
| RE-27 | Time uncertainty crosses expiry | Fail closed or stricter adopted rule |
| RE-28 | Enforcement denominator from same incomplete control plane | Require independent denominator |
| RE-29 | Release precedes enforcement reconciliation | Keep PARTIAL/UNKNOWN |
| RE-30 | Synthetic tests claimed as deployed proof | Reject overclaim |

## 11. Acceptance criteria for a future authorized prototype

1. Claim evaluation and RA are distinct records.
2. Purpose, audience, scope, environment and time constraints are enforced.
3. Only explicitly pre-authorized triggers initiate provisional holds.
4. Authority-approved containment is distinct from impact recommendation.
5. Expiry never silently releases an active restriction.
6. Incident closure never restores a claim or RA.
7. Claim restoration never silently grants reliance.
8. Per-point enforcement states and denominator are visible.
9. Stale grants cannot override newer revocation/suspension.
10. Delayed, duplicated and out-of-order events are safe.
11. Incomplete consumer populations remain PARTIAL/UNKNOWN.
12. Authority epoch changes fence in-flight transitions.
13. Historical grants and restrictions remain immutable.
14. Synthetic outcomes are not described as live enforcement.

Synthetic validation establishes only model behavior within the tested harness. It does not prove identity assurance, distributed enforcement, completeness of real consumer inventories or production revocation effectiveness.

## 12. Governance questions reserved

Adopted governance must determine trigger classes eligible for automatic holds; actors/services permitted to issue containment; permitted reliance purposes/audiences; emergency override limits; maximum hold duration and escalation authority; required enforcement points and independent denominator sources; fail-closed behavior by operation class; and who may approve release, restoration and renewed reliance.

This proposal assigns none of these powers and must not be used as their source.

## 13. Current disposition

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

**Disposition:** cross-proposal integration clarification. No actual SEI reliance authorization, enforcement state or operational compliance is asserted.