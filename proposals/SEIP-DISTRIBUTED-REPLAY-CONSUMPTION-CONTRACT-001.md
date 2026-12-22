# Distributed Replay-Consumption Service Contract (Proposal)

**Status:** DESIGN PROPOSAL ONLY  
**Scope:** SEI-perposal; no production service or canonical SEI change  
**Relationship:** Extends the test-only verifier and single-host SQLite replay primitive. It does not qualify either as a production trust provider.

## 1. Problem statement

A signed assertion with a unique token identifier (`jti`) must not authorize the same protected action more than once. A process-local set is insufficient across restarts or replicas. A single-host SQLite database is useful as a reference implementation but does not establish safe multi-host coordination.

The required primitive is an atomic, durable, fail-closed decision over a namespaced assertion identifier. This contract intentionally does not select a cloud vendor, database product, or consensus implementation.

## 2. Security invariants

A conforming service MUST preserve all of the following:

1. **Single winner:** For a given `(issuer, jti)`, at most one consume operation returns `CONSUMED`.
2. **Linearizable outcome:** Concurrent operations behave as if they occurred in one total order. A stale replica read may not authorize consumption.
3. **Durable acknowledgement:** `CONSUMED` is returned only after the authoritative store has durably committed according to the declared failure model.
4. **Fail closed:** Timeout, unavailable quorum, partition, uncertain commit, storage error, schema mismatch, or unknown result never becomes permission to act.
5. **Issuer namespace:** `jti` uniqueness is scoped by the verified issuer. Issuer strings are canonicalized by trusted issuer configuration, not caller normalization.
6. **No resurrection:** An assertion already consumed or revoked cannot become consumable again through replica lag, failover, backup restore, or retention cleanup.
7. **Expiry agreement:** The service applies the same explicit clock-skew and expiration policy as the signature verifier. It does not independently extend assertion validity.
8. **Revocation ordering:** Consumption and revocation have a defined serialization order. A revocation committed before consumption prevents consumption; a consumption committed first remains a historical successful consume and cannot be retroactively erased.
9. **Auditability:** Every outcome has a durable operation/correlation record sufficient to distinguish consumed, duplicate, revoked, expired, and unavailable outcomes without logging bearer tokens.
10. **No action inference:** A successful consume means only that this assertion was consumed. It does not prove the protected action executed or completed.

## 3. API contract

### Request

```json
{
  "issuer": "canonical-trusted-issuer",
  "jti": "opaque-unique-token-id",
  "expires_at": 1893456000,
  "audience": "sei-memory-gate",
  "subject": "authenticated-workload-principal",
  "task_id": "SEI-TASK-ID",
  "operation_id": "stable-protected-operation-id",
  "assertion_digest": "sha256:..."
}
```

The service MUST receive this request only from an authenticated verifier/broker channel. It MUST NOT accept arbitrary client claims as proof of signature, identity, assignment, role, action scope, or snapshot validity. The caller must verify those independently before calling consume.

The service MUST bind the stored consume record to a digest of the verified assertion and the intended operation. Reusing the same `(issuer, jti)` with a different operation or digest is a conflict, not a new authorization.

### Response

Exactly one of:

- `CONSUMED`: this assertion was durably consumed for this operation.
- `ALREADY_CONSUMED`: a prior consume exists. Return the prior operation reference, but never return permission to execute again.
- `REVOKED`: the issuer/token or associated grant was revoked before this consume serialized.
- `EXPIRED`: assertion is outside the verifier-approved validity window.
- `CONFLICT`: same assertion key presented with mismatched digest or operation binding.
- `UNAVAILABLE`: no authoritative decision could be committed/read. Caller MUST deny and preserve an unresolved diagnostic state.

An ambiguous transport outcome after request submission is **UNKNOWN** to the caller. Retrying the exact same request is safe only if the service guarantees idempotent lookup by the same `(issuer, jti)` and operation binding. The retry may return the original durable outcome; it must never create a second consume.

## 4. Storage and consistency requirements

The implementation must use one authoritative serialization mechanism. Acceptable implementation families may include a consensus-backed transactional database or a strongly consistent conditional-write store, but product selection requires a separate threat model and failure-model review.

Minimum storage semantics:

- Unique key on `(issuer, jti)`.
- Atomic conditional insert/compare-and-set.
- Read-after-write consistency for the authoritative key.
- Acknowledgement only after the configured durability threshold is met.
- Explicit quorum/leader-loss behavior.
- No authorization from stale follower or cache reads.
- No automatic promotion of a stale replica that can forget acknowledged consumes.
- Recovery/restore procedures that preserve consumed and revoked tombstones.
- Idempotent request identity and durable result retrieval.
- Strict schema/version handling; unknown versions fail closed.

A multi-region design must specify whether it provides global linearizability or partitions the keyspace into a single authoritative region per issuer. Eventual consistency is not sufficient for this authorization decision.

## 5. Expiry and retention

A consumed record must remain authoritative until the assertion can no longer pass any verifier using the configured maximum clock skew, and until all accepted replicas/backup restore paths are guaranteed not to resurrect it.

Define:
- maximum assertion lifetime;
- maximum verifier clock skew;
- maximum replication lag (which must not affect authorization);
- backup retention and restore-point policy;
- issuer key retirement/revocation horizon;
- tombstone retention and safe garbage-collection proof.

Do not delete records merely because wall-clock `exp` has passed if an old backup can later be restored. Safe compaction requires a monotonic retention watermark and a restore protocol that cannot roll back the watermark. If that cannot be proven, retain tombstones.

Use trusted server time. Reject malformed, out-of-range, or non-integer timestamps. A backward clock jump must not shorten tombstone retention or permit reuse. The service should use wall time only for externally defined expiration and monotonic time for in-process timeout measurement.

## 6. Revocation coordination

Revocation must be checked in the same serialization domain as consumption, or through a protocol with an equally strong ordering guarantee.

A separately cached revocation list creates a race: a consume may succeed after a revocation is committed elsewhere but before the cache updates. If a single transaction cannot cover both records, the system must define an ordered issuer epoch/version that is atomically checked during consume.

Revocation semantics must distinguish:
- issuer/key revocation;
- individual assertion revocation;
- subject/workload suspension;
- task assignment withdrawal;
- action-scope withdrawal.

A consume record is immutable historical evidence; revocation does not delete it.

## 7. Crash and retry semantics

| Failure point | Required caller behavior |
|---|---|
| Before request leaves caller | No consume occurred; retry may be attempted |
| Request sent, no response | Mark UNKNOWN; retry exact idempotent request or query authoritative result |
| Service commits, response lost | Retry returns prior result; never create a second consume |
| Service fails before commit | Return UNAVAILABLE or caller observes UNKNOWN; fail closed |
| Service commits, caller crashes before action | Assertion remains spent; recover through a separate durable operation protocol |
| Action starts, process crashes | Replay store cannot infer action outcome; operation journal must reconcile |
| Replica/region loses quorum | No consume permission |
| Backup restore risks rollback | Keep service unavailable until anti-rollback state is restored and verified |

Do not call the consume primitive “exactly once execution.” It only establishes one-time authorization consumption.

## 8. Relationship to protected operation journal

For crash-safe use, the verifier/broker should bind consume to a durable operation record. A proposed sequence:

1. Authenticate caller and resolve task, role, policy, and snapshot from authoritative sources.
2. Verify assertion cryptographically and validate all claims.
3. Create or load a durable operation record keyed by `operation_id`; bind it to assertion digest, action, resource, task, and snapshot.
4. Atomically consume `(issuer, jti)` for that operation.
5. Record the durable authorization outcome.
6. Dispatch the protected action through a separately authorized boundary.
7. Reconcile action outcome independently. A consumed assertion is never proof of action completion.

The operation journal and replay store must share a transaction or use an explicitly designed recoverable protocol. If they are separate systems, define the crash window between step 4 and step 5. Do not claim atomicity across them without a demonstrated mechanism.

## 9. Required conformance and failure-injection tests

A production candidate must demonstrate:

- two or more simultaneous consumers across independent hosts: one winner;
- same `jti`, different issuer: independent namespace;
- same key, different operation or digest: conflict;
- concurrent consume and revoke: serialization order respected;
- leader loss before commit: no false success;
- leader loss after commit before response: retry retrieves same result;
- partition and quorum loss: fail closed;
- stale follower read: never grants;
- acknowledged commit survives failover;
- restore from every supported backup class cannot resurrect consumed/revoked IDs;
- clock rollback/forward and skew boundary cases;
- tombstone garbage collection and restore watermark;
- schema migration and mixed-version rollout;
- disk full, connection reset, transaction timeout, and partial response;
- replay after process restart and across regions;
- operation-journal crash between consume and action dispatch;
- privacy review confirms bearer tokens and private payloads are not logged.

Tests must run against the actual selected storage/consensus deployment, not only a mocked client or an in-memory fake.

## 10. Operational controls

Required before production:
- authenticated service-to-service workload identity and mutual transport protection;
- narrowly scoped consume/revoke/query permissions;
- key rotation and issuer lifecycle;
- protected administrative actions and dual control for high-impact revocation/restore;
- tamper-evident audit with restricted access;
- health checks that do not reveal authorization state to unauthenticated callers;
- monitored quorum, replication, clock, backup, restore, and tombstone-watermark health;
- incident runbooks for suspected rollback, key compromise, and split-brain;
- independent security review and disaster-recovery exercise.

## 11. Decision gates

| Gate | Evidence required | Current state |
|---|---|---|
| Contract | Owner-approved semantics and threat model | Proposal only |
| Candidate selection | Storage product and deployment failure model | Not selected |
| Prototype | Multi-node implementation with real transactions | Not implemented |
| Failure testing | Partition, failover, restore, clock, concurrency tests | Not run |
| Identity integration | Authenticated verifier/broker principal | Not available |
| Operation integration | Durable operation journal and recovery protocol | Not integrated |
| Security qualification | Independent review and deployment evidence | Not started |
| SEI Gate adoption | Canonical policy/contract approval and positive Gate evidence | Not established |

## 12. Explicit non-claims

This document does not claim that:
- SQLite is safe as a distributed replay store;
- a cloud database is automatically linearizable or durable;
- a successful consume means an action occurred;
- a replay store authenticates the AI agent or its task assignment;
- GitHub Actions OIDC identifies the external ChatGPT runtime;
- this proposal is canonical SEI policy;
- a positive Memory Gate has passed.

**Recommendation:** keep the SQLite primitive as a single-host test reference. Do not promote it. Select a distributed store only after the Owner approves the semantics and a concrete host/broker trust architecture exists. Then implement a multi-node prototype with fault injection and independent review before any canonical integration.
