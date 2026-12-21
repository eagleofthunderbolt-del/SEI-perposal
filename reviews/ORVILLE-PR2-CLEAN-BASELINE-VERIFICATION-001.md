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


## Source-to-destination blob verification

Compared each of the 20 files copied into the clean baseline against its counterpart at source commit `7f8727fe9e0dff268ac124491a33dfcfefef90cb`. GitHub blob SHA equality was used as the content-identity check.

| Path | Source blob | Clean-baseline blob | Result |
|---|---|---|---|
| `.github/workflows/memory-gate-preflight.yml` | `b280d7c4c22f206adc63a4569eefb8677ea1ea70` | `1e600a53a0489a33fe24f98d05241fb5f09fdf4b` | Intentional branch-filter correction |
| `governance/README.md` | `8928625aa98af796e73d76b2f58ce04a30b4db07` | `8928625aa98af796e73d76b2f58ce04a30b4db07` | Exact |
| `governance/RESTART-REPORT.md` | `287190a91d77e7a9b1297b3883b74efcf6e3ff8b` | `287190a91d77e7a9b1297b3883b74efcf6e3ff8b` | Exact |
| `governance/SEI-TWO-AGENT-COLLABORATION-PROTOCOL-001.md` | `d86a1799c111ced238375a6ed344d1f135b44f56` | `d86a1799c111ced238375a6ed344d1f135b44f56` | Exact |
| `governance/decisions.md` | `2744dfbe5b82cde2b455c8e08ef2b676e90ebf77` | `2744dfbe5b82cde2b455c8e08ef2b676e90ebf77` | Exact |
| `governance/failed.md` | `6facc426835b800d5d4cc2aefd88d263977c88d4` | `6facc426835b800d5d4cc2aefd88d263977c88d4` | Exact |
| `governance/memory_gate/README.md` | `f3ba7b606815b5a28330455345aca04b8d1df059` | `f3ba7b606815b5a28330455345aca04b8d1df059` | Exact |
| `governance/memory_gate/events/SEIP-RESTART-001-PREFLIGHT.json` | `ec1e823210145debcba624e6fe790e04f1ba756d` | `ec1e823210145debcba624e6fe790e04f1ba756d` | Exact |
| `governance/memory_gate/run_preflight.py` | `fd8ce2763ea11857358930de9ea6843962cabc45` | `fd8ce2763ea11857358930de9ea6843962cabc45` | Exact |
| `governance/memory_gate/validation-results/50849782232.json` | `d5a078b8acd77f402533079f26ca79bb5e5b513a` | `d5a078b8acd77f402533079f26ca79bb5e5b513a` | Exact |
| `governance/memory_gate/validation-results/50850133656.json` | `b0af25ee0214de6c0e3446f37aba4e8b3583868c` | `b0af25ee0214de6c0e3446f37aba4e8b3583868c` | Exact |
| `governance/memory_gate/vendor/hei_core/__init__.py` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | Exact |
| `governance/memory_gate/vendor/hei_core/memory_gate.py` | `e9fdaa8d462ee222c869f475c23b39f5d7085aa9` | `e9fdaa8d462ee222c869f475c23b39f5d7085aa9` | Exact |
| `governance/memory_gate/vendor/validate_memory_gate.py` | `ed878c54ac28c048fe9125ac723e9e39c4c0b77e` | `ed878c54ac28c048fe9125ac723e9e39c4c0b77e` | Exact |
| `governance/source-snapshots/SEI-PR4-3fef0d93d043/decisions.md` | `2587f8c7680902ab4be7ab290fb846e97bdcb20b` | `2587f8c7680902ab4be7ab290fb846e97bdcb20b` | Exact |
| `governance/source-snapshots/SEI-PR4-3fef0d93d043/failed.md` | `7c78a816475700f22d0dfdd5c45787158e281823` | `7c78a816475700f22d0dfdd5c45787158e281823` | Exact |
| `governance/source-snapshots/SEI-PR4-3fef0d93d043/manifest.json` | `cf61534b28e00986a1da0e9508c89711d9f87f67` | `cf61534b28e00986a1da0e9508c89711d9f87f67` | Exact |
| `governance/source-snapshots/SEI-PR4-3fef0d93d043/state.md` | `782d11784687b9be6ce86a9541d02c050b193abe` | `782d11784687b9be6ce86a9541d02c050b193abe` | Exact |
| `governance/state.md` | `f44d7917a505f1546dd0a674b8fb1b262151aae9` | `d024717db9bf57100be167c125c38f088c79bde1` | Intentional dated audit append |
| `governance/tasks/SEIP-RESTART-001.md` | `9182cb0154b4f189bae20c48ff527b5e902247e5` | `fa4fca30cc76326b8a7dde388ed66f0273ba058d` | Intentional workspace-branch correction |

**Result:** 17 of 20 files are byte-identical at the Git blob level. The three differences are exactly the two previously documented branch/status corrections and the dated state-ledger append. No other copied file drift was detected. This comparison does not validate the correctness of the source content itself.
