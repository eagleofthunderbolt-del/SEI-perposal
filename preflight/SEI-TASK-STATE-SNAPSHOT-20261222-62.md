# SEI Task-State Snapshot — Append-Only Update 62 — 2026-12-22

## 1. Git tree ordering and malformed-entry validation executed

Artifact:
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-GIT-TREE-ORDERING-MALFORMED-ENTRY-EXECUTED-VALIDATION-001.md`
- Commit: `08516bb0f0f78e2e052253b14ede0a57fe2b4f60`

Using Git 2.47.3 and separate disposable bare repositories:
- Sorted flat entries a.py, b.py: accepted; fsck PASS.
- Reversed entries b.py, a.py: rejected as `treeNotSorted`.
- Duplicate identical basename entries: rejected as `duplicateEntries`.
- Missing NUL, truncated object ID, empty basename, malformed mode text and missing mode/name separator: rejected by normal validation.
- Each scratch repository was deleted.

Ordering scope is limited to flat file names. Git directory-aware sorting, prefix cases, case-fold collisions, Unicode normalization collisions and platform path behavior remain untested.

## 2. Candidate interpretation

The observations support enforcing tree ordering, duplicate-name rejection and strict framing in a future DSA parser contract. They do not prove that DSA should delegate its parser to Git or define the final manifest policy. Git version-specific behavior must remain explicit.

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

Only preparatory documents in SEI-Proposals were added. Local validation used disposable temporary bare repositories, deleted after each case. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified.

**Disposition:** additional Git parser behavior is now directly reproduced for the bounded cases above. This is not DSA evaluator validation, independent oracle approval, or authorization to begin implementation.
