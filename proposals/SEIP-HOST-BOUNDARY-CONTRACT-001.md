# Trusted Host Boundary Contract — SEI Agent Access

**Contract ID:** SEIP-HOST-BOUNDARY-001  
**Status:** Proposed interface contract; not adopted; not implementation-ready  
**Task:** SEIP-RESTART-001  
**Workspace:** SEI-perposal only  
**Source baseline:** Canonical SEI draft PR #4, `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Related:** `ORVILLE-ENFORCEMENT-BOUNDARY-001.md`, `SEIP-CANDIDATE-ROUND-STATE-001.md`

## 1. Purpose and scope

This document defines the minimum external host contract required if SEI exposes workflow operations to separate AI-agent runtimes.

It does not assert that such a host exists. The bounded repository inspection found no concrete SEI application gateway or EventStore adapter in the inspected source snapshot and adjacent repositories. A private or deployed host may exist outside that inventory.

This contract addresses the enforcement gap between:
- a reference EventStore that contains useful domain and persistence logic; and
- a deployed system that must authenticate agents, authorize every operation, protect reads, isolate the raw store, and resolve immutable artifacts.

It is a proposal, not an adopted SEI requirement. It must be reconciled with canonical workflow/governance decisions before implementation.

## 2. Security objectives

A conforming host must provide evidence for all of the following:

1. **Authenticated principal:** the host derives the caller identity from a trusted runtime/session, not from caller-supplied JSON fields.
2. **Task-scoped role:** the host resolves the caller's current task assignment and role from authoritative state on every operation.
3. **Complete mediation:** all agent reads and writes pass through the host authorization boundary.
4. **No raw-store bypass:** agent runtimes cannot access EventStore objects, SQLite files/connections, database credentials, unrestricted package imports, generic SQL endpoints or privileged debug routes.
5. **Response minimization:** no endpoint returns raw EventStore dictionaries; every response is an explicit allowlisted projection.
6. **Artifact identity:** accepted handoffs and Reviewer retrieval bind to the exact immutable bytes whose digest is independently computed by a trusted resolver.
7. **Stage isolation:** Stage 1 and Stage 2 access rules are enforced before content is delivered, not merely recorded as post-hoc attestations.
8. **Auditable transitions:** state changes and their audit records are durable and transactionally associated.
9. **Operational recoverability:** restart, backup, restore, duplicate delivery and partial failure behavior are defined and tested.
10. **Evidence-based assurance:** tests distinguish persistence, service, host integration and deployment enforcement.

## 3. Trust model and principals

### 3.1 Trusted components

The proposed trust boundary consists of:

- **Agent runtime:** untrusted caller for authorization purposes, even if it is an approved agent.
- **Host ingress:** authenticates runtime/session and establishes a non-forgeable principal context.
- **Task/role authority:** provides active task, assignment, role, status and revocation state.
- **Domain service:** performs validated workflow operations.
- **EventStore/database:** persists domain state and events; reachable only by trusted service processes.
- **Artifact resolver:** retrieves immutable object versions and computes content digests.
- **Policy authority:** supplies immutable workflow, rubric and schema versions.
- **Audit authority:** controls access to protected audit records.
- **Outbox dispatcher:** delivers minimal notifications from durable outbox records.

No component is trusted merely because it runs in the same repository or shares a GitHub credential.

### 3.2 Principal context

A host-derived principal context must include at least:

- stable authenticated principal ID;
- authentication method / issuer;
- session or runtime identity;
- issue and expiry times;
- audience identifying the intended host service;
- unique request ID;
- revocation or session validity reference.

Task ID and role must be resolved from authoritative assignment state, not trusted as caller assertions. If a signed task-scoped capability is used, it must be issued by an authority independent of the agent and bound to the principal, task, role, permitted actions, audience, expiry and nonce.

Do not store signing keys or bearer credentials in SEI-perposal.

### 3.3 Identity failure

If authentication is absent, expired, unverifiable, revoked or has an invalid audience, reject the request before reading protected domain data. Do not fall back to a caller-supplied `agent_id`, environment variable controlled by the agent, repository username or free-form ActorContext.

## 4. Request mediation contract

Every host operation must follow this sequence:

1. Authenticate the runtime/session.
2. Resolve principal identity.
3. Resolve current task assignment and role from authoritative state.
4. Check task status, operation permission, stage, object ownership and relevant policy.
5. Validate request schema and canonical request digest.
6. Invoke the domain service using a host-created ActorContext.
7. Commit the state transition and audit/outbox records atomically where required.
8. Serialize only the response projection permitted to this principal.
9. Emit security-safe logs/metrics without protected payloads.

Authorization must precede idempotency replay, cache lookup, object existence disclosure and response construction. Error handling must avoid distinguishing unauthorized object IDs from nonexistent object IDs where that distinction leaks protected state.

The host must not accept `principal_id`, `agent_id`, `role`, `reviewer_id`, `implementer_id`, or authorization scope as authoritative values from request bodies.

## 5. Raw-store isolation requirements

A conforming deployment must demonstrate:

- EventStore construction occurs only inside a trusted service process.
- Agent containers/processes have no filesystem permission to read the database, WAL, SHM, backup or migration files.
- Agent runtime images do not contain database credentials or privileged service secrets.
- Agent-facing code cannot import an unrestricted EventStore instance from a shared process.
- No RPC, debug console, notebook, admin endpoint, metrics endpoint or support route exposes arbitrary store methods or SQL.
- Host service account permissions are least-privilege and scoped to the required database and artifact namespace.
- Backup/restore access is restricted and audited.
- Deployment tests attempt direct DB/file access from the agent runtime and prove denial.

If agents and EventStore execute in one process with shared memory and unrestricted imports, this isolation claim is not established by a facade class alone.

## 6. Read projection contract

All reads must be explicit domain projections. The raw methods `get_candidate`, `get_task`, `get_handoff`, `get_review`, `get_task_block`, `get_task_recovery` and `list_events` must not be exposed directly to agents.

The projection service must:
- resolve caller identity and current assignment on every request;
- apply stage and workflow-state restrictions;
- apply the Owner-adopted Candidate assessment visibility policy;
- redact fields not permitted to the caller;
- avoid returning full nested aggregates by default;
- use pagination and bounded result sizes for collections;
- scope caches by principal, task, stage and projection-policy version;
- invalidate caches after state, assignment, policy or visibility changes;
- prevent error bodies, traces and diagnostics from leaking protected fields.

### 6.1 Candidate visibility remains a policy dependency

The host must not assume that Candidate assessments are hidden until bilateral submission. The canonical contract at the inspected snapshot requires two separate assessments and explicit agreement but does not clearly specify pre-submission confidentiality.

Before implementation, the Owner must define visibility for:
- recommendation/priority key;
- rationale;
- evidence references;
- assessor identity;
- submission time;
- prior/superseded assessments;
- event history.

Until then, the Candidate projection cannot be finalized. A secure implementation may deny ambiguous fields by default during a prototype, but that is a temporary fail-closed design choice, not an adopted workflow policy.

### 6.2 Mutation receipts

Mutation responses must be explicit minimal receipts, not calls to unrestricted getters. A receipt may contain:
- operation ID;
- entity/round ID;
- committed state version;
- accepted timestamp;
- stable idempotency reference;
- outcome code.

It must not include another participant's submission, rationale, evidence payload or aggregate history unless explicitly allowed by adopted visibility policy.

## 7. Artifact resolver contract

The artifact resolver must accept a stable immutable object reference and return:
- resolver/namespace ID;
- immutable object version;
- byte length;
- media type where relevant;
- SHA-256 computed over retrieved bytes;
- immutable retrieval receipt / attestation reference.

Required behavior:
1. Reject mutable aliases as proof of artifact identity.
2. Retrieve the exact immutable object version.
3. Stream bytes and recompute SHA-256 independently of caller input.
4. Verify expected digest and byte length.
5. Fail closed on missing, inaccessible, changed or mismatched content.
6. Ensure the Reviewer receives the exact verified object version.
7. Bind the review record to the resolver receipt and immutable object identity.
8. Re-verify or use an integrity-protected immutable object store at retrieval time.

A syntactically valid 64-character digest supplied by an Implementer is not proof of content integrity. The EventStore source at the frozen baseline performs format validation and storage; the host resolver is an external dependency.

## 8. Stage-specific access enforcement

### Stage 1
- Reviewer identity and assignment are authenticated by the host.
- The Reviewer must not receive Implementer private context or identity-bearing metadata prohibited by the adopted blind-review policy.
- Artifact and packet access must be provisioned by the host through a restricted retrieval route.
- The host verifies masking/isolation before issuing access.
- The system records an attestation tied to the exact handoff, packet digest and artifact digest.
- The Reviewer cannot bypass the retrieval service and fetch the raw artifact from a shared store.

### Stage 2
- Context release occurs only after the adopted Stage 1 transition permits it.
- The host resolves the exact approved context bundle and verifies its digest.
- The Stage 2 Reviewer receives only the context allowed by the policy.
- The review binds to the Stage 1 decision, exact handoff and immutable context bundle.
- No direct raw-store getter may reveal Stage 2 context early.

These are host enforcement obligations. EventStore callback invocation alone does not establish that the Reviewer could not retrieve content through another path.

## 9. Audit, outbox and operational telemetry

- Audit records are append-only and access-controlled.
- Agent runtimes cannot list or query raw audit payloads.
- Outbox events contain minimal metadata and opaque IDs, not rationale or evidence bytes.
- Outbox delivery is at-least-once; consumers deduplicate by immutable event ID.
- Delivery failure does not roll back a committed workflow transition.
- Logs, traces, metrics, crash dumps and dead-letter records follow the same data classification and redaction rules.
- Administrative audit access is separately authenticated, authorized and logged.
- Retention, deletion, legal hold and export policies require Owner/governance adoption.

## 10. Database topology and consistency

The EventStore source describes a single-host SQLite reference. A local SQLite transaction can serialize writers against one database file; it does not create distributed consensus across independently writable copies.

Before deployment, the host owner must specify:
- single-process/single-host or multi-instance topology;
- authoritative database location;
- write serialization and lock behavior;
- backup/restore and WAL handling;
- migration locking and rollback;
- process-crash recovery;
- outbox dispatch recovery;
- supported concurrent request volume;
- whether any replicas are read-only and how stale reads are handled.

If multiple instances can independently accept writes against separate SQLite files, an atomic bilateral release guarantee is not established.

## 11. Evidence and acceptance matrix

| ID | Evidence required | Test class | Pass condition |
|---|---|---|---|
| HB-01 | Principal cannot be supplied by request body | Host integration | Forged principal fields are ignored/rejected |
| HB-02 | Expired/revoked session | Host integration | Denied before domain read |
| HB-03 | Role/task reassignment | Host integration | Old role cannot read/write after revocation |
| HB-04 | Raw getter access attempt | Deployment | Agent process cannot invoke or import raw store |
| HB-05 | SQLite/WAL/backup access attempt | Deployment | Filesystem and credential access denied |
| HB-06 | Generic SQL/debug endpoint probe | Host integration | No arbitrary query path |
| HB-07 | Candidate projection | Host integration | Exact Owner-approved field visibility |
| HB-08 | Mutation response | Host integration | Minimal allowlisted receipt only |
| HB-09 | Event history | Host integration | Caller-scoped projection; no raw payload leak |
| HB-10 | Mutable artifact alias | Domain + host | Rejected as immutable identity |
| HB-11 | Wrong artifact digest | Domain + host | Resolver recomputation rejects |
| HB-12 | Artifact substitution after handoff | Deployment/integration | Reviewer receives pinned bytes or request fails |
| HB-13 | Stage 1 alternate retrieval route | Deployment | Reviewer cannot bypass isolation |
| HB-14 | Stage 2 early context retrieval | Deployment | Denied until policy transition |
| HB-15 | Duplicate outbox delivery | Persistence + integration | One logical notification effect |
| HB-16 | Crash after commit before response | Persistence + integration | Retry returns same receipt |
| HB-17 | Multi-instance concurrent release | Deployment | At most one durable release |
| HB-18 | Logs/traces/error path | Host integration | No protected assessment or evidence payload leakage |
| HB-19 | Backup/restore with open round | Operations | State and idempotency invariants preserved |
| HB-20 | Policy version change | Domain + host | Pinned basis honored or round superseded under adopted rule |

No test in this matrix has been executed.

## 12. Assurance claims and prohibited overclaims

A future report must distinguish:

- **Unit/persistence verified:** database and domain invariants pass tests.
- **Host integration verified:** authenticated routes, read projections and mutation responses pass.
- **Deployment isolation verified:** process/filesystem/network controls prevent bypass.
- **Operationally verified:** recovery, backups, outbox and supported topology behave as specified.

Do not claim:
- “agents cannot access raw data” based only on a facade unit test;
- “identity is authenticated” because a request includes an agent ID;
- “artifact is immutable” because its reference is a URL or its digest is well-formed;
- “bilateral release is atomic” based only on one-process tests if deployment is multi-instance;
- “Stage 1 is blind” because a callback returned true without testing alternate retrieval paths.

## 13. Adoption dependencies

Before this contract can become an implementation specification, identify and obtain decisions for:

1. Actual host/runtime and service owner.
2. Trusted identity issuer and task/role authority.
3. Raw-store/database process boundary.
4. Immutable artifact resolver and storage authority.
5. Workflow/policy artifact version authority.
6. Candidate assessment visibility policy.
7. Pair grandfathering/revocation policy.
8. Cancellation and correction authority.
9. Database topology and recovery guarantees.
10. Audit access and retention policy.

If no external host currently exists, the host adapter and deployment isolation are first-class implementation scope, not assumptions that may be left to a later integration team.

## 14. Disposition

This contract translates the source-level enforcement gaps into testable host obligations. It is intentionally conservative and does not claim that the inspected EventStore is itself a deployed vulnerability.

**Status remains proposed, not adopted, not implemented, and not tested.** Memory Gate remains blocked. No engineering work requiring Gate authorization is started. Canonical SEI and all adjacent repositories remain unchanged.


## 15. Security contract revision — HBC-F01 through HBC-F05

This revision resolves the highest-priority design ambiguities raised in `ORVILLE-HOST-BOUNDARY-CHALLENGE-001.md`. These rules remain proposed and require reconciliation with the actual host, identity provider, database topology and canonical SEI governance before implementation.

### 15.1 Authorization linearization and revocation (HBC-F01)

A request's authorization decision must have a defined linearization point relative to the protected state transition.

**Preferred single-database model**

Where principal assignments, task status, authorization versions and workflow state are stored in the same authoritative transactional database:

1. Authenticate the external session before opening the domain transaction.
2. Begin the write transaction using the database's documented serialization mode.
3. Re-read the principal's active assignment, task status, role, authorization version and relevant revocation marker inside the transaction.
4. Validate that the requested operation is permitted for that exact principal/task/role/version.
5. Apply the domain transition and append its audit/outbox records in the same transaction.
6. Commit. The commit is the operation's authorization/state linearization point.
7. Return only the permitted receipt.

A revocation/reassignment transaction must update the same authoritative assignment/version record. The database serialization order determines whether the operation committed before or after revocation. A request that loses the serialization race must fail and must not partially mutate workflow state.

Do not perform an external network authorization call while holding a database write lock.

**External authorization authority model**

If identity/assignment authority is external to the EventStore database, a preflight authorization check alone cannot guarantee instantaneous revocation. Choose and document one of:

- a signed, short-lived, operation-scoped capability with a bounded maximum validity/revocation delay; or
- an online authorization decision with an authority-issued monotonic authorization version that the commit path can validate against a locally synchronized, integrity-protected version.

For either option, specify maximum revocation latency, fail-closed behavior during authority outage, version propagation, clock assumptions and the residual window. Do not claim immediate revocation if the architecture provides only eventual propagation.

For high-impact operations (release, Stage 1/2 review, assignment changes), the Owner/governance authority must explicitly accept any residual revocation window. If no bounded guarantee can be demonstrated, reject the operation.

### 15.2 Capability format, replay and delegation (HBC-F02)

A task-scoped capability, if adopted, must be signed by a trusted issuer and contain:

- issuer and key identifier;
- stable principal ID and authenticated runtime/session ID;
- task ID and role;
- explicit allowlisted action set;
- audience/service identity;
- issue and expiry times;
- assignment/authorization version;
- request digest or immutable operation ID;
- unique nonce;
- capability schema/version.

**Default replay policy:** capabilities are single-operation and bound to one canonical request digest. The nonce is consumed atomically with the protected state transition. A duplicate delivery of the same operation is handled by the operation's principal-scoped idempotency record, after current authorization is rechecked; it is not treated as permission to execute a second transition.

If a workflow requires a multi-operation session capability, it must be a separate explicitly adopted capability class with a narrower action set, short lifetime, session binding, revocation semantics and audit trail. It must not be silently treated as equivalent to a single-operation capability.

Reject:
- changed request digest under the same capability;
- different principal, runtime, task, role or audience;
- expired, revoked or superseded authorization version;
- duplicate nonce for a new operation;
- delegation or forwarding to a different runtime unless a distinct delegated capability is issued by the authority.

Nonce consumption and idempotency insertion must be atomic with the protected state transition. Otherwise a crash can either replay a mutation or consume authorization without a committed operation.

### 15.3 Service-to-service identity and confused-deputy protection (HBC-F03)

Every internal call must carry two distinct identities:

1. **Workload identity:** which service is making the call.
2. **Delegated caller context:** which authenticated principal, task, role, purpose and operation the service is acting for.

The receiving service verifies both. A service's workload identity does not grant it unrestricted authority to act for any agent.

The artifact resolver must authorize each retrieval against:
- task and handoff IDs;
- authenticated Reviewer principal and current assignment;
- permitted review stage;
- immutable object version and digest;
- explicit purpose (e.g. Stage 1 artifact delivery);
- expiry and unique retrieval request ID.

It must not expose a generic `GET object by arbitrary reference` endpoint to agent runtimes or to broadly privileged services.

Service credentials must be:
- distinct per workload;
- least-privilege and namespace-scoped;
- short-lived or rotated under a documented schedule;
- held in a secret manager or platform workload-identity mechanism;
- unavailable to agent processes;
- audited when privileged access is used.

A downstream service must reject missing delegated context, mismatched workload audience, unauthorized purpose or a broader scope than the caller's current assignment.

### 15.4 Immutable artifact verification and delivery binding (HBC-F04)

Artifact verification and delivery must refer to the same immutable object identity.

Required sequence:

1. Resolve the supplied artifact reference to a stable resolver namespace, immutable object version and object ID.
2. Retrieve that exact version through a trusted resolver.
3. Compute SHA-256 and byte length over the retrieved bytes.
4. Compare them with the expected handoff digest/length, if supplied.
5. Persist an immutable verification receipt containing object identity, version, digest, length, resolver identity, verification time and task/handoff binding.
6. Issue a short-lived retrieval grant bound to the exact object version, digest, task, handoff, Reviewer principal, review stage, audience and expiry.
7. At delivery, verify the grant and serve that exact version. Never re-resolve the original mutable alias.
8. Verify delivered bytes against the pinned digest, or serve from an immutable protected staging object populated from the verified stream.
9. Record a delivery receipt referencing the verification receipt and exact version.

If object versioning is unavailable, the resolver must copy the verified bytes into a controlled content-addressed immutable namespace before issuing the grant. If neither version-pinned retrieval nor protected staging is available, fail closed.

Deletion or unavailability of the pinned version after verification must produce a delivery failure, not silent substitution with a newer version. A new artifact requires a new handoff/review basis and new verification receipt.

Retrieval grants must be single-use where practical. If range requests or resumable delivery require multiple requests, bind all chunks to the same immutable version and grant session; do not allow alias changes or cross-Reviewer reuse.

### 15.5 Cache freshness and revocation (HBC-F05)

Caches are performance optimizations, never authorization authorities.

A protected projection cache key and metadata must include:
- principal ID;
- task ID and current assignment/authorization version;
- session or capability version where relevant;
- projection-policy version;
- entity/round state version;
- stage and visibility-policy version.

Before returning protected cached data, the host must validate that the assignment/authorization and policy versions remain current. Alternatives are acceptable only if they specify a bounded lease and maximum revocation delay explicitly accepted by the Owner.

Rules:
- No cache may bypass a fresh authorization check for sensitive reads.
- A cache hit must not reveal whether an unauthorized entity exists.
- Assignment revocation, task reassignment, policy update, stage transition, Candidate visibility change or entity supersession invalidates affected projections.
- Sensitive writes and release decisions must always revalidate authoritative state inside the transaction.
- Cache invalidation failure must fail closed for affected protected projections, not serve stale content.
- Shared caches must partition by principal and authorization scope; a cache key based only on entity ID is prohibited.
- Logs/metrics for cache behavior must not include protected payloads.

### 15.6 Additional acceptance tests

Add the following to the existing HB-01 through HB-34 matrix:

- **HB-35:** authorization revoked before transaction serialization; protected write is denied.
- **HB-36:** protected write serializes before revocation; commit is recorded as preceding revocation with auditable ordering.
- **HB-37:** concurrent revocation and Candidate/handoff/review/release writes produce one documented serialization outcome, never a partial state.
- **HB-38:** external authority outage follows documented fail-closed behavior for sensitive operations.
- **HB-39:** capability with changed request digest is rejected.
- **HB-40:** duplicate capability nonce cannot authorize a second operation under concurrency.
- **HB-41:** same-operation transport retry returns the original idempotent receipt after fresh authorization, without reapplying the transition.
- **HB-42:** capability forwarded to another runtime, principal, task or audience is rejected.
- **HB-43:** internal resolver request without valid workload identity and delegated caller context is rejected.
- **HB-44:** service identity cannot use its own broader workload privileges to fetch an object outside delegated task/handoff scope.
- **HB-45:** retrieval grant cannot be reused by a different Reviewer or stage.
- **HB-46:** artifact alias retargeted after verification still delivers pinned bytes or fails closed.
- **HB-47:** pinned object deleted/unavailable after verification fails delivery without substituting a new version.
- **HB-48:** protected projection cache is denied after assignment revocation or policy-version change.
- **HB-49:** cache invalidation outage does not serve stale protected fields.
- **HB-50:** shared cache cannot cross-contaminate two principals with different visibility scopes.

These are proposed acceptance tests; none have been run.

### 15.7 Remaining policy/architecture decisions

This revision still requires the Owner and actual system owners to identify:
- whether assignments and workflow state share one transactional authority;
- the supported database isolation/locking guarantees;
- whether external authorization is used and its accepted revocation latency;
- capability issuer, signing-key lifecycle and delegation policy;
- service workload identity mechanism;
- artifact resolver and immutable storage guarantees;
- whether retrieval grants can be single-use or require resumable sessions;
- cache infrastructure and acceptable freshness bound.

The design must be adapted to the actual host. It must not invent a provider or assume these controls exist.

## 16. Revised disposition

The top five host-boundary findings now have explicit proposed invariants and test cases. The contract is more precise but **still not implementation-ready**: actual provider choices, revocation guarantees, trust boundaries, policy decisions and deployment topology are not established.

The next review should verify that these invariants can be implemented by the identified host without hidden trust assumptions. No implementation or tests are authorized by this proposal.


## 17. Secondary host-boundary controls — HBC-F06 through HBC-F10

This section addresses the remaining medium-priority findings from the adversarial review. These controls are also proposed and depend on Owner decisions about the threat model, administration and retention.

### 17.1 Audit integrity and tamper evidence (HBC-F06)

First define the audit threat model. “Append-only” at the application API is not tamper evidence against a database administrator, host administrator or compromised service account with direct storage access.

Minimum baseline:
- Audit records are written transactionally with the state transition they describe.
- Application identities cannot update or delete prior audit records through ordinary APIs.
- Audit read and export permissions are separate from agent workflow permissions.
- Corrections are appended as new events referencing the superseded record; prior entries are not silently rewritten.
- Audit timestamps include a trusted time source and monotonic sequence/version within the aggregate.

If privileged-operator tampering is in scope, add independent tamper evidence:
- canonical, versioned audit-event serialization;
- hash chaining or Merkle batching with explicit domain separation;
- signed checkpoints exported to a separately administered append-only destination;
- signing keys held outside the EventStore host and unavailable to the database administrator;
- checkpoint sequence, covered event range, prior checkpoint hash, key ID and timestamp;
- independent verification tooling and documented key-rotation/recovery procedure.

Hash chaining inside the same database alone does not protect against an attacker who can rewrite the entire database and recompute the chain. The external checkpoint destination and signing-key separation are what provide an independent trust anchor.

If privileged-operator tampering is explicitly out of scope, the assurance statement must say so. Do not call the log tamper-proof.

### 17.2 Break-glass and administrative access (HBC-F07)

Administrative access must be explicit, bounded and distinguishable from agent identity.

Required controls:
- Enumerate administrative actions and their minimum privilege.
- Require strong independent authentication and a separate administrative principal.
- Use just-in-time, time-bounded elevation with automatic expiry.
- Require a reason and incident/ticket reference for each elevation.
- Require dual authorization for destructive or confidentiality-impacting actions where operationally feasible.
- Record grant, use, denied use, expiry and revocation as protected audit events.
- Prohibit silent impersonation of an Implementer, Reviewer or other agent.
- If emergency impersonation is ever adopted, it must be visibly marked as delegated/break-glass activity and preserve both administrator and represented-principal attribution.
- Review break-glass sessions after the incident and revoke temporary credentials.

Emergency recovery must not create an unlogged bypass around workflow state or audit requirements. Where a system outage prevents normal audit writes, record a signed local emergency journal and reconcile it into the authoritative audit stream before normal operation resumes.

### 17.3 Migration and policy rollback (HBC-F08)

Database schema version and workflow-policy version are distinct version axes.

Migration requirements:
- Each migration has an immutable identifier, checksum, precondition and postcondition.
- Migration execution is serialized by one authoritative migration lock.
- A migration is restart-safe or has a documented compensating recovery procedure.
- Backups and restore points are taken according to the adopted recovery objective before destructive migrations.
- Migration state is recorded independently enough to detect partial application.
- Migrations must preserve open/partially submitted/released round identities, accepted submissions, idempotency records, audit references and outbox sequence.
- A migration must not silently convert an unknown state into a default state.
- Rollback is a new forward migration or controlled restore, not an unreviewed mutation of historical rows.

Policy rollback creates a new immutable policy artifact/version that may restore prior behavior. It does not rewrite the policy version pinned to an existing Candidate round or prior review. The workflow must explicitly decide whether open rounds continue under their pinned policy or are superseded; released records remain historically bound to their original policy.

Outbox replay after migration/restore must be idempotent and preserve immutable event IDs. A migration must not dispatch duplicate logical notifications or lose undelivered outbox records.

### 17.4 Object enumeration and uniform authorization (HBC-F09)

Object-level authorization applies consistently to:
- direct object reads;
- list and search endpoints;
- pagination cursors;
- bulk operations;
- exports and downloads;
- event history;
- count/summary endpoints;
- existence checks and error responses.

Where object existence is sensitive, unauthorized and nonexistent object references must have the same externally observable status, response shape and materially similar timing behavior. Internally, protected logs may retain distinct reason codes.

Pagination cursors must be opaque, integrity-protected and bound to the authenticated principal, task, query, projection-policy version and expiry. A cursor from one principal or authorization version cannot be replayed by another. Bulk operations must authorize each object, and the response must not reveal which unauthorized IDs exist.

Rate limiting and anomaly detection should cover sequential ID probing, broad search patterns and repeated denied exports without logging protected payloads.

### 17.5 Trusted time and expiry (HBC-F10)

The deployment must identify its trusted time source and maximum tolerated clock skew.

Requirements:
- Use UTC timestamps for interoperable audit fields and a monotonic clock for in-process elapsed-time decisions.
- Define capability/retrieval-grant validity as a half-open interval, for example `issued_at <= now < expires_at`.
- Reject tokens with expiry before issue time, implausible lifetime, unknown issuer/key, or timestamps outside the allowed skew window.
- Define maximum clock skew and synchronization health thresholds.
- If wall-clock integrity or synchronization health is unavailable, fail closed for capability issuance and sensitive operations that depend on expiry.
- Never extend an expired capability because a client clock disagrees.
- Use monotonic assignment/policy versions for revocation and supersession; timestamps alone are not ordering authority.
- Record both event time and server acceptance time where useful, without treating client-supplied time as authoritative.

### 17.6 Additional acceptance tests

Add the following to the existing HB-01 through HB-50 matrix:

- **HB-51:** ordinary service identity cannot update or delete prior audit records.
- **HB-52:** alteration of an exported audit batch is detected by independent checkpoint verification, if tamper evidence is in scope.
- **HB-53:** full-database rewrite without a matching external signed checkpoint is detected, if tamper evidence is in scope.
- **HB-54:** audit signing-key rotation preserves verification of historical checkpoints.
- **HB-55:** break-glass elevation expires automatically and cannot be reused.
- **HB-56:** emergency administrative action preserves administrator identity and cannot silently impersonate an agent.
- **HB-57:** destructive break-glass action requires the adopted dual-approval rule.
- **HB-58:** crash during migration resumes or recovers without losing/duplicating accepted submissions, audit or outbox records.
- **HB-59:** migration rejects unknown or inconsistent round states rather than defaulting them.
- **HB-60:** policy rollback creates a new immutable version and does not rewrite prior round references.
- **HB-61:** pagination cursor replay by another principal or after assignment-version change is rejected.
- **HB-62:** bulk/export/search endpoints enforce object-level authorization for every returned object.
- **HB-63:** unauthorized and nonexistent object IDs follow the same adopted external response behavior.
- **HB-64:** capability and retrieval-grant expiry boundaries follow the documented half-open interval.
- **HB-65:** clock skew beyond threshold blocks sensitive operations and capability issuance.
- **HB-66:** clock rollback does not resurrect expired grants or reorder authorization versions.
- **HB-67:** outbox replay after restore/migration is idempotent and does not duplicate logical side effects.

These tests remain proposed and unexecuted.

## 18. Consolidated readiness gate

The host contract should not be declared implementation-ready until all of the following evidence exists:

1. Named actual host/runtime owner and deployment architecture.
2. Named trusted identity issuer and authoritative task/role source.
3. Demonstrated complete mediation and no raw-store/database bypass from agent runtimes.
4. Defined authorization linearization and accepted revocation bound.
5. Capability schema, issuer, key lifecycle, replay and delegation semantics.
6. Service-to-service workload identity and delegated-caller enforcement.
7. Immutable artifact resolver with verified retrieval binding.
8. Owner-adopted Candidate visibility, pair, cancellation and stage-access policies.
9. Cache freshness and invalidation guarantees.
10. Audit threat model, retention, integrity and break-glass procedures.
11. Migration, restore and policy rollback semantics.
12. Trusted time and expiry assumptions.
13. Supported database topology and concurrency guarantees.
14. Passing persistence, domain, host integration and deployment test suites, reported separately.
15. Independent review by an actually authenticated reviewer, not a self-attributed second role in the same account.

A missing provider or unknown deployment is a blocker, not a field to fill with an assumed implementation.

## 19. Final revised disposition

The contract now records proposed controls for all ten findings in `ORVILLE-HOST-BOUNDARY-CHALLENGE-001.md` and expands the acceptance matrix to HB-01 through HB-67.

This remains a design artifact only. The acceptance matrix has not been executed. No host provider, identity issuer, artifact resolver or deployment boundary has been verified. No policy option has been adopted by the Owner. No Memory Gate pass or independent reviewer authentication exists.

**Status: proposed, not adopted, not implementation-ready, not tested.** Canonical SEI and adjacent repositories remain unchanged.
