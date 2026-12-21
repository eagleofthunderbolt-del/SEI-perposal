# SEI Task-State Snapshot — Append-Only Update 45 — 2026-12-21

## 1. Atomic DSA test contract prepared

Published a detailed draft refining the DSA-Minimal-01 acceptance criteria:
- Path: `pilot-candidates/SEI-DSA-MINIMAL-01-ATOMIC-TEST-CONTRACT-001.md`
- URL: https://github.com/eagleofthunderbolt-del/SEI-perposal/blob/main/pilot-candidates/SEI-DSA-MINIMAL-01-ATOMIC-TEST-CONTRACT-001.md
- Latest update commit: `68a25cef772e778951120c31ee2595d5216ed65f`
- Verified blob SHA: `05650fbc44a318a734a89b74b1e7b31a547fb933`
- Read-back: PASS.
- Matrix count: 22 atomic proposed cases. An initial count of 23 was corrected after counting the actual rows; the current file consistently states 22.

## 2. Main proposed contract decisions

- v0.1 conformance claim is path-set equality only. Blob IDs, modes and sizes remain provenance/safety metadata, not content-integrity predicates.
- Scope is strictly eligible tracked Python file paths beneath `hei_core/` at the pinned Git tree. No system-wide completeness claim.
- Proposed conservative path policy rejects invalid UTF-8, backslashes, empty/dot/traversal components, absolute/drive paths, NUL, non-NFC names and case-fold collisions.
- Git symlink, gitlink and unsupported modes receive distinct treatment; no following or recursive traversal.
- Deterministic JSON serialization rules are specified, including sorted keys, UTF-8, canonical array ordering, no floats and stable error ordering.
- The 22-case matrix splits duplicate/path normalization, mode, schema, deterministic output, source drift, unavailable object, interrupted enumeration and no-write/harness boundary cases.
- No-mutation evidence requires read-only enforcement and attempted-write observation; before/after hashes alone are insufficient.
- Fixture bytes and expected outcomes remain subject to independent review before oracle freeze.

These are draft design proposals, not adopted requirements or tested behavior.

## 3. Correction note

The first published draft stated 23 cases while the actual matrix contained 22 rows. The count was corrected in a follow-up commit and verified by fetching the updated file. No test cases were removed; only the inaccurate count was fixed.

## 4. Current status

- Active jointly qualified, selected and assigned engineering Task: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Atomic test contract: DRAFT PREPARED; NOT FROZEN.
- Fixtures: NOT ALL CREATED.
- Expected outcomes: NOT INDEPENDENTLY APPROVED.
- Oracle: NOT FROZEN.
- Owner selection / task promotion / assignment: NOT ESTABLISHED.
- Bilateral qualification / authenticated Orville review: NOT ESTABLISHED.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Pilot: NOT STARTED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 5. Protected boundaries

Only preparatory documents in SEI-Proposals were added or updated. Canonical SEI was read only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified. No implementation, tests, task promotion/assignment, pilot, baseline freeze or Owner adoption is claimed.

**Disposition:** the candidate now has a more precise draft test contract; all engineering execution gates remain in force.
