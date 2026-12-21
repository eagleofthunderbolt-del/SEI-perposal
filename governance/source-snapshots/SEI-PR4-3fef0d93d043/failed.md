# HEI Failed Attempts and Known Failure Record

This file records attempted HEI implementation actions that failed, their evidence, and recovery. Do not erase failed approaches; append a correction or mark an entry superseded.

## HEI-MVP-BOOTSTRAP-001 — Initial CI memory gate failed on stale state snapshot hash
- **Date:** 2026-12-15
- **Task:** HEI-MVP-BOOTSTRAP
- **Attempt:** Initial GitHub Actions run of `HEI MVP validation` on commit `d55a6a16314adebcf0121e850a17f7a56b87357b`.
- **Expected:** Memory Gate validates the committed decisions, state, and failed-attempt snapshots.
- **Observed:** `MEMORY_GATE: BLOCKED: state: source snapshot hash mismatch; memory is stale`.
- **Evidence:** GitHub Actions run `49517942323`, job `152449465302`.
- **Cause:** The `state.md` content committed through the GitHub API differed from the local source used to calculate the manifest SHA-256. The committed version contained an additional word ("shared"), so the pinned hash was incorrect.
- **Recovery:** Updated `memory-header.json` with the SHA-256 calculated from the committed `state.md` content in commit `14c66f6568b5098a8ce98e7dff70efd335daf310`.
- **Recovery status:** Local equivalent validation passes. GitHub CI rerun for the corrected head has not yet been observed.
- **Disposition:** Corrected; retain this record because it documents a real failure and recovery.

## HEI-GATE-CONSOLIDATION-001 — CI fixture step used retired CLI interface
- **Date:** 2026-12-15
- **Branch:** `integration/workflow-contract-v0.2`
- **Attempted commit:** `72eea39b9046518ac1fa43e5f5eb11b52a5509e5`.
- **Expected:** Combined tests and canonical Memory Gate fixture validation both complete successfully.
- **Observed:** 60 tests passed, then the fixture step failed because `.github/workflows/hei-ci.yml` still invoked `validate_memory_gate.py` with the old `--root`-only argument contract.
- **Evidence:** [GitHub Actions run 49597390360](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49597390360).
- **Cause:** Confirmed stale CI command after replacing the legacy validator with a strict adapter requiring trusted expected commit, tree, agent identity, role and task.
- **Recovery:** Added `scripts/validate_memory_fixture.py`; updated the workflow to generate an isolated snapshot, independently calculate its Git tree, construct an event envelope from exact fixture quotations and call the canonical CLI with trusted expected values.
- **Recovery evidence:** [GitHub Actions run 49597709891](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49597709891), SUCCESS; 60 tests passed and the Gate fixture returned VALID with `action_allowed: true`.
- **Disposition:** Recovered and verified on commit `2ab9844cc8d4d6d39c8a7a3588512e42360d6778`. Preserve the failure and recovery evidence.

## HEI-GATE-CONSOLIDATION-002 — CI fixture quotation drift after state refresh
- **Date:** 2026-12-15
- **Branch:** `integration/workflow-contract-v0.2`
- **Attempted commit:** `930a671f3b52bc3a0713bb9aa687b9cf67be1f6d`.
- **Expected:** 60 tests and canonical Memory Gate fixture validation both pass after refreshing authoritative state.
- **Observed:** 60 tests passed; the fixture validator rejected the state quotation because the refreshed `state.md` included the word "real" while the preserved fixture quotation did not.
- **Evidence:** [GitHub Actions run 49598154776](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49598154776).
- **Cause:** Confirmed exact-quotation drift between the fixture's preserved historical wording and the revised current-state sentence.
- **Recovery:** Restored the exact historical sentence in `state.md` without changing its meaning; retain the exact quotation so the fixture continues to test source matching.
- **Recovery status:** Correction committed as `dfd4c032054ccc2738fe27d5cb047a8b2b32f89c`; subsequent CI run [49598461388](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49598461388) passed 60 tests and returned `VALID` for the canonical fixture on commit `bdfce2d831100d4ff23b015b4bbc0d84e732a00d`.
- **Disposition:** Recovered and verified by CI run [49598461388](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49598461388); preserve both failure and recovery.

## HEI-WORKFLOW-REDESIGN-001 — Initial Candidate/Task test contract corrections
- **Date:** 2026-12-15
- **Branch:** `integration/workflow-contract-v0.2`
- **Affected runs:** [49600668295](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49600668295), [49600830459](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49600830459), and [49600882922](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49600882922).
- **Observed:** The first redesigned workflow test runs failed while exercising the new Candidate/Task API. Failures included test setup that assessed a Candidate before creating it, bilateral rejection ordering, missing promotion queue-evidence arguments, and a queue-policy test that rejected promotion before it could exercise selection.
- **Cause:** Confirmed mismatches between the newly separated API contract and test fixtures, plus a decision-order defect where a single REJECT recommendation masked bilateral rejection.
- **Recovery:** Updated test setup to create Candidates; made only bilateral REJECT/DEFER terminal; supplied explicit promotion queue evidence; separated promotion eligibility from the later selection rejection test.
- **Disposition:** Superseded by later successful workflow validation. Preserve the failed runs as evidence of the correction process.

## HEI-WORKFLOW-REDESIGN-002 — Candidate pair lookup used an incomplete database projection
- **Date:** 2026-12-15
- **Branch:** `integration/workflow-contract-v0.2`
- **Affected run:** [49601313730](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49601313730).
- **Observed:** 58 tests passed and 13 failed with `IndexError: No item with that key` when priority assessment attempted to read the Candidate's recorded agent pair.
- **Cause:** Confirmed query selected only the Candidate status while the new immutable-pair guard also needed `agent_pair_json`.
- **Recovery:** Changed the query to retrieve the complete Candidate row. Added an immutable-pair regression test.
- **Disposition:** Corrected; later successful run [49601649412](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49601649412) passed 71 tests and the Memory Gate fixture.

## HEI-WORKFLOW-REDESIGN-003 — Single-use authorization test asserted the wrong failure layer
- **Date:** 2026-12-15
- **Branch:** `integration/workflow-contract-v0.2`
- **Affected run:** [49601442621](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49601442621).
- **Observed:** 70 tests passed; one test expected a second assignment attempt to fail as AuthorizationDenied, but the Task-state guard correctly rejected it earlier as InvalidTransition because the Task was already ASSIGNED.
- **Cause:** The test asserted the authorization failure through a public action whose earlier state guard should take precedence.
- **Recovery:** The test now verifies that the grant's `consumed_at` is set and directly confirms that the authorization guard cannot return the consumed grant.
- **Disposition:** Corrected; subsequent run [49601649412](https://github.com/eagleofthunderbolt-del/HEI/actions/runs/49601649412) passed 71 tests.

## Recording format

For each failure, record:
- Date and task ID.
- Exact attempted command/action and target version.
- Expected result and observed result.
- Error output or evidence reference.
- Root cause status: confirmed, probable, possible, or unknown.
- Recovery attempted and result.
- Remaining risk and whether a repeat test is required.
