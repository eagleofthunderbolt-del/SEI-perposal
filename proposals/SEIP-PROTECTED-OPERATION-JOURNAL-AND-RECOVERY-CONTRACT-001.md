# Protected Operation Journal and Crash-Recovery Contract (Proposal)

**Status:** DESIGN PROPOSAL ONLY  
**Scope:** SEI-perposal; no production service or canonical SEI change  
**Related:** Trusted Agent Context Bootstrap; Distributed Replay Consumption Contract; Hooker Execution Journal design (separate project proposal, not imported as SEI policy).

## 1. Purpose and boundary

One-time assertion consumption prevents the same authorization assertion from being consumed twice. It does not make the protected action atomic with that consumption. A process can crash after the assertion is consumed but before dispatch, or after dispatch but before recording the outcome.

This contract defines a durable operation record that binds authorization to one intended action and makes uncertainty explicit. It does not promise exactly-once side effects. External systems must provide their own idempotency/receipt contract if stronger delivery semantics are required.

The journal is an authorization and recovery record, not a source of identity. It must not create agent identity, task assignment, role, policy, or snapshot truth.

## 2. Stable operation identity and immutable binding

Every protected action has a caller-generated, high-entropy `operation_id` scoped by authenticated principal and tenant/workspace. The server stores an immutable binding:

- operation ID and authenticated principal;
- verified issuer and assertion JTI;
- digest of the exact signed assertion (never the bearer token);
- task ID and task-assignment version;
- role and policy version;
- canonical Memory snapshot commit and tree digest;
- action name and resource identifier;
- canonical payload digest (or a privacy-preserving reference);
- creation time, expiry, and protocol/schema version.

The binding is immutable after creation. A retry with the same operation ID and identical binding returns the existing operation state. A retry with any changed binding returns `CONFLICT`. A new operation ID does not make a consumed JTI reusable.

The server, not the caller, canonicalizes structured fields before computing the binding digest. Caller-provided digests are not trusted without recomputation.

## 3. State model

States are deliberately conservative:

| State | Meaning | Permitted next states |
|---|---|---|
| `RECEIVED` | Request durably recorded; no authorization claim | `VERIFIED`, `DENIED`, `EXPIRED` |
| `VERIFIED` | Signature and independently sourced claims validated; no JTI consumed yet | `AUTHORIZED`, `DENIED`, `EXPIRED` |
| `AUTHORIZED` | JTI consumption and authorization record committed atomically | `DISPATCH_INTENT`, `ABANDONED` |
| `DISPATCH_INTENT` | Durable intent recorded before crossing side-effect boundary | `DISPATCH_RETURNED`, `UNKNOWN` |
| `DISPATCH_RETURNED` | Dispatch API returned; external acceptance is not yet proven | `CONFIRMED`, `REJECTED`, `UNKNOWN` |
| `CONFIRMED` | Destination-specific receipt meets an approved proof contract | terminal |
| `REJECTED` | Evidence proves action was not accepted/performed under the defined destination contract | terminal |
| `UNKNOWN` | Side effect may have occurred; evidence is insufficient | `CONFIRMED`, `REJECTED`, `ABANDONED` |
| `ABANDONED` | Owner/authorized operator closes unresolved operation without claiming success | terminal |

`DENIED` and `EXPIRED` are terminal pre-authorization outcomes. A terminal state cannot be reopened by retry. A new attempt requires a new operation and a fresh assertion, subject to policy.

The terms `DISPATCH_RETURNED`, `CONFIRMED`, and `REJECTED` must not be conflated. A successful client API return may prove only request acceptance at that API boundary, not persistence or downstream delivery.

## 4. Required atomic authorization transaction

The operation journal and replay record should share one authoritative transactional store where feasible. The critical transaction is:

1. Begin serializable/linearizable transaction.
2. Lock or conditionally create the operation ID.
3. If operation exists, compare the full immutable binding. Return existing state or conflict; do not repeat side effects.
4. Verify the assertion's replay key is not already consumed or revoked in the same serialization domain.
5. Insert the unique `(issuer, jti)` consume record bound to operation ID and assertion digest.
6. Change operation state to `AUTHORIZED`.
7. Append an audit event with monotonically increasing sequence/version.
8. Commit durably.
9. Only after acknowledged commit may the caller proceed to dispatch-intent recording.

The transaction must ensure no state where the JTI is consumed but the operation row is absent, or vice versa. If the chosen storage cannot transact both records, a formally specified recoverable protocol is required; two independent writes are not atomic.

## 5. Dispatch protocol and outbox boundary

Before any external side effect, atomically transition `AUTHORIZED` to `DISPATCH_INTENT` and persist:
- a unique dispatch attempt ID;
- destination/adapter identity and version;
- exact payload digest/reference;
- deadline and attempt policy;
- external idempotency key, only if the destination documents its semantics.

A worker may claim the dispatch intent with a lease and fencing token. Lease expiry does not prove the previous worker did nothing. A replacement worker must first reconcile the prior attempt. It must not blindly resend merely because the lease expired.

If the destination supports durable idempotency keys, retries must reuse the same key and exact payload binding. If it does not, uncertain outcomes become `UNKNOWN` and require destination-specific reconciliation or authorized abandonment. A transactional outbox guarantees durable local intent, not exactly-once remote execution.

## 6. Crash matrix

| Crash/failure point | Durable state | Recovery rule |
|---|---|---|
| Before operation insert | No record | New request may start |
| After `RECEIVED`, before verification | `RECEIVED` | Resume verification only while assertion valid; otherwise expire |
| After verification, before authorization transaction | `VERIFIED` | Reverify current assignment/policy/snapshot; do not trust stale in-memory result |
| During authorization transaction, before commit | Transaction rolls back | Retry same immutable request |
| Commit succeeds, response lost | `AUTHORIZED` plus consumed JTI | Query/retry same operation ID; never consume a new JTI implicitly |
| After `AUTHORIZED`, before dispatch intent | `AUTHORIZED` | Safe to resume by writing dispatch intent if still permitted |
| After `DISPATCH_INTENT`, before network call | `DISPATCH_INTENT` | Treat as potentially dispatched unless adapter can prove call was not made |
| During network call, no definitive response | `UNKNOWN` | Reconcile; no blind resend |
| Destination accepts, response lost | `UNKNOWN` locally | Query destination by stable idempotency/operation key if supported |
| Dispatch returns, process crashes before journal update | `DISPATCH_INTENT` | Reconcile; return value was not durably recorded |
| Receipt obtained, crash before confirmation commit | `DISPATCH_RETURNED` or `UNKNOWN` | Re-fetch/validate receipt and commit confirmation |
| Confirmation committed | `CONFIRMED` | Terminal; duplicate requests return prior state only |

The system must never infer `REJECTED` from timeout, connection reset, worker lease expiry, missing UI element, or absence of a receipt unless the destination contract makes that evidence conclusive.

## 7. Fencing, leases, and concurrency

- Every operation update uses compare-and-set on the expected state and version.
- Each worker claim receives a monotonically increasing fencing token.
- A stale worker cannot update the journal after a newer claim.
- Fencing protects journal writes only if every downstream side-effect adapter also validates the fence or uses a destination idempotency key. Otherwise an old worker may still perform a late external action.
- Lease expiry triggers reconciliation, not automatic re-dispatch.
- State transitions are validated server-side against the transition table.
- Duplicate events are idempotently recorded by event ID; conflicting duplicate event IDs fail closed.

## 8. Evidence and confirmation contract

A receipt must be bound to:
- operation ID and dispatch attempt;
- destination identity and account/tenant scope;
- exact payload digest;
- destination's documented receipt semantics;
- timestamp and destination event/reference ID;
- verifier identity and verification result.

Evidence levels must be explicit, for example:
1. local intent persisted;
2. request submitted to adapter;
3. destination API accepted request;
4. destination confirms durable object/message persistence;
5. downstream recipient delivery/read, if the destination exposes a verifiable contract.

Only the level required by the protected action's policy may set `CONFIRMED`. Evidence from one level cannot be silently promoted to a stronger level. A screenshot, UI toast, HTTP 200, or local click event is not automatically proof of durable destination persistence.

## 9. Reconciliation and abandonment

Reconciliation is a separate authorized action. It must:
- preserve the original operation and attempt records;
- query only documented destination interfaces;
- bind retrieved evidence to the exact operation and payload;
- distinguish conclusive acceptance, conclusive non-acceptance, and unresolved state;
- append a new immutable event rather than rewriting history.

Abandonment closes administrative responsibility, not the factual uncertainty. It must record actor, authority, reason, and timestamp. It must never relabel `UNKNOWN` as `REJECTED` or `CONFIRMED`.

## 10. Audit and privacy

- Append-only event records with per-operation monotonic sequence and immutable binding digest.
- Tamper evidence is not authentication; protect signing keys and audit storage independently.
- Do not store bearer assertions or private message content by default.
- Prefer payload digests and encrypted references with explicit retention/deletion policy.
- Restrict query visibility by principal, task, role, and operation scope.
- Audit reads of sensitive operation evidence.
- Redact secrets and personal data from logs and error messages.

## 11. Required tests

At minimum:
- concurrent same-operation retries: one immutable operation;
- same operation ID with altered payload/task/snapshot: conflict;
- different operation IDs with same JTI: one authorization only;
- crash at every transaction boundary;
- commit-success/response-lost recovery;
- duplicate dispatch-intent event;
- stale worker fencing rejection;
- lease expiry while previous worker is still active;
- dispatch timeout and connection reset remain UNKNOWN;
- destination acceptance followed by local crash;
- idempotency key reuse with changed payload rejected;
- receipt bound to wrong payload/destination rejected;
- unsupported receipt level cannot confirm;
- concurrent revoke and authorization ordering;
- backup restore does not erase consumed JTI or confirmed operation;
- state transition bypass and terminal-state reopening rejected;
- privacy/logging tests for token and payload leakage.

## 12. Adoption gates

| Gate | Required evidence | Current state |
|---|---|---|
| Semantics | Owner-approved operation and evidence levels | Proposal only |
| Storage | Selected transactional store and failure model | Not selected |
| Prototype | Atomic operation + JTI transaction | Not implemented |
| Dispatch adapter | Documented idempotency/receipt contract | Not selected |
| Recovery | Crash injection across all boundaries | Not run |
| Identity | Authenticated caller and assignment authority | Not established |
| Security review | Independent review and deployment evidence | Not started |
| Canonical adoption | Canonical SEI decision and Gate evidence | Not established |

## 13. Explicit non-claims

This contract does not establish exactly-once remote effects, destination persistence, recipient delivery, trusted caller identity, canonical SEI policy, or positive Memory Gate qualification.

**Recommendation:** prototype the operation row and JTI consume in one local SQLite transaction as a test-only reference, then inject crashes and duplicate requests. Keep external dispatch out of scope until a destination's idempotency and receipt semantics are documented.
