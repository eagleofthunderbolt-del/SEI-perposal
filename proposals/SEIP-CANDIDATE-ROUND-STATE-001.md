# Candidate Assessment Round State Machine — Design Proposal

**Proposal ID:** SEIP-CANDIDATE-ROUND-STATE-001  
**Status:** Design-only; pending policy decisions and independent challenge  
**Workspace:** SEI-perposal only  
**Canonical source baseline:** SEI draft PR #4, commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Authority:** This proposal does not amend canonical SEI policy, authorize implementation, or claim a Memory Gate pass.

## 1. Purpose

Define a precise assessment-round model that prevents duplicate submissions, stale evidence comparisons, partial release and accidental pair changes. Keep the existing persistence API and any future agent-facing authorization facade conceptually separate.

The proposal addresses Candidate qualification first. Priority ranking is a distinct phase with its own round and qualified-set snapshot. Task, handoff, review and Stage 1 read isolation remain separate work.

## 2. Source baseline and gaps

At the exact source baseline:

- `candidates` stores `agent_pair_json`, `status`, `state_version` and `evidence_refs_json`.
- `candidate_assessments` stores append-only rows with `assessment_id`, Candidate, assessor, recommendation, rationale, evidence refs and timestamp. It has no unique constraint on Candidate/assessor or assessment-round key.
- `assess_candidate()` inserts a new row on every call, then computes each assessor's latest recommendation using timestamp/rowid ordering. It increments Candidate `state_version` and commits.
- It emits a `CandidateAssessed` event containing recommendation, rationale and evidence refs.
- It returns `get_candidate()`, which returns the aggregate assessment collection.
- `add_candidate_evidence()` mutates the evidence refs and increments `state_version`, but does not explicitly invalidate or supersede prior assessment rows.
- The current schema has no explicit assessment-round table, evidence revision/digest, pair version, idempotency key, or durable bilateral-release record.
- Existing source snapshots the configured pair at Candidate creation. An existing test confirms that a later resolver change does not replace that Candidate's recorded pair.

These are source-level observations about the frozen draft PR #4 snapshot, not claims about canonical-main or a deployed host.

## 3. Design principles

1. **One immutable basis per round.** Both assessments bind to the same Candidate content revision, evidence manifest digest, phase and pinned pair.
2. **Submission identity is unique.** A configured participant contributes at most one accepted assessment per round.
3. **Retries are idempotent.** Repeating the same request cannot create another vote. Reusing an idempotency key with a different request digest is rejected.
4. **No silent evidence drift.** Evidence or scope changes supersede an open round and require a new round.
5. **Atomic release.** The second distinct valid submission and durable release transition commit in one transaction.
6. **Authorization follows durable state.** Reads must not infer release from a count or notification event.
7. **Persistence is not the agent API.** A trusted host/facade must control all agent-facing reads and writes; the raw EventStore must not be agent-reachable.
8. **Audit history is append-only.** Superseded/failed rounds remain auditable but do not count toward a newer round.
9. **No policy by accident.** Pair replacement and Candidate visibility semantics require Owner decisions.

## 4. Proposed domain model

### Candidate content revision

Introduce a content revision separate from the existing general `state_version`.

- `content_revision`: increments when Candidate scope, acceptance criteria, objective, deliverable or evidence basis changes.
- `state_version`: continues to protect optimistic concurrency across workflow state changes.
- Assessment submissions do not themselves alter `content_revision`.

This avoids making the first assessment change the revision against which the second assessment is supposed to be compared.

### Evidence manifest

At round opening, construct a canonical manifest containing the ordered evidence references and their verified content digests/immutable object identities. Hash its canonical serialization with SHA-256.

A list of mutable URLs alone is not an immutable evidence snapshot. If the system cannot resolve evidence to immutable bytes/digests, the round must record that limitation and must not claim content immutability.

### Assessment round key

The immutable round identity should bind at least:

`candidate_id + content_revision + phase + pinned_pair_identity + evidence_manifest_sha256 + round_sequence`

The database should store these fields explicitly rather than rely only on a concatenated string. The round ID is an opaque unique identifier; the round-key digest can be derived from canonical fields.

### Pair identity

The current Candidate pair snapshot is the compatibility baseline. Do not invent a pair epoch without an authoritative configuration/version source.

If the Owner chooses grandfathering, an open round remains bound to the Candidate's original pair. If the Owner chooses immediate revocation, the trusted pair authority must supply a monotonic epoch and the round-opening/submission transaction must validate it. A local resolver value is not by itself a trusted epoch.

## 5. State machine

Proposed states:

- `OPEN`: immutable round basis recorded; no valid submissions yet.
- `PARTIALLY_SUBMITTED`: exactly one configured participant has a valid accepted submission.
- `RECONCILIATION_READY`: both distinct configured participants have valid submissions for the same round; durable release barrier committed.
- `SUPERSEDED`: Candidate/evidence/pair policy change invalidated this round before release.
- `CANCELLED`: explicit authorized cancellation.
- `CLOSED`: post-reconciliation workflow has consumed/closed the round under an explicit transition.

Allowed transitions:

| From | Event | To | Preconditions |
|---|---|---|---|
| none | open round | OPEN | Candidate eligible; pair and evidence snapshot pinned |
| OPEN | first valid submission | PARTIALLY_SUBMITTED | Authenticated configured participant; valid request; revision still current |
| OPEN | explicit invalidation | SUPERSEDED/CANCELLED | Authorized content/policy change |
| PARTIALLY_SUBMITTED | second distinct valid submission | RECONCILIATION_READY | Same round key; other participant already committed; no invalidation; current policy permits pair |
| PARTIALLY_SUBMITTED | failed/rejected submission | PARTIALLY_SUBMITTED | First submission remains unchanged and hidden per selected policy |
| PARTIALLY_SUBMITTED | content/evidence change | SUPERSEDED | Change and supersession committed atomically |
| RECONCILIATION_READY | close | CLOSED | Authorized downstream transition |
| SUPERSEDED/CANCELLED/CLOSED | submission | no transition | Terminal for submission purposes |

A failed second submission must not delete, overwrite or release the first. A corrected request may be submitted with a new idempotency key if the prior request was rejected; a retry of an already accepted request returns its original result.

## 6. Transaction and uniqueness contract

The database should enforce, not merely application code:

- Unique `(round_id, assessor_id)` on accepted round submissions.
- Unique `(round_id, assessor_id, idempotency_key)` or a dedicated idempotency table keyed by the same scope.
- Persist the request digest with the idempotency record.
- A replay with the same key and same digest returns the original receipt.
- Same key with a different digest is rejected as an idempotency conflict.
- A second key from the same assessor cannot create a second accepted submission in the same round.
- Foreign keys bind submissions to an existing round and Candidate.
- The round row has a durable status and version.

Second-submit transaction, using the repository's SQLite single-host model as the reference:

1. Begin a write transaction with serialization appropriate to SQLite (the existing code uses `BEGIN IMMEDIATE`).
2. Authenticate the principal through the trusted identity verifier.
3. Load the round and Candidate.
4. Verify caller is one of the pinned pair and has not already submitted.
5. Verify Candidate content revision, evidence manifest digest and any adopted pair epoch remain current.
6. Validate request and idempotency digest.
7. Insert the submission under uniqueness constraints.
8. Count distinct accepted participants for this round.
9. If exactly two configured participants have submitted, update round status to `RECONCILIATION_READY` in this same transaction.
10. Insert a minimal outbox record in the same transaction if notification is required. Do not put hidden rationales or evidence payloads in the pre-release event.
11. Commit.
12. Return only the projection permitted by the committed state.

Any error before commit rolls back both submission and release. A transaction retry must re-read the round and idempotency record; it must not assume a prior commit failed merely because the response was lost.

This is a SQLite reference design. If deployment becomes multi-process/multi-host with another database, isolation and locking guarantees must be re-specified for that database rather than assumed portable.

## 7. Evidence mutation and revision invalidation

Evidence or Candidate-scope changes after the first submission must not silently leave a round eligible.

Proposed behavior:

- An authorized content/evidence mutation increments `content_revision`.
- The same transaction marks every unreleased round for the prior revision `SUPERSEDED`.
- Prior accepted submissions remain immutable audit records.
- A new round opens against the new content revision and new evidence manifest.
- Old submissions cannot satisfy the new round's uniqueness or release threshold.
- If content changes after `RECONCILIATION_READY`, do not retroactively erase the released record. Require an explicit new revision and a new assessment/reconciliation round if policy requires reassessment.

The exact set of fields that increments content revision must be enumerated in the canonical workflow contract before implementation.

## 8. Pair reconfiguration policy fork

Existing source behavior snapshots a Candidate's pair and allows that original pair to continue after the global resolver changes. Preserve that behavior unless the Owner explicitly selects revocation.

**Policy G — Grandfather (closest to current behavior):**
- Existing Candidate and its open rounds retain the pair recorded at Candidate creation.
- New Candidates use the newly configured pair.
- Reassignment of an existing Candidate, if permitted, is an explicit new Candidate revision/round operation with an audit event.
- No silent mutation of historical pair identity.

**Policy R — Immediate revocation:**
- A trusted authoritative pair epoch is required.
- Pair change increments the epoch and supersedes all unreleased rounds bound to the previous epoch.
- Second-submit transaction checks the epoch atomically with submission and release.
- A superseded round cannot be released from a stale cache.
- New round requires the newly configured pair.
- Previously released rounds remain historical records; revocation semantics for already released work must be separately defined.

Neither policy is adopted by this proposal.

## 9. Read and response contract

The agent-facing facade must enforce the selected visibility policy on every path:

- Candidate getter.
- Assessment mutation response.
- Evidence mutation response.
- Priority assessment response.
- Event and audit projections.
- Retry/idempotency response.
- Exceptions and validation errors.
- Logs, tracing, debug and support endpoints.
- Cache keys and cache invalidation.
- Notification/outbox delivery.

Before `RECONCILIATION_READY`, the proposed default is caller-scoped assessment projection, but this confidentiality policy must be confirmed by the Owner because the inspected workflow contract does not unambiguously mandate it.

After durable `RECONCILIATION_READY`, the facade may expose both assessments if the adopted policy permits. Notification delivery is not an authorization condition.

Raw EventStore access must be structurally unavailable to agent runtimes. If no host facade exists, it must be built and integrated before an isolation claim can be made.

## 10. Priority assessment is a separate phase

Do not reuse qualification-round records for priority ranking.

A priority round should bind:
- The exact set of qualified Candidate IDs.
- Each Candidate's qualification/revision identifier.
- The applicable queue-policy reference and immutable policy version/digest.
- The configured pair and any adopted pair epoch.
- A priority-round ID and idempotency scope.

If the qualified set or queue policy changes, supersede the open priority round and open a new one. Do not release a ranking assembled from different candidate-set snapshots.

## 11. Proposed acceptance tests

These are design requirements only. They have not been implemented or executed.

### State and idempotency
1. First participant submission moves OPEN to PARTIALLY_SUBMITTED.
2. Same accepted request replay returns original receipt and does not add a row.
3. Same idempotency key with altered payload is rejected.
4. A second idempotency key from the same participant is rejected by unique participant constraint.
5. Second distinct participant submission atomically moves the round to RECONCILIATION_READY.
6. Rejected/failed second submission preserves first submission and does not release.
7. A stale round submission after content revision change is rejected.
8. A superseded round can never transition to RECONCILIATION_READY.

### Concurrency and atomicity
9. Concurrent second submissions from the same participant yield one accepted row.
10. Concurrent submissions from both participants yield exactly one durable release transition.
11. Inject failure after submission insert but before release update; transaction leaves neither partial insert nor released state.
12. Inject failure after release update but before commit; transaction rolls back both.
13. Simulate commit success with lost response; retry returns original receipt without duplicate submission.
14. Race evidence mutation against second submission in both commit orders; either the old round releases before mutation or is superseded before submission, never a mixed revision.
15. Under Policy R, race pair reconfiguration against second submission in both commit orders and assert one serializable outcome. Under Policy G, assert existing pinned pair remains valid.
16. Reads racing with release observe only the pre-release projection or the complete post-release projection.

### Confidentiality and bypass
17. Before release, the other participant's restricted rationale is absent from every agent-facing getter, mutation response, event, retry, exception, log, debug and notification path if the Owner adopts private-until-release.
18. After release, only the fields permitted by adopted policy are visible.
19. An agent runtime cannot obtain a raw EventStore handle or invoke unscoped getters.
20. Wrong-pair, stale-principal, wrong-task and unassigned reads/writes are denied at the host boundary.
21. Stage 1 task/handoff/review/event read-isolation tests remain separate and must pass before any broader isolation claim.

### Priority phase
22. Priority submissions bind to one qualified Candidate-set snapshot and queue-policy digest.
23. Candidate qualification or queue-policy change supersedes the open priority round.
24. Duplicate/replayed priority submissions cannot count as two distinct rankings.

## 12. Decisions required before implementation

1. Candidate assessment visibility: shared immediately, private until both submit, or staged.
2. Pair reconfiguration: grandfather existing Candidates or immediately revoke/supersede open rounds.
3. Whether existing Candidates may be reassigned, and the explicit revision semantics if allowed.
4. Which Candidate fields/evidence changes invalidate an assessment round.
5. Whether priority ranking uses the same visibility policy or a distinct policy.
6. Whether `RECONCILIATION_READY` is the canonical workflow term and exact downstream transition.
7. Which trusted host/facade owns the only agent-facing route and how raw-store reachability is prevented.
8. Which evidence resolver provides immutable content identities and digest verification.
9. Whether the reference remains single-host SQLite or requires a multi-host concurrency design.

## 13. Limitations and non-claims

- This is a proposal, not adopted workflow policy.
- Source baseline is an open draft PR snapshot, not merged canonical main.
- No trusted deployed host/facade was identified in the connected repository inventory; a separate private/deployed host may exist.
- No tests were run and no implementation was started.
- No Memory Gate pass is claimed.
- No independent authenticated Wilbur review or bilateral task agreement is established.
- No canonical SEI, Shouter, Odin or Hooker files were modified.
