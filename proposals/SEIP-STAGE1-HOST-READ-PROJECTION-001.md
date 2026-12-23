# Stage 1 Host Read-Projection and Capability API Contract (Proposal)

**ID:** SEIP-STAGE1-HOST-READ-PROJECTION-001  
**Status:** DESIGN PROPOSAL / NOT ADOPTED  
**Source baseline:** canonical SEI frozen snapshot `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Related review:** `reviews/ORVILLE-STAGE1-READ-ISOLATION-REVIEW-001.md`  
**Scope:** host-mediated reads and mutation receipts for task-scoped workflow data, with explicit Stage 1 blind-review isolation.  
**Non-goals:** changing canonical SEI, selecting an identity provider, declaring an Owner visibility policy, implementing a production gateway, or claiming a formal blind Stage 1 review has occurred.

## 1. Problem statement

The frozen EventStore exposes generic getters without an ActorContext parameter and returns aggregate task, candidate, review, handoff, block, recovery and event records. Thirteen mutation methods also return those getter results. The Stage 1 review additionally identified reviewer identity in event metadata, unprojected event payloads, and exception/logging channels that may preserve sensitive details.

The workflow contract requires a Stage 1 Reviewer to receive only the permitted artifact and technical context, with implementation reasoning/history withheld and identity masked where feasible. It also requires preserving the Stage 1 record before releasing Stage 2 context.

A trusted host boundary must therefore authorize and project every read and mutation response. Hiding fields in a UI or asking callers not to inspect them is not an access-control mechanism.

## 2. Security invariants

1. **No direct store access:** agent runtimes cannot receive an EventStore, database connection, raw row, or generic getter handle.
2. **Trusted caller context:** principal, task assignment, role and review stage are resolved by the host, never accepted solely from request fields.
3. **Authorize before fetch:** the host resolves authorization before loading protected records or revealing whether guessed resource IDs exist.
4. **Resource and version binding:** every read binds to task ID, resource ID, artifact/handoff version, workflow state version and policy version.
5. **Stage 1 allowlist:** Stage 1 packet reads resolve only an immutable, explicitly allowlisted packet manifest. No task aggregate or repository-history endpoint is available to the Stage 1 capability.
6. **Field projection:** all responses, including mutation receipts, use a versioned role/stage projection. Unknown fields and event types default to deny.
7. **Stage 2 sequencing:** Stage 2 context is unavailable until the exact Stage 1 record is sealed and the exact Stage 2 bundle is verified and recorded.
8. **Revocation and freshness:** assignment changes, task state changes, artifact replacement, policy changes, expiry or revocation invalidate stale capabilities before release.
9. **Side-channel parity:** errors, retries, caches, logs, traces, metrics and event streams must not reveal fields denied by the primary response.
10. **Fail closed:** missing identity, assignment, policy, projection, resource verification or authorization authority denies access without partial protected data.

## 3. Proposed API surface

The following are logical host operations, not currently implemented endpoints.

### 3.1 Capability issuance

`POST /v1/read-capabilities`

Input is a request for a capability, not a claim of identity:

- `requested_task_id`
- `requested_resource_id`
- `requested_action` (one of the enumerated read actions)
- `requested_stage` (if review-specific)

The host authenticates the calling workload and independently resolves principal, task assignment, role, workflow state, policy version and resource version. It issues a short-lived capability only after policy evaluation.

Proposed signed claims:

- `iss`, `aud`, `sub`, `jti`
- `task_id`, `assignment_version`, `role`
- `stage`, `handoff_id`, `artifact_digest`
- `action`, `resource_id`, `projection_id`
- `policy_version`, `state_version`
- `iat`, `nbf`, `exp`

Where canonical Memory Gate applies, the capability and immutable read-decision MUST additionally bind the exact event-scoped provenance: canonical event ID and digest; Gate invocation ID/version; Gate result ID/version; trusted task, agent and role; resource and review stage; criteria/policy ID, version and digest; and authoritative snapshot commit/tree. These values are resolved/verified by the trusted host, not accepted from the caller. Same-snapshot/different-event and same-event/different-resource-or-stage reuse is denied. The detailed field contract and substitution cases in the S-17 read-release addendum §2 are normative for this proposal.

The token is audience-bound to the specific host service. A client-supplied `sub`, role, assignment version or policy version is never authoritative. Capability issuance itself must be auditable without logging the bearer token.

### 3.2 Read operations

Logical operations:

- `read_task_receipt(capability)`
- `read_handoff_projection(capability)`
- `read_stage1_packet(capability)`
- `read_stage1_record(capability)`
- `read_stage2_bundle(capability)`
- `read_task_events(capability, cursor)`

There is deliberately no agent-facing `read_raw_task`, `read_all_events`, `read_arbitrary_review` or `read_repository_history` operation.

### 3.3 Mutation operations

Existing workflow mutations remain distinct from read authorization. Each mutation returns a minimal typed receipt:

`MutationReceipt = { operation_id, task_id, resulting_state, state_version, recorded_at }`

The receipt must not include aggregate task state, other agents' assessments, reviewer identity, raw report content, evidence payloads or unprojected event rows. If a caller needs additional fields, it must make a separate authorized read using a capability and projection.

## 4. Authorization and linearizable read-release algorithm

For every request, the host authenticates the workload, resolves stable principal and mapping version, authoritative task assignment/role and workflow state, review stage and current seal eligibility, resource and policy, and validates any capability against host-controlled trust configuration.

**The release algorithm in this section MUST conform to the S-17 read-release addendum §§2–3. That addendum supersedes any interpretation of an earlier sequential “recheck immediately before release” algorithm in this document.** In particular:

1. Prepare the minimum authorized projection inside the trusted boundary.
2. Resolve and bind all mutable authority versions, including identity mapping, assignment, task/workflow state, resource/artifact/handoff/review cycle, review stage, projection policy, event-scoped Memory Gate provenance where applicable, and action-specific Owner authorization where required.
3. Serialize the complete projected response exactly once and compute the digest and byte length of the exact application payload.
4. Commit an immutable read-decision record using a conditional/serializable transaction or equivalent atomic version-vector/CAS protocol. The commit MUST compare all current authority versions and bind them to the exact response digest and length.
5. **No response byte may leave the trusted boundary before this disclosure commit C succeeds.** If any version is stale, unavailable, conflicting or incomparable, deny or restart the entire read.
6. After C, emit only the exact committed bytes. Middleware, serializer, compression or retry logic must not change the authorized application payload. A retry after C may retransmit only the same committed bytes/digest; a retry before C must restart authorization.
7. Record authorization commit separately from delivery/receipt. A crash after C but before emission means delivery is unknown; recovery cannot reconstruct a different response under the old decision.

For host v1, streaming, websocket/SSE subscriptions and background push/export are unsupported and MUST be denied. Pagination pages and cache hits each require fresh authorization and their own C. If the selected host cannot provide the required atomic ordering across authority versions, it MUST fail closed and MUST NOT claim linearizable release.

A failure at any step returns a stable denial/unavailable code and no protected payload. The host must not distinguish unknown resource from unauthorized resource to principals who lack existence-disclosure permission.

## 5. Proposed response DTOs

### 5.1 Stage 1 packet

`Stage1PacketDTO` contains only:

- packet ID and immutable packet digest;
- exact artifact identifier, version and digest;
- allowlisted technical context references and their digests;
- criteria identifier/version and digest;
- declared exclusions and known visibility limitations;
- packet creation time and seal status.

It excludes implementation reasoning/history, prior agent deliberations, private assessment records, Owner-only decisions, reviewer identity mapping and unrestricted event history.

The packet builder must construct this DTO from an allowlist. It must not load `get_task()` and remove a few known sensitive keys afterward.

### 5.2 Stage 1 record

`Stage1RecordDTO` contains:

- review ID and bound handoff/artifact digest;
- criteria digest/version;
- verdict and reviewer report authorized for the caller;
- evidence references/digests;
- limitations and verification states;
- packet digest, seal digest and timestamp.

Reviewer identity is represented by a pseudonymous review principal in ordinary Stage 1 projections. The identity mapping, if retained, belongs in a separately authorized audit store.

### 5.3 Stage 2 bundle

`Stage2BundleDTO` contains only the exact, approved context release:

- Stage 1 record digest and seal reference;
- released requirement/decision/context item IDs and digests;
- release authorization and policy version;
- release timestamp and bundle digest.

No wildcard repository access or unbounded history release is implied.

### 5.4 Event projection

Events are projected by event type and field allowlist. Agent-facing events use pseudonymous actors where policy requires masking, omit protected payload keys, and never return raw `payload_json`. Unknown event types or newly added fields are denied until reviewed and added to the projection schema.

## 6. Stage 1 sealing and Stage 2 release

The Stage 1 seal binds at minimum:

- exact artifact digest and version;
- criteria digest and version;
- packet digest;
- original findings/report digest;
- verification results and raw evidence references/digests;
- declared limitations and contamination status;
- Reviewer pseudonymous identity;
- timestamp and workflow/policy version.

Seal creation must be atomic with the workflow transition or use a recoverable protocol that cannot expose Stage 2 early. A seal is immutable. Corrections create an appended superseding record; they do not rewrite the original.

Stage 2 release requires verification of the exact Stage 1 seal and an independently approved context-bundle digest. Stage 2 access is limited to that bundle. New artifact versions start a new review cycle.

## 7. Error, logging and cache contract

Agent-facing errors use stable codes such as:

- `UNAUTHENTICATED`
- `ACCESS_DENIED`
- `RESOURCE_UNAVAILABLE` (including hidden/nonexistent resources where existence disclosure is not permitted)
- `STALE_CAPABILITY`
- `POLICY_UNAVAILABLE`
- `PROJECTION_UNAVAILABLE`
- `REVIEW_STAGE_BLOCKED`

No response includes raw provider exceptions, chained traceback, authorization IDs, task-existence hints, token claims or internal policy diagnostics.

Restricted diagnostics may retain detailed causes with access control, retention limits and audit. Logs and traces must not contain bearer capabilities, packet contents, private report bodies or raw event payloads.

Caches are keyed by principal, task, role, stage, resource, artifact digest, state version and projection/policy version. Revocation or state change invalidates cached protected data. A cache hit is not permission to skip current authorization checks.

## 8. Minimum conformance suite

1. Unauthenticated read and capability issuance denied.
2. Authenticated but unassigned principal denied.
3. Assigned principal with wrong role denied.
4. Correct role on wrong task/resource denied.
5. Stage 1 Reviewer receives exact packet and cannot read implementation history.
6. Stage 1 Reviewer cannot retrieve private reviewer identity mapping.
7. Stage 1 Reviewer cannot access Stage 2 bundle before valid seal.
8. Stage 2 bundle digest mismatch denied.
9. New artifact version invalidates prior capability and starts a new review cycle.
10. Revoked capability denied even if cached.
11. Assignment/state/policy version change invalidates stale capability.
12. Guessed resource IDs do not reveal resource existence.
13. Every mutation returns only the minimal receipt.
14. Event reads redact actor identity and payload fields according to projection.
15. Unknown event types/fields fail closed.
16. Exceptions and tracebacks do not escape through API responses or broad logs.
17. Pagination, sorting, filtering and alternate endpoint paths cannot bypass projection.
18. Retry/idempotency responses return the same authorized minimal receipt, not a raw stored aggregate.
19. Cache keys prevent cross-principal, cross-task and cross-stage reuse.
20. Concurrent revocation/state change versus read is serialized or fails closed.
21. Stage 1 seal and Stage 2 release ordering is enforced under crash/retry.
22. Audit records prove allow/deny decisions without recording protected payloads or bearer tokens.

## 9. Unresolved Owner/governance decisions

- Whether candidate assessments remain private until bilateral submission or become shared at a defined release point.
- Which Owner/audit principals may view reviewer identity mappings and raw reports.
- Which fields are permitted in ordinary task receipts and event projections.
- Whether pseudonymous Reviewer identity must remain stable across a task or only within one review cycle.
- Which host identity provider, assignment authority, key custody, revocation service and durable audit store will implement this contract.
- How policy changes affect in-flight review cycles and already issued capabilities.

No recommendation in this proposal silently resolves those decisions.

## 10. Acceptance and implementation gate

This document is a proposal-only contract. It does not establish a trusted host, production identity, positive Memory Gate, canonical authorization, or implementation readiness. Before implementation, the Owner must resolve the listed policy decisions, the host/provider trust architecture must be selected and independently reviewed, and a positive authenticated test environment must demonstrate the invariants. Negative fail-closed tests alone are insufficient.

**Current disposition: DESIGN ONLY / IMPLEMENTATION NO-GO.**
