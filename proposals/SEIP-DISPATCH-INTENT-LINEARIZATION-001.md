# Dispatch-Intent Linearization and External-Effect Recovery Contract 001

**ID:** SEIP-DISPATCH-INTENT-LINEARIZATION-001  
**Related review item:** Wilbur S-14  
**Status:** DESIGN / NOT ADOPTED / TESTS NOT EXECUTED  
**Scope:** SEI-perposal proposal repository only  
**Implementation:** NO-GO

## 1. Purpose and separation from S-17

S-14 concerns authorization to initiate an external action. S-17 concerns disclosure of response bytes. They require separate linearization points and evidence.

A successful read-release commit C does not authorize dispatch. A successful dispatch-intent commit C_d does not authorize arbitrary reads or prove external delivery. The same host may implement both, but it must not conflate their transaction records, payloads or tests.

This contract proposes a one-time durable dispatch-intent model. It does not claim an external destination or idempotency API exists.

## 2. Immutable dispatch decision binding

Before a protected external action, the trusted coordinator resolves and binds:
- authenticated issuer, workload subject, stable agent ID, mapping version and trust-root/revocation epoch;
- workspace, task, assignment record/version, role and task/workflow state version;
- exact action type, destination/resource identity and action scope;
- exact canonical action payload bytes, schema/canonicalization version, digest and byte length;
- canonical Memory Gate event ID/digest, invocation/result IDs and versions, trusted task/agent/role/resource/stage, criteria/policy ID/version/digest and snapshot commit/tree where Gate applies;
- action-specific Owner authorization ID/version, grantee, target, scope, expiry and revocation epoch where required;
- policy/projection version, operation ID, JTI namespace/consumption record, idempotency key and destination contract version;
- current cancellation/fencing epoch and expected predecessor operation state.

All values are resolved by trusted authorities. Caller-supplied identity, role, Gate, digest, authorization or version claims are requests only.

## 3. Dispatch-intent commit C_d

The dispatch coordinator MUST create the immutable operation binding and durable outbox/dispatch intent in one atomic authority, or use an explicitly proven recoverable protocol that preserves equivalent atomicity.

At C_d, the authority conditionally verifies that all mutable facts still match current authoritative state:
- workload mapping and trust/revocation epoch;
- assignment, role and task/workflow state;
- exact Gate event/invocation/result/criteria/snapshot binding where required;
- Owner authorization and revocation epoch where required;
- action policy and destination contract version;
- operation/JTI replay state;
- cancellation/fencing epoch and expected operation state;
- exact canonical action payload digest and length.

If any fact is stale, unavailable, conflicting or incomparable, C_d fails. No external side effect may be initiated before C_d.

**C_d is the linearization point at which the one-time action intent is authorized and durably registered.** A later revocation is ordered after this committed intent, but it may cancel an intent that has not yet been claimed for sending. The state machine is:
- Before C_d: any required revocation defeats the commit.
- After C_d but before worker claim: revocation/cancellation and worker claim race through one atomic compare-and-swap; exactly one wins. If cancellation wins, the intent becomes permanently non-dispatchable.
- After worker claim but before confirmed send: revocation is honored only if the actual send boundary enforces a destination fencing token or the architecture proves the old worker cannot resume/send. A database lease expiry is not such proof. Without enforced fencing or a proven single-writer boundary, the claim is non-transferable; if worker liveness is uncertain, mark UNKNOWN and do not start a replacement sender.
- After possible network transmission: revocation cannot recall bytes/action already sent. Without destination idempotency/receipt or cancellation support, outcome remains UNKNOWN and no automatic retry occurs.

The winning order and any uncertainty are recorded. The host must not claim that C_d makes a later revocation irrelevant to an unclaimed intent.

The dispatch worker may claim only an immutable committed outbox item. It cannot modify payload, destination, action, principal or authorization evidence. A claim/fencing token prevents concurrent workers from independently sending the same intent only if the destination or a trusted single-writer execution boundary enforces that fence at the actual send operation. A database lease/CAS by itself does not stop a paused stale worker from resuming and sending after another worker has taken over.

## 4. External delivery, retries and UNKNOWN

- A destination idempotency contract, if available, must be versioned and bound to the exact operation ID and payload digest.
- If destination supports idempotency and fencing, retries use the same idempotency key, monotonically scoped fencing token and exact payload bytes. The destination must reject stale fencing tokens and duplicate idempotency keys. Changed payload under the same operation ID is denied.
- If destination does not provide a qualified idempotency/receipt/fencing contract, a timeout after possible transmission or an uncertain worker claim is UNKNOWN. Do not automatically retry or transfer the send to a replacement worker, because a paused prior worker may resume.
- Local outbox commit, worker claim, network transmission, destination receipt and observed completion are separate states/evidence.
- A local state such as AUTHORIZED or DISPATCH_INTENT does not prove SENT, DELIVERED or COMPLETED.
- A crash after C_d but before transmission leaves a durable authorized intent with delivery NOT_ATTEMPTED/UNKNOWN according to recorded worker evidence. Recovery uses the same immutable payload and fencing rules.
- A crash or timeout after transmission but before receipt is UNKNOWN unless the destination can reconcile the same idempotency key safely.
- Revocation/cancellation after C_d follows the explicit cancellation-vs-claim ordering above. It cannot silently mutate an already claimed or transmitted payload.
- No exactly-once external delivery claim is permitted without a destination contract and evidence that supports it.

## 5. Split-authority recovery protocol

The preferred deployment is one transaction authority for replay consumption, immutable operation binding and dispatch outbox. If separate stores are unavoidable, the host must implement a named, durable recovery protocol with a coordinator ledger and these monotonic states:

1. `PREPARED`: durable coordinator record binds operation ID, JTI, exact payload digest, all verified authority provenance and intended participants; no dispatchable outbox exists.
2. `REPLAY_CONSUMED`: issuer-scoped JTI consumption is durably recorded against the prepared operation ID; retries are idempotent.
3. `OPERATION_COMMITTED`: immutable operation binding is durable and references the prepared record and replay consumption.
4. `OUTBOX_COMMITTED`: immutable outbox payload/digest is durable and references the committed operation.
5. `READY`: coordinator has verified all prior records and atomically marks the intent dispatchable. Only READY may be claimed.
6. `ABORTED` or `RECOVERY_REQUIRED`: used for terminal safe denial or unresolved authority/participant state. Neither is dispatchable.

The protocol must define durable acknowledgements, idempotent participant operations, coordinator recovery ownership, fencing, timeout/partition behavior and reconciliation. A consumed JTI without a recoverable PREPARED record is forbidden. An outbox record without a committed operation and replay-consumption evidence is non-dispatchable. If recovery cannot establish a coherent order, remain RECOVERY_REQUIRED and fail closed. Do not describe separate-store composition as atomic unless the selected protocol and failure tests prove the invariant.

## 6. Conformance cases

| Test ID | Procedure | Required result |
|---|---|---|
| CT-117 | Change assignment, role, task state or mapping after preflight but before C_d | C_d fails; no outbox intent or external side effect |
| CT-118 | Substitute Gate event/invocation/result/resource/stage or criteria digest before C_d | C_d fails; Gate PASS from another scope cannot authorize dispatch |
| CT-119 | Revoke/change required Owner authorization or trust-root epoch before C_d | C_d fails; no intent or external side effect |
| CT-120 | Race cancellation and worker dispatch claim against the same operation/fencing epoch | Exactly one CAS winner; loser cannot send/cancel; ordering retained |
| CT-121 | Crash before/after C_d, worker claim, network transmission and destination receipt | Recover one immutable operation; classify NOT_ATTEMPTED/UNKNOWN/receipt accurately; no unsafe automatic resend |
| CT-122 | Retry with same operation ID but changed payload/destination/action or canonicalization version | Reject; only exact immutable payload and qualified idempotency key may be retried |
| CT-123 | Run concurrent workers against one outbox item | One valid claim/fencing winner; no duplicate uncoordinated send |
| CT-124 | Destination lacks idempotency/receipt contract; inject timeout after possible send | Mark UNKNOWN; no automatic retry or SENT/COMPLETED inference |
| CT-125 | Attempt dispatch directly from local AUTHORIZED state without committed outbox intent | Deny; local state label is not dispatch authority |
| CT-126 | Restore operation/outbox database before C_d or cancellation watermark | Independent operation/fencing epoch detects rollback; fail closed until reconciled |

## 7. Evidence requirements

A future implementation review must include:
- exact operation schema and canonical payload bytes/digest;
- authoritative transaction model and proof of atomic JTI/operation/outbox commit;
- source of every authority version and the compare-and-swap predicate;
- cancellation-vs-worker-claim race harness and raw schedule logs;
- worker fencing and concurrent claim evidence;
- destination idempotency/receipt contract or explicit UNKNOWN-only recovery behavior;
- crash-injection evidence at every boundary in CT-121;
- exact source/build/configuration, raw logs and destination receipts;
- independent review of all alternate dispatch routes and direct database/queue access.

Synthetic tests cannot establish an external destination's real idempotency semantics or production delivery guarantee.

## 8. Disposition

S-14 is specified at design level only. It remains distinct from S-17 read-release. No production dispatch host, destination contract, atomic outbox authority or external side effect has been qualified. No tests have been executed. Implementation remains NO-GO.

**Disposition: DISPATCH COMMIT, REVOCATION, FENCING AND SPLIT-AUTHORITY RECOVERY DESIGN PREPARED / INDEPENDENT REVIEW PENDING / TESTS NOT EXECUTED / IMPLEMENTATION NO-GO.**
