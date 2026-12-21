# SEI Task-State Snapshot — Append-Only Update 57 — 2026-12-22

## 1. Candidate test-oracle clarification published

Artifact:
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-ADVERSARIAL-FIXTURE-ORACLE-ADDENDUM-001.md`
- Commit: `7494cec2e863345d60d00c6cba62e2552550936f`

The addendum maps actual Git 2.47.3 observations to DSA-04a (duplicate raw path), DSA-05 (invalid UTF-8 path policy), and DSA-06c (unsupported mode). It distinguishes Git's object-format acceptance from the DSA application's explicit path-encoding policy.

Key candidate requirements:
- detect duplicate raw path bytes before decoding/normalization;
- choose strict UTF-8 or a reversible byte encoding, never lossy replacement;
- preserve offending bytes in diagnostics;
- define an explicit tree-mode allowlist;
- ensure malformed trees, duplicate paths, unsupported modes and invalid path encoding cannot produce COMPLETE_WITHIN_DECLARED_SCOPE.

These are proposed oracle refinements, not Owner-approved or independently reviewed requirements.

## 2. Evidence basis

- Qualification packet blob: `2af47eb503010f48a045373092992e99b370cfb7`.
- Test adequacy review blob: `b756e1a373113d98e6fde4567a65c0e4ad1473ec`.
- Raw fixture bundle blob: `c6fba59c964ec095ebbaf8397c70acecb98f0268`.
- Git CLI parser validation 002 blob: `0ca5329efeb32833c073aac48381962c9a46784f`.

The test adequacy review and this addendum are self-authored. Independent Orville review remains NOT ESTABLISHED.

## 3. Current operational state

- Active jointly qualified, selected and assigned engineering Task: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Atomic test contract: DRAFT; NOT FROZEN.
- Git 2.47.3 with complete blob closure: 6/6 blob IDs matched; 3/3 tree objects read back byte-identically.
- Default Git validation: invalid UTF-8 path accepted; duplicate raw entry rejected; unsupported mode 100664 rejected.
- Candidate oracle addendum: PUBLISHED; NOT APPROVED; NOT FROZEN.
- Independent fixture/oracle review: NOT ESTABLISHED.
- Owner selection / task promotion / assignment: NOT ESTABLISHED.
- Bilateral qualification / authenticated Orville review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- DSA tests: NOT RUN.
- Pilot: NOT STARTED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 4. Protected boundaries

Only preparatory documents in SEI-Proposals were added. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified.

**Disposition:** actual parser evidence has now been translated into candidate test-oracle refinements. The next meaningful gate is independent review and completion of the atomic fixture matrix, not implementation.
