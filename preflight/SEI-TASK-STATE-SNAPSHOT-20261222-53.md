# SEI Task-State Snapshot — Append-Only Update 53 — 2026-12-22

## 1. Raw Git tree payload fixtures prepared

A byte-preserving fixture bundle was created in SEI-Proposals. It stores raw tree payload bytes as hexadecimal strings so that non-UTF-8 path bytes and duplicate entry names can be represented without JSON path-string normalization.

- Path: `pilot-candidates/fixtures/SEI-DSA-MINIMAL-01-RAW-GIT-TREE-FIXTURE-BUNDLE-001.json`
- Commit: `d43b1ef2b2096a9d803a235fa1ace1777ec51dfa`
- Blob: `c6fba59c964ec095ebbaf8397c70acecb98f0268`
- Read-back: PASS.

Three payload cases are included:
1. Invalid UTF-8 path basename containing raw byte `FF`.
2. Duplicate raw basename entries named `duplicate.py`.
3. Unsupported raw mode text `100664`.

Each payload includes the declared byte length, raw payload hex, and a locally computed Git tree SHA-1 value. The payloads reuse existing synthetic baseline blob object IDs from the SEI-Proposals fixture tree.

## 2. Verification status — intentionally conservative

The JSON bundle was fetched back and its text content matches the published record. However:
- SHA-1 recomputation from the fetched bundle: NOT YET independently repeated.
- Raw-byte payload round-trip: NOT RUN.
- Git object parser validation: NOT RUN.
- Upload into any Git object database: NO.
- Branch/ref updates for raw objects: NONE.
- Independent oracle review: NOT ESTABLISHED.

Therefore these are **serialized raw-object payload fixtures**, not yet verified Git objects. The declared hashes must not be treated as verified until recomputed from the exact fetched bytes and validated by a raw-object parser.

The duplicate-name and unsupported-mode payloads may be rejected by Git implementations. That behavior is part of the future parser/harness investigation, not a result already established.

## 3. Correct next verification sequence

1. Recompute each object hash from `tree <length> NUL || payload_bytes` using an independent implementation.
2. Decode each hex payload to exact bytes and assert the declared byte length.
3. Parse raw entries without UTF-8 coercion; confirm the invalid byte, duplicate basename count and unsupported mode are preserved.
4. Validate whether a standard Git object reader accepts, rejects or normalizes each object; record exact tool/version and result.
5. Keep expected DSA dispositions separate and pending independent oracle review.

No DSA evaluator should consume these fixtures until these checks and the fixture-oracle approval are complete.

## 4. Current operational state

- Active jointly qualified, selected and assigned engineering Task: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Atomic test contract: DRAFT; NOT FROZEN.
- Synthetic GitHub tree fixtures: 7 structurally read back.
- Synthetic blobs: 7/7 payload read-back verified.
- Raw tree payload bundle: PUBLISHED; raw validation PENDING.
- Independent fixture/oracle review: NOT ESTABLISHED.
- Owner selection / task promotion / assignment: NOT ESTABLISHED.
- Bilateral qualification / authenticated Orville review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- Tests: NOT RUN.
- Pilot: NOT STARTED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 5. Protected boundaries

Only preparatory files in SEI-Proposals were added. Raw payloads remain hex data in a JSON file; no raw objects were written into a Git object database and no branch/ref was changed for them. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified. No evaluator, implementation or test execution is claimed.

**Disposition:** the raw-byte fixture data is now representable and published. Its object hashes and parser behavior remain unverified; the next step is exact-byte verification, not implementation.
