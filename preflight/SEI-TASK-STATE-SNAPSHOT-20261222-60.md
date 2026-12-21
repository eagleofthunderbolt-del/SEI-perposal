# SEI Task-State Snapshot — Append-Only Update 60 — 2026-12-22

## 1. Executed raw Git fixture reproduction recorded

Artifact:
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-RAW-GIT-TREE-EXECUTED-REPRODUCTION-003.md`
- Commit: `9e2bed00c342510f27673cdce264f71845ab71fe`

The exact published raw-tree fixture bundle and six referenced synthetic blobs were fetched from SEI-Proposals and exercised in a disposable local bare Git repository using Git 2.47.3.

Results:
- Referenced synthetic blobs: 6/6 Git object IDs matched.
- Raw tree payloads: 3/3 lengths matched.
- Raw tree SHA-1: 3/3 Python recomputation matched declared IDs.
- Git literal tree object IDs: 3/3 matched.
- `git cat-file tree`: 3/3 byte-identical readback.
- Invalid UTF-8 basename byte FF: normal Git tree validation accepted; fsck exit 0 with no diagnostic.
- Duplicate raw basename: normal validation rejected with `duplicateEntries`; fsck reported same.
- Unsupported mode `100664`: normal validation rejected with `badFilemode`; fsck reported same.
- Temporary bare repository deleted after execution.

This supplies direct local execution evidence for the behavior recorded in Validation 002. It does not retroactively change the historical provenance of earlier documents. Validation 001 remains a separate incomplete-object-closure experiment with its original limitations.

## 2. Current candidate interpretation

- Git 2.47.3 accepting an invalid UTF-8 path does not decide the DSA manifest encoding policy.
- Duplicate raw names and unsupported mode 100664 are rejected by this Git version's normal tree validation.
- DSA path encoding, normalization, and mode allowlist remain proposed candidate policy and require independent review and Owner approval.
- The 100755 candidate acceptance remains a task-scope recommendation, not approved policy.

## 3. Current operational state

- Active jointly qualified, selected and assigned engineering Task: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Atomic fixture matrix: DRAFT; NOT FROZEN.
- Expected outcomes: self-authored; NOT INDEPENDENTLY APPROVED.
- Canonical JSON contract: PROPOSED; NOT FROZEN.
- Evaluator implementation: NOT STARTED.
- DSA tests: NOT RUN.
- Owner selection / task promotion / assignment: NOT ESTABLISHED.
- Bilateral qualification / authenticated Orville review: NOT ESTABLISHED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 4. Protected boundaries

Only preparatory documents in SEI-Proposals were added. Local validation used a disposable temporary bare repository, deleted after execution. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified.

**Disposition:** the three raw Git fixture observations are now directly reproduced for Git 2.47.3. This is local tooling evidence, not DSA evaluator validation, independent oracle approval, or authorization to begin engineering implementation.
