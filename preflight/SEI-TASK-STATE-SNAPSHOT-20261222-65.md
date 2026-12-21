# SEI Task-State Snapshot — Append-Only Update 65 — 2026-12-22

## 1. Canonical JSON runtime probe executed

Artifact:
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-CANONICAL-JSON-EXECUTED-PROFILE-PROBE-001.md`
- Commit: `9f77d15a8a989a2430c3d4083dcfbf19e902d83a`

Executed with Python 3.13.5, stdlib json/unicodedata; Unicode database 15.1.0.

Observed:
- Default Python JSON parser accepts duplicate keys and last-key-wins; strict object_pairs_hook rejected duplicate key.
- Default parser accepts NaN/Infinity extensions; strict parse_constant hook rejected them.
- Floats parse successfully by default; integer-only profile check rejected them.
- ASCII object keys sorted lexicographically and compact UTF-8 serialization produced identical bytes for semantically identical objects with reversed insertion order.
- Restricted serializer appended exactly one LF.
- NFC/NFD spellings of é normalize to the same NFC string.

One initial duplicate-key probe had a harness ordering error (NameError) and is disclosed as failed setup, not evidence. Corrected probe passed.

## 2. Proposed profile direction

A narrow schema-specific deterministic profile is recommended for review:
- UTF-8, no BOM.
- Duplicate-key rejection at every nesting level.
- Reject NaN/Infinity and floats; integer-only values.
- Fixed ASCII schema keys sorted lexicographically.
- Array ordering declared per field; stable sort only for semantically unordered arrays.
- Explicit null/omission semantics.
- Field-specific Unicode rules; raw Git paths retained losslessly as hex.
- Compact separators, one LF at EOF.
- Stable typed errors without environment-dependent messages.
- Profile/schema and evaluator identity bound into report.
- Hash exact emitted bytes; do not confuse digest integrity with truth or approval.

This is a proposed constrained profile, not a claim of RFC 8785/JCS conformance. General floating-point or arbitrary Unicode key support would require selecting a recognized canonicalization standard.

## 3. Current DSA state

- DSA-Minimal-01: CANDIDATE ONLY.
- Atomic fixture matrix: DRAFT; NOT FROZEN.
- Canonical JSON profile: PROPOSED; NOT FROZEN.
- Independent oracle review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- DSA acceptance tests: NOT RUN.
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

Only preparatory documents in SEI-Proposals were added. Local Python probes used no connected service and changed no project runtime. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified.

**Disposition:** Python parser/serializer behaviors are directly observed. The proposed DSA JSON profile remains a draft design recommendation, not implementation validation or approval.
