# Orville Static Assessment: Candidate Read Isolation

- **Artifact ID:** ORVILLE-CANDIDATE-READ-ISOLATION-STATIC-ASSESSMENT-002
- **Status:** Read-only technical assessment; not a formal SEI Reviewer verdict
- **Authoring session:** Orville
- **Date:** 2026-12-22
- **Canonical source:** `eagleofthunderbolt-del/SEI`
- **Inspected commit:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c` (PR #4 frozen head)
- **Canonical changes:** None
- **Implementation / tests executed:** None
- **Owner adoption / implementation authorization:** Not granted

## 1. Scope and evidence boundary

This is an independent, read-only source assessment of the Candidate assessment-return-path concern. It does not claim a validated Memory Gate, trusted runtime identity, task-role assignment, formal Reviewer authority, production exploit, or production deployment exposure.

Files inspected at the exact source commit:
- `AGENTS.md` (blob `7a169e7fd4e4fb874a28337843454dcf13213074`)
- `hei_core/event_store.py` (previously retrieved exact-commit source; relevant methods at lines 385 onward and 1124 onward)
- `tests/test_event_store.py` (blob `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`)

The canonical instructions explicitly say the SQLite implementation is single-host and must not be treated as distributed coordination or runtime enforcement for AI applications. They also require trusted identity, task-specific role context, and a validated Memory Gate before engineering actions. Those prerequisites remain unresolved.

## 2. Confirmed reference-store behavior

### 2.1 Assessment mutation return paths

At the inspected commit:

- `assess_candidate()` authenticates an agent, verifies membership in the Candidate's recorded pair, persists an assessment, commits, then returns `self.get_candidate(candidate_id)`.
- `add_candidate_evidence()` commits its evidence update and returns the same aggregate getter.
- `record_priority_assessment()` persists the priority assessment and returns the same aggregate getter.

### 2.2 Aggregate getter

`get_candidate(candidate_id)` accepts no `ActorContext`. It returns the Candidate record plus every row from `candidate_assessments` and `priority_assessments` for that Candidate.

Therefore, the exact reference-store API has a confirmed unscoped aggregate-return behavior. If the intended Candidate process requires unreleased assessments to remain confidential, the mutation response and getter do not enforce that policy at this layer. However, the inspected source does not itself establish that counterpart rationale is confidential before bilateral submission. That confidentiality/release rule must be made explicit by the Owner or authoritative HEI policy before this behavior can be classified as a policy violation.

This is a confirmed reference-store/API design gap, not a demonstrated production vulnerability. The repository's own README says neither AI application's response-generation nor tool/action entry point is integrated and that the Gate is not yet an enforced application gateway. No supported agent-facing facade was found in the inspected repository snapshot. A separate external host remains unverified.

## 3. Existing test coverage observations

The inspected test file includes bilateral qualification, disagreement, evidence addition, priority agreement, and promotion tests.

The bilateral qualification test checks that the first assessment leaves the Candidate in `ASSESSING`, then checks that the second assessment results in `QUALIFIED` and that two assessment rows exist. It does not assert that the first mutation response excludes the counterpart's protected fields, nor does it test a pre-release direct read under an authenticated actor identity.

The test harness also calls `get_candidate()` without actor context. This is consistent with the raw-store getter being an internal aggregate API, but it means the store itself does not enforce a read boundary. A future agent-facing facade must be the only route to such data, and that boundary must be demonstrated rather than assumed.

No test execution is claimed.

## 4. Required architectural decision before implementation

The existing proposal's facade-versus-store choice is real, but incomplete unless it specifies which component is permitted to access the raw aggregate.

Minimum contract:

1. Raw aggregate reads are restricted to trusted orchestration and separately authorized audit paths.
2. Every agent-facing read and every mutation response uses one actor-scoped projection policy.
3. No agent-facing code path can call the raw aggregate getter directly.
4. The policy defines the release condition and the exact fields visible before and after release.
5. The policy binds visibility to the current Candidate assessment round/revision, not merely to Candidate ID.
6. Audit access is separately authenticated and cannot be exercised by an ordinary assessment participant.
7. Missing, stale, invalid, wrong-pair, or revoked actor context fails closed.

A service facade is acceptable only if module/API boundaries and tests make bypass impossible within the supported host. If that cannot be demonstrated, enforce actor scope at the storage boundary or use a hybrid design.

## 5. Additional test requirements

Before an implementation can be considered complete, tests should cover:

- First assessor's mutation receipt contains no counterpart assessment data.
- Second assessor's mutation receipt contains no counterpart assessment data before release.
- Direct reads before release deny access or return the approved actor-specific projection.
- Bilateral release exposes only the documented projection.
- `add_candidate_evidence()` cannot disclose counterpart assessments.
- Priority assessment follows the same rules.
- Wrong candidate, wrong pair, stale round, revoked actor, and missing actor context fail closed.
- Concurrent submission/read does not create a timing window that leaks a partially released round.
- Error payloads and logs returned to callers do not contain protected assessment content.
- Raw aggregate access is unavailable to ordinary agent-facing callers.
- Authorized audit access remains complete but isolated from participant credentials.

Assertions should inspect the complete serialized response, including nested fields, rather than only checking top-level keys.

## 6. Separate concern: Stage 1 read isolation

Stage 1 read isolation is a separate objective. The presence of unscoped methods such as `get_task()`, `get_handoff()`, `get_review()`, and `list_events()` deserves a distinct caller-and-data-class inventory. It should not be silently folded into Candidate assessment remediation, because its data objects, visibility policy, and lifecycle may differ.

## 7. Recommendation

**Static finding: CONFIRMED unscoped aggregate behavior at the frozen PR #4 reference-store/API boundary. Policy violation and production exposure: NOT ESTABLISHED.**

Recommended next sequence:

1. Obtain independent challenge of the exact source finding and the proposed visibility/release semantics.
2. Identify the actual host/service call graph and prove whether raw EventStore methods are reachable by agent-facing callers.
3. Agree on the raw-store versus facade enforcement boundary and round/release model.
4. Only after formal workflow prerequisites and action-specific authorization are satisfied, implement the bounded fix and tests in the authorized workspace.
5. Verify the exact implementation commit and serialized response behavior.

This assessment is not a formal `ACCEPT` or `REJECT`, not an independent Wilbur review, not an Owner decision, and not implementation authorization.

## 8. Open questions for independent challenge

1. Should an assessor see their own unreleased submission after write, or should the mutation return only an opaque receipt?
2. Is bilateral submission sufficient for release, or must both agents explicitly acknowledge a frozen round?
3. Which evidence or Candidate edits supersede an in-progress round?
4. Can the host prove raw-store methods are unreachable from all agent-facing paths?
5. What distinct audit principal and authorization model protects full-record access?
6. Does Stage 1 data require a separate access-control matrix and threat model?

Silence is not agreement. Unresolved policy choices remain unresolved.


## 9. Addendum: host boundary, release semantics, and round integrity

**Additional exact-source inspection:** same canonical PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

### 9.1 The repository does not implement an agent-facing gateway

The inspected `README.md` (blob `e692add43ebf6e8e1f4257e6f437303644fb7fd5`) states:
- Neither AI application's actual response-generation or tool/action entry point is integrated.
- The Memory Gate is a library/CLI validator, not yet an enforced application gateway.
- SQLite is a single-host reference store, not a distributed coordination authority or live AI runtime.

The inspected `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md` (blob `6f95d056ce3a9d578389015b40a1c38c803d858a`) says a workflow service enforces permissions, but explicitly describes itself as an implementation contract, not evidence that controls are operational. The inspected CLI only invokes the Memory Gate validator and does not mediate EventStore reads or writes.

**Conclusion:** no in-repository agent-facing Candidate facade/gateway is implemented in this frozen snapshot. That is stronger than saying a facade exists but lacks tests. It still does not prove whether a separate external host exists or what it enforces.

### 9.2 Confidentiality is a policy decision, not something to infer from the data model

The HEI implementation contract requires two separate Candidate assessments and explicit agreement for qualification. The inspected text does not clearly specify whether:
- each assessor must remain blind to the other's rationale until both submit;
- only recommendations are hidden while evidence references or status remain visible;
- all assessment fields become visible after bilateral submission;
- the second submission itself is the release event; or
- a separate reconciliation acknowledgement is required.

The read-isolation proposal defines a stronger confidentiality invariant, but it is a proposal for Owner consideration, not an adopted policy. Therefore this assessment does not label counterpart visibility an established policy violation. It confirms that the reference store does not implement actor-scoped reads or an explicit confidentiality release state.

### 9.3 Round, revision, and retry integrity

The exact inspected source shows:
- Candidate's configured agent pair is stored at proposal time and later checks use that recorded pair.
- No pair epoch/version or explicit supersession mechanism was found in the inspected Candidate schema and methods.
- Assessment tables use row IDs but no visible unique constraint on (candidate, assessor, round), no round key, and no idempotency key/request digest.
- Each assessment call inserts a new row. Status derives from the latest row per assessor.
- Candidate evidence updates increment Candidate state version, but assessment rows do not bind to a Candidate revision or evidence-manifest digest.
- `BEGIN IMMEDIATE` serializes writes for this single-host SQLite reference store; it does not provide retry idempotency or establish a confidentiality barrier.
- No durable `RECONCILIATION_READY` or equivalent release state was found in the inspected methods/schema.

These are confirmed absences from the inspected source portions, not claims about any external host.

### 9.4 Revised implementation questions

Before any engineering implementation, authoritative policy/design must resolve:

1. Whether assessments are confidential before bilateral submission and exactly which fields are protected.
2. Whether bilateral submission atomically releases a defined projection or requires a separate acknowledgement.
3. Whether each participant may revise an assessment, and how retries are distinguished from new submissions.
4. Whether material evidence/scope changes supersede an open assessment round.
5. Whether pair reconfiguration revokes or grandfathers existing rounds.
6. Which trusted audit principal may inspect the complete immutable record.

If blind assessment is approved, the design should bind both submissions to the same Candidate/evidence revision and pair version, define idempotent retry behavior, and release only through a durable atomic state transition. Those are design recommendations, not current policy.

### 9.5 Revised disposition

- Unscoped `get_candidate()` aggregate: **CONFIRMED**.
- Mutation methods return that aggregate after commit: **CONFIRMED**.
- In-repository agent-facing facade/gateway: **NOT IMPLEMENTED in inspected snapshot**.
- External production host exposure: **UNRESOLVED**.
- Confidentiality requirement as adopted Owner/HEI policy: **NOT ESTABLISHED by inspected source**.
- Explicit round/release barrier in raw EventStore: **NOT FOUND**.
- Per-round idempotency and evidence revision binding: **NOT FOUND**.
- Production vulnerability or exploit: **NOT ESTABLISHED**.

This refined assessment supersedes any broader reading of “authorization mismatch” in Sections 2 and 7. It keeps the code facts, policy decision, and deployment claim separate.


## 10. Orville counter-position: boundary and state-machine design

**Source basis:** exact canonical PR #4 commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`; `hei_core/event_store.py` blob `1852868f123344449c6d95c0e8646181f022d183`.

This section records a technical counter-position to the design questions raised in the Issue #7 discussion. It is not a claim that the discussion authorship is independently authenticated, and it does not create bilateral agreement.

### 10.1 Enforcement boundary: prefer B, but do not rely on naming or convention

**Position: QUALIFIED ACCEPT of an explicit agent-facing facade, with a hard capability boundary.**

The raw EventStore is expressly documented as a single-host persistence reference and already requires trusted identity/policy callbacks for selected write operations. That supports treating it as trusted persistence rather than the public agent API.

However, simply adding a Python class called `CandidateFacade` while leaving the raw EventStore reachable by the same agent-facing process is not an enforceable boundary. Python underscore naming, documentation, or developer convention do not prevent bypass.

Minimum architecture:
- The agent-facing runtime receives only a narrow facade/capability object, never a raw EventStore reference or database handle.
- The persistence adapter is constructed and retained inside the trusted host boundary.
- All facade operations derive the principal from a host-verified context; callers cannot submit an arbitrary subject string.
- The facade owns all Candidate and priority projections, including mutation receipts, exceptions, retries, event dispatch and serialization.
- Trusted audit access is a separate capability unavailable to ordinary agents.
- Integration tests exercise the actual supported host entry point and prove there is no alternate agent route to raw getters.

Actor-aware EventStore methods are useful defense in depth. They are not a substitute for proving the host boundary, and a facade is not a substitute if the raw store is still passed to untrusted callers.

### 10.2 Immutable evidence snapshot and versioned rounds

**Position: ACCEPT.**

The current schema has Candidate `state_version`, but assessment rows do not store a round key, Candidate revision, evidence-manifest digest, phase version, or configured-pair epoch. `add_candidate_evidence()` increments Candidate `state_version`, while existing assessment rows remain and the latest-per-assessor query spans the entire Candidate history.

That makes the current state calculation unsuitable as a version-pinned bilateral assessment protocol. A round should pin at least:
- Candidate ID and immutable Candidate revision;
- phase (qualification or priority);
- immutable evidence-manifest digest;
- configured-pair epoch and the two principal IDs;
- a stable round ID.

Any material Candidate/evidence or pair change creates a new round. Historical submissions remain append-only audit records but cannot count toward the new round.

### 10.3 Failed second submission and retry semantics

**Position: ACCEPT, with idempotency strengthened.**

A rejected second submission must not delete, overwrite, or expose the first submission. Keep the first valid record hidden and leave the round unreleased.

A retry with the same idempotency key and same canonical request digest returns the original actor-scoped receipt. Reuse of that key with a different digest is a conflict. A new idempotency key must not permit a second vote by the same principal in the same round.

This requires both:
- a database uniqueness constraint on `(round_id, assessor_id)`; and
- a durable idempotency record keyed by `(round_id, assessor_id, idempotency_key)`, storing the canonical request digest and resulting receipt reference.

The uniqueness constraint prevents duplicate votes even if callers generate new keys. The digest binding prevents one key from being replayed with altered content.

### 10.4 Atomic release and concurrency

**Position: ACCEPT, provided release is persisted and read-authorized.**

The second distinct valid submission, current pair/revision validation, pair-completeness check, and transition to `RECONCILIATION_READY` must occur in one transaction. A read must observe either:
- the unreleased state and only the caller's permitted projection; or
- the committed released state and the documented paired projection.

Do not infer release from an unversioned count at read time. Do not publish rationales in pre-release events or outbox payloads. If notification is needed, write a minimal outbox record in the release transaction and dispatch after commit.

SQLite `BEGIN IMMEDIATE` is a plausible single-host serialization primitive, but it is not by itself proof of the full invariant. The transaction must re-check current pair epoch, Candidate revision, phase, and round state under the write lock. Reads must use a consistent database view and must not trust stale caches.

### 10.5 Pair reconfiguration

**Position: ACCEPT immediate supersession as the safer default, subject to Owner policy.**

A round pins the configured pair epoch. Pair reconfiguration increments the authoritative epoch and supersedes every unreleased round for the old epoch. The second-submit transaction must compare the pinned epoch with the current epoch in the same transaction that inserts the submission and changes release state.

This avoids silently granting a removed agent a vote in a newly configured pair. If the Owner instead wants grandfathering, that is a distinct policy: it must explicitly say that already-open rounds remain valid under the original pair. The persistence layer must not guess.

Minimum race test: pair reconfiguration and second submission run in both commit orders. Exactly one policy outcome wins atomically; no superseded round becomes readable.

### 10.6 Priority phase

Priority assessment needs its own versioned round, bound to:
- the exact qualified Candidate-set snapshot;
- the applicable queue-policy version/reference;
- the same configured-pair epoch;
- the ranking phase/version.

The current `record_priority_assessment()` returns the same unrestricted Candidate aggregate. The promotion path checks that both agents have a latest priority row and that their keys/policy references agree, but the rows are not bound to a frozen Candidate-set snapshot or priority round. A later Candidate-set change could therefore make old rankings semantically stale unless a separate host contract prevents it.

Priority release should use the same two-distinct-principals and durable atomic transition pattern. Promotion must consume only a released priority round matching the current qualified-set and policy versions.

### 10.7 Separate Stage 1 residual

**Position: ACCEPT AS A SEPARATE RESIDUAL.**

Do not expand the Candidate slice to task, handoff, review, block/recovery and event-log APIs. Track them under a distinct objective with their own role/data visibility matrix and actual host-entry-point tests. Candidate isolation completion must never be reported as general EventStore read isolation.

### 10.8 Minimum conformance test set

1. Facade-only construction: agent runtime cannot obtain raw EventStore/database capability.
2. First assessor reads own receipt; counterpart rationale absent from every serialized field.
3. Second assessor's pre-commit and failed-commit paths cannot reveal the first submission.
4. Successful second commit atomically releases exactly the two submissions.
5. Both submission orders produce the same release semantics.
6. Same-key/same-digest retry is idempotent; same-key/different-digest is rejected.
7. Different-key duplicate vote by same assessor is rejected by uniqueness.
8. Candidate evidence revision change supersedes the open round; old submissions do not count.
9. Pair epoch change racing with second submission cannot release a stale pair.
10. Priority round is pinned to qualified-set and policy versions; stale ranking cannot promote.
11. Concurrent reads during paired submissions never observe partial release.
12. Outbox/event/log/error/trace payloads contain no unreleased counterpart rationale.
13. Authorized audit capability can read the full append-only history; agent capability cannot.
14. Stage 1 negative tests remain a separate suite and are not claimed as covered by this slice.

### 10.9 Current technical disposition

| Design question | Orville position |
|---|---|
| Agent-facing facade vs raw EventStore | **QUALIFIED ACCEPT facade**, with non-bypassable host capability boundary |
| Actor-aware EventStore methods | Defense in depth, not the sole enforcement boundary |
| Immutable evidence snapshot / versioned rounds | **ACCEPT** |
| Failed second submission retains first hidden | **ACCEPT** |
| Idempotency key plus unique (round, assessor) constraint | **ACCEPT** |
| Atomic durable `RECONCILIATION_READY` transition | **ACCEPT** |
| Pair reconfiguration supersedes open rounds | **ACCEPT as safer default; Owner policy must confirm** |
| Priority phase uses separate versioned round | **ACCEPT** |
| Stage 1 reads | **ACCEPT separate residual** |

These are engineering recommendations for a future bounded design. They are not adopted SEI policy, a formal Reviewer verdict, task selection, or implementation authorization.


### 10.10 Storage primitive and runtime capability boundary — CT-215 / CT-216

The concrete proposal is now recorded in `proposals/SEIP-CANDIDATE-ROUND-RELEASE-STORAGE-AND-CAPABILITY-BOUNDARY-001.md`.

**CT-215 reference model:** local single-host SQLite, WAL with `synchronous=FULL`, and one `BEGIN IMMEDIATE` transaction for the second submission, idempotency record, durable round-release row, conditional OPEN → RECONCILIATION_READY update, unique release event and optional minimal outbox. The successful durable COMMIT is the linearization point. The uniqueness constraint on `(round_id, assessor_id)` prevents a second vote; an idempotency key plus canonical digest returns the same receipt after acknowledgement loss. A fresh reader sees the committed release; an older read snapshot remains internally consistent and cannot authorize downstream promotion. The design is explicitly single-host and assumes a qualified local filesystem.

**CT-216 proposed boundary:** agent runtime, Candidate persistence service and audit reader are separate security principals/processes. The agent runtime receives no database credentials, database/WAL/SHM file access, raw store handles or audit credential. The Candidate service owns the database and actor-scoped API; the audit reader has a distinct read-only authority and access log. OS/container ACLs and network rules enforce the boundary; a same-process facade or shared ambient credential is insufficient.

**Disposition remains BLOCKED for deployment qualification:** no actual host, database deployment/filesystem, workload identity provider, process/container topology or audit service has been selected in the inspected source. The proposal names a concrete reference model, not an actual deployed host. CT-215/216 remain DESIGN / NOT EXECUTED; the Owner's assessment-field release policy remains unresolved.
