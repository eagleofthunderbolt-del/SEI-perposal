# SEI Task-State Snapshot — Append-Only Update 64 — 2026-12-22

## 1. Unicode and case-fold Git path validation executed

Artifact:
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-UNICODE-CASEFOLD-PATH-EXECUTED-VALIDATION-001.md`
- Commit: `f3d2fb4ca6b1b0ed5db4e9fea162af59ec6a1ffe`

Actual Git 2.47.3 execution in three separate disposable Linux bare repositories confirmed that Git accepts and preserves distinct raw tree paths for:
- `Foo.py` and `foo.py`.
- NFC `é.py` and NFD `e◌́.py`.
- `Straße.py` and `STRASSE.py`.

All three Git tree object IDs matched independently computed SHA-1 values, and all three `cat-file tree` readbacks were byte-identical. Python Unicode normalization/case-fold checks confirmed the proposed portability collisions. All scratch repositories were deleted.

The available Linux filesystem is case-sensitive. Cross-platform filesystem collision behavior was NOT TESTED. Git path validity and DSA portable-manifest policy are distinct.

## 2. Candidate recommendation

Preserve exact Git path bytes as the source identity. Apply a separate versioned portable-path key for NFC/case-fold collision checks. Do not normalize the raw source path in place. Pin the Unicode database/version if this policy becomes normative.

The matrix's strict UTF-8/NFC/case-fold policy remains PROPOSED, DRAFT, NOT INDEPENDENTLY REVIEWED, and NOT OWNER-APPROVED.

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

**Disposition:** Git accepts the tested byte-distinct names. The portable manifest collision policy remains a separate unresolved DSA design decision.
