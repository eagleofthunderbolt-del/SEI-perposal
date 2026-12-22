# Trusted Context and Operation Journal Boundary Audit 001

**ID:** SEIP-TRUSTED-OPERATION-JOURNAL-BOUNDARY-AUDIT-001  
**Status:** STATIC PROTOTYPE AUDIT / PREPARATORY EVIDENCE  
**Inspected repository:** `eagleofthunderbolt-del/SEI-perposal`  
**Prototype baseline:** PR #6 head `9d2413c39ebc1f8155fa0812697929e02c3d54ef`  
**Files:** `identity-prototype/context_verifier.py`, `authorization_gate.py`, `operation_journal.py`, `replay_store.py`  
**Related design:** `proposals/SEIP-STAGE1-TRUST-CONTEXT-RECONCILIATION-001.md`  
**Scope:** Static review of prototype API boundaries, not a production deployment assessment.

## 1. Executive finding

The PR #6 prototype is explicitly test-only and performs no external dispatch. Its tests demonstrate selected cryptographic-verification and local SQLite transaction properties. They do not establish a production authorization gateway.

The source review identifies four concrete API-boundary limitations that should be carried into the integration design:

1. `authorize_verified()` accepts identity, task, role, policy, snapshot, action and resource values as independent caller-supplied parameters rather than accepting one verifier-produced context object and deriving those bindings internally.
2. `get_operation()` returns the full stored binding, including issuer, token ID, assertion digest, task, role, policy, snapshot, action, resource and payload digest, without any actor/role/task authorization parameter. This is acceptable only as a private test/prototype storage method; it must not be exposed directly to agent-facing callers.
3. `record_dispatch_intent()` changes operation state using operation ID and expected version but has no authenticated principal, role, action-specific authorization, current assignment/state/policy recheck, or resource-scoped capability parameter.
4. The operation journal's `AUTHORIZED` state records successful local assertion/JTI binding. It does not itself prove canonical Memory Gate PASS, Owner authorization, current workflow assignment, Stage 1/Stage 2 visibility permission, or permission to perform an external action.

These are prototype boundary gaps, not evidence of production exposure or exploitability.

## 2. Findings

### J-01 — Verified context is not the journal API's input type

**Source:** `identity-prototype/operation_journal.py`, `SQLiteOperationJournal.authorize_verified()`.

The method accepts separate keyword arguments for issuer, token ID, assertion digest, task ID, task version, role, policy version, snapshot commit/tree, action, resource and payload digest. Its docstring says the caller must have independently verified all claims.

The method cannot inspect or prove that these parameters came from the `VerifiedContext` returned by `verify_context()`. A future caller could accidentally or deliberately pass a verified token identifier alongside mismatched task/role/resource values. The method would bind the values it receives.

**Classification:** CONFIRMED API design limitation in the test prototype. No hostile caller path is demonstrated.

**Required design correction:** A future adapter should accept a verifier-produced immutable context object plus host-resolved resource and payload facts. It should derive all duplicated identity/task/role/snapshot claims from that object, reject caller-provided duplicates, and validate the context type/provenance within the trusted process boundary. Resource and policy facts must be resolved by the host, not copied from request JSON.

### J-02 — Raw operation lookup returns the complete private binding

**Source:** `identity-prototype/operation_journal.py`, `SQLiteOperationJournal.get_operation()`.

The method accepts only `operation_id` and returns decoded `binding_json` together with state, version and timestamps. The binding contains sensitive authorization metadata, including assertion digest, task, role, policy version, snapshot identifiers, action, resource and payload digest.

There is no principal, task assignment, role, review stage, projection or capability check in this method.

**Classification:** CONFIRMED absence of authorization/projection in this prototype method. The prototype README labels the journal test-only; no external route to this method is shown.

**Required design correction:** Keep raw journal lookup private to a trusted recovery service. Agent-facing reads must go through a host projection that authenticates the caller, resolves current assignment and operation scope, and returns a minimal typed receipt. Audit access to full bindings must be separately authorized and logged.

### J-03 — Dispatch-intent transition is not bound to current authorization

**Source:** `identity-prototype/operation_journal.py`, `SQLiteOperationJournal.record_dispatch_intent()`.

The method accepts `operation_id`, `expected_version` and `now`, then performs a compare-and-set transition from AUTHORIZED to DISPATCH_INTENT. It checks state and version, but the method itself does not revalidate principal, current assignment, Owner authorization, Memory Gate result, policy version, resource, revocation or action-specific scope.

The transaction's compare-and-set protects against a stale journal version. It does not prove that the authorization basis remains valid at dispatch-intent time.

**Classification:** CONFIRMED method-level limitation. The proposal's broader architecture may intend a trusted caller to perform additional checks; that integration is not implemented in this method.

**Required design correction:** A production dispatch coordinator must re-resolve/revalidate all required controls immediately before dispatch intent and atomically bind the decision to the operation state transition. If any required authority is stale or unavailable, the transition must fail closed. The journal should not independently infer or assert that these checks passed.

### J-04 — AUTHORIZED is narrower than permission to act

**Source:** `SQLiteOperationJournal.authorize_verified()` initial state and operation event.

The method writes state `AUTHORIZED` after caller-side assertion verification and local atomic JTI/operation persistence. The method does not evaluate canonical Memory Gate, assignment authority, action-specific Owner authorization or Stage 1/Stage 2 data policy.

**Classification:** CONFIRMED semantic scope of the prototype method.

**Required design correction:** Rename or document this state as a narrowly scoped assertion-consumption/operation-registration result unless the full authorization chain is actually evaluated by a trusted coordinator. Prefer distinct durable decision fields for:
- signed assertion cryptographic validity;
- workload-to-agent authentication;
- authoritative task/role assignment;
- Memory Gate result and exact snapshot;
- action-specific Owner authorization;
- resource/stage projection authorization;
- replay/operation binding;
- dispatch authorization.

No single `AUTHORIZED` label should imply all of them unless the transaction's evidence establishes every required control.

## 3. Cross-control enforcement table

| Control | Required evidence | Prototype method that currently establishes it | Finding |
|---|---|---|---|
| Cryptographic assertion validity | Signature, issuer/key, audience, time, claims | `verify_context()` | Synthetic verifier only; expected values supplied by caller |
| Authenticated workload identity | Trusted provider assertion and issuer policy | None | Not established |
| Stable agent mapping | Host-controlled mapping/version | None | Not established |
| Task-specific assignment | Authoritative assignment record/version | None | Not established |
| Canonical Memory Gate | Validator PASS against exact authoritative snapshot with trusted expected values | None in journal | Not established |
| Owner authorization | Action/target/grantee/scope/expiry/revocation/state binding | None in journal | Not established |
| Resource and stage authorization | Host-resolved resource, review cycle/stage and projection policy | None | Not established |
| Replay consumption + operation record | Same durable transaction | `authorize_verified()` | Local SQLite prototype only |
| Current authorization at dispatch | Recheck and atomic dispatch-intent decision | `record_dispatch_intent()` | Not established by method |
| Authorized operation read | Principal-scoped projection | `get_operation()` | Not implemented |
| External action outcome | Destination contract and verified receipt | None | No external dispatch |

## 4. Required future API separation

A production design should distinguish these internal components:

1. **Verifier:** verifies signed claims using trust roots obtained from a protected control plane.
2. **Context resolver:** resolves workload-to-agent mapping, task assignment, role, current workflow state and exact snapshot.
3. **Memory Gate adapter:** invokes the canonical validator with independently trusted expected values and preserves exact result evidence.
4. **Owner authorization resolver:** checks action-specific authorization and revocation independently.
5. **Resource policy engine:** resolves resource, review stage, field projection and current policy.
6. **Operation coordinator:** constructs an immutable binding from the outputs above and atomically records the one-time assertion consumption and operation.
7. **Dispatch coordinator:** rechecks the required controls and commits dispatch intent under a defined concurrency/fencing model.
8. **Read projection service:** returns only the authorized operation receipt or role/stage DTO; raw journal access remains private.
9. **Audit service:** records allow/deny decisions and state transitions without exposing bearer assertions or protected payloads.

The verifier must not become the assignment authority, the journal must not become the policy engine, and the read projection must not become a substitute for the Memory Gate.

## 5. Additional conformance cases

1. Attempt to pass a VerifiedContext for task A with journal binding values for task B; the adapter rejects before persistence.
2. Attempt to change role, agent, snapshot or issuer between verification and journal call; rejected.
3. Raw `get_operation()` is unreachable from all agent-facing interfaces.
4. Implementer cannot retrieve Reviewer-only or Owner-only operation fields by guessing operation IDs.
5. Stage 1 Reviewer cannot retrieve implementation operation bindings through journal reads, logs, retries or recovery endpoints.
6. A stale assignment or changed policy prevents dispatch-intent transition.
7. Missing or revoked Owner authorization prevents protected dispatch even when assertion verification succeeded.
8. Memory Gate NOT_RUN/BLOCKED/FAIL prevents covered engineering dispatch/action.
9. A Gate PASS with wrong task, role or snapshot cannot authorize the operation.
10. Concurrent revocation versus dispatch intent has a defined atomic ordering.
11. Operation receipt exposes only approved minimal fields.
12. Full audit binding retrieval requires a separate audit principal and creates an access event.
13. The state name `AUTHORIZED` cannot be interpreted by downstream consumers as proof of controls not represented in the operation evidence.

## 6. Disposition

This audit does not request changes to canonical SEI or to the PR #6 prototype code. The existing prototype is explicitly test-only and should remain a bounded demonstration of local assertion verification and atomic local JTI/operation persistence.

Before any host integration, the proposal set must define the complete control chain, make the journal API consume trusted context rather than parallel caller-supplied identity fields, keep raw operation reads private, and revalidate authorization at dispatch intent.

**Status: STATIC PROTOTYPE AUDIT COMPLETE / PRODUCTION AUTHORIZATION NOT ESTABLISHED / IMPLEMENTATION NO-GO.**
