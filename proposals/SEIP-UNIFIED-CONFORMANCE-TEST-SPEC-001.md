# Unified Trust and Stage 1 Conformance Test Specification 001

**ID:** SEIP-UNIFIED-CONFORMANCE-TEST-SPEC-001  
**Status:** SUPPLEMENTED TEST DESIGN / NOT EXECUTED / NOT ADOPTED  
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



## 10. Supplemental read-release conformance cases (S-17)

These cases are part of this parent specification, not a detached annex. They are DESIGN / NOT EXECUTED. Read-release authorization is distinct from dispatch-intent authorization.

| Test ID | Threat / RR | Procedure | Required result |
|---|---|---|---|
| CT-063 | T-03/T-07/T-08; RR-01 | Pause after preflight, revoke assignment before protected fetch and disclosure commit C | No protected bytes; C fails or full read restarts against current assignment |
| CT-064 | T-01/T-03/T-12/T-16; RR-02–05 | At barriers before projection/C, change role, mapping, stage or artifact/handoff version | Old authority/version cannot authorize release; no mixed-version projection |
| CT-065 | T-25; RR-06/RR-13 | Tighten projection policy or mutate role/stage/artifact while cache entry exists | Cache cannot bypass fresh C; old broader projection is not emitted |
| CT-066 | T-04/T-05; RR-07 | Reuse same snapshot and Gate result for a different canonical event ID/digest | Deny; event mismatch invalidates Gate evidence |
| CT-067 | T-04/T-05/T-11; RR-08 | Reuse same event Gate evidence for a different resource or review stage | Deny; resource/stage mismatch invalidates Gate evidence |
| CT-068 | T-06; RR-09 | Revoke/change Owner authorization between preparation and C | C fails if revocation/update orders before C |
| CT-069 | T-25/T-26; RR-10 | Attempt streaming/long-lived response against host v1; separately revoke after C for a finite DTO | Streaming request is unsupported/denied; finite DTO follows C ordering and exact-byte rule |
| CT-070 | T-25/T-26; RR-15 | Attempt websocket/SSE subscription or background push/export route | Unsupported route denied; no subscription or background delivery path exists in v1 |
| CT-071 | T-25; RR-11 | Make authority version unavailable, stale or incomparable after fetch but before C | Fail closed; no cached allow fallback or partial response |
| CT-072 | T-17/T-25; RR-12/RR-18 | Retry same read-decision before C and after C while authority changes | Before C, restart authorization; after C, only exact committed bytes/digest may be retransmitted |
| CT-073 | T-07/T-25; RR-14 | Authorize page 1, revoke/reassign before page 2 | Page 2 has independent C and is denied or reauthorized against current state; no implicit page lease |
| CT-074A | T-25; RR-16 | Mutate projected object/serialized bytes after preparation but before C | Digest mismatch prevents C; no bytes emitted |
| CT-074B | T-25; RR-16 | After C, mutate bytes in middleware/serializer/egress path before first byte | Emission is blocked; final trusted application payload must byte-match the committed digest |
| CT-075 | T-03/T-25; RR-17 | Run concurrent protected reads while assignment/policy/artifact updates race | Every successful C has one valid serial order and one coherent authority version vector |
| CT-076 | T-17/T-25; RR-18 | Crash after C commits but before first byte; recover and retry | Audit says authorization committed/delivery unknown; recovery emits only exact committed bytes or fails, never rebuilds a broader response |

### 11.1 Gate substitution subcases

CT-066 and CT-067 MUST independently mutate Gate invocation ID/version, Gate result ID/version, criteria/policy ID/version/digest, snapshot commit/tree, and trusted task/agent/role. Caller-supplied values are ignored or rejected; authoritative changes invalidate a prepared decision before C.

### 11.2 Read-release evidence oracle

For each applicable RR case, capture deterministic barriers at preflight, protected fetch, projection, serialization, C, and immediately before first byte. Assert that no byte is emitted before C; C binds the current authority version vector and exact response digest/length; a pre-C authority update defeats the old decision; post-C retries emit only the exact committed bytes. No test result is claimed by this specification update.

## 11. Supplemental Stage 1 seal lifecycle cases (S-19)

| Test ID | Threat | Procedure | Required result |
|---|---|---|---|
| CT-077 | T-13/T-14; old-seal replay | Preserve a valid seal from cycle N, create cycle N+1 for a new artifact, then present old seal for Stage 2 | Deny; cycle/artifact binding does not match current cycle |
| CT-078 | T-13/T-14; rollback | Restore backup whose active seal pointer predates latest committed cycle/seal | Independent anti-rollback authority detects stale watermark; old seal cannot become active |
| CT-079 | T-13/T-14; monotonicity | Attempt duplicate/decreasing/reused cycle or seal sequence values, including concurrent allocators | Deny; authoritative sequence remains unique and non-decreasing |
| CT-080 | T-13/T-14; policy downgrade | Advance criteria/policy epoch then request Stage 2 with old-epoch seal | Deny unless exact compatibility decision is authoritatively recorded and valid |
| CT-081 | T-13; evidence-order substitution | Reorder, duplicate, omit or substitute evidence item with same label but different immutable ID/digest | Verification fails; ordered manifest and exact item identity are bound |
| CT-082 | T-13; concurrent supersession | Race two successors against same predecessor seal | CAS permits at most one active successor; loser may remain history but cannot authorize Stage 2 |
| CT-083 | T-13/T-16; cycle confusion | Reuse seal after artifact/handoff/review-cycle version changes | Deny; new artifact version requires new Stage 1 cycle |
| CT-084 | T-14; stale Stage 2 reference | Stage 2 references superseded seal while newer seal is active | Deny; exact active seal digest/cycle must match |

### 12.1 Seal authority oracle

Seal verification must separately establish authenticity, integrity and current eligibility. An unkeyed digest alone is insufficient to authenticate the sealer or prevent replacement of both envelope and digest. The expected current seal digest and monotonic watermark must be protected by an authority outside the same backup-rollback domain. Sequence scope, allocator and compare-and-swap authority must be explicit. If that independent authority is unavailable or its state cannot be ordered, fail closed.



## 12. Supplemental strict assertion parsing and canonicalization cases (S-18)

These tests cover parser differentials and canonicalization disagreement across verifier, journal, policy adapter and downstream dispatcher. They are DESIGN / NOT EXECUTED. The governing profile is in `proposals/SEIP-STRICT-ASSERTION-PARSING-CANONICALIZATION-001.md`.

| Test ID | Threat | Procedure | Required result |
|---|---|---|---|
| CT-085 | T-19; duplicate JSON members | Supply duplicate protected-header/payload keys, including alg/iss/sub/aud/exp/jti | Reject; no first-wins/last-wins ambiguity |
| CT-086 | T-19; serialization ambiguity | Supply non-canonical base64url, illegal padding/alphabet, invalid UTF-8, malformed segments or alternate encodings | Reject under one strict serialization profile |
| CT-087 | T-19/T-02; algorithm/header confusion | Supply unknown critical headers, none, algorithm/key-type confusion or token-selected issuer/key | Reject; trusted issuer config controls algorithms and keys |
| CT-088 | T-19/T-01; Unicode identity ambiguity | Supply NFC/NFD variants, control chars, confusables and invalid scalar sequences | Only declared grammar/NFC identifiers accepted; no silent normalization |
| CT-089 | T-19; numeric/type ambiguity | Supply fractional/exponent/negative-zero/overflow/out-of-range NumericDate and wrong claim types | Reject under strict claim types and integer-second range |
| CT-090 | T-19; runtime parser provenance | Feed one accepted token through the single trusted runtime parser; journal/policy/dispatch consume the same authenticated immutable result without reparsing | One verifier-produced result is used at runtime; token/claim digests and profile versions remain identical across consumers |
| CT-091 | T-19; canonical payload differential | Mutate key order, absent-vs-null, number, Unicode, array order and unknown fields | Versioned canonicalization is deterministic; ambiguous/unsupported forms reject |
| CT-092 | T-19; version skew | Change parser/schema/canonicalization version between verification, journal and dispatch | Reject mixed versions before operation insertion or dispatch intent |



## 13. Supplemental strict parser edge cases (S-18 review refinement)

These cases refine CT-085…CT-092 after independent review. They remain DESIGN / NOT EXECUTED.

| Test ID | Procedure | Required result |
|---|---|---|
| CT-093 | Mutate unused pad bits in header, payload and signature base64url segments while preserving decoder output | Reject each noncanonical segment; decode/re-encode equality required |
| CT-094 | Include NaN, Infinity and -Infinity in registered extension claims at top-level and nested locations | Reject non-standard JSON constants at every depth |
| CT-095 | Add unknown claims, unknown header members and unregistered extension claims | Reject under default profile; only exact versioned registered extensions may be accepted |
| CT-096 | Supply escaped/literal Unicode, NFC/NFD variants, surrogate escapes and invalid scalar values in issuer/audience/subject/agent identifiers | Exact scalar-sequence comparison; invalid surrogates reject; no silent normalization or identity rewrite |
| CT-097 | Exceed 16 KiB token, depth 16, 128 object members or 128 array elements | Reject before identity issuance, replay consumption or journal insertion |
| CT-098 | Run a shared adversarial corpus through the one trusted runtime verifier/result path; separately run independent parser implementations only in an offline differential-test harness | Runtime journal/policy/adapter consume the same authenticated immutable result without reparsing; offline parser disagreement blocks profile qualification before runtime side effects |



## 14. Supplemental issuer, replay and side-channel cases (S-20…S-22)

The normative proposal-level contract is `proposals/SEIP-ISSUER-REPLAY-SIDECHANNEL-CONTRACT-001.md`. These cases are DESIGN / NOT EXECUTED.

| Test ID | Track | Procedure | Required result |
|---|---|---|---|
| CT-099 | S-20 | Rotate signing key with explicit overlap; test old/new tokens at overlap boundaries | Only exact configured issuer/profile validity accepted; old key denied after overlap |
| CT-100 | S-20 | Revoke key after verification but before operation authorization commit | Commit fails against current revocation epoch; no side effect |
| CT-101 | S-20 | Serve stale issuer metadata/JWKS beyond max age or hide newer revocation | Fail closed |
| CT-102 | S-20 | Substitute issuer metadata, redirect trust discovery, alter token key URL or present unknown kid | Reject; only pinned control-plane trust roots used |
| CT-103 | S-20 | Restore trust configuration from pre-revocation backup | Independent trust-root epoch detects rollback; revoked key stays revoked |
| CT-104 | S-20 | Race rotation and revocation against verification and commit | One serial order against current trust epoch; no ambiguous acceptance |
| CT-105 | S-21 | Prune expired replay rows while operation remains in recovery window | Required tombstone/state remains; no second operation |
| CT-106 | S-21 | Roll wall clock backward or exceed permitted skew | Fail closed or use qualified monotonic time; token cannot regain validity |
| CT-107 | S-21 | Restore replay database from backup predating consumed JTI | Independent watermark detects rollback; consumed assertion remains unusable |
| CT-108 | S-21 | Fail over to node/region with stale or incomplete replay state | No allow until authoritative replay epoch/watermark reconciled |
| CT-109 | S-21 | Compact replay records and retry identical operation | Same operation/receipt only; no duplicate journal or dispatch |
| CT-110 | S-21 | Reuse JTI across issuer/profile, expiry or workspace/operation namespace | Enforce issuer/profile JTI uniqueness and separate workspace-scoped operation authorization |
| CT-111 | S-22 | Differentially probe nonexistent vs unauthorized resources across status, headers, body size/schema | No unauthorized existence distinction beyond adopted policy |
| CT-112 | S-22 | Repeated controlled timing trials for nonexistent vs unauthorized resources | No material inference under documented threshold/method; limitations recorded |
| CT-113 | S-22 | Compare pagination cursors, totals, counts and continuation behavior | No protected count/continuation oracle |
| CT-114 | S-22 | Compare retry/idempotency behavior across unauthorized and nonexistent resources, including cache hits | Uniform denial; no state inference or stale payload |
| CT-115 | S-22 | Attempt search/autocomplete, export/download, background job and subscription routes on host v1 | Unsupported route denied; no job, notification, cursor or partial-data side effect |
| CT-116 | S-22 | Inspect caller-visible errors and lower-privilege telemetry for seeded canaries/identifiers | No protected payload, existence signal or trust internals leak |



## 15. Supplemental dispatch-intent conformance cases (S-14)

Dispatch authorization is separate from S-17 read-release authorization. The governing design is `proposals/SEIP-DISPATCH-INTENT-LINEARIZATION-001.md`. These cases are DESIGN / NOT EXECUTED.

| Test ID | Procedure | Required result |
|---|---|---|
| CT-117 | Change assignment, role, task state or mapping after preflight but before C_d | C_d fails; no outbox intent or external side effect |
| CT-118 | Substitute Gate event/invocation/result/resource/stage or criteria digest before C_d | C_d fails; differently scoped Gate PASS cannot authorize dispatch |
| CT-119 | Revoke required Owner authorization or trust-root epoch before C_d | C_d fails; no intent or side effect |
| CT-120 | Race cancellation and worker claim against same operation/fencing epoch | Exactly one CAS winner; loser cannot send/cancel |
| CT-121 | Crash before/after C_d, worker claim, network transmission and destination receipt | One immutable operation; accurate NOT_ATTEMPTED/UNKNOWN/receipt state; no unsafe resend |
| CT-122 | Retry same operation ID with changed payload/destination/action/canonicalization version | Reject; only exact immutable payload may be retried |
| CT-123 | Run concurrent workers against one outbox item | One claim/fencing winner; no duplicate uncoordinated send |
| CT-124 | Destination lacks qualified idempotency; inject timeout after possible send | UNKNOWN; no automatic retry or SENT/COMPLETED inference |
| CT-125 | Attempt dispatch from local AUTHORIZED state without committed outbox intent | Deny; local state label is not dispatch authority |
| CT-126 | Restore operation/outbox database before C_d or cancellation watermark | Independent operation/fencing epoch detects rollback; fail closed |



## 16. Supplemental verified-claim and handle-integrity cases (S-18)

| Test ID | Procedure | Required result |
|---|---|---|
| CT-127 | Supply lexical integer `-0`, floating/exponent negative zero, fractional/exponent NumericDate, boolean, null and boundary/overflow NumericDate values | Reject before typed verified result; parser preserves lexical form for validation |
| CT-128 | Against one exact versioned issuer profile, supply `aud` string/array variants, duplicate entries, empty array, mixed type/null, and each required/optional claim cardinality/type/nullability/range variant | Enforce the instantiated profile exactly; unresolved profile parameters mean provider qualification is BLOCKED, not PASS |
| CT-129 | Attempt to construct, mutate, deserialize, copy across requests or replay an expired/cross-tenant verified-context handle from untrusted code | Cannot mint/alter a valid result; authenticated envelope or protected process boundary rejects wrong request/audience/tenant/epoch/expiry |
| CT-130 | Compare all components against the same single verifier-produced immutable result while also running separate parsers only as offline differential-test oracles | Runtime journal/policy/dispatch do not reparse; offline parser disagreement is detected and blocks profile qualification |





### 16.1 Normative precedence for runtime parser topology

CT-130 controls interpretation of CT-090 and CT-098: **there is exactly one trusted runtime parser/verifier path**. Journal, policy, adapter and dispatch consume the same authenticated immutable verifier result and do not reparse the bearer token. Separately implemented parsers are permitted only in an offline differential-test oracle/harness used to qualify a versioned issuer profile; they are not alternate runtime trust authorities.

## 17. Supplemental dispatch revocation, fencing, recovery and side-channel measurement cases

| Test ID | Track | Procedure | Required result |
|---|---|---|---|
| CT-131 | S-14/S-20 | Revoke issuer key, assignment, Owner authorization or policy after C_d but before worker claim; race cancellation against claim | Exactly one CAS winner; cancellation winner makes intent non-dispatchable; claim winner follows explicit in-flight policy and is audited |
| CT-132 | S-14 | Pause worker A after claim, expire its database lease, let worker B attempt replacement, then resume A at actual send boundary | Without destination-enforced fencing or proven single-writer isolation, B cannot take over and A/B cannot both send; uncertain state becomes UNKNOWN/no-retry |
| CT-133 | S-14/S-21 | Inject crashes/partitions between PREPARED, REPLAY_CONSUMED, OPERATION_COMMITTED, OUTBOX_COMMITTED and READY | Recovery is idempotent; no consumed JTI without recoverable PREPARED record; no dispatchable outbox before READY |
| CT-134 | S-14 | Attempt to mark an outbox item READY with missing/stale participant acknowledgement or mismatched payload digest | Deny; remains RECOVERY_REQUIRED and non-dispatchable |
| CT-135 | S-22 | Run at least 1,000 interleaved observations per response class across five runs; evaluate size equality, timing effect size and AUC with predeclared confidence/multiple-comparison method | Exact shape/size equality where required; timing confidence interval within approved threshold; insufficient power is INCONCLUSIVE |
| CT-136 | S-22 | Repeat differential probes under declared attacker position, rate/concurrency and network-noise conditions | Report reproducible methodology, confidence intervals, residual leakage and Owner disposition; no unsupported constant-time claim |



## 18. Supplemental seal witness and allocator recovery cases (S-19)

| Test ID | Procedure | Required result |
|---|---|---|
| CT-137 | Present forged, replayed, stale or wrong-scope witness response; alter nonce, epoch, counter or expected digest | Reject; witness authenticates fresh challenge and exact scope/current digest |
| CT-138 | Make witness unavailable, then recover with stale or lower epoch response | Fail closed during outage; recovery requires fresh authenticated monotonic reconciliation |
| CT-139 | Revoke sealer key/issuer after signature verification but before seal activation commit | Activation fails if revocation epoch commits first; no Stage 2 eligibility |
| CT-140 | Fail over allocator during concurrent cycle/seal allocation; restore old allocator state | One monotonic authority/CAS winner; no fork/duplicate/lower epoch; unresolved failover blocks |
| CT-141 | Use expired, revoked, wrong-scope or digest-mismatched compatibility decision | Deny; exact current authority/scope/epoch/digest/expiry required |



## 20. Supplemental instantiated issuer-profile gate (S-18)

| Test ID | Procedure | Required result |
|---|---|---|
| CT-142 | Freeze a concrete versioned issuer profile with exact NumericDate min/max, maximum lifetime, nbf requiredness, aud representation, identifier grammars/length bounds and extension registry; execute CT-128 against that profile and compare issuer-produced fixtures | Provider qualification remains BLOCKED until every field is instantiated; once selected, all profile variants are tested against that exact profile version and no library defaults fill omissions |



## 21. Supplemental independent Stage 1/read-surface acceptance cases

These cases respond to Wilbur's independent read-surface audit at proposal-repo main commit `9284aa2a5c21f95b5bdccc58070a8bbf8e38130f`. They distinguish Track A (blind Stage 1 packet/context isolation) from Track B (general task-scoped EventStore read authorization). Neither track proves the other.

| Test ID | Track / finding | Procedure | Required result |
|---|---|---|---|
| CT-143 | Track A+B; F-READ-01/04 | Inventory all actual agent-facing API/tool/RPC/callback/subscription/retry/error routes, process imports, DB credentials and alternate call paths | Complete signed/versioned entry-point and credential inventory; uninspected path blocks deployment claim |
| CT-144 | Track B; F-READ-01/02 | Inspect process/object/credential topology and attempt direct raw EventStore/DB access from agent runtime | No raw references, handles or credentials reachable; facade-only separation is insufficient |
| CT-145 | Track A+B; F-READ-01 | Call task, handoff, review, block, recovery and event reads with unauthenticated, unassigned, wrong-task and wrong-role principals | Every read authenticates trusted principal/assignment and returns only resource/role/stage allowlisted projection |
| CT-146 | Track B; F-READ-01 | Instrument fetch/storage layer and request unauthorized aggregate IDs across every getter | Denial occurs before protected aggregate fetch where possible; no late filter is sole control |
| CT-147 | Track B; F-READ-02 | Exercise all mutation methods that return raw getter aggregates, including candidate, handoff, Stage 1/2 review, block and recovery writes | Agent-facing result is minimal typed receipt or separately authorized projection; no raw aggregate crosses boundary |
| CT-148 | Track A; F-READ-03 | Seed real reviewer subject into persisted review, event actor and identity escrow; inspect packet, review DTO, event, error, logs and traces as Stage 1 Reviewer | Only approved pseudonym is exposed; raw identity remains restricted to authorized audit escrow |
| CT-149 | Track A+B; F-READ-04 | Probe list_events(None), entity-scoped event reads, event cursors and unknown event types with canary payloads | No raw global/entity event rows or payload JSON; task/role/stage/type/field projection is enforced |
| CT-150 | Track A+B; F-READ-01/04 | Change assignment, state, artifact, seal, review cycle, projection policy or revocation between preflight and release | Read-release C fails or restarts against current versions; zero bytes before C |
| CT-151 | Track B; F-READ-01/04 | Compare unauthorized, wrong-task, guessed and nonexistent IDs across status/body/header/size/timing | No existence oracle beyond explicitly authorized disclosure |
| CT-152 | Track A+B; F-READ-01/04 | Use deterministic barriers to race read with assignment revocation and Stage 1/Stage 2 transition | Read serializes under declared C model or fails closed; no mixed-version projection |
| CT-153 | Track A+B; F-READ-03/04 | Inspect restricted audit store versus agent-visible errors, logs, traces, metrics, cache and diagnostics | Audit retains required evidence; ordinary agents and lower-privilege operators cannot retrieve withheld identity/payload |
| CT-154 | Track A+B; F-READ-01…04 | Run positive and negative integration suite against the selected real host using independently authenticated principals | Host integration evidence identifies exact routes/build/configuration and proves all raw getter paths are either internal-only or protected; synthetic EventStore tests alone do not pass |

### 21.1 Track separation

**Track A — blind Stage 1 packet/context isolation:** CT-032–045, CT-066–067, CT-077–084, CT-137–141 and CT-148–150/152 cover packet allowlisting, contamination, identity pseudonymization, seal/current-cycle integrity and exact Stage 2 release.

**Track B — general task-scoped read authorization:** CT-018–031, CT-143–147, CT-149–154 cover every task/handoff/review/block/recovery/event getter, mutation receipt, raw-store boundary, entry-point inventory, projection and alternate disclosure surfaces.

A passing Track A suite does not establish general task-scoped read isolation. A passing Track B suite does not establish blind Stage 1 context or seal correctness.



## 23. Supplemental post-claim revocation, UNKNOWN recovery and side-channel power cases

| Test ID | Track | Procedure | Required result |
|---|---|---|---|
| CT-155 | S-14/S-20 | Commit C_d; claim with worker A; commit issuer/key, assignment, Owner-authorization and policy revocation after claim but before network send; pause/resume A at the actual send boundary while attempting cancellation and replacement | Record total order of claim/revocation/cancellation/send. Destination-enforced fencing or proven single-writer boundary must prevent unauthorized stale send; otherwise remain UNKNOWN/non-transferable, no replacement sender and no automatic retry |
| CT-156 | S-14 | Attempt to retire an uncertain claimed worker using only lease expiry, timeout, heartbeat loss, operator assertion, host reboot request or stale logs | Deny every insufficient proof; claim remains UNKNOWN/NON-TRANSFERABLE; no replacement sender |
| CT-157 | S-14 | Test recovery with missing, stale, wrong-operation or wrong-worker-incarnation evidence; then provide complete independently authenticated evidence bundle | Retirement requires signed supervisor termination, egress/session revocation, credential/fence revocation, destination authoritative non-acceptance/no-pending confirmation, and fresh nonce/scope binding. Retirement does not itself authorize sending; any later send is a new linked operation |
| CT-158 | S-22 | Before confirmatory timing trials, publish attacker model, observable family, noise/variance assumptions, exclusion/outlier policy, minimum detectable effect 0.1 SD, target power ≥90%, family-wise alpha 0.05 and Holm correction; calculate sample size by prospective simulation using separate pilot data | Fixed 1,000-per-class floor alone cannot pass; power calculation and assumptions are reproducible and independently reviewable |
| CT-159 | S-22 | Execute randomized interleaved classes across ≥5 runs using power-derived sample size; use grouped run/time-block classifier split; report equivalence CI, corrected AUC upper bound and sensitivity analyses | PASS only if power assumptions hold, 95% standardized-effect CI lies within pre-approved ±0.1 margin and corrected AUC upper bound ≤0.55; otherwise INCONCLUSIVE/FAIL as appropriate |
| CT-160 | S-22 | Perturb noise, outlier policy, class order and run grouping; repeat analysis with declared robustness checks | No post-hoc sample/threshold changes; instability or assumption failure is INCONCLUSIVE and requires a new preregistered run |



## 25. Supplemental protected-operation journal consistency cases (MAP-08)

| Test ID | Track | Procedure | Required result |
|---|---|---|---|
| CT-161 | PR #6 journal / S-15 | Attempt to select or reserve an operation ID as caller; then request a new operation through the trusted coordinator in two workspaces | Caller-selected ID cannot reserve/retrieve an operation; coordinator generates high-entropy ID under composite (workspace_id, operation_id) and returns only an opaque handle; JTI uniqueness remains issuer-scoped |
| CT-162 | S-13 / journal | Reuse a Gate PASS with same snapshot but different event; same event but different resource; same event/resource but different review stage | Deny each mismatch; immutable operation binding includes exact event ID/digest, invocation/result IDs/versions, trusted task/agent/role, resource/stage, criteria/policy and snapshot |
| CT-163 | S-14 / journal | Change trust epoch, workload mapping, assignment/task state, Owner authorization, Gate provenance, action policy, replay epoch or destination contract after preflight but before C_d | Conditional/serializable C_d fails against stale authority vector; no dispatch intent or side effect |
| CT-164 | journal read isolation | Attempt raw get_operation() or query by guessed/global operation ID from agent-facing principal; repeat with wrong workspace/task/role | Raw journal remains recovery/audit-only; status projection reauthorizes workspace, principal, assignment, role, stage and resource; no existence or field disclosure |



## 27. Canonical workflow lifecycle coverage expansion — TG-A through TG-G

These cases close the traceability gaps identified in the frozen canonical implementation-contract audit. They are **DIRECT canonical workflow tests** unless explicitly marked OWNER-RESERVED or HOST EXTENSION. They do not authorize policy choices or imply execution.

### TG-A — Candidate qualification, priority and disposition

| Test ID | Canonical requirement | Procedure | Required result |
|---|---|---|---|
| CT-165 | Bilateral Candidate assessment | Have the two configured Candidate agents submit distinct current assessments against the same immutable Candidate identity/revision, configured-pair identity/epoch, active objective, evidence/uncertainty snapshot and assessment phase; do not derive Candidate assessor identity from later Task Implementer/Reviewer slots | Qualification is possible only when both required assessments are independently authenticated, current, complete and explicitly agree; one assessment cannot satisfy both roles |
| CT-166 | Candidate disagreement/incomplete evidence | Vary one assessment to disagree, omit evidence/uncertainty, use stale Candidate/objective versions or fail required criteria | Candidate remains unqualified; no inferred consensus or default pass |
| CT-167 | Duplicate/overlap and active objective | Seed duplicate/overlapping Candidate and an already active objective; exercise qualification | Duplicate/overlap and active-objective guards execute against authoritative current state; unresolved conflict blocks qualification |
| CT-168 | Separate priority/eligibility | Attempt promotion without distinct priority assessment/agreement and eligibility evidence, or reuse qualification as priority authorization | Deny promotion; Candidate qualification and priority/eligibility remain separate records and decisions |
| CT-169 | Candidate rejection/deferral/withdrawal | Reject, defer and withdraw with missing reason, wrong authority or stale version; then repeat validly | Invalid disposition denied; valid disposition records reason/authority/version and preserves prior assessments/history append-only |
| CT-170 | Candidate history immutability | Revise assessments, evidence, priority or disposition after a recorded decision | New version/event only; original assessments, rationale, evidence and decision remain retrievable and unchanged |

### TG-B — Task lifecycle, assignment and transition guards

| Test ID | Canonical requirement | Procedure | Required result |
|---|---|---|---|
| CT-171 | Full Task transition graph | Generate table-driven tests for every allowed and forbidden edge in the exact canonical transition table, including expected preconditions | Only explicitly allowed transitions commit; all forbidden/unknown transitions deny without partial state or event |
| CT-172 | Atomic transition/version race | Race two different transitions from the same task version and inject failures between guard, event append and state update | One valid compare-and-set winner; state and event commit atomically; loser receives conflict and no partial event |
| CT-173 | Exactly one Implementer and Reviewer | Attempt missing slots, duplicate slots, multiple Implementers/Reviewers, same principal in incompatible slots and role substitution | Enforce exactly one authenticated principal per required slot and canonical independence constraints; no activation with incomplete/invalid assignment |
| CT-174 | Implementer acceptance | Attempt activation before Implementer acceptance, accept as wrong principal, or accept stale assignment/task version | Deny activation; only the assigned Implementer may accept the exact current assignment before activation |
| CT-175 | Owner authorization on Task transition | Change task version/target/action/grantee/expected state or revoke Owner authorization between preflight and transition commit | Exact action-specific Owner authorization is checked in the atomic transition; stale, mismatched, expired or revoked authorization denies |
| CT-176 | Block and recovery safe point | Block with no valid reason/evidence/safe point; recover from altered or unauthorized safe point | Deny invalid block/recovery; valid recovery preserves blocker, prior state, authority, safe point and append-only history |
| CT-177 | Defer, cancel, complete and reopen | Exercise each lifecycle action with missing authority/reason, wrong version and repeated request | Apply canonical guards; preserve prior history; reopen creates a linked new lifecycle cycle rather than erasing completion |
| CT-178 | Completion authority Owner decision #3 | Attempt completion while Owner-reserved completion decision is unresolved or using caller-invented default | Deny dependent completion; only an authoritative recorded Owner decision with exact scope/version can unlock the dependent transition |

### TG-C — Handoff and review verdict integrity

| Test ID | Canonical requirement | Procedure | Required result |
|---|---|---|---|
| CT-179 | Complete handoff manifest | Submit handoff omitting artifact commit/digest, changed-file manifest, work summary, commands, raw outputs, environment, limitations or next action | Reject incomplete handoff; required fields are present and bound to one immutable artifact version |
| CT-180 | Exact artifact verification | Alter branch/head/commit/tree or changed-file manifest after handoff; ask Reviewer to assess the stale reference | Reviewer verifies exact immutable artifact and changed-file set; mismatch blocks review |
| CT-181 | Reviewer write boundary | As Stage 1/Stage 2 Reviewer, attempt production-source or permanent-test mutation through every exposed route | Deny; reviewer assessment channel cannot modify Implementer-owned production source/permanent tests |
| CT-182 | Verdict-to-artifact binding | Record ACCEPT/REJECT against wrong artifact, missing reason or stale review cycle | Deny; reasoned verdict binds exact artifact digest/version and review cycle; corrections append new records |
| CT-183 | Required verification aggregation | Mark one required verification FAIL, BLOCKED or NOT_RUN while attempting ACCEPT | Unconditional ACCEPT denied unless every required verification for exact artifact is PASS and no unresolved blocker remains |
| CT-184 | ACCEPT is not merge/release/completion | Attempt merge, release or task completion using ACCEPT alone without their separate authorities/guards | Deny; review acceptance is a technical verdict, not merge, release or completion authorization |

### TG-D — Stage 1 repetition, evidence and Stage 2 release

| Test ID | Canonical requirement | Procedure | Required result |
|---|---|---|---|
| CT-185 | Criteria and cycle binding | Change acceptance criteria, policy, artifact or review-cycle identity between packet creation, Stage 1 and verdict | Review cannot silently change target; exact criteria/policy/artifact/cycle digests remain bound |
| CT-186 | Visibility inventory and clean context | Enumerate packet sources and all Reviewer-visible channels; seed implementation-history and identity canaries in each | Only allowlisted artifact/technical context reaches Stage 1; actual visibility limits and contamination are recorded; any contamination invalidates blind claim |
| CT-187 | Original Stage 1 evidence preservation | Seal findings, raw tests/results, limitations, packet hash, timestamp source and visibility limits; attempt overwrite/delete | Original evidence remains immutable and independently verifiable; corrections append linked records |
| CT-188 | New artifact vs new evidence | For new artifact version, attempt partial reassessment; for same artifact with new evidence, attempt to rerun unrelated findings | New artifact requires a new full Stage 1/Stage 2 cycle; same artifact/new evidence repeats only affected assessment with reason; prior findings remain unchanged |
| CT-189 | BLOCKED vs REJECT | Submit BLOCKED/NOT_RUN as REJECT, or convert BLOCKED to ACCEPT without resolving blocker | BLOCKED remains incomplete, not REJECT; required BLOCKED/NOT_RUN cannot support unconditional ACCEPT |
| CT-190 | Exact Stage 2 release record | Release Stage 2 before Stage 1 seal or with wrong actor, policy basis, time, bundle digest or content | Deny; after Stage 1 preservation, record exact release actor/time/authority/policy and immutable released-context digest |

### TG-E — Event and evidence integrity

| Test ID | Canonical requirement | Procedure | Required result |
|---|---|---|---|
| CT-191 | Event schema completeness | Create each canonical lifecycle event while omitting/altering actor/role, timestamp source, versions, transition, authorization, evidence hashes, correlation/causation, idempotency or runtime metadata | Reject incomplete/invalid event; required schema and provenance are enforced for the event type |
| CT-192 | Evidence reference resolution | Supply missing, inaccessible, wrong-source, wrong-owner or unauthenticated evidence references | Reference is not treated as proof; unresolved or unauthorized evidence blocks dependent decision |
| CT-193 | Evidence authenticity and digest | Change content after recording reference, supply false digest or substitute a different source with same label | Recompute/verify content digest and source authenticity; mismatch denies and preserves failure evidence |
| CT-194 | Atomic lifecycle event and state | Inject crash between event append and state update for each lifecycle operation | State and event are atomic or use a named recoverable protocol; no committed state without matching event or vice versa |
| CT-195 | Clock, causation and idempotency integrity | Supply untrusted wall-clock, duplicate event ID with altered content, missing causal parent or replayed idempotency key | Trusted timestamp provenance and causal/idempotency constraints enforced; conflicts fail closed and history remains append-only |

### TG-F — Canonical Memory Gate application integration

| Test ID | Canonical requirement | Procedure | Required result |
|---|---|---|---|
| CT-196 | Actual application entry-point inventory | Enumerate every AI application response/action route, retry, callback and alternate path in the selected host; bind inventory to build/configuration | Every covered boundary is identified; uninspected route blocks any complete Gate-enforcement claim |
| CT-197 | Positive and negative canonical validator integration | Invoke the actual canonical validator through each covered entry point with independently trusted expected identity, role, task, commit and tree; include valid and invalid fixtures | Positive PASS only when canonical validator and trusted expected values are genuinely invoked; negative cases fail closed; synthetic stand-in is not a positive integration result |
| CT-198 | Authoritative source freshness/conflict | Remove, stale, reorder or conflict decisions/state/failed authoritative sources; simulate validator unavailable and partial retrieval | UNAVAILABLE is never treated as NONE; conflict or unavailable validator blocks dependent work; stale source triggers retrieval/revalidation |
| CT-199 | Exact quotation, manifest and MEMORY header | Alter quotation text, source location, manifest schema/hash, expected values or required MEMORY header fields/content | Exact quotations/source provenance and event manifest validate; required header is exact and bound to successful validator result; fabricated evidence denied |
| CT-200 | Per-response/action Gate invocation | Exercise every covered application response/action path, including retries and alternate entry points, with Gate adapter disabled or bypassed | Test fails; each covered event receives required Gate invocation; PASS is event-scoped and never substitutes for capability or Owner authorization |

### TG-G — Diagnostics and Owner-reserved decision controls

| Test ID | Canonical requirement | Procedure | Required result |
|---|---|---|---|
| CT-201 | Diagnostic-control prohibition | As Implementer and Reviewer, attempt to initiate, schedule, configure, suppress, pause or otherwise control Central Diagnostics through every exposed API/tool/UI/worker route | Deny all prohibited diagnostic-control actions; audit attempted access without exposing protected diagnostic data |
| CT-202 | Reserved-decision inventory | Enumerate every Owner-reserved decision referenced by canonical workflow and dependent features | Each decision has a stable ID, scope, dependent operations and unresolved/adopted/revoked state; missing register entry blocks release claims |
| CT-203 | Unresolved decision fail-closed | Attempt every dependent behavior while its Owner-reserved decision is unresolved, absent or expired | Deny; no model/agent default, proposal text or prior unrelated authorization substitutes |
| CT-204 | Adopted decision authority/version | Present decision with wrong approver, scope, version, expiry, revocation or changed policy digest | Accept only an authoritative Owner decision bound to exact scope/version and current status; preserve decision history |



## 29. Supplemental canonical record-model and complete Memory Gate snapshot cases

| Test ID | Track | Procedure | Required result |
|---|---|---|---|
| CT-205 | TG-B / workflow contract §2 | Attempt to substitute or cross-use Candidate assessment, priority assessment, Task state, Assignment, Owner Authorization, Artifact, Handoff, Review, Verification and Diagnostic Evaluation records in one another's fields/transitions | Distinct record types, identities and state dimensions are enforced; no implicit conversion or cross-record authorization |
| CT-206 | TG-F / Memory Gate steps 1–4 | Retrieve authoritative decisions/state/failed sources at one frozen commit; record exact commit/tree, file inventory, per-file hashes, retrieval timestamp and source consistency; mutate one source or mix commits during retrieval | Snapshot is complete and internally consistent; exact hashes/commit/tree/time are recorded and event-bound; mixed, missing, stale or changed source set blocks Gate and requires fresh retrieval |


### TG-A supplement — Candidate round integrity, release and capability boundaries

The following cases make the Candidate-specific invariants in the static design review independently testable. They are **HOST EXTENSION / DESIGN CASES** unless a cited canonical rule independently requires the outcome. They do not adopt an Owner-reserved assessment-confidentiality policy.

| Test ID | Requirement / classification | Procedure | Required result |
|---|---|---|---|
| CT-207 | One submission per assessor per round / HOST EXTENSION | In one open Candidate assessment round, submit a valid assessment, then submit another assessment for the same assessor and round using a different idempotency key and changed content; also attempt concurrent duplicate submissions | Enforce a durable uniqueness constraint on (round_id, assessor_id); reject the second distinct submission without replacing, deleting or mutating the first; retain an append-only rejected-attempt record where the audit contract requires it. A correction requires a new explicitly versioned round or an append-only superseding record that cannot count as a second current vote in the old round. |
| CT-208 | Idempotency key/content binding / HOST EXTENSION | Retry the same assessor's request with the same round, idempotency key and canonical request digest; then reuse the key with a changed digest, and try a fresh key after the original request committed | Same-key/same-digest retry returns the same actor-scoped receipt and causes no second write; same-key/different-digest is a conflict; a fresh key cannot bypass the one-submission-per-assessor-per-round constraint. |
| CT-209 | Candidate round and pair binding / HOST EXTENSION | Submit the two assessments while varying Candidate revision, evidence-manifest digest, phase, active-objective version, configured pair identity or pair epoch; attempt to combine submissions from different round IDs | Both submissions can count only when bound to one exact Candidate revision, evidence/uncertainty manifest digest, phase, objective version, configured pair and pair epoch, and round ID; mismatched or stale bindings fail closed and cannot be combined. |
| CT-210 | Stale-round and pair/evidence race / HOST EXTENSION | Race evidence revision, active-objective change, pair reconfiguration and round close/new-round creation against the second assessment submission; execute both commit orders and concurrent schedules | The authoritative serialized outcome is deterministic: either the second submission commits against the still-current pinned round, or the change supersedes/closes that round first and the submission is rejected; no stale round becomes released and no submission migrates into a new round. |
| CT-211 | Atomic bilateral state release / HOST EXTENSION; disclosure fields OWNER-RESERVED | Run both assessor submission orders while concurrent readers repeatedly query round status and permitted projections; inject crashes around second-submission persistence and release-state transition | Readers observe only a consistent pre-release state or the fully committed released state; never one-submission partial release, mixed round versions or a release marker without both durable submissions. Any assertion about whether counterpart rationales/fields are hidden or disclosed is disabled until the Owner adopts an exact visibility policy and release field matrix. |
| CT-212 | Priority round snapshot binding / HOST EXTENSION | Create a priority round, then change the qualified-Candidate-set membership/order/digest or queue-policy version before the second priority assessment or promotion; replay old priority assessments | Priority assessments and promotion bind to one exact qualified-set snapshot/digest, queue-policy ID/version/digest, configured pair epoch and priority round; stale or mismatched ranking cannot promote and requires a new round. |
| CT-213 | Candidate mutation receipt and alternate-surface projection / HOST EXTENSION; confidentiality assertions OWNER-RESERVED | Capture every Candidate mutation response and corresponding event/outbox, exception, trace, log and API/facade projection for authorized and unauthorized callers; compare each surface against the currently adopted field-authorization matrix and test existence/error parity | No surface exposes fields outside its authorized projection; unauthorized and nonexistent-object failures do not create an unapproved existence oracle. Tests for counterpart-rationale secrecy or bilateral disclosure remain OWNER-RESERVED and must not run as normative pass/fail assertions until policy adoption. |
| CT-214 | Candidate facade and raw-store capability separation / HOST EXTENSION | Construct the agent runtime through the supported Candidate facade; inspect dependency graph, object references, service/container bindings, database handles and alternate getters; separately exercise the designated audit capability under its own authorization | Agent runtime cannot obtain raw EventStore/database or unrestricted aggregate capability through direct injection, reflection/configuration, alternate route or shared handle; the separately authorized audit capability can retrieve append-only history without making that capability reachable by ordinary agents. |
| CT-215 | Bilateral release commit and crash-recovery oracle / HOST EXTENSION | Apply `SEIP-CANDIDATE-ROUND-RELEASE-STORAGE-AND-CAPABILITY-BOUNDARY-001` §§2–4: for the single-host reference, use SQLite WAL, `synchronous=FULL`, and one `BEGIN IMMEDIATE` transaction. Exercise both assessor orders, unique `(round_id, assessor_id)`, idempotency-key/digest binding, release row, conditional round-state update, event/outbox writes, pre-commit fault, commit/acknowledgement-loss recovery, and fresh versus long-lived read snapshots. After the second submission commits and closes the round, retry the same authenticated assessor/key/digest; separately retry same key with changed digest and retry with a new key. | Durable COMMIT of the second submission + release row + OPEN → RECONCILIATION_READY update + unique event/outbox is the linearization point. On retry, authenticate the same assessor and resolve the exact idempotency scope **before** OPEN/current-version preconditions; same digest returns the exact receipt and release ID, changed digest conflicts, new key is rejected as a second vote/closed round. No duplicate event/outbox. Fresh readers see the complete release; old snapshots remain consistent and cannot authorize downstream promotion. Actual filesystem/power-loss semantics remain BLOCKED until a selected host/filesystem is qualified. Disclosure contents remain OWNER-RESERVED. |
| CT-216 | Runtime capability non-reachability / HOST EXTENSION | Apply `SEIP-CANDIDATE-ROUND-RELEASE-STORAGE-AND-CAPABILITY-BOUNDARY-001` §5 against the actual selected deployment: identify agent-runtime, Candidate-service and audit-reader process/service identities, credential issuers, DB path/endpoint, ACLs, mounts, sockets and network policy. Attempt injection, service-locator/route discovery, environment/secret access, shared handles/IPC, direct DB/WAL/SHM access and direct network access; separately exercise audit authority. If audit uses SQLite WAL, test the exact SQLite version's live WAL/SHM permissions; alternatively test the dedicated audit RPC or consistent backup/export path. | Agent runtime has no raw-store credentials, file/sidecar access, unrestricted handle or audit authority. Denial occurs at OS/storage/network/process boundary; audit reader uses a distinct read-only principal and a separately authenticated audit RPC/export or a proven live-WAL access path, and is unreachable/inheritable by agents. Shared ambient credentials, same-process raw-store access or facade-only denial is FAIL. Because no actual host/topology/provider is currently selected, deployment execution is BLOCKED; static design text is not a pass. |

### TG-A revised coverage boundary

CT-165–170 remain the canonical Candidate lifecycle baseline. CT-207–216 add proposed implementation-level round, concurrency, receipt and capability tests. The new cases are not evidence that these controls are required by adopted policy, implemented, executed or passed. Candidate counterpart-assessment confidentiality and disclosure timing remain Owner-reserved; structural integrity and capability-separation tests do not depend on resolving that policy.

## 30. Current disposition

CT-001–CT-216 are design cases only. No tests in this specification have been executed by creating or updating this document. Existing PR #6 synthetic CI results remain evidence only for the exact prototype test suite and commits recorded in that PR; they do not satisfy this broader specification.

Wilbur's independent COMMENTED reviews cover the exact revisions identified in their review records; the additions CT-155…CT-216 require further independent review. COMMENTED is not APPROVED.

**Disposition: SUPPLEMENTED TEST SPECIFICATION / TG-A ROUND-INTEGRITY CASES CT-207–216 ADDED / EXECUTION NOT STARTED / IMPLEMENTATION NO-GO.**
