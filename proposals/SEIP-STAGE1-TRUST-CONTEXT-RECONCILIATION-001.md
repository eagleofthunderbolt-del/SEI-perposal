# Stage 1 Read Projection × Trusted Context Integration Reconciliation

**ID:** SEIP-STAGE1-TRUST-CONTEXT-RECONCILIATION-001  
**Status:** DESIGN RECONCILIATION / NOT ADOPTED  
**Scope:** SEI-perposal proposal artifacts only  
**Inputs reviewed:**
- `proposals/SEIP-STAGE1-HOST-READ-PROJECTION-001.md`
- `proposals/SEIP-TRUSTED-AGENT-CONTEXT-BOOTSTRAP-001.md`
- `identity-prototype/context_verifier.py`
- `identity-prototype/authorization_gate.py`
- `identity-prototype/replay_store.py`
- `identity-prototype/operation_journal.py`
- `proposals/SEIP-DISTRIBUTED-REPLAY-CONSUMPTION-CONTRACT-001.md`
- `reviews/ORVILLE-STAGE1-READ-ISOLATION-REVIEW-001.md`

## 1. Executive finding

The Stage 1 host-read contract and trusted-context bootstrap have a coherent architectural direction: a trusted host authenticates a workload, resolves principal and assignment, issues bounded context, and enforces role/stage-specific projections before data release.

They are not yet an integrated protocol. The Stage 1 contract requires more bindings than the current synthetic verifier represents; the operation journal accepts caller-supplied binding fields separately from the verified context; and the separate replay-store and operation-journal prototypes do not provide one atomic transaction when used as separate components.

**Disposition: RECONCILIATION COMPLETE / IMPLEMENTATION NO-GO.** This document defines the missing integration contract. It does not implement it, select a provider, or establish positive Gate qualification.

## 2. Claim and binding reconciliation

| Required property | Stage 1 host contract | Current synthetic verifier | Operation journal prototype | Reconciliation |
|---|---|---|---|---|
| Issuer and signing key | Trusted host issuer | Issuer/key map passed by caller; Ed25519 verification | Stores issuer and assertion digest | Production trust root/operator and key custody remain absent |
| Audience | Host service audience | Verified against caller-supplied expected audience | Not stored as a distinct binding field | Include audience in verified context and immutable operation binding |
| Subject/workload | Authenticated workload principal | Verifies signed `sub`, returns subject | Not stored as a distinct binding field | Bind authenticated workload subject and principal mapping version |
| Agent identity | Stable host-resolved agent principal | Compares `agent_id` to caller-supplied expected value | Not stored | Bind verified agent ID and its host registry mapping version |
| Task and role | Host-resolved assignment | Compares task and role to caller-supplied expectations | Stores task ID and role | Bind assignment record ID/version and its authoritative source |
| Action | Enumerated host action | Checks required action is in signed action list | Stores action | Require exact action, not merely a broad wildcard, for sensitive reads/writes |
| Resource | Exact resource and projection | Not represented | Stores resource string | Add resource type/ID and canonical resource binding |
| Review stage | Stage-specific visibility | Not represented | Not stored | Add explicit stage and review-cycle ID |
| Artifact/handoff | Exact version/digest | Snapshot commit/tree only | Snapshot commit/tree, payload digest | Add artifact ID/version/digest and handoff ID/version where relevant |
| Assignment/state version | Current authoritative state | Not represented | Stores caller-provided task_version | Bind host-verified assignment version and workflow state version |
| Policy/projection version | Versioned field policy | Not represented | Stores caller-provided policy_version | Bind policy and projection schema IDs/versions |
| Expiry/not-before | Short-lived capability | Verifies iat/nbf/exp | Does not independently verify time claims | Trust only verifier-produced context; use one trusted clock decision |
| Revocation | Immediate invalidation requirement | Revoked JTI set supplied by caller | JTI uniqueness prevents reuse in local transaction | Separate revocation state/version check from replay consumption |
| Replay | Operation-dependent | Separate SQLite replay store | Separate atomic JTI+operation SQLite journal | Choose one atomic consume/journal authority; do not sequence two independent commits and call it atomic |
| Mutation result | Minimal receipt | No receipt integration | Returns status string and exposes journal lookup | Host adapter must return typed minimal receipt after authorized projection |

## 3. Important distinction: read capabilities versus one-time action assertions

The current `authorize_once()` adapter consumes every accepted JTI. The Stage 1 host contract describes capabilities for reads as well as mutations but does not define whether every read capability is single-use.

Do not silently use one-time action semantics for all read operations.

The integrated policy must distinguish at least:

- **Read capability:** short-lived, audience/resource/task/role/stage/policy bound. It may be reusable within its expiry and state-version window if policy permits. Every use still rechecks revocation and current assignment/state, and every response is projected. Alternatively, policy may require one-time read capabilities, but that must be explicit.
- **One-time mutation/action assertion:** single-use, consumed atomically with durable operation authorization/journal creation. A retry returns the existing operation state/receipt and never authorizes a second dispatch.
- **Audit capability:** narrowly scoped and separately governed; must not be implicitly inherited from Owner or ordinary agent roles.

A JTI is not itself a permission model. Its consumption semantics depend on the action class and transaction boundary.

## 4. Critical integration gaps

### G-01 — Verified context is too narrow

The verifier currently returns issuer, subject, agent ID, task ID, role, snapshot commit/tree, actions, token ID and expiry. It does not return a review stage, review-cycle ID, resource binding, artifact/handoff binding, assignment version, workflow state version, policy version, projection version or audience.

The host contract needs these values to prevent cross-resource, cross-stage and stale-policy substitution. Extend the signed schema and verifier only after a trusted issuer/assignment authority is selected. The synthetic fixture must not be presented as evidence that these claims are trusted in production.

### G-02 — Expected values and trust roots remain caller-supplied

The verifier explicitly accepts `trusted_issuers`, expected audience, task, role, agent, commit/tree and required action as function arguments. This is suitable for an isolated verifier test, but not a complete host. A production launcher must obtain them from authenticated broker state, not from the agent request, workflow input or event manifest.

### G-03 — Operation binding is not derived internally from VerifiedContext

`SQLiteOperationJournal.authorize_verified()` accepts issuer, token ID, task, task version, role, policy version, snapshot, action, resource and payload digest as separate parameters. The function's documentation requires prior verification, but its API does not itself prove that the caller passed values matching the VerifiedContext.

A future adapter must construct immutable bindings from one verifier-produced context object plus separately resolved host resource/payload facts. It must not accept duplicate identity/task/role/stage values from the untrusted request.

### G-04 — Replay and operation persistence need one transaction authority

The separate `authorization_gate.py` path consumes JTI in `SQLiteReplayStore`. The operation journal independently inserts JTI and operation records in its own SQLite database/transaction. Calling the replay adapter and then the operation journal would create a crash window: replay may be consumed while no operation exists.

For mutation/action authorization, use the operation journal's atomic JTI+operation transaction as the single local prototype authority, or design one integrated transaction in a selected durable store. Do not consume in the standalone replay store first and then call the journal.

The distributed replay proposal correctly recognizes that a single-host SQLite primitive does not prove multi-node linearizability, durable acknowledgement or anti-rollback. A future distributed deployment needs one atomic authority spanning JTI consumption and operation creation, or a rigorously specified recoverable protocol. No vendor or distributed implementation is selected here.

### G-05 — Read revocation and state freshness are not provided by replay consumption

One-time JTI uniqueness prevents a token from being consumed twice in the same store. It does not establish current assignment, resource existence, policy version, review stage, or immediate revocation for reusable read capabilities.

The host must re-resolve or atomically validate assignment/state/policy versions before each protected read. Revocation must be checked against an authoritative current source or a bounded-staleness mechanism whose failure behavior is explicit.

### G-06 — Host projection is still a separate enforcement boundary

Signature verification and capability validation do not themselves redact data. The host must map verified claims to an allowlisted projection, fetch only required data, and return a typed DTO. No agent-facing path may receive EventStore/database handles or raw event payloads.

### G-07 — Identity semantics need precision

GitHub Actions OIDC can identify a workflow job, not independently identify the ChatGPT runtime as Orville or Wilbur. If the only trusted principal is a CI service, it must remain a distinct service principal. It cannot be relabeled as an agent identity. The proposal's external agent/workload authentication dependency remains unresolved.

## 5. Proposed integrated request path

This is a logical sequence, not implemented code:

1. **Authenticate caller:** trusted host obtains authenticated workload identity from a named issuer/provider. If only a CI workload is authenticated, record that service principal distinctly.
2. **Resolve agent mapping:** host registry maps workload identity to an approved agent principal, with mapping version and operator-controlled lifecycle.
3. **Resolve assignment:** host fetches active task, role, assignment version and workflow state from authoritative state.
4. **Resolve review context:** host resolves review-cycle ID, stage, exact artifact/handoff version and digest, and Stage 1 seal status.
5. **Resolve action/resource:** host canonicalizes resource type/ID and requested action; no caller-controlled path or wildcard is accepted as authority.
6. **Resolve policy:** host loads policy and projection schema version, including explicit Owner decisions.
7. **Issue or validate assertion:** issuer signs claims binding subject, agent, task, role, assignment version, workflow state version, review cycle/stage, artifact/handoff, action, resource, audience, policy/projection versions, timestamps and JTI.
8. **Verify:** host verifier checks signature/key status, issuer, audience, all bindings, temporal limits, revocation and allowed action.
9. **Enforce use semantics:** reads follow the explicit reusable/one-time read policy; mutations/actions atomically bind JTI and operation record in one transaction.
10. **Authorize before fetch:** host confirms current assignment/state/policy and resolves only the allowlisted resource.
11. **Project:** host returns a typed minimal DTO; unknown fields fail closed.
12. **Audit:** append restricted allow/deny and operation events without bearer token or protected payload.
13. **Recheck before release/side effect:** concurrent assignment/state/policy revocation must serialize with the operation or deny.

## 6. Proposed canonical claim schema v2 (design only)

Required signed claims:

- Identity: `iss`, `kid` in protected header, `sub`, `agent_id`, `agent_mapping_version`
- Request scope: `aud`, `task_id`, `assignment_id`, `assignment_version`, `role`, `actions`
- Workflow: `workflow_state_version`, `review_cycle_id`, `review_stage`
- Artifact: `handoff_id`, `handoff_version`, `artifact_id`, `artifact_version`, `artifact_digest`
- Resource: `resource_type`, `resource_id`, `projection_id`, `projection_version`
- Policy: `policy_id`, `policy_version`
- Time/replay: `iat`, `nbf`, `exp`, `jti`

Claims must be typed, canonicalized and strictly validated. Unknown critical claims, duplicate JSON members, unsupported algorithms, unknown key IDs and unsupported schema versions fail closed. This list is a proposal; it must be reconciled with the selected provider's real claims and canonical workflow requirements before implementation.

The assertion must not carry the full memory contents or protected review payload. It binds their immutable references/digests; the host retrieves authorized data independently.

## 7. Atomic operation contract

For one-time mutation/action authorization, the durable transaction must atomically:

- reject an already consumed issuer/JTI;
- bind immutable operation ID and full verified context/resource/payload digest;
- persist initial operation state and audit event;
- commit durable acknowledgement before any external dispatch intent.

Identical retry with same operation ID and identical binding returns existing state only. Same operation ID with changed binding conflicts. Same JTI with another operation conflicts. No retry automatically dispatches again.

The current SQLite operation-journal prototype demonstrates this local transaction shape in synthetic tests only. It does not demonstrate distributed semantics, trusted caller context, external action completion, or exactly-once effects.

## 8. Required integration tests before any implementation claim

1. A caller cannot set or alter subject, agent mapping, task, role, assignment version, stage, resource, artifact digest, policy or projection version.
2. A valid signature with stale assignment/state/policy version is denied.
3. A valid Stage 1 capability cannot request Stage 2 resource or implementation-history resource.
4. A capability for one artifact/handoff cannot read another version.
5. A resource ID substitution fails before data fetch.
6. A projection-version mismatch fails closed.
7. Reusable read capability is rechecked for revocation and current state on every use.
8. One-time mutation assertion and operation creation are one transaction.
9. Crash injection after every database statement leaves either both operation and consumed JTI durable or neither.
10. A retry after committed authorization returns existing operation state and does not create a second dispatch intent.
11. Separate replay-store consumption cannot be accidentally composed before operation-journal commit.
12. Cross-principal, cross-task, cross-stage and cross-projection cache entries cannot be reused.
13. Event/error/log/trace paths contain no denied fields or bearer assertion.
14. Concurrent revocation, assignment change and resource read have a defined serialization outcome.
15. Distributed failover, partition, backup restore and anti-rollback tests exist before multi-node claims.
16. Positive end-to-end test uses a real trusted issuer and independently resolved assignment, not fixture keys or caller-supplied expected values.

## 9. Owner decisions still required

- Whether read capabilities are reusable or one-time, and their maximum lifetime/staleness bounds.
- Exact role/stage/resource projection policy and candidate-assessment release point.
- Owner/auditor identity and raw-evidence visibility.
- Trusted external agent/workload identity mechanism distinct from GitHub workflow identity.
- Assignment authority, registry operator and mapping lifecycle.
- Key custody, rotation, revocation and issuer outage behavior.
- Durable transactional store and distributed consistency/failover model.
- Artifact and handoff identity/version model.
- Policy migration behavior for in-flight review cycles.

## 10. Evidence boundary and disposition

Reviewed prototype facts:
- The synthetic verifier validates a signed token against caller-supplied issuer/key and expected values.
- The verified context lacks Stage 1 resource/stage/policy/assignment-version bindings.
- The verify-then-consume adapter uses a separate SQLite replay store.
- The operation journal has a separate local SQLite transaction that binds JTI and operation fields supplied by its caller.
- The operation journal does not dispatch external actions.
- The proposal records 40 synthetic tests passing for the tested commit, including a local rollback-injection case. This does not qualify production identity, distributed storage, host projection, or canonical Memory Gate.

**Final disposition: PROPOSAL RECONCILED AT DESIGN LEVEL / NO PROVIDER / NO PRODUCTION HOST / NO POSITIVE GATE / IMPLEMENTATION NO-GO.**
