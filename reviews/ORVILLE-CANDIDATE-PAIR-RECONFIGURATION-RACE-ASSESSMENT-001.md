# Orville Technical Assessment — Candidate Pair Reconfiguration Race

**Task context:** SEI issue #7 / SEIP-RESTART-001  
**Prepared:** 2026-12-22  
**Status:** DESIGN-ONLY TECHNICAL ASSESSMENT — OWNER POLICY DECISION REQUIRED  
**Canonical SEI:** read-only  
**Implementation/tests:** NOT PERFORMED.

## 1. Question

Can a Candidate assessment round be released if the configured agent pair changes concurrently with the second assessment submission?

Example:
- Round R is opened under configured pair epoch 4, with agents A and B.
- A submits a valid assessment for R.
- The Owner replaces B with C, creating pair epoch 5.
- B's second submission races with that reconfiguration.

A check performed before the transaction, or against a stale in-memory pair, can incorrectly release a pair that is no longer current.

## 2. Recommended invariant

A round may transition to RECONCILIATION_READY only if its pinned pair epoch is still the authoritative current epoch at the commit point of the second distinct valid submission.

Formally:

release(R) iff R.status = OPEN AND R.pair_epoch = current_pair_epoch AND submissions(R) contain exactly the two distinct members of the configured pair pinned by R AND both submissions bind to the same immutable round key.

The immutable round key should include at least:
- Candidate ID and Candidate revision;
- phase (Candidate assessment or priority assessment);
- evidence-manifest digest;
- configured-pair epoch/version;
- any ranking-set/version identifier required for priority assessment.

The pair epoch is a version identifier, not an identity credential. Authentication of the submitting principal remains a separate requirement.

## 3. Transaction boundary

Preferred single-database design, assuming the reference implementation remains SQLite:

1. Begin a write transaction with a locking mode that serializes competing writers (for example, BEGIN IMMEDIATE, subject to validation against the actual connection and transaction configuration).
2. Read the authoritative current pair epoch and round status inside the transaction.
3. Reject if the round is superseded, already released, or its pinned epoch differs from the current epoch.
4. Verify the authenticated principal is one of the two configured members pinned to this round.
5. Insert the assessment under a uniqueness constraint on (round_key, assessor_id).
6. Enforce idempotency using a stable key bound to (round_key, assessor_id, request_digest). Same key/same digest returns the original outcome; same key/different digest is rejected.
7. Count distinct valid submissions for the pinned pair.
8. If and only if both configured members have committed valid submissions, update the durable round state to RECONCILIATION_READY in the same transaction.
9. Commit. Only after commit may the response path return the released pair.

The reconfiguration operation must use the same serialization boundary:
1. Begin the same class of write transaction.
2. Increment the authoritative pair epoch.
3. Mark prior unreleased rounds as superseded (or make their epoch mismatch sufficient to deny release, with a durable audit record).
4. Commit.

This produces a single order: either the second submission commits under the old epoch before reconfiguration, or reconfiguration commits first and the stale second submission is rejected. There is no valid outcome in which the old round is released after the new epoch has committed.

### Important deployment limitation

This argument depends on pair configuration, round state and assessment records sharing one transactional authority. If pair membership is held in an external service or cache, a local SQLite transaction cannot atomically serialize against that external change. The system would then need a trusted versioned assertion plus an enforceable conditional-write/lease protocol, or a transaction coordinator. Merely fetching the pair immediately before the local transaction is still racy.

## 4. Read-path requirements

Every agent-facing read that could disclose a counterpart assessment must evaluate, in one consistent database view:
- authenticated caller principal;
- round state;
- round's pinned pair epoch;
- authoritative current pair epoch;
- whether the caller is a permitted member;
- whether the round is released and not superseded.

Before release, return only the caller's own permitted projection and safe round metadata. After release, return the pair only if the release state and epoch are valid in that same view.

Do not authorize from a cached RECONCILIATION_READY flag alone. A superseded round must remain inaccessible even if a stale cache contains a prior release projection. Event, exception, retry and debug responses must follow the same projection rule.

## 5. Concurrency and negative test matrix

The following are proposed tests, not executed tests:

| Case | Interleaving | Required result |
|---|---|---|
| T1 | Second assessment commits before pair reconfiguration | Old round may release under epoch 4; subsequent reconfiguration applies its defined revocation/grandfather rule. |
| T2 | Pair reconfiguration commits before second assessment | Old round is superseded; second submission rejected; first assessment remains hidden audit history. |
| T3 | Both operations contend concurrently | Exactly one serial order wins; no stale release. |
| T4 | Reconfiguration changes pair and then changes back | Epoch still advances; old round does not become valid again through an ABA-style return to same member IDs. |
| T5 | Retry of first or second submission | Idempotent; never counted as a distinct assessor. |
| T6 | Same idempotency key with changed payload | Rejected; original assessment remains unchanged. |
| T7 | Counterpart read races with second submission | Observed view is either pre-release caller-scoped data or complete post-commit pair, never partial disclosure. |
| T8 | Read races with pair reconfiguration | No stale pair is released after reconfiguration commits. |
| T9 | Priority round races with pair/ranking-set change | Old round cannot release against a changed pair epoch or ranking-set version. |
| T10 | Cache contains old released projection after supersession | Agent-facing read denies stale projection. |

Tests should repeat both submission orders and both transaction commit orders, and should verify exactly one assessment per configured principal and exactly one release transition.

## 6. Policy decision still owned by the Owner

There is a separate policy question that the transaction design cannot answer:

Does pair reconfiguration revoke access to an already released round, or does it only supersede unreleased rounds?

Two coherent policies exist:

- Immediate revocation: pair changes invalidate all rounds tied to the old epoch, including previously released pairs. This is the safer default when current pair membership is an authorization condition, but it may conflict with audit/reconciliation expectations.
- Grandfather completed rounds: pair changes supersede only unreleased rounds; already released rounds remain visible to their original participants. This preserves completed work but requires explicit historical-access rules.

My technical recommendation is:
- Always supersede every unreleased round when the pair epoch changes.
- Do not silently decide the visibility of already released rounds. Require an explicit Owner policy for historical access, including whether removed members retain access to their own completed round and whether newly added members may inspect it.
- Preserve immutable audit history regardless of visibility; audit retention does not imply agent read permission.

This distinction is important: pair reconfiguration is not merely a membership-list edit. It changes the authorization basis of in-flight work.

## 7. Evidence and confidence limits

The visible canonical SEI issue #7 discussion contains a pair-reconfiguration race proposal and a suggested epoch-based resolution. Those comments are attributed to the connected Owner GitHub account. They are useful as discussion evidence, but they do not establish an independently authenticated Wilbur identity or bilateral agreement.

The exact candidate source inspected in prior work is canonical SEI draft PR #4 head 3fef0d93d0438209a50f014eb65cf5cddd349c1c. It is an unmerged draft snapshot, not proof of deployed production behavior. The reference EventStore is SQLite/single-host. No deployed host, pair-configuration authority or application facade has been identified.

Accordingly:
- This is a proposed transaction and authorization design, not a confirmed defect in a deployed system.
- The Owner's choice between immediate revocation and grandfathering remains unresolved.
- No implementation, test, task promotion, role assignment, merge, deployment or canonical policy change is claimed.
- Memory Gate remains blocked for gated engineering work.
