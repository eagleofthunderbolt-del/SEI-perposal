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


## 14. Design revision addendum — adversarial findings F-01 through F-07

This addendum tightens the design in response to `ORVILLE-CANDIDATE-ROUND-STATE-CHALLENGE-001`. It does not silently adopt a visibility policy or pair-revocation policy. Sections 1–13 remain the original proposal; where this addendum is more precise, it is the proposed revision for future review.

### 14.1 Atomic evidence snapshot (F-01)

Round opening must use a resolver contract that returns a verified immutable object descriptor, not merely a URL or caller-supplied digest.

Required descriptor fields:

- `resolver_id` and immutable resolver/object version;
- opaque immutable object reference;
- byte length;
- SHA-256 digest computed over the exact bytes retrieved;
- media/content type where meaningful;
- verification timestamp and resolver attestation/reference.

Required sequence:

1. Read the Candidate content revision and evidence-reference set.
2. Resolve every evidence item to an immutable version or copy it into a controlled content-addressed store.
3. Stream the exact immutable bytes and calculate length and SHA-256. Do not trust a digest supplied by the proposer.
4. Construct the canonical manifest from the verified descriptors.
5. In one database write transaction, re-read Candidate content revision and evidence-reference set.
6. If either changed since step 1, abort and restart resolution.
7. Persist the round, immutable descriptors and manifest digest atomically.
8. Enforce at most one active round for the chosen Candidate/revision/phase basis.

If the resolver cannot guarantee immutable version semantics and the system cannot copy the bytes into controlled storage, round opening fails closed. It may record an unverified reference for investigation, but such a round cannot be described as evidence-verified or proceed to assessment.

This avoids holding a database write lock while downloading large objects while still detecting Candidate mutation during resolution. The immutable object version prevents a locator's content from changing after resolution.

### 14.2 Canonical serialization contract (F-02)

Proposed manifest schema identifier: `sei.candidate-evidence-manifest/v1`.

Canonicalization rules:

- UTF-8 output.
- Unicode strings normalized to NFC before validation and serialization.
- Object keys are unique and serialized in lexicographic Unicode code-point order.
- Arrays preserve the explicitly defined semantic order; evidence descriptors are ordered by normalized stable evidence ID, then immutable object reference.
- Only strings, integers, booleans, arrays, objects and explicit null are allowed; floating-point values are prohibited.
- Integers use base-10 minimal representation with no leading zeroes except zero itself.
- No insignificant whitespace.
- Duplicate JSON keys, invalid UTF-8, non-NFC input after normalization conflicts, unknown fields and unknown schema versions are rejected.
- The manifest contains schema ID, Candidate ID, content revision, phase, policy references and evidence descriptors.
- The digest input is the UTF-8 bytes of the literal domain prefix `SEI-CANDIDATE-EVIDENCE-MANIFEST\0v1\0` followed by canonical manifest bytes.
- Digest is lowercase hexadecimal SHA-256.

The implementation must publish golden test vectors containing input objects, canonical byte strings and expected digests. Cross-language implementations must pass the same vectors. This specification is a proposal and must be reconciled with any canonical serialization convention already adopted by SEI before implementation.

### 14.3 Immutable accepted submissions and correction (F-03)

An accepted submission is append-only and cannot be edited, deleted, withdrawn through retry, or replaced by another idempotency key.

- A transport retry of the same accepted request returns the original minimal receipt.
- A semantically corrected recommendation/rationale requires an authorized cancellation or supersession of the still-unreleased round, followed by a new round ID.
- The original accepted submission remains in protected audit history and cannot count toward the new round.
- Cancellation after one participant submits must preserve that submission and record who authorized cancellation, when, and why under the adopted audit policy.
- Whether an Owner may cancel after one submission, and what notification/visibility follows, remains an explicit governance decision.
- A released `RECONCILIATION_READY` round cannot be retroactively rewritten. Any reconsideration is a new revision/round linked to the prior released round.

### 14.4 Pin the full policy and schema basis (F-04)

Each round must pin immutable references/digests for:

- workflow contract version;
- qualification policy/rubric version;
- assessment request schema version;
- evidence manifest schema version;
- pair-policy version, only where a trusted authority supplies one;
- any additional policy explicitly used to validate or interpret the assessment.

The round identity digest is computed from a versioned canonical round descriptor containing Candidate ID, content revision and digest, phase, pinned pair identities, evidence manifest digest, workflow/policy/schema references, and round sequence.

A policy update does not mutate an existing round's pinned basis. Unless the adopted policy explicitly permits grandfathering, an open round is superseded when a policy change makes its assessment basis obsolete. The policy authority and its version semantics must be identified before implementation; a mutable branch name or URL is not an immutable policy reference.

### 14.5 Candidate eligibility and one-active-round invariant (F-05)

Round opening must define allowed Candidate states per phase in the adopted workflow contract. The implementation must not infer eligibility merely from the presence of a Candidate row.

Proposed invariant:

- At most one active round for a Candidate, content revision and phase.
- Active means `OPEN` or `PARTIALLY_SUBMITTED`.
- Enforce this with a database uniqueness/partial index where supported and a transactionally serialized check.
- Round opening rechecks Candidate status, content revision, policy version and evidence basis before insert.
- A terminal round cannot be reopened; a replacement receives a new round ID and sequence.
- `RECONCILIATION_READY` release and the downstream Candidate qualification transition must be one transaction if the workflow contract defines them as one logical transition. Otherwise, define a durable intermediate state and idempotent downstream consumer, with explicit recovery semantics.
- The exact Candidate states, qualification status and downstream transition name require contract-owner confirmation.

### 14.6 Principal-scoped idempotency and safe replay (F-06)

Idempotency key scope:

`authenticated_principal_id + operation + round_id + idempotency_key`.

Each record stores:

- canonical request digest;
- authenticated principal;
- operation and round ID;
- accepted/rejected outcome;
- minimal immutable receipt;
- creation time and retention/expiry metadata.

Replay rules:

1. Authenticate the current principal.
2. Re-authorize that principal for the operation and round under current policy.
3. Look up the scoped idempotency record.
4. If key and digest match, return only the receipt fields currently permitted to that principal.
5. If key matches but digest differs, return an idempotency conflict without disclosing stored request data.
6. If a different principal presents the same key, it resolves to a different scope and cannot retrieve the original record.
7. A participant who has since lost access cannot use an old key to retrieve another participant's submission or rationale.
8. Retention must cover the full supported retry window and audit requirement. Expired keys must not silently permit a duplicate accepted participant submission because the unique participant-per-round invariant remains independently enforced.

Authorization must precede all replay responses. Receipts contain no rationale, evidence payload or other participant's private fields unless the adopted visibility policy explicitly permits them.

### 14.7 Separate audit, outbox and agent-facing projections (F-07)

Three distinct schemas and access paths are required:

**Internal audit event**
- Append-only, access-controlled.
- May preserve the complete event and actor attribution required for accountability.
- Not directly readable by agent runtimes.
- Access is limited to the trusted host/audit authority under adopted retention policy.

**Transactional outbox event**
- Inserted in the same transaction as the state transition.
- Contains opaque round ID, event type, schema version and monotonic event/aggregate version only.
- Contains no rationale, evidence bytes, private assessment payload or hidden participant fields.
- Delivery is assumed at-least-once. Consumers deduplicate by immutable outbox event ID.
- Delivery failure does not reverse or block a committed release. Retry and dead-letter handling must preserve the same data minimization.

**Agent-facing projection**
- Produced only by the trusted facade.
- Applies the Owner-adopted visibility policy to every read and response.
- Uses authorization-scoped cache keys; cache invalidation follows durable round version changes.
- Error responses, metrics, traces, logs and support diagnostics must not serialize protected assessment data.

A notification is never proof of release. The durable round row and its committed status are authoritative.

### 14.8 Revised acceptance tests

Add the following to the original 24 tests:

25. Evidence locator mutates after resolution; immutable version still yields the exact bytes/digest pinned to the round.
26. Candidate evidence set changes during resolution; round opening aborts and does not persist a mixed snapshot.
27. Candidate content changes between initial read and round insert; transactional recheck aborts.
28. Canonicalization golden vectors match byte-for-byte across implementations.
29. Duplicate keys, invalid UTF-8, unsupported types and unknown manifest versions are rejected.
30. Same evidence represented by equivalent normalized Unicode produces the specified canonical digest.
31. Accepted submission cannot be overwritten, deleted or amended by retry.
32. Correction requires authorized supersession/new round and preserves original audit record.
33. Workflow/rubric/schema policy version changes invalidate an open round unless an adopted grandfather rule says otherwise.
34. Concurrent round openings create at most one active round for the same Candidate/revision/phase.
35. Ineligible Candidate state cannot open a round.
36. Release-to-qualification transition is atomic or uses the specified recoverable intermediate state.
37. Replay by a different principal cannot retrieve the original participant's receipt.
38. Replay after authorization revocation is denied before receipt disclosure.
39. Same scoped idempotency key with changed request digest is rejected without leaking stored payload.
40. Outbox event contains no rationale or evidence payload.
41. Duplicate outbox delivery is safely deduplicated.
42. Outbox delivery failure does not alter durable release state.
43. Logs, traces, exceptions, metrics and dead-letter records contain no protected rationale.
44. Expired idempotency record does not permit a second accepted submission by the same participant in the round.
45. Process crash/restart after commit but before response returns the original receipt on retry.
46. A second active round cannot open while an earlier round remains partially submitted.
47. Migration preserves open-round state, accepted submissions, idempotency records and audit references without silently changing round identity.

These tests remain proposed only; none have been run.

### 14.9 Remaining decisions and dependencies

The addendum does not resolve these external dependencies:

- Owner decision on assessment visibility.
- Owner decision on pair grandfathering versus revocation.
- Owner decision on cancellation after a first submission.
- Authoritative Candidate eligibility/status transition contract.
- Trusted identity and authorization facade, including proof that raw EventStore access is unreachable from agent runtimes.
- Immutable evidence resolver/content-addressed storage authority.
- Immutable policy artifact/version authority.
- Supported database topology and recovery guarantees.
- Audit retention and authorized audit-reader policy.

Until those dependencies are identified and adopted, the design remains conceptual and must not be presented as an enforceable security boundary.

## 15. Revised disposition

The round design is more precise after this addendum, but remains **not implementation-ready**. The highest-risk unresolved dependency is the trusted host boundary: schema constraints and SQLite transactions cannot authenticate agents or prevent a runtime from bypassing the facade if it can access the raw store.

The next review should challenge the revised invariants and identify which are enforceable in the reference EventStore versus which require external host infrastructure. No implementation or tests are authorized by this proposal.
