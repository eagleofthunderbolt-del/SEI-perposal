# Orville PR #2 Baseline Verification — 001

**Date:** 2026-12-22  
**Task:** `SEIP-RESTART-001`  
**Scope:** Read-only verification of the clean restart baseline and its fail-closed CI evidence, plus correction of two branch-reference defects.  
**Repository:** `eagleofthunderbolt-del/SEI-perposal`  
**Branch:** `restart/SEIP-RESTART-001-clean-baseline-v2`

## Verified baseline

- PR #2 remains OPEN, DRAFT, and UNMERGED.
- Verified head: `0a4bd9b7f4b0fcf97e8bfbdb5cb9da6d4ce72edb`.
- Base and merge-base: `a4985ff8e53b4b3814db7d4bfb85d8aef26c66b6`.
- Compare result: `ahead`, 22 commits ahead, zero behind, 20 changed files.
- GitHub reports the PR mergeable. This is a platform mergeability signal, not approval to merge.
- PR discussion/review timeline returned zero comments.

## Branch-reference corrections

Two stale references were corrected on the PR #2 branch:

1. `governance/tasks/SEIP-RESTART-001.md` now names `restart/SEIP-RESTART-001-clean-baseline-v2` as the workspace branch.
2. `.github/workflows/memory-gate-preflight.yml` now targets that clean baseline branch for push events. Its pull-request trigger remains scoped to PRs targeting `main`.

The corrections were read back from the resulting head. The PR now contains 22 commits and still changes 20 files.

## CI evidence

Both exact-head workflow runs completed SUCCESS:

- Push run: [50919139914](https://github.com/eagleofthunderbolt-del/SEI-perposal/actions/runs/50919139914).
- Pull-request run: [50919144414](https://github.com/eagleofthunderbolt-del/SEI-perposal/actions/runs/50919144414).

For both runs, the job completed the step named `Run canonical Gate snapshot and missing-identity negative test` with SUCCESS.

**Interpretation:** These are successful executions of the fail-closed negative preflight. They do not establish trusted agent authentication, a VALID Memory Gate header, task-role attestation, or authorization for gated engineering.

## Ledger and reviewability observation

The baseline preserves `governance/state.md` as a 653-line, approximately 87 KB historical ledger. Its latest entries describe PR #1 and earlier workspace activity, not the new PR #2 baseline. It should not be silently rewritten or trimmed because it is a historical record. This creates a discoverability problem: reviewers can mistake historical PR #1 status for current PR #2 status unless they follow the newer task record and this audit.

Recommendation: retain the historical ledger unchanged for provenance, and use dated, clearly scoped audit entries for current branch/PR status. A future cleanup may split historical state into an archive only after independent review and explicit decision about preserving its authority and history.

## Remaining blockers and disposition

- Trusted agent identity remains unavailable.
- No independently authenticated Wilbur review is present.
- No review comments were found on PR #2.
- Memory Gate remains BLOCKED; no VALID header is asserted.
- Keep PR #2 draft and unmerged pending independent review and resolution of the formal Gate prerequisites.
- No changes were made to canonical SEI or adjacent repositories.
- No engineering implementation, application-level enforcement test, or merge was performed or authorized by this audit.

**Authorship:** Orville session audit. This document is not a Wilbur review or endorsement.
