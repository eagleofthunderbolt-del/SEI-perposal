# DSA-Minimal-01 — Atomic Test Contract 001

**Record ID:** SEI-DSA-MINIMAL-01-ATOMIC-TEST-CONTRACT-001  
**Version:** 0.1-draft  
**Date:** 2026-12-21  
**Status:** PREPARATORY SPECIFICATION; NOT FROZEN; NOT INDEPENDENTLY REVIEWED; NOT EXECUTED.

## 1. Purpose and relationship

This document refines the ten candidate acceptance-test groups into atomic, independently observable subcases in response to findings TA-01 through TA-07 in Test Adequacy Review 001.

It is subordinate to the Owner-approved workflow and the qualification gates. It does not promote or assign a Task, authorize implementation, establish an authoritative test oracle, or claim that any test has run.

## 2. Normative v0.1 scope choices proposed for review

### 2.1 Conformance claim: paths only

The v0.1 conformance predicate is **exact equality of the set of eligible tracked Python paths** under the declared root `hei_core/` at one pinned Git tree.

- Path membership is normative.
- Git mode, object type, blob ID and byte size are recorded as source provenance and safety-classification inputs.
- Blob identity/content equality is NOT part of the v0.1 inventory-conformance claim.
- The report must not imply content integrity, code correctness, interface completeness or system-boundary completeness.
- A separate future profile would be required to claim path-plus-object identity.

The only positive completeness label permitted is `COMPLETE_WITHIN_DECLARED_SCOPE`, with the full scope string: “eligible tracked Python file paths beneath `hei_core/` at Git tree `4389b30729f371406b25a43efa4f714a6ca567db`.” Author identity and wider system-boundary completeness remain UNKNOWN.

### 2.2 Eligible path policy

Git tree path identity is based on the raw path bytes represented by Git tree entries, not host-OS path normalization.

For v0.1 cross-platform acceptance:
1. Require valid UTF-8 decoding. Invalid UTF-8 is REJECTED, not replaced.
2. Require relative paths rooted exactly at `hei_core/`.
3. Require Git's slash separator. Reject backslash characters for this portable profile.
4. Reject empty components, `.`, `..`, leading slash, drive-prefix forms and NUL.
5. Require Unicode NFC. Do not silently normalize; reject non-NFC input as ambiguous.
6. Detect and reject case-fold collisions within the declared population, even though Git itself can represent both names.
7. Do not resolve symlinks or consult host filesystem canonicalization to determine Git path identity.
8. The baseline fixture currently contains ASCII paths only; Unicode and collision behavior must be exercised with synthetic fixtures.

This is a proposed conservative portability policy. It must be independently reviewed before freeze.

### 2.3 Git tree entry modes

- `100644` and `100755`: regular blob candidates; include eligible `.py` paths in path inventory. The current reference fixture contains only `100644`.
- `120000`: symlink. Record as unsupported for this profile; do not follow target. If path ends in `.py`, report a typed unsupported-entry finding with `evaluation_result=FAIL` and `coverage_status=INCOMPLETE`.
- `160000`: gitlink/submodule. Do not recurse into the referenced commit. Record a typed unsupported-entry finding with `evaluation_result=FAIL` and `coverage_status=INCOMPLETE` if within the declared root.
- Any other mode/type combination: typed unsupported-entry finding; set `evaluation_result=FAIL` and `coverage_status=INCOMPLETE` (or `ERROR` only if the evaluator cannot safely classify the entry); fail closed.
- A non-Python entry is outside the declared Python-path population, but must be counted in an explicit exclusion ledger. The evaluator must not silently discard unsupported entries under the root.

Whether non-Python symlinks/gitlinks under the root should block the Python-only claim is an explicit review question. Conservative default in this draft: any unsupported tree mode under `hei_core/` blocks a complete result.

### 2.4 Result vocabulary

- `PASS`: all required evaluation steps completed and the expected condition holds.
- `FAIL`: completed evaluation found a tested violation or mismatch.
- `BLOCKED`: required source object, fixture, permission or observation was unavailable.
- `ERROR`: evaluator could not complete due to an execution or parsing error.
- `NOT_RUN`: no execution evidence exists.
- `REJECT`: input or fixture violates a pre-evaluation format/path/schema rule; no conformance evaluation is performed and coverage is `NOT_APPLICABLE`.
- `NOT_APPLICABLE`: no coverage disposition is meaningful because evaluation was rejected before scope evaluation.
- `COMPLETE_WITHIN_DECLARED_SCOPE`: only the narrow positive coverage label, permitted after exact path reconciliation and all mandatory safety checks.
- `INCOMPLETE`: known omission, orphan, unsupported in-scope mode or incomplete enumeration.
- `UNKNOWN`: the evidence does not establish a disposition.

No aggregation may convert BLOCKED, ERROR, NOT_RUN or UNKNOWN into PASS.

## 3. Canonical report serialization proposal

For deterministic JSON:
- UTF-8 encoding, no byte-order mark.
- Object keys sorted lexicographically by Unicode code point.
- Arrays representing sets sorted by raw Git path byte sequence; ordered event arrays retain event order.
- No insignificant whitespace.
- Exactly one trailing LF.
- No floating-point values.
- Integers use base-10 JSON integer representation.
- Distinguish omitted fields from explicit `null`; schema defines each required field.
- Error and finding arrays sorted by stable tuple `(code, path_bytes, detail_code)`.
- Strings must be valid Unicode scalar sequences; no replacement characters introduced by serializer.
- Input JSON object key order must not affect output.
- Duplicate JSON object keys are rejected before schema validation.

This is a project-specific canonicalization profile, not a claim of conformance to a general canonical JSON standard. A later implementation must use one specified serializer/version and publish test vectors.

## 4. Atomic test matrix

All cases are proposed. Expected outcomes are design expectations, not observed test results. Synthetic Git trees and object fixtures must be independently generated or reviewed and hashed before test-oracle freeze.

| Case | Parent group | Fixture mutation | Expected observable outcome |
|---|---|---|---|
| DSA-01 | Baseline | Exact six eligible paths at pinned tree | PASS; six paths; COMPLETE_WITHIN_DECLARED_SCOPE |
| DSA-02 | Missing | Omit `hei_core/cli.py` from manifest | FAIL; exact missing path; INCOMPLETE |
| DSA-03 | Orphan | Add nonexistent `hei_core/not_present.py` | FAIL; exact orphan path; INCOMPLETE |
| DSA-04a | Duplicate | Duplicate identical raw manifest path | REJECT; stable duplicate-path code |
| DSA-04b | Normalized duplicate | Two spellings collide under the specified path policy | REJECT before filesystem access |
| DSA-05a | Traversal | Absolute path, drive-prefix, `.` or `..` component | REJECT; no out-of-scope access |
| DSA-05b | Separator/encoding | Backslash, repeated slash, NUL, invalid UTF-8 or non-NFC | REJECT with typed path-policy code |
| DSA-05c | Case collision | Two paths collide under Unicode case-fold | REJECT; report both colliding entries |
| DSA-06a | Symlink | In-scope `120000` entry named with `.py` suffix | `evaluation_result=FAIL`; `coverage_status=INCOMPLETE`; classify symlink; never follow |
| DSA-06b | Gitlink | In-scope `160000` entry | `evaluation_result=FAIL`; `coverage_status=INCOMPLETE`; classify gitlink; never recurse |
| DSA-06c | Unsupported mode | Unsupported mode/type combination | `evaluation_result=FAIL` and `coverage_status=INCOMPLETE`; use `ERROR` only when safe classification itself fails; never treat as regular blob |
| DSA-07a | Malformed JSON | Truncated or syntactically invalid JSON | ERROR; structured parse error; no PASS |
| DSA-07b | Schema | Unknown schema version | REJECT/BLOCKED per frozen compatibility rule; no silent fallback |
| DSA-07c | Field types | Wrong type, missing required field, duplicate JSON key | REJECT; stable validation code |
| DSA-08a | Repeatability | Same tree, manifest, evaluator and environment twice | Byte-identical canonical report |
| DSA-08b | Input order | Reorder semantically unordered manifest entries | Byte-identical canonical report |
| DSA-09a | Source drift | Supply manifest/report bound to a different commit/tree | FAIL or BLOCKED; prior binding invalidated; never reuse PASS |
| DSA-09b | Missing object | Referenced tree/blob object unavailable | BLOCKED; no completeness claim |
| DSA-09c | Interrupted traversal | Inject failure before all tree entries are consumed | ERROR/BLOCKED; no partial PASS |
| DSA-10a | Read-only target | Execute with target object source mounted/read-only under harness control | PASS only if enforced read-only condition is observed; otherwise BLOCKED |
| DSA-10b | Write-attempt sentinel | Instrument target write attempts and compare before/after immutable tree/worktree fingerprints | PASS only if zero target write attempts and fingerprints unchanged; any attempted write is FAIL even if reverted |
| DSA-10c | Harness boundary | Verify test harness writes only within isolated scratch area | PASS if all writes are confined; otherwise FAIL/BLOCKED |

The table has 22 atomic cases. This count is a test inventory, not a statistical confidence statement.

## 5. No-mutation evidence contract

A before/after Git status check is insufficient on its own.

The future harness should:
1. Use an immutable Git object source or disposable read-only export for the target.
2. Enforce read-only filesystem permissions/mount where the platform supports it.
3. Place writable scratch/output only in a separate isolated directory.
4. Instrument or audit attempted writes to the target boundary, not merely successful persistent changes.
5. Capture pre/post tree and worktree fingerprints.
6. Verify that the harness itself cannot write into the target.
7. Return BLOCKED if attempted-write observation is unavailable or incomplete.

A test can establish no observed writes only within the tested harness, operating system and instrumentation. It cannot prove universal absence of writes on all platforms.

## 6. Fixture and oracle custody requirements

For every atomic case retain:
- Stable case ID and fixture ID.
- Fixture-generation source and exact bytes/digest.
- Expected result and rationale, authored before implementation results are revealed.
- Actual result, stdout/stderr, exit code and report bytes.
- Evaluator version and execution environment.
- Fixture author, oracle custodian, implementer and reviewer role declarations.
- Access/conflict declarations and any role overlap.
- Exact reviewed artifact revision and challenge disposition.

The same individual may prepare a fixture and expected result only if this overlap is declared. It does not count as independent oracle review. An authenticated independent reviewer must challenge fixture semantics and expected outcomes before the oracle is called independently approved.

## 7. Freeze checklist

The test oracle must remain NOT FROZEN until all are true:
1. Path-only conformance claim accepted or amended by authorized review.
2. Path policy and Unicode/case collision rules reviewed.
3. Tree mode behavior and unsupported-entry policy reviewed.
4. Canonical JSON profile and test vectors reviewed.
5. All 22 fixture bytes and expected outcomes independently reviewed and frozen.
6. No-mutation instrumentation is feasible and its limitations documented.
7. Source commit/tree and all fixture digests re-fetched and reconciled.
8. Reviewer identity/role and independence claims are supportable.
9. Workflow gates, Owner task selection, bilateral qualification and assignment are satisfied.

## 8. Current disposition

- Test contract: DRAFT PREPARED.
- Atomic cases: 22 proposed.
- Fixtures: NOT ALL CREATED.
- Expected outcomes: NOT INDEPENDENTLY APPROVED.
- Oracle: NOT FROZEN.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Owner selection / task promotion / assignment: NOT ESTABLISHED.
- Bilateral qualification: NOT ESTABLISHED.
- Phase 2: PAUSED.

No canonical SEI files or runtime were changed. No implementation or test execution is claimed.
