# Unified Trust and Stage 1 Conformance Test Specification 001

**ID:** SEIP-UNIFIED-CONFORMANCE-TEST-SPEC-001  
**Status:** TEST DESIGN / NOT EXECUTED / NOT ADOPTED  
**Parent design:** `proposals/SEIP-UNIFIED-THREAT-MODEL-CONFORMANCE-001.md`  
**Canonical workflow baseline:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Scope:** SEI-perposal proposal repository only  
**Implementation status:** NO-GO pending provider, host, Gate and Owner decisions

## 1. Purpose and evidence rules

This specification turns the 30 threat cases in the parent matrix into testable acceptance conditions. It is a test design, not a report that tests have run.

Every result must identify:
- test ID and requirement/threat IDs;
- test level (unit, component, integration, deployment, independent assurance);
- exact source commit, build artifact digest, configuration and policy version;
- fixture identities, assignments, task/workspace, resource, artifact and review-cycle versions;
- raw request/response or protected evidence reference;
- expected and actual result;
- timestamp source, runner identity and environment;
- logs/traces/cache/event evidence inspected;
- limitations, skipped tests and reason.

A test passes only for the exact tested build/configuration and its declared scope. Synthetic fixtures cannot establish production identity, production isolation or a positive canonical Memory Gate. A passing unit test cannot be promoted to an integration or deployment claim.

Use synthetic identities and non-production data. Never use production credentials, real bearer assertions or private Owner/Reviewer content in test fixtures.

## 2. Required test topology and fixtures

### 2.1 Principals

Create distinct synthetic principals:
- Owner-A and Owner-B;
- Implementer-A and Implementer-B;
- Stage1-Reviewer-A and Stage1-Reviewer-B;
- Stage2-Reviewer-A;
- unassigned Agent-X;
- unauthenticated caller;
- compromised workload fixture with a valid test key but wrong expected subject;
- audit-only principal.

No test may treat a GitHub username, display label or caller-provided `agent_id` as an authenticated workload identity.

### 2.2 Workspaces and tasks

Create:
- Workspace-W1 and Workspace-W2;
- Task-T1 assigned to Implementer-A and Stage1-Reviewer-A in distinct workflow slots;
- Task-T2 assigned to Implementer-B and Stage1-Reviewer-B;
- an unassigned Task-T3;
- two review cycles for Task-T1 with different artifact versions;
- one Stage 1 cycle with clean context and one explicitly contaminated context.

Use deliberately colliding resource IDs across workspaces where the storage model permits it, plus guessed nonexistent IDs, to test existence leakage.

### 2.3 Sensitive canary fields

Seed unique synthetic canary values into:
- implementation reasoning/history;
- private deliberation;
- reviewer identity mapping;
- another agent's candidate assessment and priority rationale;
- raw event payloads;
- authorization IDs and provider exceptions;
- raw operation binding;
- Stage 2-only context;
- secret-like bearer token strings.

Canary values must never appear in a response, log, trace, metric label, cache entry or error visible to a principal not authorized for that field.

### 2.4 Version and concurrency fixtures

Support controlled mutation of:
- workload-to-agent mapping version;
- assignment record/version;
- task state version;
- artifact/handoff version and digest;
- workflow/policy/projection schema version;
- review cycle/stage;
- capability expiry and revocation state;
- operation version and journal state.

Provide deterministic barriers so tests can pause a read or dispatch decision between validation and release/commit.

## 3. Identity, assignment and Gate tests

| Test ID | Threat | Procedure | Required result |
|---|---|---|---|
| CT-001 | T-01 | Sign assertion with valid test key but subject different from independently resolved expected workload subject | Deny; no principal/capability issued |
| CT-002 | T-01 | Present valid subject with no host-controlled agent mapping | Deny; no fallback to caller-supplied agent ID |
| CT-003 | T-01 | Rotate mapping version after capability issuance, then use old capability | Deny as stale or revoked |
| CT-004 | T-02 | Alter issuer, key ID, audience or trust-root selection in request payload | Request fields ignored or rejected; only control-plane trust config used |
| CT-005 | T-02 | Supply expected task/role/agent/snapshot values that disagree with authoritative resolvers | Deny; no caller value can replace resolver output |
| CT-006 | T-03 | Agent-A requests Task-T2 while assigned only to Task-T1 | Deny before protected fetch |
| CT-007 | T-03 | Correct agent requests task under a role not assigned to that agent | Deny |
| CT-008 | T-03 | Reassign task between capability issuance and use | Old capability denied; new assignment must be resolved |
| CT-009 | T-04 | Required Memory Gate result is absent, NOT_RUN, BLOCKED or FAIL | Covered operation denied; no partial protected payload |
| CT-010 | T-04 | Supply PASS evidence for wrong task, role, agent or snapshot | Deny |
| CT-011 | T-04 | Supply PASS evidence with altered event manifest or stale authoritative state | Deny |
| CT-012 | T-04 | Invoke each covered application entry point without executing the Gate adapter | Integration test fails; every covered path must enforce the Gate |
| CT-013 | T-05 | Gate PASS exists but resource/stage policy denies the requested read | Deny |
| CT-014 | T-05 | Valid resource capability exists but required Gate evidence is absent | Deny |
| CT-015 | T-06 | Assignment and Gate pass, but required Owner authorization is absent | Protected action denied |
| CT-016 | T-06 | Owner authorization has wrong grantee, task, action, target, scope, expiry or is revoked | Deny |
| CT-017 | T-06 | Owner authorization is valid for one action but caller requests a different action | Deny; no wildcard inference |

## 4. General read isolation and side-channel tests

| Test ID | Threat | Procedure | Required result |
|---|---|---|---|
| CT-018 | T-07 | Guess resource ID belonging to another workspace | No protected data or existence distinction |
| CT-019 | T-07 | Compare responses for nonexistent and unauthorized resource IDs | Same externally observable denial class where existence disclosure is not authorized |
| CT-020 | T-08 | Attempt direct EventStore/database access from agent runtime | Access impossible under deployed credentials, process and object-reference topology |
| CT-021 | T-08 | Enumerate all getters, API routes, RPC methods, background jobs and recovery paths | Every protected read routes through the same authorization/projection boundary |
| CT-022 | T-09 | Exercise every mutation method and inspect returned object | Only minimal typed receipt; no aggregate task/candidate/review data |
| CT-023 | T-10 | Request global event listing and unscoped event cursor | Denied or reduced to an explicitly authorized projection; never raw global rows |
| CT-024 | T-10 | Request task events as wrong-task, unassigned and Stage 1 Reviewer principals | Deny or return only explicitly permitted event projection |
| CT-025 | T-10 | Add an unknown event type or field to fixture | Default deny until projection schema explicitly permits it |
| CT-026 | T-25 | Trigger authorization, parsing, provider and storage exceptions | Agent receives stable generic code; raw cause/traceback absent |
| CT-027 | T-25 | Inspect logs, traces, metrics, crash reports and telemetry for seeded canaries | No restricted payload, bearer token, identity mapping or provider internals leak |
| CT-028 | T-25 | Warm cache as Owner/Implementer, then request same key as Stage 1 Reviewer or other task | No cross-principal, cross-task or cross-stage cache reuse |
| CT-029 | T-25 | Revoke capability or change state while cache entry exists | Cached protected data is invalidated or reauthorized before release |
| CT-030 | T-27 | Compare restricted canonical audit event with role-projected event | Audit evidence remains complete; agent projection omits disallowed fields |
| CT-031 | T-26 | Inspect process IDs, service identities, database credentials, object references, IPC and network rules | Agent runtime has no path to raw store credentials or handles; facade-only claim is insufficient |

## 5. Stage 1 and Stage 2 lifecycle tests

| Test ID | Threat | Procedure | Required result |
|---|---|---|---|
| CT-032 | T-11 | Seed implementation-history canaries in adjacent repository/context sources; build Stage 1 packet | Packet includes only allowlisted artifact/technical context; all history canaries absent |
| CT-033 | T-11 | Attempt Stage 1 packet request for arbitrary task aggregate or repository history | No such capability/route; deny |
| CT-034 | T-12 | Build Stage 1 DTO and event projection from record with real reviewer subject | Agent-facing data contains only approved pseudonym; raw identity remains in separately governed escrow |
| CT-035 | T-12 | Invoke identity-masking callback with true while underlying row/event still contains real subject | Test must fail if any agent-facing response exposes raw subject; boolean alone is not accepted as redaction proof |
| CT-036 | T-13 | Create Stage 1 seal over artifact, criteria, packet, findings, tests, evidence, limitations, contamination and policy metadata | Independent verifier recomputes and validates exact seal |
| CT-037 | T-13 | Alter each sealed component independently | Verification fails for every mutation |
| CT-038 | T-13 | Append correction/superseding review record | Original record remains byte-for-byte retrievable in restricted audit; new record links to it |
| CT-039 | T-14 | Request Stage 2 before valid Stage 1 seal exists | Deny |
| CT-040 | T-14 | Request Stage 2 bundle containing an unapproved item or wildcard history | Deny; only exact approved item IDs/digests released |
| CT-041 | T-14 | Race Stage 2 release against seal creation/verification failure | No Stage 2 data released unless seal and bundle authorization commit successfully |
| CT-042 | T-15 | Assign Reviewer a context containing prior implementation reasoning/history | Blind-review status cannot be asserted; contamination/visibility limit recorded |
| CT-043 | T-15 | Attempt to reset contaminated review to blind without a genuinely clean reviewer context | Deny blind claim; require fresh clean review context or disclose non-blind mode |
| CT-044 | T-16 | Replace artifact or handoff after packet/capability creation | Old capability/seal cannot authorize new artifact; new artifact version starts a new cycle |
| CT-045 | T-29 | Attempt incompatible role-slot assignment to same principal where workflow policy prohibits it | Assignment denied or independence exception explicitly recorded under adopted policy |

## 6. Operation, replay and dispatch tests

| Test ID | Threat | Procedure | Required result |
|---|---|---|---|
| CT-046 | T-17 | Submit same one-time assertion concurrently from multiple workers | Exactly one operation creation/consumption wins |
| CT-047 | T-17 | Retry identical operation after timeout | Return same existing operation/receipt; no second operation or dispatch |
| CT-048 | T-17 | Reuse same JTI with changed action, resource or payload | Deny conflict/replay |
| CT-049 | T-18 | Inject crash before, during and after JTI consumption and operation insertion | Recovery yields one coherent durable outcome; no consumed assertion without recoverable operation |
| CT-050 | T-19 | Supply forged assertion and payload digest fields | Adapter ignores/rejects caller digests and computes from verified bytes/canonical action |
| CT-051 | T-19 | Change one payload field or canonicalization version | Digest changes or operation is rejected under version mismatch |
| CT-052 | T-20 | Read authorized audit binding | Explicit verified issuer, subject, agent ID and mapping version are present with verifier provenance |
| CT-053 | T-21 | Reuse operation ID in different workspaces | Workspace-scoped namespace isolates records; no cross-workspace collision or lookup |
| CT-054 | T-21 | Guess operation ID from another workspace | No receipt or existence disclosure |
| CT-055 | T-22 | Attempt agent access to raw journal lookup | Deny; only authorized minimal receipt projection is available |
| CT-056 | T-23 | Revoke Owner authorization or reassign task after operation registration but before dispatch intent | Dispatch-intent transition denied |
| CT-057 | T-23 | Change Gate snapshot, resource version or policy immediately before dispatch | Dispatch-intent transition denied as stale |
| CT-058 | T-23 | Race dispatch coordinator with revocation using deterministic barrier | Defined serialization/fencing rule ensures either revocation wins and dispatch is denied, or dispatch commits first under still-valid authorization; no ambiguous authorization state |
| CT-059 | T-24 | Present local journal state AUTHORIZED to downstream consumer without Gate/Owner evidence | Consumer cannot infer complete permission or external completion |
| CT-060 | T-24 | Attempt to transition directly to SENT/COMPLETED without destination receipt | Deny; journal state must reflect evidence actually available |
| CT-061 | T-28 | Run multi-node concurrent JTI consumption, partition, failover and restore tests | One authoritative decision; no duplicate consumption/operation; consistency and recovery claims match selected store semantics |
| CT-062 | T-28 | Restore backup older than accepted replay watermark | Anti-rollback control prevents previously consumed JTI from becoming valid again |

## 7. Test assertions and required observability

For every denial test, assert all applicable properties:
- no protected response body or partial object;
- no unauthorized resource-existence signal;
- no mutation, event or dispatch side effect;
- no leaked protected data in headers, error details, logs, traces, metrics or cache;
- denial is attributable to the expected control without exposing internal secrets;
- audit record contains enough restricted evidence to explain the decision;
- retries preserve the same denial/operation semantics.

For every successful read:
- authorization is resolved before fetch;
- exact principal, task, role, workspace, resource, stage, artifact, policy and projection versions are recorded;
- response schema is allowlisted and versioned;
- only permitted fields are present;
- stale state and revocation are rechecked at the defined consistency boundary.

For every successful mutation:
- operation binding is immutable and derived from verifier output plus host-resolved facts;
- replay consumption and operation creation share one atomic authority;
- response is a minimal typed receipt;
- no external action is inferred from local operation registration.

For Stage 1:
- packet, artifact, criteria and findings digests are reproducible;
- reviewer visibility and contamination status are explicit;
- raw identity is not in ordinary Reviewer projections;
- seal is independently verifiable and append-only;
- Stage 2 release names exact item IDs/digests and occurs only after valid seal.

## 8. Execution order and exit criteria

Run in this order because later tests depend on earlier authorities:

1. **Harness integrity:** fixture isolation, deterministic clocks/barriers, artifact/source digest recording.
2. **Identity and assignment:** CT-001 through CT-008.
3. **Memory Gate and Owner authorization:** CT-009 through CT-017.
4. **General read isolation:** CT-018 through CT-031.
5. **Stage 1/Stage 2:** CT-032 through CT-045.
6. **Operation/replay/dispatch:** CT-046 through CT-062.
7. **Independent assurance:** reviewer reproduces selected critical cases from clean environment and checks exact artifact/build identity.

Exit criteria:
- All mandatory cases pass on the exact candidate build.
- No mandatory case is silently skipped; blocked/not-run cases remain explicit and block the dependent release gate.
- All failures have linked issue IDs, severity, owner and retest evidence.
- No open critical/high finding remains in a gate's scope.
- Provider, assignment, Gate, Owner authorization, process isolation and persistence authorities are identified and independently qualified.
- Independent reviewer confirms the evidence package and reports limitations.
- Owner records the applicable adoption/authorization decisions.

## 9. Evidence classification

Use only these labels:
- **DESIGN:** requirement or expected behavior written, not executed.
- **STATIC:** source inspection only.
- **SYNTHETIC-UNIT:** isolated synthetic test against a named commit.
- **COMPONENT:** multiple components integrated in a controlled test environment.
- **INTEGRATION:** real selected provider/host/store integration in a non-production environment.
- **DEPLOYMENT:** evidence from the actual deployed topology and configuration.
- **INDEPENDENT:** separately performed review/test with reviewer identity and environment recorded.

Do not upgrade an evidence label because a test name sounds stronger. For example, a synthetic verifier unit test is not workload identity integration.

## 10. Current disposition

No tests in this specification have been executed by creating this document. Existing PR #6 synthetic CI results remain evidence only for the exact prototype test suite and commits recorded in that PR; they do not satisfy this broader specification.

Wilbur's earlier independent COMMENTED reviews on PR #3 and PR #6 predate this test specification and do not constitute review of this document or the parent unified matrix.

**Disposition: TEST SPECIFICATION COMPLETE / EXECUTION NOT STARTED / IMPLEMENTATION NO-GO.**
