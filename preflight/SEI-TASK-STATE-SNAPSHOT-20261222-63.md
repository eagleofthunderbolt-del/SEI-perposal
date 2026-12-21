# SEI Task-State Snapshot — Append-Only Update 63 — 2026-12-22

## 1. Directory-aware ordering and prefix cases executed

Artifact:
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-DIRECTORY-AWARE-ORDERING-PREFIX-EXECUTED-VALIDATION-001.md`
- Commit: `460b8f1c34291ef2cd11c4359e083b1a29a552b2`

Using Git 2.47.3 in fresh disposable bare repositories with valid referenced objects:
- File `a.c` followed by directory `a`: accepted; fsck PASS.
- Directory `a` followed by file `a.c`: rejected as `treeNotSorted`.
- Regular file `a` followed by `a.c`: accepted.
- Regular file `a.c` followed by `a`: rejected as `treeNotSorted`.
- Temporary repositories deleted.

The tests demonstrate directory-aware Git ordering: a directory comparison name behaves as if a trailing slash were appended. A naive lexical sort over raw basenames is insufficient.

## 2. Interpretation and remaining scope

This is Git 2.47.3 behavior for the tested cases. Case-fold collisions, Unicode normalization, platform filesystem equivalence and DSA manifest path policy remain unresolved. DSA should preserve raw Git path identity and separately define any portability collision policy.

## 3. Current DSA state

- DSA-Minimal-01: CANDIDATE ONLY.
- Atomic fixture matrix: DRAFT; NOT FROZEN.
- Expected outcomes: self-authored; NOT INDEPENDENTLY APPROVED.
- Canonical JSON contract: PROPOSED; NOT FROZEN.
- Evaluator implementation: NOT STARTED.
- DSA tests: NOT RUN.
- Owner selection / task promotion / assignment: NOT ESTABLISHED.
- Bilateral qualification / authenticated Orville review: NOT ESTABLISHED.
- Active jointly qualified, selected and assigned engineering Task: NOT ESTABLISHED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 4. Protected boundaries

Only preparatory documents in SEI-Proposals were added. Local validation used disposable temporary bare repositories, deleted after execution. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified.

**Disposition:** directory-aware tree ordering and the tested prefix cases are directly reproduced. No DSA evaluator validation, independent oracle approval, or implementation authorization is implied.
