# Enforcement Boundary Review: Candidate Rounds and Reference EventStore

**Review ID:** ORVILLE-ENFORCEMENT-BOUNDARY-001  
**Status:** Static source review; design-only  
**Source baseline:** Canonical SEI draft PR #4, commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Workspace:** SEI-perposal only  
**Relationship:** Companion to `SEIP-CANDIDATE-ROUND-STATE-001.md` and `ORVILLE-CANDIDATE-ROUND-STATE-CHALLENGE-001.md`

## 1. Executive conclusion

The reference EventStore can enforce important persistence invariants, but it cannot by itself establish the complete security boundary assumed by the proposal.

The inspected source has an injected identity verifier for methods that call `_principal(context)`. It also has write-path checks for assigned roles and selected workflow transitions. However, several read methods accept only an object ID and return records without ActorContext. Aggregate getters expose nested records, and `list_events()` returns raw event rows. Several mutation methods commit and then return those unscoped getters.

Therefore:

- Database constraints and transactions can protect consistency when all writes pass through one trusted EventStore instance and the same database.
- The EventStore's current context-aware write checks do not imply context-aware reads.
- A trusted host/facade must control process access, database access, identity verification, and all agent-facing routes.
- If an agent can import or instantiate the raw EventStore, open its SQLite file, call unscoped getters or query the database directly, a facade-only authorization design is bypassable.
- No production host integration was identified in the frozen repository snapshot or bounded adjacent-repository inventory. This is not proof that no external/private host exists.

## 2. Exact source observations

All observations below refer only to the frozen draft PR #4 commit above.

### 2.1 Identity verifier is injected, not self-authenticating

The EventStore's `_principal(context)` requires an `ActorContext` and delegates identity resolution to `self.identity_verifier(context)`. It validates the returned Principal's basic shape and kind.

This is a useful dependency-injection seam. It does not show who supplies the verifier, how the verifier authenticates the calling process, whether the verifier is isolated from agent control, or whether the caller can construct a forged ActorContext accepted by a weak host callback.

**Classification:** EventStore validates the verifier's returned shape; trusted identity authentication is a host responsibility.

### 2.2 Several getters are unscoped

The following methods were inspected:

- `get_candidate(candidate_id)`: returns Candidate data, the full assessment collection and full priority-assessment collection.
- `get_task(task_id)`: returns task, assignment, handoffs, blocks, recoveries and reviews.
- `get_handoff(handoff_id)`: returns the handoff record and evidence references.
- `get_review(review_id)`: returns review report and evidence references.
- `get_task_block(block_id)` and `get_task_recovery(recovery_id)`: return the corresponding record and evidence references.
- `list_events(entity_id=None)`: returns raw event rows, including payload JSON.

These methods do not accept ActorContext in the inspected source. They do not apply caller, role, task-assignment, stage or release-state filtering.

**Classification:** Confirmed unscoped reference-store read APIs at this source snapshot. Whether an external host prevents agent access is unresolved.

### 2.3 Mutation return values cross the read boundary

The inspected source shows methods that commit a write and then return an unscoped getter result:

- Candidate creation returns `get_candidate()`.
- Candidate assessment and evidence mutation return the aggregate Candidate.
- Task promotion/selection/assignment/acceptance return `get_task()`.
- Handoff submission returns `get_handoff()`.
- Stage 1 and Stage 2 review recording return `get_review()`.
- Task block/recovery operations return their corresponding getters.

Consequently, write authorization does not by itself constrain the response payload. Even if a caller is allowed to submit one record, the response may contain a larger aggregate.

**Classification:** Confirmed source-level response-scope gap. External route serialization and agent visibility remain unknown.

### 2.4 Stage verifier callbacks are narrow write gates

`record_stage1_review()` invokes `stage1_access_verifier` before recording the Stage 1 review. Its attestation includes task/handoff IDs, reviewer ID, packet reference/digest, artifact reference/digest, isolation evidence reference and identity-masking flag.

`record_stage2_review()` invokes `stage2_context_verifier` before recording Stage 2. Its attestation includes task/handoff/reviewer IDs, Stage 1 review ID/report and context-bundle reference/digest.

These callbacks gate the respective write transitions. In the inspected methods, they do not wrap `get_review()`, `get_handoff()`, `get_task()`, `get_candidate()` or `list_events()`. They are not, by themselves, process-level access control, database isolation, identity escrow or a complete read projection.

**Classification:** Callback-based verification is present for particular write operations; broad read isolation is not established by those callbacks.

### 2.5 Handoff digest validation is syntactic at the EventStore boundary

`submit_handoff()` validates that `artifact_sha256` is a 64-character hexadecimal digest and stores the caller-provided artifact reference and digest. In the inspected method, it does not resolve artifact bytes or recompute the digest.

The Stage 1 callback receives the stored reference and digest and could perform host-side verification, but the callback implementation is external to this EventStore source. The separate review-packet utility was previously found to have no production call site in the frozen tree.

**Classification:** EventStore validates digest format; content identity and digest recomputation require an external resolver/verifier.

## 3. Enforcement matrix

| Requirement | EventStore can enforce if all writes use one trusted instance? | Requires trusted host/provider? | Current source status |
|---|---|---|---|
| Unique participant submission per round | Yes, with schema constraints and transaction logic | No, but host must prevent DB bypass | Not implemented in snapshot |
| Atomic second-submit release | Yes, with one transaction and durable round row | Deployment topology must be controlled | Not implemented in snapshot |
| Candidate revision/supersession | Yes, with transactionally updated revision and round rows | Trusted route must prevent direct DB mutation | Not implemented in snapshot |
| Idempotency | Yes, with unique scoped keys and request digests | Identity provider required to bind principal | Not implemented in snapshot |
| Immutable evidence manifest | Store can persist verified descriptors/digests | Yes, immutable resolver or controlled object store | Not implemented in snapshot |
| Workflow/rubric version pinning | Store can persist immutable references | Yes, authoritative policy artifact source | Not implemented in snapshot |
| Authenticated actor identity | Can consume a verifier result | Yes, trusted identity verifier/runtime | Injected verifier seam exists; provider not identified |
| Role/task authorization on writes | Can check Principal and assignment rows | Trusted principal source required | Some write paths enforce it |
| Caller-scoped Candidate/Task/Handoff/Review reads | Can implement context-aware methods | Yes, all access must be forced through them | Current getters are unscoped |
| Mutation response minimization | Can return minimal receipts | Host route must not expose raw objects elsewhere | Several methods return unscoped aggregate getters |
| Event-log confidentiality | Can implement filtered projections | Host must prevent raw DB/store access | `list_events()` is unscoped |
| Stage 1 blind-access enforcement | Can call a host verifier before review write | Yes, host must implement actual isolation | Callback invoked on Stage 1 write; read paths not wrapped |
| Raw-store bypass prevention | No, not from inside the same exposed object | Yes, process/container/DB permissions and route architecture | Not established |
| Multi-host serializability | SQLite single-file transaction model is local | Yes, authoritative shared database/locking architecture | No external deployment evidence |

## 4. Minimum viable host boundary

A future implementation should not be called secure merely because a new `AgentFacade` class exists. The following must all be true:

1. Agent runtimes do not receive the EventStore object, database path, SQLite connection, database credentials or unrestricted filesystem access to the DB.
2. Agent requests enter through an authenticated host boundary that derives principal identity from a trusted runtime/session, not request-supplied identity fields.
3. The host resolves task assignment and role from authoritative task state for every operation.
4. Every read and write route uses an authorization-aware service. No route returns raw EventStore dictionaries.
5. The host does not expose a generic SQL/query/debug endpoint to agents.
6. Logs, traces, exception handlers, metrics, admin tools and support endpoints have separate access controls and data minimization.
7. Stage 1 artifact isolation is enforced by the host before the Reviewer can retrieve the artifact or packet, not merely attested by the Reviewer after access.
8. The only process with DB access is the trusted service, or DB-level credentials/permissions enforce an equivalent boundary.
9. Integration tests exercise actual host routes and prove denied access, not only unit tests of facade methods.
10. Deployment documentation and runtime configuration identify the service boundary and the authority that provisions principals and roles.

If any agent process can access the SQLite file or import an unrestricted EventStore instance, the proposed facade does not establish a security boundary.

## 5. Required implementation layers if Gate later permits engineering

**Layer A — Persistence invariants**
- Round, submission, idempotency, policy-reference and outbox tables.
- Unique constraints and foreign keys.
- Transactional state transitions.
- Append-only accepted submission and audit semantics.
- Migrations that preserve existing workflow records.

**Layer B — Domain service**
- Open-round snapshot coordinator.
- Evidence resolver adapter contract.
- Submission/replay service.
- Atomic release and supersession logic.
- Policy-version and Candidate-state checks.
- Minimal receipt generation.

**Layer C — Host authorization**
- Trusted principal authentication.
- Task/role authorization.
- Caller-scoped read projections.
- Route-level serialization and response allowlists.
- Stage 1/Stage 2 retrieval controls.
- No raw-store/DB reachability from agents.

**Layer D — Operations and proof**
- Database backup/recovery and supported topology.
- Audit/outbox retention and delivery.
- Secret and credential isolation.
- Integration tests against the deployed host boundary.
- Deployment attestation and operational monitoring.

A unit test at Layer A cannot prove Layers C or D.

## 6. Test strategy separation

The future test suite should be reported in four separate groups:

1. **Persistence tests:** uniqueness, transaction rollback, idempotency, migration and state transitions.
2. **Domain-service tests:** immutable evidence, policy pinning, Candidate revision and round lifecycle.
3. **Host integration tests:** identity, assignment, read filtering, mutation response minimization, raw-store bypass and Stage 1 access control.
4. **Deployment tests:** process permissions, database access, secret isolation, restart/recovery and multi-instance topology.

Do not combine a successful persistence test result into a claim that agent-facing confidentiality or platform enforcement is verified.

## 7. Unresolved evidence and questions

- Is there a private/deployed host outside the inspected repositories?
- Which process owns EventStore construction and the SQLite file?
- Can agent runtimes import the package or access its database path?
- What concrete implementation supplies `identity_verifier`?
- What concrete implementation supplies `stage1_access_verifier` and `stage2_context_verifier`?
- Does the host serialize only allowlisted response fields, or return EventStore objects directly?
- What immutable evidence resolver is used by actual handoff retrieval?
- What is the supported database topology in deployment?

No answer is inferred from absence in the frozen source tree.

## 8. Disposition and boundaries

- Unscoped getters, raw event listing and aggregate mutation returns are confirmed in the frozen PR #4 source.
- Agent-facing exposure is not established; external host integration remains unknown.
- EventStore can enforce data invariants but cannot prevent bypass if the agent can reach its raw API or database.
- Static inspection only; no tests executed.
- No Memory Gate pass; no implementation started.
- No independent authenticated Wilbur review.
- No canonical SEI, Shouter, Odin or Hooker files modified.
