# Unified Threat Model and Conformance Matrix 001

**ID:** SEIP-UNIFIED-THREAT-MODEL-CONFORMANCE-001  
**Status:** DESIGN SYNTHESIS / NOT ADOPTED  
**Scope:** Proposal repository only; no canonical SEI changes  
**Inputs:** Stage 1 host projection contract, trusted-context bootstrap, Stage 1/trusted-context reconciliation, operation-journal boundary audit, independent review synthesis  
**Canonical reference baseline:** `eagleofthunderbolt-del/SEI@3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Review evidence:** Wilbur's independent COMMENTED reviews on PR #3 and PR #6  
**Implementation status:** NO-GO

## 1. Purpose and threat boundary

This document unifies the security controls and conformance evidence needed before a production host can mediate SEI workflow reads, Stage 1 review data, trusted agent context and protected operations.

It does not assert that the reference EventStore is deployed behind an exposed endpoint, that a production exploit exists, or that a production isolation boundary currently exists. The inspected EventStore and identity components are reference/prototype artifacts. Production process topology, credentials, application entry points, identity provider, data store and runtime enforcement have not been established.

The threat model assumes an untrusted or compromised agent-facing caller may:
- forge or alter request fields such as task, role, resource, stage, workspace and operation ID;
- replay, substitute, delay or mix signed assertions;
- guess resource/operation identifiers;
- exploit stale assignment, policy, review-stage or artifact state;
- call alternate getters, mutation-return paths, event feeds, recovery routes or diagnostics;
- inspect errors, logs, traces, caches, metrics, retry responses and serialized objects;
- exploit concurrency between revocation/reassignment and a read or dispatch decision;
- attempt to obtain another task, tenant, agent, Reviewer or Owner's data;
- present a contaminated Stage 1 context as blind or obtain Stage 2 material before Stage 1 is preserved.

The host, identity broker, assignment authority, Memory Gate adapter, Owner-authorization service, policy engine, operation coordinator and audit store are trusted only to the extent their independent authentication, deployment and integrity are established. A design diagram is not evidence of a deployed trust boundary.

## 2. Security objectives

- **O1 Identity authenticity:** authenticate a workload independently of claims supplied by that workload.
- **O2 Principal binding:** map the authenticated workload to a stable agent principal with a versioned host-controlled mapping.
- **O3 Task authorization:** resolve the exact current task assignment and role from authoritative state.
- **O4 Memory Gate integrity:** validate the required authoritative snapshot at each covered response/action boundary using independently trusted expected values.
- **O5 Owner authorization:** independently validate applicable action-specific Owner approval immediately before protected action.
- **O6 Read confidentiality:** authorize before fetch and return only allowlisted resource/role/stage projections.
- **O7 Blind Stage 1:** prevent implementation reasoning/history and identity mapping from reaching Stage 1 Reviewer channels; record actual visibility and contamination.
- **O8 Stage sequencing:** preserve/seal Stage 1 before releasing the exact approved Stage 2 bundle.
- **O9 Operation integrity:** bind a one-time assertion, verified principal, action, resource and payload to one immutable operation record.
- **O10 Replay and concurrency safety:** define atomicity, revocation ordering, retries and stale-state behavior.
- **O11 Auditability:** preserve canonical audit evidence while limiting agent-facing projections.
- **O12 Honest assurance:** distinguish prototype tests, static review, CI results, Gate validation and production qualification.

## 3. Trust-control chain

Every protected read or action must evaluate only the controls applicable to that operation, in an explicit order. No single control substitutes for another.

1. **Workload authentication:** trusted issuer authenticates the calling workload.
2. **Agent mapping:** host resolves workload subject to stable agent ID and mapping version.
3. **Assignment resolution:** authoritative task service resolves task, assignment record/version and task-specific role.
4. **Memory Gate:** where canonical policy requires it, validate the exact authoritative snapshot and event-specific manifest using trusted expected task/role/agent values.
5. **Owner authorization:** for protected actions, resolve the separate action-specific authorization and current revocation/state.
6. **Resource/stage policy:** resolve workspace, resource, artifact/handoff version, review cycle/stage and field projection.
7. **Capability verification:** verify signature, issuer, audience, time, action and exact bindings using trust roots from protected control plane.
8. **Operation transaction:** for one-time mutations, atomically consume the assertion and create the immutable operation binding.
9. **Read or dispatch boundary:** recheck mutable authority at the point of release/dispatch; project minimum data or commit dispatch intent.
10. **Audit:** append protected allow/deny and state-transition evidence without exposing restricted payloads to agent callers.

A Memory Gate PASS does not grant resource access. A valid capability does not prove a Gate PASS. An assignment does not constitute Owner authorization. Owner authorization does not override Stage 1 confidentiality. A journal state does not prove an external side effect occurred.

## 4. Threat and control matrix

| ID | Threat / attack path | Required control | Required negative/positive conformance evidence | Current evidence / gap |
|---|---|---|---|---|
| T-01 | Forged workload subject or self-asserted agent ID | Trusted issuer authentication; independently resolved expected subject; host-controlled agent mapping/version | Valid signature with wrong expected subject denied; unmapped subject denied; mapping rotation invalidates stale assertion | Synthetic verifier only; no provider or broker |
| T-02 | Caller supplies trusted issuer/key/audience/expected claims | Trust roots and expected values loaded only by protected control plane | Request cannot override issuer/key/audience/task/role/agent/snapshot; configuration tampering fails closed | Prototype caller-supplied expectations |
| T-03 | Role string spoofing or stale/reassigned role | Authoritative assignment record ID/version and task-specific role resolution | Wrong task, wrong slot, unassigned, expired/reassigned assignment denied | Assignment resolver not implemented |
| T-04 | Memory Gate bypass or false PASS | Separate per-response/action Gate adapter with trusted expected values and exact snapshot evidence | NOT_RUN/BLOCKED/FAIL denies covered operation; PASS for wrong task/role/snapshot denied; entry-point tests cover every covered route | No positive canonical Gate or application integration |
| T-05 | Gate PASS confused with authorization | Separate Gate and capability/policy decisions | Gate PASS with denied resource remains denied; valid read capability with Gate missing remains blocked where Gate required | Separation documented; no integrated host |
| T-06 | Owner approval confused with assignment/Gate/capability | Separate action-specific authorization bound to grantee, task, action, target, scope, expiry, revocation and state | Wrong action/target/grantee, expired/revoked/stale approval denied | No Owner authorization resolver |
| T-07 | Cross-workspace/task resource-ID guessing | Workspace/task binding; authorize before fetch; existence-hiding response | Same guessed ID across workspaces yields no cross-tenant data or existence oracle | Design only |
| T-08 | Generic EventStore getters bypass host | No raw store/DB handle in agent runtime; all reads through gateway | Enumerate every getter, alternate route, direct object reference and DB credential; agent cannot call raw path | Static EventStore gaps found; process boundary unknown |
| T-09 | Mutation response leaks aggregate data | Minimal typed mutation receipt; separate authorized read | Test all 13 identified mutation return paths for absence of aggregate/reviewer/other-agent data | Static review found unscoped getter returns |
| T-10 | Event payload or global event feed leaks data | Event-type/field allowlists; task-scoped cursors; separate audit store | Test list-all, filtered events, subscriptions, new/unknown event types, payload keys and cursor tampering | Static review found unscoped list_events and rich payloads |
| T-11 | Stage 1 Reviewer receives implementation history | Immutable allowlisted packet built from permitted source records only | Seed canary implementation-history data; prove absent from packet, DTO, logs, traces, retries and cache | Proposal only; no host |
| T-12 | Stage 1 Reviewer identity exposed | Pseudonymous projection; identity escrow isolated to authorized audit | Actual identity absent from DTO/events/errors; pseudonym stable only within approved scope; audit access separately logged | Prototype callback does not prove redaction; identity persisted |
| T-13 | Stage 1 packet altered or seal incomplete | Immutable seal binds artifact/version, criteria, packet, findings, evidence, limitations, contamination, pseudonymous reviewer, timestamp and policy/workflow versions | Alter each component; seal verification fails; append-only supersession preserves original | Full host seal not implemented |
| T-14 | Stage 2 released early or too broadly | Verify Stage 1 seal then release exact independently approved bundle digest | Stage 2 denied before valid seal; wildcard/history request denied; exact released item list/digests audited | Design only |
| T-15 | Blind review claimed after contamination | Record prior access and actual visibility limits; invalidate blind claim on contamination | Reviewer with prior implementation context cannot be marked blind; restart requires genuinely clean context | Current Orville review explicitly not blind |
| T-16 | Artifact swap or stale handoff/cycle | Bind artifact ID/version/digest, handoff version, review-cycle ID and workflow state/version | Replace artifact or handoff; old capability/seal rejected; new version starts new cycle | Proposed claims not integrated |
| T-17 | Replay or duplicate mutation | One durable transaction for JTI consumption + operation creation; stable operation identity | Concurrent same JTI has one winner; identical retry returns same operation; conflicting payload denied | Single-host SQLite test prototype only |
| T-18 | Crash between replay consume and journal insert | One transaction authority or rigorously specified recoverable protocol | Inject crash at every persistence boundary; no consumed JTI without recoverable operation | Separate stores create known crash window |
| T-19 | Caller substitutes assertion/payload digest | Compute digests inside trusted adapter from exact token bytes and canonical payload | Supplied digest ignored/rejected; byte changes alter digest; canonicalization version pinned | Prototype accepts caller digests |
| T-20 | Operation record cannot identify principal reliably | Persist issuer, verified subject, agent ID, mapping version, key ID/JTI and provenance | Audit can identify principal without decoding bearer token; tampered provenance rejected | Design follow-up specified; prototype lacks explicit fields |
| T-21 | Cross-tenant operation-ID collision or enumeration | Workspace-scoped operation key; authorization on every lookup; issuer-scoped JTI uniqueness | Same ID in different workspaces isolated; guessed ID yields no receipt or existence leak | Namespace selected in proposal, not implemented |
| T-22 | Raw journal lookup leaks binding | Raw get_operation private to trusted recovery/audit service; agent-facing minimal projection | No agent-facing route reaches raw method; audit role required and access logged | Prototype method unscoped; no route shown |
| T-23 | Dispatch after assignment/revocation/policy changes | Revalidate all applicable controls immediately before atomic dispatch-intent transition | Race tests order revocation/reassignment/policy update against dispatch; stale operation denied | Prototype CAS checks journal version only |
| T-24 | AUTHORIZED state overclaims | State names and evidence model distinguish assertion verified, operation registered, dispatch authorized, dispatch intent, outcome | Consumers cannot infer Gate/Owner/assignment/external completion from local AUTHORIZED | Semantic limitation documented |
| T-25 | Error/trace/cache side channel | Stable denial codes; restricted diagnostics; cache key includes principal/task/role/stage/resource/artifact/state/policy/projection; revocation invalidation | Differential unauthorized/unknown probes; inspect logs/traces/metrics/cache and chained exceptions | Proposal only; no runtime audit |
| T-26 | Shared process defeats facade | Separate trust boundary, credentials and process identity; no raw DB/store capability in agent runtime | Inspect deployment graph, credentials, memory/object references, IPC and network policy; attempt direct access | No production topology |
| T-27 | Audit redaction destroys authoritative evidence | Preserve complete canonical events in restricted store; produce separate redacted views | Compare immutable source event to authorized projections; prove no loss or overexposure | Design only |
| T-28 | Distributed replay store split-brain/rollback | Selected durable authority with documented consistency, fencing, backup/restore and anti-rollback semantics | Multi-node concurrent replay, partition, failover, restore and clock-skew tests | SQLite single-host only |
| T-29 | Reviewer/Implementer independence compromised | Authoritative role slots, identity separation and clean review context | Same principal cannot occupy incompatible slots where prohibited; assignment changes invalidate access | Workflow design exists; runtime authority absent |
| T-30 | Prototype/CI evidence misrepresented as production proof | Evidence taxonomy and explicit environment/source commit binding | Reports distinguish static, synthetic unit, integration, Gate and production tests | Existing reports preserve this limitation |

## 5. Required decision and evidence artifacts

A production implementation proposal is not ready until it names and supplies evidence for each of these:

1. Identity provider and issuer trust domain, including key custody, rotation, revocation and workload subject semantics.
2. Workload-to-agent mapping authority, versioning and recovery procedure.
3. Authoritative assignment source, task role slot semantics and concurrency/version model.
4. Canonical Memory Gate adapter, trusted expected-value source, event-specific manifests, exact snapshot retrieval and application entry-point enforcement.
5. Owner authorization service and revocation/freshness semantics.
6. Resource registry and versioned projection policy, including candidate assessment visibility decision.
7. Stage 1 packet builder, complete seal format, seal verification, identity escrow and contamination declaration.
8. Stage 2 bundle approval and exact release mechanism.
9. Operation journal durable authority, workspace namespace, assertion/payload canonicalization, replay transaction and recovery.
10. Dispatch coordinator, external destination contract, idempotency and outcome evidence.
11. Process/service topology, secrets/credentials, network boundaries and raw-store isolation.
12. Event/log/trace/cache/metrics redaction, audit access policy, retention and backup/restore.
13. Independent conformance test plan with adversarial fixtures and required negative cases.
14. Independent review plan and explicit acceptance authority.

No provider or platform choice is made by this matrix. Where the canonical contract is silent, the item remains a host/provider design choice or Owner decision, not a retroactive canonical requirement.

## 6. Minimum release gates

The following gates are sequential. Passing one does not imply passing the next.

- **G0 — Design completeness:** all trust authorities, data flows, threat cases, failure modes and Owner decisions identified.
- **G1 — Provider qualification:** real workload identity, key custody, mapping, assignment authority and revocation behavior independently verified.
- **G2 — Memory Gate integration:** exact canonical validator and trusted expected values enforced at every covered application response/action boundary.
- **G3 — Read isolation:** every read, mutation receipt, event, retry, cache, log, trace, exception and recovery route passes role/task/stage projection tests.
- **G4 — Stage 1 lifecycle:** packet allowlist, identity masking, contamination handling, immutable seal and Stage 2 release sequencing pass independent tests.
- **G5 — Operation integrity:** trusted context binding, digest derivation, replay/operation atomicity, idempotent retry, namespace isolation and crash recovery pass.
- **G6 — Dispatch authorization:** current Gate/assignment/Owner/resource policy is revalidated atomically before dispatch; external outcome semantics are verified.
- **G7 — Independent assurance:** clean independent review, exact source/build binding, raw test evidence, unresolved limitations and explicit Owner disposition.

A failure or unavailable prerequisite blocks the dependent gate. No gate may be inferred from a successful unrelated CI job.

## 7. Open Owner/provider decisions

- Candidate assessment and priority visibility by role/stage.
- Which identity provider and workload subject semantics are trusted.
- Which authority owns agent mapping and task assignment.
- Whether read capabilities are reusable within a short freshness window or single-use.
- Memory Gate frequency and exact application entry points, consistent with canonical requirements.
- Owner/audit visibility and identity escrow access.
- Stage 1 pseudonym scope and reviewer identity disclosure policy.
- Stage 1 seal signing authority, timestamp source and retention.
- Operation-ID namespace and distributed replay authority.
- Revocation consistency/freshness and dispatch race ordering.
- Audit retention, privacy, encryption, backup and anti-rollback.
- External destination confirmation and retry semantics.

## 8. Disposition

This matrix is a proposal-level synthesis of the frozen canonical workflow contract, static source observations, synthetic prototype boundaries and independent COMMENTED reviews. It is not an adopted policy, production threat assessment, security certification or implementation plan approved by the Owner.

**Current evidence state:**
- Static source concerns documented.
- Independent review comments received on PR #3 and PR #6.
- Synthetic verifier and local SQLite transaction tests exist.
- No production workload identity provider.
- No production host or process isolation.
- No integrated positive Memory Gate.
- No complete Stage 1 seal implementation.
- No production read gateway or dispatch coordinator.
- No production conformance results.

**Disposition: DESIGN SYNTHESIS COMPLETE / AUTHORITIES AND OWNER DECISIONS OPEN / IMPLEMENTATION NO-GO.**
