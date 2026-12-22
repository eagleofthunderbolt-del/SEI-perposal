# Read-Release TOCTOU Conformance Matrix 001

**Status:** INDEPENDENT REVIEW PROPOSAL / NOT ADOPTED  
**Scope:** SEI proposal repository only  
**Related:** PR #3; S-17; unified threat model T-03, T-07, T-08, T-11, T-12, T-16, T-25, T-26  
**Implementation:** NO-GO; no host/runtime implementation assessed.

## 1. Purpose

Authorization followed by fetch and later serialization is unsafe if relevant authority or data state can change between those steps. The protected object is the disclosure event: exact fields/bytes released under a specific principal, assignment, role, resource, stage, artifact version and projection policy.

This is a proposed test matrix. It does not claim a production race, vulnerability or deployed endpoint exists.

## 2. Required read-decision binding

For every protected read, define an immutable decision binding containing, as applicable under canonical policy:

- workload issuer, authenticated subject, stable agent ID and mapping version;
- task, assignment record/version and role slot;
- workspace/tenant, resource ID/type;
- artifact/handoff/review-cycle ID, version and digest;
- review stage and projection-policy ID/version;
- Memory Gate invocation/result ID, exact covered response/action event ID or digest, Gate policy/criteria version and authoritative snapshot commit/tree;
- Owner authorization ID/version/revocation epoch where required;
- request ID, read-decision ID, freshness/expiry rule;
- projection schema/version and digest of the exact serialized response.

A Gate PASS or capability is not a substitute for the underlying control.

## 3. Consistency model — choose and specify

**A — Linearizable release.** Authorization state and disclosure commit are serialized through one authority or transaction protocol. If revocation/reassignment commits before release, release fails. If release commits first, it is ordered before revocation. Bytes must not leave the trusted boundary before the release commit.

**B — Version-pinned snapshot with bounded revocation.** The read binds immutable versions of all relevant authority/data and specifies maximum revocation propagation, treatment of in-flight reads/streams, and whether reads can complete during the window. This is not immediate revocation and requires policy-owner acceptance.

A hybrid is acceptable only with explicit ordering/failure semantics. Unavailable, stale, conflicting or incomparable authority versions fail closed.

## 4. Adversarial schedule notation

P = preflight; F = protected fetch; J = projection/DTO construction; C = disclosure commit (first point bytes may leave trusted boundary); R = revocation/reassignment/role/stage/policy update; A = artifact/handoff replacement or review-cycle supersession.

For Model A, if R/A linearizes before C, C must fail or restart against new state. If C linearizes first, disclosure is ordered before R/A. Already disclosed bytes cannot be recalled.

## 5. Test matrix

| ID | Interleaving | Expected result |
|---|---|---|
| RR-01 | P succeeds; assignment revoked before F | No stale protected fetch/release; deny or restart. |
| RR-02 | P and F succeed; role reassigned before J | Old-role projection is not released. |
| RR-03 | P succeeds; workload-to-agent mapping rotates before C | Old mapping cannot authorize C unless explicitly covered by selected consistency model. |
| RR-04 | P succeeds; review advances Stage 1→2 before C | Stale Stage 1 packet is not released as current. |
| RR-05 | P succeeds; artifact/handoff replaced before C | Old bytes denied or explicitly bound to permitted immutable historical read. |
| RR-06 | P succeeds; projection policy tightens before C | Old broader projection cannot be released after update wins. |
| RR-07 | Gate result is for event E1; request covers E2 with same snapshot | Deny; snapshot equality does not equate event scope. |
| RR-08 | Gate event matches but resource or stage differs | Deny. |
| RR-09 | Required Owner authorization revoked between P and C | Deny under selected ordering model. |
| RR-10 | C commits; revocation commits during streaming | Follow declared consistency model; specify handling of remaining stream; never claim emitted bytes recalled. |
| RR-11 | Authority service times out or returns stale/incomparable version after F | Fail closed; no cached allow fallback. |
| RR-12 | Retry reuses read-decision ID after authority changes | Re-evaluate, or return only a still-valid response with identical immutable binding. |
| RR-13 | Cache hit after role/stage/artifact/policy change | Invalidate/miss; no cross-context reuse. |
| RR-14 | Page 1 authorized; assignment revoked before page 2 | Page 2 denied or governed by explicitly documented snapshot lease. |
| RR-15 | Subscription active; role/revocation/stage changes | Future events stop or are reprojected; delivered events acknowledged as irreversible. |
| RR-16 | Serializer/middleware mutates projection after C decision | Reject; emitted digest must equal authorized projection digest. |
| RR-17 | Concurrent reads race with revocation and each other | Every release has a valid serial order; no mixed-version projection. |
| RR-18 | Crash after decision commit but before bytes emitted | Retry semantics explicit; stale decision cannot be replayed after freshness/authority changes. |

## 6. Required invariants

1. **Authorize before fetch:** no unauthorized content retrieval through alternate paths or existence/size/timing oracles.
2. **Bind before release:** each response is tied to immutable decision provenance and exact projection digest.
3. **No mixed versions:** identity, assignment, policy, artifact, stage and Gate evidence satisfy one declared consistency model.
4. **No stale cache bypass:** cache keys and invalidation cover every authority and projection input.
5. **Honest revocation:** already disclosed bytes cannot be recalled; ordering and in-flight behavior are explicit.
6. **Fail closed:** missing, stale, conflicting or incomparable authority cannot become allow.
7. **Audit without leakage:** protected audit stores provenance; agent-facing denials do not reveal protected existence or fields.

## 7. Minimum implementation evidence

A future implementation review requires: (a) architecture/data-flow diagram identifying release commit and all byte-emission paths; (b) selected consistency model and linearization/lease semantics; (c) deterministic concurrency harness with barriers at P/F/J/C; (d) passing RR-01…RR-18 or reasoned applicability dispositions; (e) coverage of HTTP, streaming, pagination, subscriptions, retries, caches, exports and background delivery where present; (f) exact source commit, test command, raw CI logs and failure-injection output; and (g) independent proof no alternate getter, DB handle, callback or middleware bypasses release boundary.

## 8. Limits and disposition

This matrix does not decide Candidate/priority visibility, adopt canonical rules, select an identity provider/database, or authorize implementation. It does not prove a race exists in production. The inspected EventStore is a reference artifact; production host topology is unknown.

**Disposition: DESIGN-LEVEL TEST MATRIX / CONSISTENCY AND OWNER DECISIONS OPEN / IMPLEMENTATION NO-GO.**
