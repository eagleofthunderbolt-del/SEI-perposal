# DSA-Minimal-01 Test Adequacy Review 001

**Record ID:** SEI-DSA-MINIMAL-01-TEST-ADEQUACY-REVIEW-001  
**Date:** 2026-12-21  
**Disposition:** DOCUMENT-LEVEL REVIEW; REVISION REQUIRED BEFORE TEST ORACLE FREEZE.  
**Independence:** Self-authored review of current candidate documents. This is not independent Orville review.

## 1. Scope reviewed

- Qualification packet: `pilot-candidates/SEI-PILOT-DSA-MINIMAL-01-QUALIFICATION-001.md`, blob `2af47eb503010f48a045373092992e99b370cfb7`.
- Candidate comparison: `pilot-candidates/SEI-PILOT-CANDIDATE-COMPARISON-001.md`, blob `a4dbc30c8714b231e88f689f2fe462bb7ad2d95f`.
- Reference inventory fixture: `pilot-candidates/fixtures/SEI-DSA-MINIMAL-01-REFERENCE-INVENTORY-001.json`, blob `2312c555443ce1f043d2730f6544fc9b14f6ea50`.
- Blob retrieval verification: `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-REFERENCE-INVENTORY-VERIFICATION-001.md`, blob `51294be1ddba5c18ec45df700efef642c6b54f7e`.

This review checks whether the proposed ten acceptance cases are sufficiently atomic and observable to freeze as a minimum fixture set. No code was implemented and no tests were executed.

## 2. Positive findings

1. The source denominator is now concrete: six tracked `.py` paths under `hei_core/` at a pinned Git tree.
2. All six exact blob objects were fetched; their UTF-8 byte lengths match Git tree metadata.
3. The packet correctly prohibits target-code execution, arbitrary manifest-selected code, and writes to canonical SEI.
4. The proposed report is bound to source commit/tree, manifest and evaluator versions.
5. The packet explicitly limits the claim to tracked path coverage, not symbols, runtime behavior or whole-system assurance.

## 3. Findings requiring correction

### TA-01 — HIGH: DSA-06 combines distinct Git object modes

Symlink, submodule/gitlink and unsupported mode are materially different cases. A single fixture cannot show that each is classified correctly. The current pinned tree contains only regular blobs for the six in-scope files, so the exceptional-mode behavior needs synthetic Git-tree fixtures with known object modes and expected dispositions.

**Required correction:** split into at least three cases: symlink (120000), gitlink/submodule (160000), and unsupported/invalid mode. Assert that no target is followed or executed.

### TA-02 — HIGH: DSA-09 combines three independent failure conditions

Changed tree identity, unavailable tree object and interrupted enumeration exercise different trust boundaries. One passing test cannot demonstrate all three.

**Required correction:** split into distinct cases. Changed commit/tree must invalidate the prior manifest/report binding; unavailable object must produce BLOCKED/ERROR; interrupted/incomplete traversal must never produce a complete PASS.

### TA-03 — HIGH: DSA-10's no-mutation oracle is underspecified

“Offline” and “no mutation” are different properties. An offline process can still mutate a local checkout, and a before/after status check alone can miss writes that are later reverted.

**Required correction:** run against a disposable read-only reference object store or immutable export, enforce filesystem-level read-only permissions where supported, retain before/after tree and worktree hashes, monitor attempted writes, and ensure the test harness itself cannot write into the target. Treat any inability to observe attempted writes as a limitation, not proof of no mutation.

### TA-04 — MEDIUM: Path normalization adversarial coverage is too narrow

A traversal-like path does not cover backslash separators, repeated separators, dot segments, NUL, Unicode normalization, case-fold collisions on case-insensitive filesystems, or ambiguous encodings.

**Required correction:** add parameterized normalization fixtures with a platform-independent canonical path policy. Reject ambiguous forms before filesystem access. Do not rely on host OS path normalization to define Git path identity.

### TA-05 — MEDIUM: Exact-match case should bind content identity as well as paths

The stated objective is path inventory, so path equality is sufficient for the narrow path-coverage claim. However, the reference fixture already records blob IDs, modes and sizes. If the report emits those fields, a path-only comparison could miss a content/mode change at the same path.

**Required correction:** choose explicitly between (A) path-only scope, where blob IDs/modes/sizes are provenance metadata and not conformance predicates, or (B) path-plus-object identity scope, where path, mode, object type and blob ID are compared. Do not blur the two claims. Recommended v0.1: path-only acceptance claim, with object metadata recorded as source provenance; add a separate object-binding test if object identity is made normative.

### TA-06 — MEDIUM: Determinism case needs a canonicalization contract

Byte-stable JSON requires specified key ordering, Unicode encoding, newline policy, number representation, path ordering, omission/null rules, and stable error ordering.

**Required correction:** freeze canonical JSON rules and include a test where input ordering differs but semantic content is identical. The output must be byte-identical if ordering is semantically irrelevant.

### TA-07 — MEDIUM: The six-file denominator's authority is not the same as its retrieval integrity

The tree enumeration and blob retrieval establish a reproducible snapshot inventory. They do not prove that `hei_core/` is the correct denominator for a broader system claim, nor that the source commit is authored by a trusted subject. The commit is unsigned.

**Required correction:** retain the claim label `COMPLETE_WITHIN_DECLARED_SCOPE` and name the scope as “tracked Python file paths directly beneath hei_core/ at tree 4389…”. Keep author identity and system-boundary completeness UNKNOWN.

## 4. Proposed minimum test-set revision

Keep the existing DSA-01–DSA-10 identifiers stable for traceability, but split composite cases into subcases:

- DSA-01: exact six-path baseline match.
- DSA-02: one expected path omitted.
- DSA-03: one unexpected manifest path.
- DSA-04a: duplicate raw path; DSA-04b: duplicate after normalization.
- DSA-05a: absolute/traversal path; DSA-05b: separator/dot-segment/ambiguous encoding cases.
- DSA-06a: symlink; DSA-06b: gitlink; DSA-06c: unsupported mode.
- DSA-07a: malformed JSON; DSA-07b: unsupported schema; DSA-07c: invalid field types.
- DSA-08a: repeated identical run; DSA-08b: semantically equivalent reordered input.
- DSA-09a: changed source tree; DSA-09b: unavailable object; DSA-09c: interrupted enumeration.
- DSA-10a: target read-only enforcement; DSA-10b: attempted-write detection and before/after integrity.

This produces at least 21 separately observable subcases, not ten. The number of identifiers is not the quality metric; atomic expected outcomes are.

## 5. Recommended freeze conditions

Before implementation:
1. Freeze whether v0.1 checks paths only or path plus object identity.
2. Freeze Git tree mode semantics and synthetic fixtures.
3. Freeze canonical path normalization and JSON serialization.
4. Freeze independent expected outcomes and fixture hashes.
5. Specify measurable no-write enforcement and observation.
6. Have an independent reviewer challenge the source denominator, each fixture and each expected outcome.
7. Keep all untested or unobservable claims UNKNOWN/BLOCKED.

## 6. Disposition

**ACCEPT THE BOUNDED CANDIDATE DIRECTION; DO NOT FREEZE THE CURRENT TEN-ROW TEST TABLE AS SUFFICIENT.**

The candidate remains promising and feasible, but its test table currently compresses multiple failure modes into composite cases. This is fixable at the specification layer before implementation.

No implementation, test execution, task promotion, assignment, Owner adoption or pilot is claimed. Canonical SEI was read only. No protected repository or runtime was modified.
