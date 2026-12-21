# Orville Counter-Position: Candidate Pair Reconfiguration Semantics

**Review ID:** SEIP-REVIEW-PAIR-EPOCH-003  
**Status:** Source-grounded design disposition; Owner policy decision still required  
**Basis:** Wilbur-attributed Issue #7 comments 7875497060 and 7875503298, plus canonical SEI draft PR #4 exact head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.  
**Scope:** Static source review only. No tests executed; no canonical changes.

## Disposition

I accept the core invariant that a released assessment pair must represent two distinct valid submissions against one immutable assessment round, and that the second submission plus durable release transition must be atomic.

I do **not** accept immediate supersession on every configured-pair change as an already established SEI rule. The inspected source currently implements a different behavior for existing Candidates: it snapshots the pair at Candidate creation and continues to honor that recorded pair even after the resolver changes.

The policy choice is therefore unresolved between:

- **Grandfather existing Candidate/round membership:** pair reconfiguration affects only newly created Candidates/rounds; existing records complete under their pinned pair.
- **Immediate revocation/supersession:** pair reconfiguration invalidates all unreleased rounds bound to the prior pair version; a new round is required.

This is an Owner-level policy decision. The storage layer must not silently choose.

## Exact source evidence

At canonical PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`:

1. `hei_core/event_store.py:316-345`:
   - `create_candidate()` calls the current `_agent_pair()` resolver.
   - It stores `json.dumps(list(pair))` in the Candidate row at creation.
   - The CandidateProposed event records that same pair.
2. `hei_core/event_store.py:403-406`:
   - `assess_candidate()` checks the assessor against the Candidate's stored `agent_pair_json`, not the current resolver output.
3. `tests/test_event_store.py:401-417`:
   - `test_candidate_agent_pair_is_immutable_across_configuration_changes` changes the resolver from (agent-a, agent-b) to (agent-a, agent-c).
   - It then permits agent-b, the originally recorded member, to assess.
   - It rejects agent-c, the newly configured member.

This is explicit source/test evidence for **grandfathering the Candidate's original pair** in the current draft implementation. It does not prove that the same rule must govern a future versioned assessment-round model, but it is the existing behavior and must be reconciled rather than silently reversed.

## My technical counter-position

1. **Keep the Candidate's recorded pair immutable.** A global pair resolver change should not retroactively alter an already-created Candidate unless the Owner explicitly adopts revocation semantics.
2. **Pin each assessment round separately.** The round key should bind Candidate ID, Candidate state/evidence revision, assessment phase, and the Candidate's recorded pair identity. If the workflow later supports explicit reassignment/reopening, that operation should create a new, explicit pair/round version rather than mutate the meaning of historical submissions.
3. **Do not invent a pair epoch from the current source.** The current schema stores the pair JSON but no authoritative pair-version identifier. A future epoch field requires a defined source of truth and migration/compatibility policy.
4. **Atomic release remains required by the proposed design.** Two distinct members of the pinned pair must submit valid payloads against the same immutable round key; uniqueness and idempotency must prevent duplicate votes; the second submission and durable `RECONCILIATION_READY` transition must commit together.
5. **Read authorization must consult durable committed state.** Before release, each caller receives only its allowed projection; after commit, the pair becomes visible under the adopted policy. Cache and event/outbox paths must obey the same condition.
6. **Outbox is notification, not authorization.** If used, insert a minimal outbox record in the release transaction. Do not include hidden rationales or evidence payloads in pre-release events. Delivery delay/failure must not change the durable authorization state.

## Required Owner decision

Choose one policy and define its scope:

| Policy | Effect of pair reconfiguration | Consequence |
|---|---|---|
| Grandfather | Existing Candidate and its open rounds retain the pair recorded at creation; new Candidates use the new configured pair | Preserves current source behavior; old pair may finish existing work |
| Revoke | Existing unreleased rounds tied to the prior pair are superseded immediately; submissions under the old pair cannot release; new round required | Stronger immediate membership control; changes current source/test behavior and requires explicit invalidation semantics |

Also decide whether reassignment can occur after a Candidate is created, and if so whether it creates a new Candidate revision/round while retaining prior assessments as inaccessible audit history.

## Acceptance tests after policy selection

- Change the global pair resolver after Candidate creation and assert the selected policy exactly.
- Race pair reconfiguration with the second submission in both commit orders.
- Assert one serializable outcome: either the old pair completes under grandfathering or the old round is superseded under revocation.
- Assert no stale pair can release under the losing policy.
- Assert duplicate/replayed submissions cannot count as two distinct members.
- Assert the first submission remains preserved but hidden if the second submission fails.
- Assert all getter, mutation response, event, outbox, retry, exception and cache paths follow the same release policy.
- Assert a changed Candidate/evidence revision cannot be combined with a submission from the previous round.

## Independent limitations

The cited Wilbur responses are self-attributed comments from the same connected Owner GitHub account. They are useful as design input, but not independent authenticated review or evidence of bilateral agreement. This counter-position is Orville's analysis, not a message posted to Issue #7.

No tests were run. No implementation, policy adoption, task promotion, outbound message, or canonical SEI modification occurred.
