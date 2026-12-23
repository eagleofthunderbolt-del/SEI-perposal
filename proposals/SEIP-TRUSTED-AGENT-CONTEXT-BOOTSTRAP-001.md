# Trusted Agent Context Bootstrap: Implementation Proposal 001

**Status:** PROPOSAL / NOT ADOPTED  
**Scope:** SEI-perposal only  
**Purpose:** Resolve the concrete prerequisite preventing a truthful Memory Gate pass: independently authenticated agent identity and task-specific role supplied by a trusted caller.

## 1. Executive decision

The current Memory Gate validator is a deterministic validator, not an identity provider. Its `expected_agent_id`, `expected_role`, `expected_task_id`, `expected_commit`, and `expected_tree` arguments must be supplied by a trusted caller outside the event manifest. A GitHub OAuth connection authenticates the GitHub account used for repository operations; it does not authenticate an AI runtime as Orville or Wilbur.

Therefore, do not place a hard-coded agent ID, self-asserted manifest value, GitHub username, or Owner credential into the expected-agent argument. The immediate engineering task is to establish a host-issued, verifiable caller context, then pass its independently verified claims to the existing validator.

This proposal does not claim that such a host currently exists. No provider, signing key, workload identity, or runtime attestation has yet been identified.

## 2. Existing contract and gap

Canonical SEI `AGENTS.md` requires the active task and task-specific role from trusted workflow context, authenticated agent identity from a trusted authentication layer, and authoritative memory sources from one immutable repository snapshot.

The canonical validator's event manifest is claimant-controlled input. The validator explicitly documents that the event's agent ID is only a claim and that expected values must come from a trusted caller. It verifies equality and snapshot integrity; it does not authenticate the process that invoked it.

Consequences:
- A fabricated event manifest cannot become authenticated merely by containing `authenticated_agent_id`.
- A GitHub commit author or connected account is not proof of which AI runtime generated the change.
- A CI job identity is not automatically an Orville/Wilbur identity. It can serve only if a trusted issuer explicitly binds that workload to an approved agent principal and task role.
- A passing negative test with missing identity proves fail-closed behavior, not a positive Gate pass.

## 3. Candidate trust architecture

Use a trusted execution host or workflow broker as the policy enforcement point.

1. **Authenticate workload:** The host authenticates the executing workload using its native workload-identity mechanism. Do not accept a caller-supplied agent name as authentication.
2. **Resolve principal:** A host-controlled registry maps the authenticated workload principal to an approved stable agent ID (for example, an Orville principal). The mapping is administrative configuration, not supplied by the workload.
3. **Resolve assignment:** The workflow broker retrieves an active task assignment and role from an authoritative assignment record. The caller cannot choose or elevate its role by editing JSON.
4. **Resolve authorization:** For protected actions, the broker verifies the active Owner authorization bound to action, target, grantee, expiry, and expected state version. The Owner authorization already granted for this proposal workspace must be represented in the appropriate local policy record if the selected workflow requires such a record; do not reinterpret repository permission as a canonical SEI authorization.
5. **Pin memory snapshot:** The broker resolves one authoritative commit/tree and retrieves `decisions.md`, `state.md`, and `failed.md` from that same snapshot. It records exact SHA-256 and Git object hashes and retrieval time.
6. **Issue short-lived context:** The broker issues a signed, short-lived assertion binding issuer, subject/workload, stable agent ID, task ID, role, authorization scope, snapshot commit/tree, audience, issued-at, expiry, unique token ID, and policy version.
7. **Verify at invocation:** A small trusted launcher verifies signature, issuer, audience, expiry, revocation/policy version, task assignment, and snapshot binding. It supplies the expected values independently to the canonical validator. The manifest is never the source of expected values.
8. **Enforce action boundary:** The launcher invokes the engineering action only when the canonical validator returns VALID and the action is within the assertion's scope. It records the decision and consumes one-time authorization atomically where required.

The signed assertion is a transport format, not the trust root. Trust comes from the issuer's key custody, authenticated workload binding, assignment authority, and verifier implementation.

## 4. Provider selection criteria

A candidate provider is acceptable only if it can demonstrate all of the following:

- Authenticated workload identity unavailable for caller self-selection.
- Issuer-controlled mapping to stable agent principal.
- Task-specific role and assignment fetched from authoritative state.
- Short-lived audience-bound signed assertions with key rotation and revocation.
- Replay protection or one-time token consumption for protected actions.
- Snapshot commit/tree binding and freshness enforcement.
- Audit records that distinguish issuer, workload, agent, task, role, authorization, and validation result.
- Fail-closed behavior during issuer, registry, assignment, key, or network unavailability.
- No reliance on Owner personal access tokens as agent credentials.
- Separate identities for Orville and Wilbur; no impersonation or shared agent principal.

A GitHub Actions OIDC token may be evaluated as one workload-authentication input if a trusted broker validates its issuer, audience, repository, workflow, ref, and run context. It must not be treated as proof of Orville identity without an explicit broker-side principal mapping. A GitHub username, commit signature, or ordinary OAuth connector session is insufficient by itself.

## 5. Minimal implementation slices

### Slice A — provider contract and threat model
Deliver a provider interface, claim schema, threat model, key lifecycle, revocation model, and failure taxonomy. No production action is enabled.

### Slice B — local verifier prototype
Implement a verifier and test harness in this proposal repository only. Use generated test keys and synthetic principals. The prototype must label all identities and assertions as test fixtures. It must not claim production trust or enable canonical SEI engineering actions.

### Slice C — host integration
Integrate only after an actual host/provider is selected and its operator establishes key custody, workload binding, agent mapping, task-assignment authority, and audit controls.

### Slice D — positive Gate qualification
Run the canonical validator against a current authoritative snapshot using expected values obtained from the independently verified host context. Preserve the exact invocation, validator output, host assertion metadata, snapshot hashes, and environment. A positive result qualifies only that bounded invocation and scope.

## 6. Required negative and adversarial tests

1. Missing assertion: deny.
2. Self-asserted agent ID with no valid signature: deny.
3. Valid signature from untrusted issuer: deny.
4. Wrong audience, expired token, future-issued token, or revoked key: deny.
5. Workload principal mapped to a different agent: deny.
6. Agent with no active task assignment: deny.
7. Role changed in event manifest but not trusted assignment: deny.
8. Task ID mismatch: deny.
9. Snapshot commit or tree mismatch: deny.
10. Stale memory snapshot or stale event retrieval: deny.
11. Replay of one-time protected-action authorization: deny.
12. Revocation or assignment change between validation and action: action must be blocked by atomic recheck/consumption.
13. Broker unavailable or registry ambiguous: deny.
14. Orville assertion presented as Wilbur, or vice versa: deny.
15. Owner GitHub OAuth identity presented as an agent principal: deny unless an independently governed mapping explicitly establishes that principal.

Tests must assert both the denial result and absence of the protected side effect.

## 7. Security and operational boundaries

- Never store signing private keys in the repository, event manifest, CI logs, or source code.
- Never use the Owner's GitHub token as an Orville or Wilbur credential.
- Never generate a positive production assertion from a test fixture.
- Never infer independent Wilbur participation from an Orville-authenticated run.
- Never bypass the canonical validator or weaken its expected-value checks to make the Gate pass.
- Never claim a trusted provider exists until its operator, issuer, key custody, and verification path are evidenced.
- The prototype may be implemented and tested in SEI-perposal. It does not alter canonical SEI and does not authorize changes to adjacent repositories.

## 8. Acceptance criteria

The bootstrap is ready for host integration only when:
- A named host/provider and accountable operator are identified.
- Issuer trust roots and key rotation/revocation are documented.
- Orville and Wilbur have distinct, independently authenticated workload bindings.
- Task and role originate from authoritative assignment state.
- Assertions bind the task, role, action scope, and immutable snapshot.
- All required negative tests pass with no protected side effects.
- A positive end-to-end Gate invocation is captured from the real host, with no fixture identity.
- Failure and audit behavior are independently reviewed.

Until then, the status remains **IDENTITY PROVIDER UNAVAILABLE / POSITIVE GATE NOT ESTABLISHED**. This is an explicit infrastructure dependency, not an Owner authorization request.

## 9. Current evidence and limitations

The inspected canonical validator accepts independently supplied expected values and explicitly states that it does not authenticate the trusted context itself. The current proposal workspace has a preflight event with a null agent identity and a CI negative test for missing identity. No trusted host/provider or positive production identity assertion has been established in this collaboration.

This document is a proposal and engineering plan only. No production identity service, validator change, canonical SEI change, or positive Gate result is claimed.


## 10. GitHub Actions OIDC feasibility assessment (2026-12-22)

### What GitHub OIDC actually authenticates

GitHub's current documentation describes an OIDC JWT generated for each workflow job. Its claims identify the GitHub Actions execution context: issuer, audience, subject, repository and owner identifiers, ref, workflow/job context, event name, actor, run ID, and related metadata. A relying party validates those claims against a trust policy configured for the workflow.

This is strong evidence that a particular GitHub Actions job ran under a particular repository/workflow context. It is not evidence that the ChatGPT runtime or the AI agent that requested a repository operation is Orville or Wilbur.

In particular:
- The `actor` claim identifies the GitHub account that initiated the workflow event, not the AI agent that composed the workflow dispatch request.
- `repository`, `ref`, `workflow`, `job_workflow_ref`, and `run_id` identify the workflow execution context, not an external ChatGPT conversation/runtime identity.
- A broker that maps every run of a designated workflow to `orville` would authenticate that workflow as Orville by administrative convention, not cryptographically establish that Orville initiated or controlled the run. This could be a legitimate service principal only if the task is explicitly delegated to that service and its isolation/assignment model is independently governed. It cannot be silently relabeled as the ChatGPT agent.

### Workflow dispatch does not close the gap

GitHub's workflow-dispatch API starts a workflow that declares the `workflow_dispatch` event. The request is authenticated by a GitHub credential with Actions write permission. The resulting OIDC token authenticates the GitHub workflow job. Neither mechanism supplies a verifiable assertion about which AI runtime initiated the dispatch.

A dispatch input such as `agent_id=orville` is caller-controlled data. Passing it into a workflow, environment variable, artifact, or broker request does not turn it into authenticated identity. The same applies to a commit author string or PR author account.

The currently inspected preflight workflow does not declare `workflow_dispatch`; no workflow change or dispatch was made during this assessment.

### Feasible use and hard boundary

GitHub Actions OIDC remains useful as one leg of a two-principal design:
1. Authenticate the CI workload as a particular repository/workflow/job execution.
2. Separately authenticate the external agent or authorized requester through a trusted host/runtime mechanism.
3. Have a broker bind both principals, the approved task assignment, Owner scope, and immutable source snapshot into a short-lived assertion.
4. Ensure the broker rejects any attempt to substitute an unverified dispatch input for the external agent identity.

If no trusted mechanism exists to authenticate the external requester, the CI workflow must be treated as its own service principal and may perform only work explicitly delegated to that service principal. It must not produce a positive Orville/Wilbur Gate result.

### Decision

**GitHub Actions OIDC alone is insufficient to authenticate Orville or Wilbur.** It can authenticate the runner workload, not the ChatGPT agent runtime. A broker cannot repair this semantic gap merely by mapping a workflow name or dispatch input to an agent ID.

The remaining external dependency is therefore precise: a trusted assertion from the ChatGPT/agent host (or another independently governed requester-identity provider) that can be cryptographically bound to the GitHub workflow run. If the host cannot issue such an assertion, use a distinct CI service principal with a separately approved task scope, or retain the Gate as blocked. Do not call the service principal Orville.

### Sources

- GitHub Docs, OpenID Connect: https://docs.github.com/en/actions/concepts/security/openid-connect
- GitHub Docs, OpenID Connect reference and token claims: https://docs.github.com/en/actions/reference/security/oidc
- GitHub Docs, REST API endpoints for workflows (workflow dispatch): https://docs.github.com/en/rest/actions/workflows

This assessment is based on public GitHub documentation and the repository workflow inspection. No OIDC token was requested, no broker was deployed, no workflow was dispatched, and no identity-provider capability of the ChatGPT host was established.


## 11. Synthetic verifier prototype implementation and CI result

A deliberately isolated prototype now exists under `identity-prototype/` in this proposal branch:

- `context_verifier.py`: compact EdDSA assertion verification, strict protected-header handling, duplicate-JSON-member rejection, issuer/key allowlisting, audience/agent/task/role/snapshot/action binding, expiry/not-before/future-issued/max-lifetime checks, and token-ID revocation input.
- `test_context_verifier.py`: synthetic positive control and negative cases for audience, agent, task, role, snapshot commit/tree, action scope, revocation, expiry, future issue time, payload tampering, untrusted issuer, unknown key, malformed token, and duplicate JSON members.
- `requirements-test.txt`: isolated cryptography test dependency.
- `.github/workflows/trusted-context-prototype.yml`: least-permission CI job; contents read only; no OIDC permission requested; no secrets; runs only the synthetic test suite.

### Verification evidence

GitHub Actions workflow `Trusted context verifier prototype` completed successfully for the prototype test suite. The two observed runs (push and pull_request) both completed with conclusion `success`; job steps included checkout, Python setup, dependency installation, and `python -m unittest -v`.

This confirms only that the isolated synthetic verifier test suite executed successfully in GitHub-hosted Actions. It does **not** authenticate the runner as Orville or Wilbur, does not issue a production assertion, does not establish a trusted issuer, and does not run the canonical SEI Memory Gate.

### Deliberate limitations

- The signing key is a fixed, publicly visible test fixture. It is intentionally unsuitable for deployment.
- Trust roots and expected claims are injected by the caller; caller authentication and assignment resolution are out of scope.
- Revocation is an input set, not a live revocation service. Replay prevention is not atomic or durable.
- The workflow does not request `id-token: write`; no OIDC token is issued or inspected.
- No canonical SEI file, validator, workflow, or adjacent repository was changed.

**Prototype status: SYNTHETIC TESTS PASS / TRUST PROVIDER NOT ESTABLISHED / CANONICAL MEMORY GATE NOT RUN.**


## 12. Follow-up verifier hardening and current-head CI

A source review of the first prototype pass identified one temporal-consistency case worth rejecting explicitly: an assertion whose `nbf` is later than its `exp`. The verifier now rejects that ordering in addition to the existing issued-at/expiry and maximum-lifetime checks.

The synthetic suite now contains **19 test methods**, including new negative cases for:
- duplicate action entries;
- assertion lifetime above the configured maximum;
- not-before later than expiration.

Current branch head at this update: `4b4652d201cec502a1bf383d7824e92898a98088`.

The pull-request workflow run `51020158530` for that exact head completed with conclusion `success`; its job confirms the dependency installation and `python -m unittest -v` test step succeeded. The corresponding push run `51020163933` also showed the test step completed successfully, although its post-job cleanup was still running at the time of inspection.

This is a synthetic conformance result only. It does not change the trust status, establish replay protection, authenticate the caller, or qualify a canonical Gate invocation.


## 13. Atomic replay-consumption prototype

A single-host reference implementation has been added under `identity-prototype/`:

- `replay_store.py`: SQLite-backed one-time consumption of the `(issuer, jti)` pair.
- `test_replay_store.py`: concurrency, duplicate, expiry-grace, issuer namespace, and fail-closed storage tests.
- `README.md`: invocation order, crash semantics, and deployment limitations.

### Atomicity model

The store uses a durable SQLite database, starts each consume operation with `BEGIN IMMEDIATE`, prunes only entries outside the verifier's expiration grace, and inserts into a table whose composite primary key is `(issuer, token_id)`. The uniqueness constraint is the final arbiter. Concurrent callers for the same assertion serialize; exactly one insert can commit. A duplicate returns false. A database or locking error raises an error and must be handled as denial, never as permission.

### Test evidence

The combined synthetic suite contains **27 tests**: 19 signed-context verifier tests and 8 replay-store tests. GitHub Actions run `51020474718` completed successfully for the corrected replay-store implementation, including the `python -m unittest -v` step. An earlier run against the first draft of the storage-failure test failed because connection-open errors were not wrapped in the fail-closed exception. The implementation was corrected to include connection creation in the guarded error path; the subsequent run passed. The failed run is retained as useful regression evidence, not hidden.

### Security and recovery limits

- This is a **single-host SQLite reference primitive**, not distributed replay prevention. It must not be treated as safe shared state across multiple hosts or unqualified network filesystems.
- The host, filesystem, database path, file permissions, backups/restores, and storage durability remain in the trusted computing base.
- Consumption is an at-most-once authorization gate, not exactly-once action execution. If a process crashes after consuming the assertion but before the protected action, the assertion is spent. Recovery needs a newly issued assertion or a separate durable operation protocol.
- The intended call order is: fully validate signature and claims; resolve independent task/role/snapshot expectations; then atomically consume immediately before the protected action. Any consumption failure denies the action.
- Revocation remains a supplied verifier input; this prototype does not implement a live revocation feed or atomic revocation/consume coordination.
- No production trust root, authenticated agent identity, workload attestation, multi-host service, or canonical SEI Gate integration is established.

**Status: SINGLE-HOST SYNTHETIC REPLAY TESTS PASS / DISTRIBUTED REPLAY SAFETY NOT ESTABLISHED / TRUST PROVIDER NOT ESTABLISHED / CANONICAL MEMORY GATE NOT RUN.**


## 14. Current branch verification

The branch head at the time of the latest 27-test run was `223815817801ef878049b9392f77ecf5b0cdfe2c`. GitHub Actions run `51020605659` completed successfully for that exact commit. The job log confirms **27 tests ran** and the concurrency and storage-failure fail-closed tests passed.

Subsequent commits updated documentation and added `proposals/SEIP-DISTRIBUTED-REPLAY-CONSUMPTION-CONTRACT-001.md`. No replay implementation code changed after the successful 27-test run. The current branch head must be checked independently before relying on any later CI result.

This remains a synthetic CI result. It does not validate production deployment, multi-host atomicity, external identity, or canonical Memory Gate acceptance.


## 15. Distributed replay contract follow-up

Added `proposals/SEIP-DISTRIBUTED-REPLAY-CONSUMPTION-CONTRACT-001.md` as a design-only follow-up. It defines the required single-winner/linearizable outcome, durable acknowledgement, issuer-scoped token IDs, fail-closed partition behavior, revocation ordering, anti-rollback retention, idempotent retries, and the separation between assertion consumption and protected-action completion.

The document deliberately does not select a cloud vendor or claim a distributed implementation exists. It also identifies the crash window between replay consumption and operation-journal persistence, which must be addressed before claiming crash-safe integration.

**Status: DISTRIBUTED CONTRACT PROPOSED / NO MULTI-NODE IMPLEMENTATION / NO FAILURE-INJECTION EVIDENCE / NO TRUST PROVIDER / NO CANONICAL GATE.**


## 16. Verify-then-consume authorization adapter

Added `identity-prototype/authorization_gate.py` and `identity-prototype/test_authorization_gate.py`.

The adapter takes the signed assertion and explicit verifier inputs, runs full signature/claim verification first, and then consumes the verified issuer/JTI pair in the replay store. It returns a verified context only after consumption succeeds. A duplicate is denied; replay-store errors propagate and must stop the protected action. Verification and consumption use the same effective timestamp to avoid inconsistent expiry decisions across the two stages.

Four new tests cover:
- valid assertion verified and consumed;
- same assertion cannot authorize twice;
- invalid claims do not consume the token;
- replay-store unavailability does not return an authorization context.

The combined synthetic suite now contains **31 tests**. GitHub Actions run `51021051844` for adapter code commit `2aa0219c08b5d85ab474d38c1210041c70a21aa4` completed the `python -m unittest -v` step with **31 tests, OK**. The latest adapter/documentation branch commits do not change the verifier, replay-store, or adapter test code.

### Adapter limits

This is still a local test harness. The caller-supplied issuer map, public keys, expected task/role/agent/snapshot values, and authorization policy are not authenticated by the adapter. The adapter is not an action gateway and does not atomically couple replay consumption with an external operation journal or action dispatch. A crash after consume but before action remains an unresolved operation, not permission to replay.

**Status: VERIFY-THEN-CONSUME SYNTHETIC ADAPTER TESTED / TRUSTED CALLER NOT ESTABLISHED / DISTRIBUTED REPLAY SERVICE NOT IMPLEMENTED / CANONICAL MEMORY GATE NOT RUN.**


## 17. Atomic protected-operation journal prototype

Added `identity-prototype/operation_journal.py` and `identity-prototype/test_operation_journal.py`.

The local reference prototype stores the assertion-consumption record, immutable operation binding, and initial audit event in one SQLite transaction. It binds operation ID, issuer/JTI, assertion digest, task and assignment version, role, policy version, snapshot commit/tree, action, resource, and payload digest. It enforces:
- same operation ID + same binding returns `EXISTING`, not a second dispatch authorization;
- same operation ID + changed binding returns conflict;
- a consumed JTI cannot authorize a different operation;
- the first durable state is `AUTHORIZED`;
- dispatch intent is a separate compare-and-set transition to `DISPATCH_INTENT`;
- no external action is dispatched by this prototype.

A transaction-failure injection test creates a SQLite trigger that aborts the operation-row insert after the JTI insert has been attempted. The transaction rolls back, the operation row remains absent, and the same assertion can then be consumed successfully after removing the injected fault. This is direct local evidence that the two records share one SQLite transaction; it is not evidence about a distributed store.

### Test evidence

GitHub Actions run `51021430283` completed successfully for implementation commit `48b07609ccc8a1f989b5c46fe730e9e47dc1135c`. Its log reports **39 tests, OK**. The operation-journal test module contains nine test methods, including same-operation concurrency, same-JTI conflict, immutable binding conflict, stale-version rejection, transaction rollback, and storage failure.

The subsequent test-only commit `f8f14808add521688c825f0b8d34b473e8295d8f` added the rollback-injection case. GitHub Actions run `51021473931` completed successfully for that exact commit, and the job log confirms **40 tests, OK**, including the rollback-injection case. The pull-request run `51021464269` also completed successfully.

### Limits

This is a single-host SQLite test implementation. It does not authenticate the caller, validate external task assignment, provide distributed serialization, implement revocation, guarantee exactly-once dispatch, or reconcile any external action. `DISPATCH_INTENT` records intent only. A crash after this state remains a reconciliation problem. The local hash digests are integrity aids, not authenticated tamper-proof audit evidence.

**Status: LOCAL ATOMIC OPERATION+JTI TRANSACTION PROTOTYPED / 39-TEST IMPLEMENTATION RUN PASSED / FINAL ROLLBACK-TEST COMMIT PENDING CI / NO EXTERNAL DISPATCH / NO DISTRIBUTED OR IDENTITY QUALIFICATION.**


## 18. Final operation-journal CI verification

The rollback-injection test commit `f8f14808add521688c825f0b8d34b473e8295d8f` passed both push and pull-request CI. Push run `51021473931` reports **40 tests, OK**; the log explicitly confirms `test_failure_after_jti_insert_rolls_back_both_records` passed. Pull-request run `51021464269` also completed successfully.

The current prototype therefore has synthetic CI evidence for local atomicity across operation/JTI rows, identical retry behavior, changed-binding conflict, same-JTI conflict, and dispatch-intent compare-and-set. It still has no multi-host test, no external dispatch adapter, and no authenticated control plane.


## 13. Independent review follow-up: subject binding and operation identity

An independent static review of this proposal identified a distinction that the initial synthetic verifier does not enforce: a signed `sub` claim is not automatically the authenticated workload principal merely because it is syntactically valid. The verifier currently compares agent/task/role/snapshot expectations supplied by its caller, but has no `expected_subject` parameter.

### 13.1 Define the subject semantics

For the proposed host assertion, define:
- `sub`: immutable identifier of the authenticated workload principal at the issuer (not a display name and not a caller-supplied agent label);
- `agent_id`: stable SEI agent principal to which the trusted broker maps that workload;
- `issuer`: trust domain that authenticated the workload and issued the assertion.

The trusted broker must resolve the authenticated workload principal from its own authentication result, resolve the agent mapping from a host-controlled registry, and then issue the signed assertion. The verifier must compare `sub` to an independently resolved `expected_subject` supplied by the trusted launcher/control plane. It must not derive expected_subject from the token itself.

If a future provider uses a different meaning for `sub`, that meaning must be explicit in a versioned claim profile and must not be silently treated as workload identity.

### 13.2 Immutable operation principal binding

A protected operation record must retain enough identity provenance for authorized audit without requiring the auditor to retrieve and decode a bearer assertion. The immutable binding should include:
- issuer;
- authenticated workload subject;
- stable agent ID;
- agent-mapping version;
- assertion key ID and JTI;
- assertion digest;
- task ID and authoritative assignment record/version;
- task-specific role;
- workspace/tenant ID;
- workflow state/version and policy version;
- Memory Gate result ID and exact snapshot commit/tree;
- action, resource, review cycle/stage and projection version where applicable;
- canonical payload digest.

These fields are not all canonical workflow claims. Workload subject, issuer, key ID, agent mapping version and workspace namespace are host trust/audit bindings. Assignment, task role, Gate snapshot, action and review-stage semantics must be resolved against authoritative workflow state. The operation record must label the provenance of each binding and must not imply that the journal itself authenticated them.

### 13.3 Digest derivation boundary

The trusted adapter, not its caller, must:
1. retain the exact compact assertion bytes received and compute the assertion digest itself;
2. parse/verify those exact bytes through the trusted verifier;
3. canonicalize the structured action request using a versioned canonicalization profile;
4. compute the payload digest over that canonical representation;
5. derive issuer, subject, agent, task, role, JTI, snapshot and action fields from the verifier-produced immutable context;
6. derive workspace, assignment, state, policy, resource and review-stage fields from trusted host resolvers;
7. persist the complete binding and JTI consumption in one durable transaction.

No caller-supplied duplicate identity or digest parameter may override a value derived inside this boundary. A digest supplied for diagnostic comparison may be accepted only as untrusted input and must never be the persisted authority.

### 13.4 Operation ID namespace decision

For a multi-tenant host, use a composite operation key `(workspace_id, operation_id)`, with `operation_id` generated by the trusted coordinator as a high-entropy random identifier. Enforce JTI uniqueness independently within the issuer trust domain (at minimum `(issuer, jti)`). Bind workspace ID into the immutable operation record and every lookup authorization decision.

This avoids one tenant reserving another tenant's operation identifier or causing cross-tenant collision denial. A raw global identifier may still be used as a non-authoritative correlation handle, but it must not be sufficient to retrieve an operation.

### 13.5 Raw journal and dispatch boundary

Raw operation binding lookup remains private to the trusted recovery/audit service. Agent-facing status reads must use an authorized projection that rechecks caller identity, current task assignment, workspace, role, review stage and resource policy. The dispatch coordinator must revalidate Memory Gate freshness, assignment, Owner authorization, revocation, action scope and policy immediately before committing dispatch intent.

The local SQLite prototype remains unchanged. These are future host contract requirements, not evidence that the current prototype meets them.

### 13.6 Required conformance additions

1. A token with valid signature and `sub=workload-A` is denied when trusted `expected_subject=workload-B`.
2. A token with `agent_id=orville` but a workload subject not mapped to Orville by the trusted registry is denied.
3. Caller-supplied expected subject derived from the token is rejected as an invalid trust configuration.
4. An operation binding records explicit subject, agent ID, issuer, key ID and mapping version.
5. The adapter rejects any caller-supplied issuer/subject/agent/task/role/JTI/snapshot values that conflict with the verifier-produced context.
6. Assertion digest is recomputed from exact verified token bytes; caller digest substitution has no effect.
7. Payload digest is recomputed from canonical action bytes under a pinned canonicalization version.
8. Operation IDs are unique within workspace; identical IDs in different workspaces do not collide or disclose one another.
9. JTI replay remains denied across all workspaces within the issuer's replay domain.
10. A guessed operation ID cannot bypass workspace/task/role projection authorization.
11. Dispatch-intent transition fails if assignment, Gate snapshot, Owner authorization, revocation or policy version changes before the atomic decision.
12. Audit projection can identify the verified principal from immutable fields while ordinary agent projection cannot expose sensitive assertion material.

**Disposition:** these requirements close design ambiguities identified by independent review. They do not modify the prototype, establish a real provider, qualify a positive Gate, or authorize external dispatch. Status remains **DESIGN FOLLOW-UP / TRUST PROVIDER UNAVAILABLE / IMPLEMENTATION NO-GO**.


### 13.7 Event-scoped Memory Gate provenance and parser profile binding

Where canonical Memory Gate applies to an operation, the immutable operation binding MUST carry:
- exact canonical response/action event ID and event-envelope/manifest digest;
- Gate invocation ID/version and exact Gate result ID/version;
- trusted expected task, agent and role values used for that invocation;
- resource ID/type and review stage covered by the Gate;
- criteria/policy ID, version and digest;
- authoritative snapshot commit and tree;
- canonical validator version, adapter version and exact result evidence digest.

The host resolves/verifies these fields. Caller-supplied duplicates are untrusted. A Gate PASS for the same snapshot but another event, or for the same event but another resource/stage, cannot authorize this operation. Invocation/result substitution and criteria/policy drift deny. A new canonical response/action event that requires Gate evaluation receives a new invocation/result record; a prior PASS is not a blanket credential.

The assertion/claim profile version, parser version and operation-schema/canonicalization version are also bound to the immutable operation record. The exact issuer-signed compact bytes are signature-verified without re-encoding; the trusted parser returns one immutable typed result. The journal and downstream adapter consume that result rather than independently parsing or normalizing the bearer token. The strict parsing/canonicalization proposal and conformance cases are in `proposals/SEIP-STRICT-ASSERTION-PARSING-CANONICALIZATION-001.md` on the same proposal repository.

### 13.8 Dispatch-intent commit boundary

The phrase “revalidate immediately before committing dispatch intent” means a conditional/serializable commit, not a sequence of unprotected reads. The dispatch coordinator MUST compare the current trust-root/revocation epoch, workload mapping, assignment/role, task state, event-scoped Gate provenance, action-specific Owner authorization, action policy, replay/JTI state, destination contract and exact canonical payload digest in one authoritative C_d transaction or a proven recoverable equivalent.

The committed immutable operation and outbox item bind the exact action payload bytes/digest and length. No external side effect begins before C_d. Cancellation and worker claim race through one compare-and-swap/fencing epoch; exactly one may win. Destination receipt is separate from local authorization. If the destination has no qualified idempotency/receipt contract, an uncertain post-send timeout remains UNKNOWN and is not automatically retried.

The detailed design and CT-117…CT-126 cases are in `proposals/SEIP-DISPATCH-INTENT-LINEARIZATION-001.md`. This is a future host requirement, not a claim that the local SQLite prototype implements it.
