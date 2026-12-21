# SEI Task-State Snapshot — Append-Only Update 68 — 2026-12-22

## 1. Manifest schema and semantic profile draft created

### JSON Schema
- Path: `pilot-candidates/specifications/dsa-minimal-01-manifest-0.1.schema.json`
- Creation commit: `9513d1f1a96411367d3baf3596cc1b291e5c1610`
- Schema identifier correction commit: `0fda86af9e37ab95e331c85d4da1ca1fb456172d`
- Fetched-back blob after correction: `127e78d39c6d40f3e4d2f631e7a06e24144a0bfb`
- Disposition: PROPOSED; NOT VALIDATED WITH AN INDEPENDENT JSON-SCHEMA IMPLEMENTATION; NOT FROZEN.

### Semantic decision record
- Path: `pilot-candidates/specifications/SEI-DSA-MINIMAL-01-MANIFEST-SEMANTICS-001.md`
- Commit: `f4b472c2f7082594a6e672e7301f5e21ac2dc159`
- Fetched-back blob: `6f09a9652b219460909a81954fa6439142ab0f09`
- Fetched content length: 12,072 characters.
- Disposition: PROPOSED PROFILE RESOLUTION; NOT FROZEN; NOT INDEPENDENTLY REVIEWED; NOT OWNER-APPROVED.

## 2. Proposed resolutions recorded

The semantic decision record proposes:
1. Delegate Git object decoding/tree ordering to a pinned Git 2.47.3 executable through a NUL-delimited byte-preserving adapter, rather than implement a second raw tree parser.
2. Use a staged complete bare object database or immutable object export; no network fetch during evaluation.
3. Define v0.1 scope as direct children of `hei_core/`, with nested directories BLOCKED rather than silently expanding the denominator.
4. Exclude regular non-Python blobs from the Python path set but record them; block symlink/gitlink entries under scope; reject unknown/malformed modes.
5. Set deterministic validation phase order and status precedence.
6. Record both raw and canonical manifest digests, clarifying that reordered raw inputs cannot have identical complete reports if raw digest is included.
7. Treat Unicode 15.1.0 as a candidate pinned portability version, subject to independent runtime verification.
8. Keep host no-write assurance separate and NOT ESTABLISHED until a platform-specific monitor and positive control are qualified.

An illustrative six-entry manifest is included using the reference inventory's path-byte hex values. These entries are examples, not an approved oracle.

## 3. Limitations and freeze blockers

- The schema's shape constraints do not replace semantic validation (duplicate JSON keys, unique IDs/paths, raw path grammar, display/path consistency and canonicalization).
- No independent Draft 2020-12 schema validator was run.
- No fixture suite or evaluator was run.
- The pinned Git adapter interface is not yet specified at command/byte protocol level.
- Object-closure, wrong-object-type and incomplete-store fixtures remain to be authored.
- Direct-child scope and non-Python/link policy require independent review and Owner acceptance.
- Unicode version and no-write monitor remain unqualified.
- No independent reviewer has challenged the proposed decisions.

## 4. Current DSA and operational state

- DSA-Minimal-01: CANDIDATE ONLY.
- Integrated contract: DRAFT, NOT FROZEN.
- Manifest schema: PROPOSED, NOT VALIDATED, NOT FROZEN.
- Manifest semantics: PROPOSED, NOT FROZEN.
- Contract traceability review: AUTHOR SELF-REVIEW only.
- Atomic fixture matrix: DRAFT, NOT FROZEN.
- Independent oracle review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- Acceptance tests: NOT RUN.
- Owner selection/task promotion/assignment: NOT ESTABLISHED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 5. Protected boundaries

Only SEI-Proposals was modified. Canonical SEI, Shouter, Odin, Hooker, connected applications, runtime and governance baselines remain untouched. No evaluator code was created and no acceptance test was run.

**Disposition:** A schema draft and semantic decision record were created and fetched back by blob identity. They make the candidate more concrete but do not qualify, promote, or authorize implementation.
