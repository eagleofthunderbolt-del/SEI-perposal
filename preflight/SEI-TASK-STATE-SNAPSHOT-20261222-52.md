# SEI Task-State Snapshot — Append-Only Update 52 — 2026-12-22

## 1. Fixture-authoring capability probe

A bounded probe was performed against the connected GitHub Git Trees API to determine whether it can create the remaining adversarial tree fixtures.

### Duplicate path attempt
- Submitted two entries with identical path `hei_core/duplicate.py`.
- API accepted tree creation and returned tree `6f873d9f5973d298fa1bdb750b8f21e8f78368af`.
- Recursive read-back was non-truncated and contained only one `hei_core/duplicate.py` entry.
- Conclusion: this authoring route did not preserve the duplicate entry. It cannot provide a valid duplicate-raw-name fixture based on this attempt.

### Unsupported mode attempt
- Submitted mode `100664`, type `blob`.
- GitHub API rejected the request with HTTP 422: `Must supply a valid tree.mode`.
- Conclusion: the connected API wrapper cannot create this unsupported-mode fixture. This is not a DSA test result.

### Invalid UTF-8 raw path
- Not attempted through JSON string transport because that interface does not provide byte-preserving proof for arbitrary invalid UTF-8 path bytes.
- A raw Git tree-object byte writer or controlled local Git fixture generator is required.

## 2. Capability review artifact

- Path: `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-FIXTURE-AUTHORING-LIMITATIONS-001.json`
- Commit: `c90eeae950278954afa250466f5a995a466e6b15`
- Blob: `c92d8d3c9ac06ee5aa4c831d2a681b7893371fe0`
- Fetched back: PASS.

The record separates observed API behavior from Git-format facts and from future DSA evaluator behavior.

## 3. Seven-tree fixture status

The prior seven synthetic trees remain structurally retrieved and reconciled:
- baseline
- missing path
- symlink
- gitlink
- case-fold collision
- literal backslash
- NFC/NFD Unicode normalization

Verification record 002 remains the read-back evidence. This does not resolve invalid raw UTF-8, duplicate raw tree names, additional unsupported modes or downstream parser behavior.

## 4. Correct next engineering route

Do not keep trying to force unsupported fixtures through a JSON GitHub API and then call the result a test. The next valid route is to prepare a byte-preserving, isolated local Git fixture generator in SEI-Proposals, with:
- deterministic fixture source,
- raw tree-object byte serialization,
- independent hash recomputation,
- Git object-format validation,
- exact raw-byte read-back,
- explicit expected parser disposition,
- no branch/ref updates,
- scratch-only writes and immutable baseline fingerprints.

Interrupted traversal, unavailable-object and no-write scenarios should be injected at the evaluator/harness boundary, not mislabeled as static tree fixtures.

## 5. Current operational state

- Active jointly qualified, selected and assigned engineering Task: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Atomic test contract: DRAFT; NOT FROZEN.
- Synthetic Git trees: 7 structurally read back.
- Synthetic blobs: 7/7 payload read-back verified.
- Remaining malformed raw-object fixtures: NOT MATERIALIZED.
- Independent fixture/oracle review: NOT ESTABLISHED.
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

## 6. Protected boundaries

Only preparatory documents and unreferenced synthetic Git objects in SEI-Proposals were created or updated. No branch/ref was changed to publish the synthetic tree objects themselves. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified. No evaluator, implementation or test execution is claimed.

**Disposition:** the connected GitHub API's fixture-authoring limitations are now documented. A byte-preserving local fixture generator is the technically appropriate next preparatory artifact; independent oracle and workflow gates remain open.
