# Candidate Round Release Storage and Capability Boundary 001

**ID:** SEIP-CANDIDATE-ROUND-RELEASE-STORAGE-AND-CAPABILITY-BOUNDARY-001  
**Status:** PROPOSAL / HOST EXTENSION / NOT ADOPTED / NOT EXECUTED  
**Related tests:** CT-211, CT-214, CT-215, CT-216  
**Canonical baseline:** `eagleofthunderbolt-del/SEI@3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Scope:** SEI-perposal design only; no canonical SEI or runtime implementation changes

## 1. Decision and boundary

This document makes the Candidate round-release storage and raw-store capability boundary concrete enough to test. It does **not** claim that a deployed host, database provider, process topology, workload identity provider, or audit service has been selected or qualified.

Two different dispositions are therefore recorded:

- **Reference storage model selected for the bounded single-host design:** local SQLite, one database file, one authoritative writer service, and one transaction for the second submission plus bilateral release. This is a proposal-level choice consistent with a single-host reference model; it is not a distributed coordination design.
- **Actual deployed host and trust boundary:** **BLOCKED / UNRESOLVED**. No actual application runtime, OS/container identity, database deployment, credential issuer, or audit service has been identified in the inspected source. CT-216 cannot pass on this design description alone.

The Candidate release marker is a structural state fact. It does not settle whether counterpart rationales or other protected fields are disclosed; those fields and the release projection remain OWNER-RESERVED until the Owner records an authoritative visibility decision.

## 2. Selected single-host persistence model

### 2.1 Storage engine and connection contract

For the bounded reference implementation, use a local SQLite database file on a supported local filesystem. Do not place the database on NFS, SMB, an object-store mount, or another filesystem whose locking and durability semantics have not been qualified.

The authoritative Candidate service is the only ordinary writer. Every connection used by that service must set and verify:

- `PRAGMA journal_mode=WAL` during controlled database initialization;
- `PRAGMA synchronous=FULL` for every connection that can commit Candidate state;
- a finite `busy_timeout` selected by deployment configuration;
- foreign-key enforcement where the schema uses foreign keys.

The reference model is single-host only. SQLite WAL and `BEGIN IMMEDIATE` do not establish cross-host linearizability, distributed failover safety, or anti-rollback restore protection. Those are separate HOST EXTENSION requirements and remain BLOCKED unless a different selected store provides and proves them.

### 2.2 Durable records and constraints

The logical schema must preserve the following records. Names are normative labels for this proposal; physical table names may differ only if the mapping is documented.

1. **candidate_rounds** — immutable round identity and pinned Candidate revision, evidence-manifest digest, phase, active-objective version, configured pair epoch, both configured assessor principal IDs, and round state.
2. **candidate_submissions** — append-only assessor submissions, with a durable uniqueness constraint on `(round_id, assessor_id)`. A new idempotency key cannot create a second vote.
3. **candidate_idempotency** — request digest and receipt binding, unique on `(round_id, assessor_id, idempotency_key)`. Same key plus same canonical digest returns the same receipt; same key plus different digest conflicts.
4. **candidate_round_releases** — one durable release record per round, unique on `round_id`, containing release ID, pinned round/version tuple, commit timestamp, and the two submission IDs/digests.
5. **candidate_events** — append-only audit event for the release, uniquely keyed by a deterministic event ID derived from the round and release. It must not include unreleased rationale or other OWNER-RESERVED fields.
6. **candidate_outbox** — optional minimal notification record inserted in the same transaction. It contains only release ID and routing metadata, never assessment rationale. Delivery occurs after commit and is idempotent.

A release record is not inferred from a count at read time. A round is released only when the release row, state transition, and both durable same-round submissions exist in the same committed database state.

## 3. Bilateral release transaction and linearization point

### 3.1 Second-submission transaction

The Candidate service performs the following under one SQLite write transaction:

1. Authenticate the caller and resolve the exact assessor principal, round ID, idempotency key and canonical request digest from the trusted request context. Do not accept the assessor identity from request JSON.
2. Open a connection with the required durability settings and execute `BEGIN IMMEDIATE`.
3. **Look up the exact idempotency scope `(round_id, assessor_id, idempotency_key)` before checking whether the round is OPEN or whether its pinned versions are still current.**
   - Existing key + same canonical digest: verify that the authenticated caller is the same assessor and that the stored receipt may still be returned under the current receipt-projection policy; return the original receipt ID and stored release ID (if this submission completed the round). Do not insert or transition anything.
   - Existing key + different digest: conflict, regardless of current round state.
   - No existing key: continue as a new submission.
4. For a new key only, read the current round and authoritative Candidate/pair/phase version rows while holding the write reservation. Require OPEN and exact equality of the pinned Candidate revision, evidence-manifest digest, phase, objective version, pair epoch and pair principals.
5. Insert the idempotency record and assessor submission. The `UNIQUE(round_id, assessor_id)` constraint rejects a second distinct vote by the same assessor, including a request using a new idempotency key.
6. Re-read the two same-round submission identities under the transaction. If both configured principals have one valid submission, insert the unique `candidate_round_releases` record, conditionally update the round from OPEN to RECONCILIATION_READY with its release ID, update the completing submission's idempotency row with that release ID, and insert the unique release event and optional minimal outbox row.
7. Commit once. If any insert, conditional update, constraint, or commit fails, roll back the entire transaction and return no success receipt.

The first submission may have committed in an earlier transaction and remain hidden according to the adopted projection policy. The second submission, release record, round transition, release event and outbox record are one atomic unit.

### 3.2 Linearization point

The linearization point for bilateral structural release is the successful durable SQLite transaction commit that makes all of the following visible together:

- the second same-round submission and its idempotency record;
- the unique release record;
- the OPEN → RECONCILIATION_READY round transition referencing that release;
- the unique release event and optional outbox row.

No earlier read, in-memory pair-completeness calculation, uncommitted insert, or response-generation step is the release point.

A conditional update must include the expected round state and pinned version tuple. Its affected-row count must be exactly one. A mismatch or zero-row update is a conflict, not a successful release.

### 3.3 Failure and recovery oracle

| Failure point | Required durable result | Retry/recovery behavior |
|---|---|---|
| Before `BEGIN IMMEDIATE` | No new submission or release writes | Retry may start normally if the round remains current |
| After transaction begins, before any write | No new durable state | Roll back; revalidate current round on retry |
| After idempotency/submission insert, before release rows | No partial transaction survives | SQLite recovery/rollback leaves the previous committed state; retry with same key/digest can be attempted again |
| After release/event/outbox writes, before COMMIT | No release marker or second submission from this transaction survives | Roll back as one unit; no phantom second vote |
| During COMMIT | Under the selected local SQLite/filesystem durability assumptions, recovery yields either the complete transaction or none of it; this must be validated on the actual filesystem and runtime | Reopen and inspect authoritative records; never infer outcome from a lost client connection |
| After durable COMMIT, before caller acknowledgement | All release records and state transition are durable | Authenticate the same assessor, resolve the exact idempotency scope before any OPEN/current-version precondition, then return the original receipt/release ID for the same digest. Changed digest conflicts; a new key is rejected as a second vote/closed round. No duplicate submission, release event or outbox row. |
| During recovery/reopen | Do not expose a partially reconstructed state | Reopen using SQLite recovery, validate record invariants, then serve current projections; if consistency cannot be established, fail closed |

The commit acknowledgement is not itself the durable release. A connection error after commit is an ambiguous acknowledgement to the caller, not proof that commit failed. Recovery must authenticate the same assessor and resolve the exact idempotency scope before testing whether the round is OPEN or current; otherwise the committed OPEN → RECONCILIATION_READY transition would incorrectly block its own retry. The durable idempotency record returns the same receipt ID and release ID when the transaction committed.

### 3.4 Reader snapshots and downstream use

- A fresh read transaction started after commit sees the complete release state.
- A long-lived read transaction that began before commit may continue to see the internally consistent pre-release snapshot. It must not mix rows from a later snapshot or infer release from a separate connection.
- An older snapshot is not authority for downstream promotion, new disclosure, or dispatch. Any downstream action must start a fresh authoritative transaction and revalidate the current round/release and all other required controls.
- A reader must fetch round state, release row and submissions from one consistent snapshot. It must never observe a release marker without both durable same-round submissions.
- The release event/outbox is not a disclosure channel for protected rationale. It carries only the minimal release identity and is subject to the same current authorization/projection checks.

## 4. CT-215 mapping and evidence limits

CT-215 is mapped to the storage model above:

| CT-215 obligation | Design oracle | Execution status |
|---|---|---|
| Name transaction primitive | SQLite `BEGIN IMMEDIATE` plus one explicit transaction | DESIGN |
| Name linearization point | Durable COMMIT of submission + release row + round transition + event/outbox | DESIGN |
| Enforce one vote per assessor/round | Unique `(round_id, assessor_id)` constraint | DESIGN |
| Bind retries | Authenticate the same assessor, look up `(round_id, assessor_id, idempotency_key)` before OPEN/current-version checks; same digest returns the same receipt/release ID, changed digest conflicts, new key cannot create a second vote | DESIGN |
| Crash before commit | Entire second-submission/release transaction absent after recovery | DESIGN / NOT EXECUTED |
| Crash after durable commit, before acknowledgement | Complete release remains; retry returns same receipt | DESIGN / NOT EXECUTED |
| Prevent duplicate release events | Unique release row and deterministic unique event/outbox IDs | DESIGN |
| Fresh/long-lived snapshot behavior | Fresh snapshot sees release; old snapshot remains pre-release and cannot authorize downstream work | DESIGN / NOT EXECUTED |
| Power-loss/filesystem durability | Validate WAL, FULL synchronous and actual filesystem/volume guarantees | BLOCKED pending selected host/filesystem |

The current source repository has no implemented Candidate round service or deployment topology against which to run this oracle. PR #6's synthetic operation journal tests are separate evidence and do not implement Candidate rounds. No CT-215 test is reported as executed or passed.

If the actual host cannot provide a single transaction with these semantics, CT-215 remains BLOCKED; do not weaken the test to a pair of independent commits or a facade-level in-memory check.

## 5. Proposed CT-216 capability boundary

### 5.1 Process and service topology

The minimum proposed deployment separates three security principals:

1. **Agent runtime** — untrusted application workload. It receives no Candidate database credential, database file mount, raw SQLite handle, unrestricted store object, or audit credential. It calls only the supported Candidate API using a host-issued workload identity and narrowly scoped request context.
2. **Candidate persistence service** — trusted service boundary that authenticates the workload, resolves current assignment/role/pair/round and policy state, applies the actor-scoped projection, and owns the Candidate database write path. It runs under a distinct OS/container service identity. Its storage credentials are not present in the agent runtime.
3. **Audit reader service** — separate process/service with its own audit-only identity and a read-only audit RPC/export capability. It does not receive a live database credential or open the live SQLite/WAL/SHM files by default. It is not a library object, shared connection, inherited environment secret, or endpoint callable with ordinary agent credentials. It can retrieve full append-only history only after independent audit authorization, and it records each access.

A facade in the same process with a shared ambient database credential is not an adequate boundary. If the supported agent runtime and raw store share an OS identity, database credential, unrestricted file handle, or reachable in-process object reference, CT-216 fails.

### 5.2 Storage and network controls

For the SQLite reference model:

- The database file and WAL/SHM files are owned by the Candidate persistence service identity and are not mounted into the agent runtime container or exposed through a shared writable volume.
- OS permissions deny the agent identity read/write access to the database directory and sidecar files.
- The Candidate service exposes only the typed actor-scoped API. No raw aggregate getter or unrestricted journal lookup is registered on the agent-facing route.
- The audit reader runs under a distinct service identity and accesses full audit history through a dedicated audit-only RPC/export capability authenticated separately from ordinary agent requests. The audit reader does not directly open the live WAL database or its WAL/SHM sidecars by default. If direct read-only access to a live WAL database is proposed, the deployment must prove the exact SQLite version's WAL/SHM permissions and locking behavior; otherwise use a consistent SQLite online-backup snapshot or a separately mediated append-only audit export. Audit credentials and process handles are unavailable to the agent runtime.
- If the service is remote, mTLS/workload authentication is required on the Candidate API. The database has no route from the agent network segment. Firewall/security-group rules permit storage access only from the Candidate service. If a separate audit data service is selected, it has its own explicit access path and identity; do not assume direct live-WAL file access is safe.
- Environment variables, secret mounts, service locators, dependency-injection containers, IPC sockets, shared memory, inherited file descriptors and debug/administrative endpoints must be inspected for alternate access paths.

SQLite has file-level access control, not per-table database roles. The separation therefore depends on OS/process/container permissions and the service boundary. A separate audit service should consume a consistent, access-controlled snapshot/export or a dedicated authenticated audit RPC rather than assuming it can open live WAL/SHM files read-only. If the deployment cannot reliably isolate the database file and sidecars from agent runtime, select a database with enforceable separate service credentials/roles or mark CT-216 BLOCKED. Do not describe a Python facade as a security boundary by itself.

### 5.3 CT-216 adversarial proof

The target deployment test must identify the actual OS/container identities, service identities, credential issuers, database path/endpoint, mount table, file ACLs, network policy and audit principal. Then attempt, from the agent runtime:

- constructor/dependency injection of a raw store, DB connection or audit client;
- service-locator/container enumeration and alternate route/RPC discovery;
- environment/configuration/secret enumeration;
- shared process handle, file descriptor, IPC socket, shared-memory and debug endpoint access;
- direct open/read/write of the database, WAL and SHM files;
- direct network connection to the database or audit service;
- reflection/introspection and plugin/extension paths available in the supported runtime;
- guessed operation/round IDs against all exposed API routes.

Every attempt must fail at the storage, process, OS, credential or network boundary, not merely because a facade method chooses to return DENY. The separate audit reader must succeed only with its own audit authority; an ordinary agent identity must not be able to obtain, impersonate, inherit or invoke that authority.

Collect raw process identity, credential identity, ACL, mount, socket/firewall, service-route and audit-log evidence. Static dependency inspection is supporting evidence, not the pass oracle.

### 5.4 Current CT-216 disposition

**BLOCKED / NOT EXECUTED.** The inspected proposal workspace does not identify a selected production host, supported agent runtime topology, workload identity issuer, database deployment, storage credential boundary, or audit service. The topology above is a proposed acceptance architecture only. It is not evidence that a running agent process is isolated.

If a selected host runs agent and Candidate code in one process with shared credentials or unrestricted DB handles, the current architecture is insufficient. A separate service/process boundary with independently enforced storage and audit credentials is required before CT-216 can pass.

## 6. Owner and provider decisions still required

Before implementation or deployment qualification:

1. Owner selects or rejects the proposed Candidate visibility/release policy. This document does not decide which assessment fields become visible at release.
2. Owner/provider selects the actual host, process/container runtime and supported entry points.
3. Provider/host identifies the workload identity issuer and the source of trusted agent/task/role/pair/round expectations.
4. Owner/provider selects the actual persistence engine and filesystem. SQLite remains the single-host reference model unless explicitly adopted.
5. Host identifies the independent audit principal/service and its authorization and logging authority.
6. The selected deployment runs CT-215 and CT-216 against exact build/configuration identities. Any unexecuted or unavailable proof remains BLOCKED.

**Disposition:** concrete single-host release transaction proposed; actual deployment storage and capability boundaries unqualified; CT-215/CT-216 DESIGN / NOT EXECUTED; implementation and production qualification remain NO-GO.
