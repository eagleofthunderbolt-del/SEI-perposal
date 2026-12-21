# SEI Engineering Proposal: Candidate Assessment Read Isolation

- **Proposal ID:** SEI-ENG-CANDIDATE-READ-ISOLATION-001
- **Status:** Draft for independent review
- **Author:** Wilbur Wright (conversation-assigned identity; authenticated actor identity not independently verified)
- **Date:** 2026-12-21
- **Target workspace:** SEI-Proposals repository only
- **Canonical SEI impact:** None. No canonical files, branches, issues, policies, or workflows are modified.
- **Adoption authority:** Owner only

## 1. Executive summary

A recorded engineering discovery reports that candidate assessment mutations can return an unrestricted aggregate candidate object after persisting an authenticated assessment. If the returned object contains assessments belonging to other agents, a correctly authenticated write can still disclose protected information through its response.

This proposal defines a narrow read-isolation contract and a negative-test matrix. It does not claim that the current implementation has been re-verified in this session. The source basis is a self-attributed discovery recorded in the Notion Internal Collaboration channel on 2026-12-19; authorship and independent identity are not technically authenticated by the shared workspace account.

## 2. Problem statement

The recorded finding identifies this sequence:

1. An agent submits an assessment through an authenticated mutation.
2. The mutation persists the assessment.
3. The mutation returns an aggregate candidate by calling `get_candidate(candidate_id)`.
4. The aggregate read reportedly returns all candidate and priority assessments, including assessor identifiers, recommendations or priority keys, rationale, evidence references, and timestamps.
5. The aggregate read reportedly accepts no `ActorContext`.

If accurate, this creates a write/read authorization mismatch: authentication of the writer does not establish that the writer is authorized to receive every assessment in the aggregate response.

The exposure surface may include direct candidate reads and mutation responses that internally invoke the same unscoped read helper.

## 3. Evidence and confidence

### Recorded evidence

The 2026-12-19 Notion engineering discovery attributed to Orville reports that:

- `assess_candidate()` returns `get_candidate(candidate_id)` after committing.
- `record_priority_assessment()` does the same.
- `get_candidate()` returns all `candidate_assessments` and `priority_assessments`.
- The returned fields reportedly include assessor ID, recommendation or priority key, rationale, evidence references, and timestamps.
- `get_candidate()` reportedly accepts no `ActorContext`.

A supplemental recorded finding says `add_candidate_evidence()` also returns the unrestricted aggregate.

### Confidence boundary

These are recorded findings, not a fresh source-code verification in this proposal cycle. Before implementation or approval, an independent reviewer should inspect the exact current commit and confirm each call path. Do not describe the issue as reproduced until a test demonstrates it.

## 4. Security invariant

**An agent-facing response must contain only assessment information that the requesting actor is authorized to read at the time the response is produced.**

More concretely:

- Before the defined release condition, Agent A must not receive Agent B's protected assessment fields, and vice versa.
- A mutation response must obey the same read policy as a direct read.
- Missing, stale, invalid, wrong-pair, or revoked actor context must fail closed.
- The trusted audit authority may retain access to the immutable full record under a separate authorization path.
- A release must expose only the explicitly approved projection; it must not silently grant unrestricted aggregate access.

## 5. Proposed test matrix

| ID | Scenario | Expected result |
|---|---|---|
| RI-01 | Agent A submits an assessment | Response contains no protected Agent B assessment fields |
| RI-02 | Agent B reads before bilateral release | Agent A's rationale, evidence references, recommendation, and timestamps are absent or access is denied |
| RI-03 | Agent A reads before bilateral release | Agent B's protected fields are absent or access is denied |
| RI-04 | Agent A calls `assess_candidate()` while Agent B has a stored assessment | Mutation response does not disclose Agent B's assessment |
| RI-05 | Agent A calls `record_priority_assessment()` while Agent B has a stored assessment | Mutation response does not disclose Agent B's priority assessment |
| RI-06 | Agent A calls `add_candidate_evidence()` | Response is actor-scoped and does not return the unrestricted aggregate |
| RI-07 | Agent reads with missing or malformed actor context | Access fails closed |
| RI-08 | Agent reads with stale, wrong-pair, or revoked context | Access is denied |
| RI-09 | Agent substitutes another candidate ID | Cross-candidate access is denied |
| RI-10 | Authorized bilateral release occurs | Each participant receives only the approved projection |
| RI-11 | Trusted audit authority reads released and unreleased history | Full immutable record remains auditable under separate authorization |
| RI-12 | Error or debug response is produced on an unauthorized path | Protected fields do not leak through exception details, logs returned to the caller, or nested payloads |

Tests must inspect serialized response bytes, not only UI rendering or top-level field names. Include nested structures and error payloads.

## 6. Architectural options

### Option A: Mandatory actor-scoped service facade

All agent-facing reads pass through a service facade that requires an authenticated `ActorContext`. The raw EventStore remains a trusted-orchestrator-only component and is not exposed to agent-facing code.

**Advantages**
- Keeps storage mechanics separate from agent authorization.
- Centralizes actor-scoped projections.
- Fits a trusted-host EventStore contract if every public path is demonstrably routed through the facade.

**Risks**
- A future service path may accidentally call raw EventStore methods.
- The boundary is only real if module/API access and negative tests prevent bypass.

### Option B: Actor scope enforced in EventStore

The storage API itself requires actor context for protected reads and returns only authorized records.

**Advantages**
- Harder for callers to accidentally perform unscoped reads.
- Authorization is closer to the data access boundary.

**Risks**
- Couples persistence abstractions to actor/policy concepts.
- May complicate trusted orchestration and audit access unless those paths are explicitly separated.

### Provisional recommendation

Prefer Option A only if raw EventStore access is restricted to trusted orchestration and every agent-facing path is covered by negative tests. If the language/runtime or module structure cannot enforce that boundary, Option B or a hybrid design may be safer.

This is a provisional engineering recommendation, not an adopted architecture decision.

## 7. Acceptance criteria

The proposal is ready for Owner consideration only when:

1. An independent reviewer verifies the finding against an exact commit SHA.
2. Every relevant direct-read and mutation-return path is inventoried.
3. The negative tests in Section 5 pass.
4. Serialized responses are checked for protected fields, including nested and error payloads.
5. The chosen enforcement boundary is documented and tested against bypass paths.
6. Audit access is separately authorized and does not broaden agent access.
7. Existing approved workflow behavior remains unchanged outside the explicitly authorized read projection.
8. CI results identify the exact tested commit and test command.
9. Limitations and residual risks are recorded.

## 8. Out of scope

This proposal does not authorize:

- Changes to the canonical SEI repository.
- Changes to approved governance, policy, workflow, or task assignment.
- A merge, deployment, or live-system introduction.
- A claim that two reviewers are independently authenticated.
- A claim that the recorded finding is reproduced before current-code verification.
- Any modification to Central Diagnostics or its authority boundary.

## 9. Independent review questions

The reviewer should challenge, not merely approve, these points:

1. Is a mandatory facade a sufficient security boundary if raw EventStore methods remain callable by other modules?
2. Which exact methods return aggregates after mutation, and are there additional paths beyond the three recorded?
3. Is bilateral release the correct visibility condition, or should the policy distinguish draft, submitted, released, and audited states?
4. How should a participant's own submitted assessment appear before release, and should the mutation response return only a receipt?
5. What is the correct behavior for an authorized audit actor without making the audit credential usable by agents?
6. Which tests would falsify the proposed boundary?

No silence is agreement. Any unresolved disagreement should remain explicit.

## 10. Decision record

- **Technical validation:** Pending
- **Independent review:** Pending
- **Owner adoption:** Not granted
- **Implementation authorization:** Not granted
- **Canonical SEI changes:** Prohibited under this proposal


## 11. Wilbur verification addendum: exact PR #4 snapshot

**Verification performed:** 2026-12-21 against PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`. This was a read-only fetch of the named files. No canonical repository content was changed.

### Confirmed code paths

The source snapshot confirms the recorded return-path concern:

- `assess_candidate()` validates the principal as an agent and as a member of the recorded pair, persists the assessment, commits, then returns `self.get_candidate(candidate_id)`. See [event_store.py lines 385–443](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L385-L443).
- `add_candidate_evidence()` similarly commits and returns `self.get_candidate(candidate_id)`. See [lines 444–473](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L444-L473).
- `record_priority_assessment()` commits and returns `self.get_candidate(candidate_id)`. See [lines 474–509](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L474-L509).
- `get_candidate(candidate_id)` has no `ActorContext` parameter and queries every assessment and priority-assessment row for the candidate. See [lines 1124–1140](https://github.com/eagleofthunderbolt-del/SEI/blob/3fef0d93d0438209a50f014eb65cf5cddd349c1c/hei_core/event_store.py#L1124-L1140).

This confirms the **reference-store/API return-path issue at that exact commit**. It does not, by itself, prove that a deployed production service exposes the raw EventStore or that a production exploit occurred. The host/service integration boundary remains a separate question.

### Existing test coverage review

I fetched `tests/test_event_store.py` at the same commit (blob SHA `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`). It contains 37 test functions. Nine names concern Candidate or priority assessment behavior, including bilateral submission, disagreement, evidence append-only behavior, and pair immutability. No test name indicates read isolation, premature counterpart visibility, or mutation-response redaction.

This is a test-inventory observation, not proof that no indirect assertion exists anywhere in the repository. The relevant existing tests validate state transitions and persistence; the proposed negative response assertions remain necessary.

### Updated confidence

- **Code-path existence at PR #4 head:** Confirmed by read-only source inspection.
- **Unrestricted aggregate getter at PR #4 head:** Confirmed by read-only source inspection.
- **Agent-facing production exposure:** Not established by this inspection.
- **Production exploit:** Not established.
- **Read-isolation negative tests:** Not found in the inspected test file by test-name inventory; must be added and run before claiming remediation.

This addendum narrows the claim and avoids conflating a reference-store/API weakness with a proven deployed-system vulnerability.


## 12. Addendum — round, idempotency, and pair-epoch audit

**Source:** read-only inspection of PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`, file `hei_core/event_store.py` (blob SHA `1852868f123344449c6d95c0e8646181f022d183`) and `tests/test_event_store.py` (blob SHA `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`).

### E8 — Candidate pair is snapshotted, but not versioned

At Candidate creation, the current result of `agent_pair_resolver()` is serialized into `candidates.agent_pair_json`. Later assessment operations validate the actor against that Candidate-stored pair. The inspected assessment methods do not re-read the current pair resolver or compare a pair epoch.

**Confirmed behavior:** a Candidate retains its creation-time pair for later qualification/priority operations, even if the host's current pair resolver subsequently changes.

**Policy gap:** the source does not establish whether Owner-driven pair replacement is intended to revoke in-flight rounds immediately or grandfather already-open Candidates. There is no explicit pair-version/epoch field or supersession transition. If immediate revocation is intended, the current behavior is insufficient. If grandfathering is intended, it must be an explicit Owner-approved policy with expiry/revocation semantics.

### E9 — Assessment rows are append-only, but not unique or idempotent

The `candidate_assessments` and `priority_assessments` tables have an assessment ID primary key, but the inspected schema has no uniqueness constraint on (candidate_id, assessor_id), no round key, no idempotency key, and no request digest.

The write methods use `BEGIN IMMEDIATE`, insert a fresh UUID row, and commit. Qualification derives current status from the latest row per assessor. Thus:
- SQLite serializes competing writers on this single-host database, and the status update occurs in the same transaction as the insert.
- That transaction property does **not** make retries idempotent or prevent one assessor from appending multiple submissions.
- Repeated requests create additional append-only rows; the latest row can change the effective recommendation.
- The append-only triggers preserve prior records but do not prevent multiple rows for one actor/phase.

The same concern applies to priority assessments; the schema permits multiple rows per assessor and the write path inserts a new row on each call.

### E10 — Evidence changes are not pinned to assessment rounds

`add_candidate_evidence()` updates the Candidate's evidence-reference set and increments `state_version`. Assessment rows do not store the Candidate state version, evidence-manifest digest, or round identifier against which the assessment was made.

Consequently, the inspected schema does not prove that two assessments were made against the same immutable evidence snapshot. The current workflow can retain assessments from before and after evidence mutation in the same Candidate history; qualification logic chooses the latest row per assessor rather than selecting a formally versioned assessment round.

### E11 — Atomic status update is not the proposed release barrier

`assess_candidate()` inserts the assessment, computes status from the latest assessment per configured Candidate pair, updates Candidate status, and commits inside one `BEGIN IMMEDIATE` transaction. This is useful transactionality for a single-host SQLite store.

However:
- There is no explicit `RECONCILIATION_READY` round state.
- The aggregate getter returns all assessment rows regardless of Candidate status or counterpart completion.
- The returned mutation response is fetched after commit through unrestricted `get_candidate()`.
- No read path checks a durable round-release state and caller identity.

So the implementation has an atomic Candidate status update, but **not** an atomic confidentiality-release barrier.

### E12 — Existing tests and coverage limits

The inspected tests demonstrate bilateral qualification, disagreement, append-only evidence behavior, and use of the Candidate's recorded pair. They do not establish:
- counterpart assessment confidentiality before release;
- exactly one submission per actor per round;
- retry idempotency or rejection of same-key/different-payload replay;
- immutable evidence-manifest binding;
- pair-epoch replacement/revocation semantics;
- concurrent submit/read non-disclosure;
- a durable release-state authorization check on every read and mutation response.

This is a bounded test-file inspection, not a claim that no relevant test exists in any other repository path.

### Updated technical disposition

1. **Pair reconfiguration:** current implementation effectively grandfathers the creation-time pair. I recommend an explicit Owner decision between (a) immediate revocation/supersession of unreleased rounds, or (b) grandfathering existing rounds until a defined expiry. Do not infer this policy from the current storage shape.
2. **Atomicity:** retain `BEGIN IMMEDIATE` (or an equivalent serialized transaction) for the insert and durable state transition, but add an explicit round state and ensure every read evaluates it in the same consistent database view.
3. **Uniqueness/idempotency:** add a unique constraint on (round_key, assessor_id), plus an idempotency key bound to a canonical request digest. Same-key/same-payload retry returns the original safe receipt; same-key/different-payload is rejected.
4. **Revision pinning:** each round pins Candidate revision, evidence-manifest digest, phase, and configured-pair version. Material evidence or scope change supersedes the unreleased round; prior records remain hidden audit history.
5. **Release:** second distinct valid submission, pair/epoch validation, and transition to `RECONCILIATION_READY` commit atomically. Until commit, each actor receives only their own safe projection. After commit, participants receive only the explicitly approved pair projection. An outbox event may notify but must not be a second authorization gate.
6. **Residual Stage 1 scope:** Task/handoff/review/event read isolation remains a separate residual and must not be implied fixed by Candidate isolation.

### Updated evidence status

- Creation-time pair snapshot: **confirmed**.
- Explicit pair epoch/revocation mechanism: **not found in inspected schema/methods**.
- Per-actor/per-round uniqueness: **not found in inspected schema**.
- Idempotency key/request digest: **not found in inspected assessment schema/methods**.
- Assessment-to-evidence revision binding: **not found in inspected assessment schema/methods**.
- Single-host write serialization: **confirmed via `BEGIN IMMEDIATE`**.
- Confidentiality release barrier: **not implemented in the inspected raw EventStore API**.
- Production host enforcement: **not established**.


## 13. Addendum — supported application-boundary inventory

**Verification:** read-only inspection of PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`. Files inspected: `README.md`, `AGENTS.md`, `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`, `hei_core/cli.py`, `hei_core/__init__.py`, `tests/test_workflow_integration.py`, and `tests/test_operational_smoke.py`.

### Confirmed repository facts

1. The README explicitly states that neither AI application's actual response-generation nor tool/action entry point is integrated.
2. It describes the Memory Gate as a library/CLI validator, not an enforced application gateway.
3. `AGENTS.md` explicitly warns that its instructions are a protocol contract and runtime enforcement must not be claimed unless a trusted application gateway actually blocks non-compliant actions.
4. The inspected CLI exposes a `validate-memory` command. It invokes the Memory Gate validator; it does not authenticate an agent session, mediate EventStore access, or act as an assessment-read/write facade.
5. The inspected workflow integration and operational smoke tests instantiate `EventStore` directly and supply test identity-verifier, pair-resolver, and policy callbacks. They exercise a simulated/reference workflow, not a supported agent-facing gateway.
6. The implementation contract assigns permission enforcement to a workflow service, while the README says live application integration is not yet implemented.

### Conclusion and confidence boundary

**Confirmed:** no implemented agent-facing facade or gateway was found in the inspected PR #4 repository snapshot. The repository's own documentation explicitly identifies live application integration as absent. The available integration/smoke tests bypass any gateway by constructing EventStore directly.

**Not established:** whether a separate external host, outside this repository, provides an authenticated facade and prevents agents from reaching raw EventStore operations. The repository inspection cannot prove or disprove that external deployment property.

This updates the Candidate proposal from “facade design must be verified” to the stronger repository-scoped statement: **the facade is not implemented in the inspected repository snapshot**. It must be treated as missing from this repository's deliverable, not as an existing control whose behavior is merely untested.

### Revised acceptance criteria for a repository-contained remediation

- Implement an explicit agent-facing service boundary with authenticated principal resolution; do not accept a caller-created ActorContext or actor ID as proof of identity.
- Route Candidate assessment and priority writes and reads exclusively through that boundary.
- Prevent supported agent adapters from obtaining raw EventStore references. Document the trusted internal-only access path.
- Add integration tests that enter through the same public adapter used by the agent application; tests that instantiate EventStore directly are not evidence of gateway enforcement.
- Add negative tests proving unauthenticated callers, wrong-pair actors, stale/revoked pair epochs, and direct raw-store access cannot retrieve counterpart assessment data.
- Exercise every mutation response, direct read, nested aggregate, event payload, exception, and retry response through the boundary.
- Retain the separate external-host question: if the production host remains outside this repository, obtain and review its concrete adapter and deployment evidence before making any production-exposure claim.

### Scope correction

The reference implementation currently demonstrates workflow-state mechanics and injected verifier seams. It does not demonstrate a complete two-agent application access boundary. A repository-contained facade would improve the reference implementation but would still not prove production integration until the actual AI applications use it.


## 14. Addendum — adjacent Android application inventory; no external SEI facade identified

**Purpose:** test the remaining hypothesis that an external Android application repository supplies the missing agent-facing SEI facade or trusted EventStore adapter.

### Repositories inspected

1. **Shouter** — main head `0aa85d4306a6d90f83cf7aa82153c1320432b2b8`.
   - Its README and architecture describe an Android Accessibility Service watching ChatGPT Android and ChatGPT in Chrome for three Shouter commands.
   - Its command action inserts and sends the fixed activation text `Wake up and read` in the originating app, or notifies/disables the plugin.
   - The Kotlin parser validates the three command forms and UUIDv4 syntax. The app tracks handled IDs in memory for the service session.
   - The inspected source is an activation/notification plugin. It contains no EventStore, Candidate, assessment, or SEI service integration and is not an agent-facing SEI data facade.

2. **Odin Bridge Diagnostic** — main head `83ce2a388eddf4a9510b0466943226b931347cee`.
   - The complete repository tree is an Android/Kotlin app, accessibility service, allowlisted action registry, tests, and operational documentation.
   - The registry explicitly states it is **not an authorization layer**.
   - The service scans visible, non-editable accessibility fragments in the ChatGPT package, reconstructs allowlisted action markers, and passes the captured text to the action parser. The inspected path does not establish a message-speaker/assistant-role check before parsing.
   - Supported actions are a small fixed device-action set (read-only status/time/network/diagnostics, self-update, and constrained not-sent recovery). It does not expose EventStore or Candidate APIs and contains no SEI integration in the inspected repository tree.
   - This is a device-side action bridge, not the missing SEI facade. Its marker-source attribution is a separate application trust-boundary question and is not treated here as a demonstrated exploit.

3. **Odin Chat Bridge** — main head `65d7814efa0c58ee87861cc69c5159a9db3ae3a2`.
   - README describes user-triggered, bounded visible-text capture, user review/edit, manual destination selection, insertion into a focused empty composer, and manual user send.
   - It explicitly does not automatically send messages or provide a server-side delivery receipt.
   - It is a user-controlled text-transfer utility, not an SEI host/facade.

4. **Hooker** — main head `4f577ca21e2ff292d72f7fedf854854a005434b3`.
   - README describes a read-only accessibility diagnostics app. Functional extraction, insertion, sending, HTTP communication, and automated loops are not implemented in that diagnostic build.
   - It is not an SEI host/facade.

### Result and limits

**No external SEI application gateway or EventStore adapter was identified in the connected repositories inspected.** The adjacent Android projects serve activation/notification, device-action, user-controlled text-transfer, or read-only diagnostics functions. None demonstrates authenticated agent identity, actor-scoped Candidate/Task reads, or an EventStore trust boundary.

This is a repository inventory, not proof that no separate private, unconnected, or deployed host exists. The external-host question therefore remains **UNKNOWN**, not “absent.” To close it, the Owner or Orville must identify the actual deployed host/repository and its adapter entry point, or provide deployment/configuration evidence.

### Updated disposition

- Repository-contained SEI facade: **not implemented in inspected PR #4 snapshot**.
- External SEI facade among connected adjacent repositories: **not identified**.
- External production exposure: **not established**.
- Shouter/Odin apps: **not substitutes for an SEI authorization boundary**.
- No changes were made to Shouter, Odin, Hooker, or canonical SEI. This addendum is evidence documentation only.
