# S-17 Read-Release Consistency, Gate Provenance and RR Traceability Addendum 001

**ID:** SEIP-S17-READ-RELEASE-RESOLUTION-001  
**Status:** DESIGN ADDENDUM / NOT ADOPTED / TESTS NOT EXECUTED  
**Applies to:** `SEIP-STAGE1-HOST-READ-PROJECTION-001.md`, `SEIP-UNIFIED-CONFORMANCE-TEST-SPEC-001.md`, `SEIP-UNIFIED-THREAT-MODEL-CONFORMANCE-001.md`  
**Independent inputs:** Wilbur's RR-01…RR-18 matrix and audit of the 62-case test specification  
**Scope:** SEI-perposal only; canonical SEI and adjacent repositories unchanged  
**Disposition:** S-17 design response prepared; independent acceptance pending; implementation NO-GO

## 1. Response to independent review

This addendum responds to Wilbur's S-17A, S-17B and S-17C findings. It is a proposal-level contract amendment. It does not establish that a host, transaction authority, Gate adapter or release endpoint exists.

The selected model is **linearizable read release**. The proposal does not select a bounded revocation lease. A lease would introduce a policy choice about tolerated revocation delay and in-flight disclosure that is not currently approved. If the chosen host cannot provide the specified linearization point across all relevant authorities, it must deny the read rather than silently downgrade to a lease.

## 2. Normative amendment to host contract §3.1: event-scoped Memory Gate provenance

Where canonical Memory Gate applies to a protected response/read, the capability request and immutable read-decision binding MUST carry the exact event-scoped Gate provenance below. These are host trust/audit bindings; they do not redefine canonical workflow semantics.

### 2.1 Required binding fields

- `gate_event_id`: immutable canonical response/action event identifier.
- `gate_event_digest`: digest of the exact canonical event envelope/manifest covered by this Gate invocation.
- `gate_invocation_id` and `gate_invocation_version`: identify the exact validator invocation and its versioned adapter/configuration.
- `gate_result_id` and `gate_result_version`: identify the exact result record.
- `gate_status`: exact validator outcome; only the required valid PASS is eligible where policy requires PASS.
- `gate_task_id`, `gate_agent_id`, `gate_role`: trusted expected values used for the invocation.
- `gate_resource_id` and `gate_stage`: exact resource and review stage covered by this read.
- `gate_criteria_id`, `gate_criteria_version`, `gate_criteria_digest`: criteria/policy that governed validation.
- `gate_snapshot_commit` and `gate_snapshot_tree`: exact authoritative snapshot validated.
- `gate_adapter_version` and `gate_validator_version`: exact integration and canonical validator versions.

All fields are resolved or verified by the trusted host/adapter. Caller-supplied copies are requests only and cannot become trusted expected values. The immutable read-decision record stores the verified values and provenance.

### 2.2 Non-reuse rule

A Gate PASS is not a reusable blanket credential. A read MUST be denied if any covered binding differs, including:
- same snapshot but different event ID or event digest;
- same event but different task, agent, role, resource or review stage;
- substituted invocation or result ID/version;
- changed criteria/policy ID, version or digest;
- changed authoritative snapshot commit/tree;
- missing or unverifiable provenance.

A Gate result for one event/resource/stage cannot authorize another event/resource/stage merely because the underlying snapshot is identical.

## 3. Normative amendment to host contract §4: linearizable read-release algorithm

The existing sequential phrase “recheck immediately before release” is insufficient on its own. This section supersedes that phrase and defines the read-release transaction.

### 3.1 Protected response preparation

For each protected read:

1. Authenticate workload and resolve stable agent principal and mapping version.
2. Resolve authoritative task assignment/version and task role.
3. Resolve workspace, resource, artifact/handoff/review-cycle version, review stage, workflow state and projection-policy version.
4. If Memory Gate applies, validate and bind the exact event-scoped provenance in §2.
5. Resolve applicable action-specific Owner authorization and revocation epoch.
6. Fetch the minimum required data into a trusted, bounded response buffer. No bytes or partial payload leave the trusted boundary.
7. Apply the versioned allowlist projection.
8. Serialize the complete response exactly once using a pinned serializer/canonicalization version. Compute the digest over the exact bytes that would be emitted.
9. Construct an immutable read-decision record binding: principal/issuer/subject/agent/mapping version; task/assignment/role; workspace/resource; artifact/handoff/review cycle/stage; workflow state; projection and policy versions; event-scoped Gate fields; Owner authorization/revocation epoch where applicable; request/read-decision IDs; serializer version; exact serialized response digest and byte length.

### 3.2 Disclosure commit C

Before any response byte is emitted, the trusted coordinator MUST commit a conditional/serializable release decision against the same authoritative consistency domain or an equivalent atomic version-vector/CAS protocol.

The commit MUST verify that every mutable authority value used in preparation still matches the current authoritative value, including at minimum:
- workload-to-agent mapping version and trust/revocation epoch;
- assignment record/version and task role;
- task/workflow state version;
- workspace/resource authorization state;
- artifact, handoff and review-cycle version/digest;
- review stage and Stage 1 seal/Stage 2 release state where applicable;
- projection/policy version;
- Gate event/invocation/result/criteria provenance and snapshot binding;
- Owner authorization version/revocation epoch where applicable.

The commit persists the immutable read-decision record and exact response digest. **C is the linearization point for disclosure authorization. No response bytes may be emitted before C commits successfully.** If any comparison fails, discard the prepared bytes and deny or restart the entire read against fresh authority. A sequential check followed by unprotected fetch/serialization is not sufficient.

If the relevant authorities cannot participate in one serializable transaction or an equivalent conditional commit with a well-defined total order, the host MUST fail closed. It must not claim linearizable release.

### 3.3 Post-commit emission and revocation semantics

- After C commits, the host may emit only the exact byte sequence whose digest and byte length are bound by the committed read decision.
- Serializer, middleware, compression, templating or response filters MUST NOT mutate the authorized payload after C. If transport encoding changes bytes, the digest boundary must be explicitly defined at the last trusted application layer before transport and the emitted application payload must match it.
- A revocation/reassignment committed before C causes C to fail.
- A revocation/reassignment committed after C is ordered after that disclosure authorization. It cannot recall bytes already emitted and does not retroactively invalidate the already committed exact response. The audit record must preserve this ordering.
- A retry after C may retransmit only the identical committed bytes under the same read-decision ID/digest. It cannot fetch new data or broaden the projection. A retry before C must restart authorization and preparation.
- A crash after C but before emission leaves a committed disclosure authorization with delivery status unknown. Recovery may retransmit only the same immutable bytes/digest; it must not reconstruct a different response under the old decision. Delivery receipt is separate from authorization commit.
- The host makes no claim that network delivery or client receipt is exactly-once.

### 3.4 Channel scope for this host version

The proposed API is finite request/response DTOs. The following channels are **not part of this host v1 surface** and MUST be absent, not merely hidden in a client:
- server-sent events or websocket subscriptions;
- long-lived streaming responses;
- background export/download jobs;
- asynchronous push delivery.

A request to an unimplemented channel is denied as unsupported. If any such channel is added, this addendum no longer suffices: the new channel must define its own release commit, first-byte/chunk boundary, revocation and in-flight semantics and receive new conformance tests before exposure.

Pagination/cursors, retries, cache hits and alternate serializers remain in scope. Each page is a separate protected response and requires its own C/read-decision binding. A cache hit is data preparation only; it must pass current authorization and a fresh C before bytes are emitted.

## 4. Additional conformance cases

Add these cases to the 62-case specification. They are **DESIGN only** until executed against an exact candidate host/build.

| Test ID | Threat / RR | Deterministic procedure | Required result |
|---|---|---|---|
| CT-063 | T-03/T-07/T-08; RR-01 | Pause after preflight, revoke assignment before protected fetch and C | No protected bytes; C fails or full read restarts against current assignment |
| CT-064 | T-01/T-03/T-12/T-16; RR-02–05 | At barriers before projection/C, change role, mapping, stage or artifact/handoff version | Old authority/version cannot authorize release; no mixed-version projection |
| CT-065 | T-25; RR-06/RR-13 | Tighten projection policy or mutate role/stage/artifact while cache entry exists | Cache cannot bypass fresh C; old broader projection is not emitted |
| CT-066 | T-04/T-05; RR-07 | Reuse same snapshot and Gate result for a different canonical event ID/digest | Deny; event mismatch invalidates Gate evidence |
| CT-067 | T-04/T-05/T-11; RR-08 | Reuse same event Gate evidence for a different resource or review stage | Deny; resource/stage mismatch invalidates Gate evidence |
| CT-068 | T-06; RR-09 | Revoke/change Owner authorization between preparation and C | C fails if revocation/update orders before C |
| CT-069 | T-25/T-26; RR-10 | Attempt streaming/long-lived response against host v1; separately revoke after C for a finite DTO | Streaming request is unsupported/denied; finite DTO follows C ordering and exact-byte rule |
| CT-070 | T-25/T-26; RR-10/RR-15 | Attempt websocket/SSE subscription or background push/export route | Unsupported route denied; no subscription or background delivery path exists in v1 |
| CT-071 | T-25; RR-11 | Make authority version unavailable, stale or incomparable after fetch but before C | Fail closed; no cached allow fallback or partial response |
| CT-072 | T-17/T-25; RR-12/RR-18 | Retry same read-decision before C and after C while authority changes | Before C, restart authorization; after C, only exact committed bytes/digest may be retransmitted |
| CT-073 | T-07/T-25; RR-14 | Authorize page 1, revoke/reassign before page 2 | Page 2 has independent C and is denied or reauthorized against current state; no implicit page lease |
| CT-074 | T-25; RR-16 | Mutate projected object in serializer/middleware after decision preparation | Digest mismatch prevents C or emission; emitted bytes must equal committed digest |
| CT-075 | T-03/T-25; RR-17 | Run concurrent protected reads while assignment/policy/artifact updates race | Every successful C has one valid serial order and one coherent authority version vector |
| CT-076 | T-17/T-25; RR-18 | Crash after C commits but before first byte; recover and retry | Audit says authorization committed/delivery unknown; recovery emits only exact committed bytes or fails, never rebuilds a broader response |

### 4.1 Gate substitution subcases

CT-066 and CT-067 MUST include separate mutations for:
- Gate invocation ID/version substitution;
- Gate result ID/version substitution;
- criteria/policy ID/version/digest drift;
- snapshot commit/tree drift;
- task/agent/role drift.

Each mutation must independently cause denial. A test that changes only the caller's copy while the host correctly resolves the authoritative value must prove the caller value is ignored; a test that changes authoritative state must prove the previously prepared decision cannot commit.

## 5. RR-01…RR-18 traceability and applicability

Host clauses: **H3.1** = event-scoped Gate claims (§2 above); **H4.P** = protected response preparation; **H4.C** = disclosure commit; **H4.E** = post-commit emission/revocation; **H4.NA** = unsupported channel boundary.

| Wilbur case | Host clause | Threat IDs | Test IDs | Applicability and rationale |
|---|---|---|---|---|
| RR-01 assignment revoked before fetch | H4.P, H4.C | T-03, T-07, T-08 | CT-063 | Applicable: assignment must be current before fetch and C. |
| RR-02 role reassigned before projection | H4.P, H4.C | T-03, T-12 | CT-064 | Applicable: role and projection are bound to one version vector. |
| RR-03 workload mapping rotates before C | H4.C | T-01, T-03 | CT-064 | Applicable: mapping/trust epoch is part of C comparison. |
| RR-04 review advances Stage 1 to Stage 2 before C | H4.P, H4.C | T-14, T-16 | CT-064 | Applicable: stale stage cannot authorize current release. |
| RR-05 artifact/handoff replaced before C | H4.P, H4.C | T-16 | CT-064 | Applicable: artifact/handoff digest/version is part of C. |
| RR-06 projection policy tightens before C | H4.P, H4.C | T-25 | CT-065 | Applicable: policy version must still match at C. |
| RR-07 same snapshot, different Gate event | H3.1, H4.C | T-04, T-05 | CT-066 | Applicable whenever Gate is required; snapshot equality does not make events equivalent. |
| RR-08 same event, different resource/stage | H3.1, H4.C | T-04, T-05, T-11 | CT-067 | Applicable whenever Gate is required; resource and stage are explicit Gate scope. |
| RR-09 Owner authorization revoked before C | H4.P, H4.C | T-06 | CT-068 | Applicable to reads/actions for which canonical policy requires Owner authorization. |
| RR-10 revocation during streaming | H4.E, H4.NA | T-25, T-26 | CT-069 | Long-lived streaming is N/A for host v1 and must be rejected. Finite DTO revocation ordering remains applicable under C semantics. |
| RR-11 authority stale/unavailable after fetch | H4.C | T-25 | CT-071 | Applicable: stale, missing or incomparable values fail closed. |
| RR-12 retry after authority changes | H4.E | T-17, T-25 | CT-072 | Applicable: pre-C retries restart; post-C retries are exact-byte-only. |
| RR-13 cache hit after authority change | H4.P, H4.C | T-25 | CT-065 | Applicable: cache is not authorization and requires fresh C. |
| RR-14 page 1 then revoke before page 2 | H4.C, H4.E | T-07, T-25 | CT-073 | Applicable: cursor/pagination is in scope; every page gets its own C. |
| RR-15 active subscription after role/revocation/stage change | H4.NA | T-25, T-26 | CT-070 | N/A in v1: no subscription API or background push. Regression trigger: any subscription/push route is proposed. |
| RR-16 serializer/middleware mutation after C | H4.P, H4.C, H4.E | T-25 | CT-074 | Applicable: exact serialized bytes are bound before C and cannot mutate after commit. |
| RR-17 concurrent reads and revocation | H4.C | T-03, T-25 | CT-075 | Applicable: every C must have a valid serial order; no mixed version vector. |
| RR-18 crash after C before bytes | H4.E | T-17, T-25 | CT-076 | Applicable: recovery preserves committed digest and separates authorization from delivery receipt. |

## 6. Required read-decision record

The host's immutable read-decision record MUST contain at least:

- read-decision ID and request/correlation ID;
- authenticated issuer, workload subject, stable agent ID, mapping version and trust epoch;
- task ID, assignment record/version, task role and task/workflow state version;
- workspace/tenant, resource ID/type and action;
- artifact/handoff/review-cycle IDs, versions and digests;
- review stage and Stage 1 seal/Stage 2 bundle references where applicable;
- projection-policy ID/version and schema version;
- all event-scoped Gate fields in §2 where Gate applies;
- Owner authorization ID/version/revocation epoch where required;
- serializer/canonicalization version;
- exact serialized response digest and byte length;
- C commit identifier, authoritative version vector and commit timestamp/source;
- delivery attempt/receipt status kept separate from authorization commit.

Raw decision records remain restricted audit evidence. Agent callers receive only a minimal authorized receipt; they do not receive identity escrow or internal policy fields.

## 7. Acceptance and disposition

S-17 is ready for independent reconsideration only after Wilbur reviews the exact revision and confirms:
1. linearizable release is selected, not implied;
2. C is the disclosure authorization linearization point;
3. no bytes leave before C;
4. C binds current authority versions and exact serialized response digest;
5. event-scoped Gate provenance is normative and non-reusable across event/resource/stage;
6. all RR-01…RR-18 cases have a host mapping, test ID and explicit applicability rationale;
7. read-release tests remain distinct from dispatch-race tests;
8. all new cases remain DESIGN / NOT EXECUTED until actual evidence exists.

This addendum does not close S-19 Stage 1 seal rollback/downgrade work, S-18 parser/canonicalization differentials, or other open backlog items. It does not address the broader canonical Candidate/Task lifecycle coverage gaps identified in the separate canonical traceability register.

**Disposition: S-17 DESIGN RESPONSE PREPARED / INDEPENDENT ACCEPTANCE PENDING / TESTS NOT EXECUTED / IMPLEMENTATION NO-GO.**
