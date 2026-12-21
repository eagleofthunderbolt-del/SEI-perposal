# DSA-Minimal-01 v0.1 — Deterministic Input/Output Contract (Integrated Draft)

**Record ID:** SEI-DSA-MINIMAL-01-DETERMINISTIC-CONTRACT-001  
**Date:** 2026-12-22  
**Disposition:** INTEGRATED DESIGN DRAFT; NOT FROZEN; NOT INDEPENDENTLY REVIEWED; NOT OWNER-APPROVED.  
**Authority:** Preparatory specification only. It does not promote, assign, authorize, or start implementation of DSA-Minimal-01.

## 1. Purpose and bounded claim

Specify a deterministic, offline, read-only inventory reconciler for one immutable Git tree. Its only positive assurance claim is:

`COMPLETE_WITHIN_DECLARED_SCOPE`

meaning: the evaluator completed enumeration of the declared Git tree scope and the manifest's set of regular tracked Python paths exactly matches that enumerated set under this versioned contract.

The claim does not establish that `hei_core/` is the whole SEI system, that the commit is authored by a trusted person, that code is correct or safe, or that runtime behavior, dynamically loaded code, external services, symbols, interfaces, deployment, or production state are complete.

## 2. Frozen-reference candidate (re-pin before any future task)

- Read-only repository: `eagleofthunderbolt-del/SEI`.
- Candidate commit: `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.
- Candidate root tree: `4389b30729f371406b25a43efa4f714a6ca567db`.
- Scope root: `hei_core/`.
- Observed scope rule: tracked Python file paths directly beneath `hei_core/`; the inspected tree had no recursive subdirectories under that root.
- Observed denominator: six regular blob entries.
- Commit signature status in the inventory record: UNSIGNED.

Before any implementation task is eligible, re-fetch the commit/tree from canonical SEI and verify exact object identity and the six-entry inventory. If unavailable or changed, stop and issue BLOCKED; do not silently substitute a newer branch head. Canonical SEI remains strictly read-only.

## 3. Layer separation: Git identity versus portability policy

These are different questions and must never be conflated.

### 3.1 Git tree identity layer

- Git path identity is the exact raw basename byte sequence in each tree entry, assembled with the raw parent path bytes.
- Preserve raw path bytes losslessly. In JSON, represent them as lowercase hexadecimal in a field named `path_bytes_hex`.
- Do not decode, normalize, case-fold, or rewrite raw Git path bytes to determine Git identity.
- Parse tree entries as raw bytes: mode text, one ASCII space, raw basename bytes, NUL, then the repository object-format-width object ID.
- This candidate pins SHA-1 object format for the supplied fixtures. A different object format is a distinct unsupported profile unless explicitly versioned.
- Enforce Git's directory-aware tree ordering, not ordinary Unicode or host-filesystem string sorting. For comparison, compare raw name bytes and treat a directory name as if a trailing slash byte were appended. The comparator and edge cases must be tested against the pinned Git behavior.
- Reject malformed framing, truncated object IDs, empty names, duplicate raw names, and entries not in Git tree order.
- A raw basename containing invalid UTF-8 is not, by itself, an invalid Git path. It remains representable as bytes. Whether it is eligible for the DSA Python-path scope is decided by the manifest/path policy layer, not by pretending Git rejected it.

### 3.2 Supported entry modes

Recognize Git tree mode classes explicitly:
- `100644`: regular non-executable blob.
- `100755`: regular executable blob.
- `120000`: symlink blob.
- `160000`: gitlink/submodule entry.
- `40000`: tree/directory entry.

For the v0.1 inventory population, only regular blob modes `100644` and `100755` can qualify as Python file entries. A symlink or gitlink anywhere under the declared scope root causes BLOCKED with a typed reason; never follow it, dereference it, or treat it as an ordinary file. A tree entry is traversed only within the pinned tree object graph. Unknown or malformed modes cause ERROR. The raw Git parser's acceptance of an entry is not equivalent to DSA scope eligibility.

The mode policy is a proposed DSA rule, not a claim that every Git implementation has identical behavior for malformed objects.

### 3.3 Manifest path and portability layer

- Manifest paths use slash-separated relative path components and have a lossless `path_bytes_hex` identity field.
- The human-readable UTF-8 `path` field is optional display text only and must never override the byte identity.
- Reject absolute paths, empty components, `.`, `..`, NUL, and paths that escape the declared scope root.
- A backslash byte is not rewritten into a slash. It is preserved in raw identity and flagged as non-portable under this profile.
- Unicode normalization and case-folding are portability diagnostics, not Git identity transforms.
- For valid UTF-8 display paths, compute a separate portability key using NFC followed by Unicode default case-fold, with the Unicode database version explicitly included in the evaluator profile. The current local probe used Unicode 15.1.0, but that version is a candidate pin only and must be confirmed for the eventual implementation runtime.
- If two distinct raw paths collide on the portability key, return BLOCKED under the proposed portable-manifest policy. Do not merge, overwrite, or normalize the raw paths.
- Invalid UTF-8 paths remain reportable in hex. They cannot silently become valid manifest display paths; classify them as NON_PORTABLE_PATH and BLOCKED if they fall within the declared Python inventory scope.
- NFC/NFD and case-fold examples demonstrated that Git can accept distinct raw paths that collide under portability rules. This policy is an additional DSA portability constraint, not a Git validity rule.

## 4. Manifest schema and strict JSON profile

The exact field schema is to be specified in a separate schema file before implementation. The following parsing/serialization rules are proposed for that schema-specific profile; this is not RFC 8785/JCS conformance.

1. Input is UTF-8 without BOM.
2. Reject duplicate object keys at every nesting depth during parsing.
3. Reject NaN, Infinity and -Infinity.
4. Permit integers only. Reject fractional and exponent-form numeric values unless a future schema revision explicitly adopts a standard canonicalization scheme.
5. Object keys are fixed ASCII schema identifiers.
6. Canonical object-key order is ascending lexicographic ASCII-byte order.
7. Array order is defined per field. Preserve semantically ordered arrays. Sort only fields explicitly declared set-like, using their specified stable byte key.
8. Required-null and omitted-field semantics are explicit per field. They are not interchangeable.
9. Text normalization is field-specific. Raw Git path identity is always bytes/hex and is never normalized.
10. Unicode version is part of the profile/evaluation binding wherever NFC/case-fold is used.
11. Canonical output uses UTF-8, compact separators, no insignificant whitespace, and exactly one LF at EOF.
12. Canonical output contains no timestamps, random identifiers, absolute host paths, stack traces, locale-dependent text, or host exception messages.
13. Error records use stable typed codes and deterministic ordering.
14. Report envelope binds schema version, profile version, source commit/tree, manifest digest, evaluator build identity, object format and Unicode data version.
15. Hash the exact canonical output bytes. A digest proves byte identity only, not truth, completeness, authorship, or approval.

If general floating-point values or arbitrary Unicode object keys become necessary, stop extending this ad hoc profile and select a recognized canonicalization standard in a separately reviewed revision.

## 5. Reconciliation semantics

- Independently enumerate the pinned Git tree. Never derive the source denominator from the manifest.
- Compare exact raw path identities for the inventory equality predicate.
- Record source object mode/type/blob ID/size as provenance. In v0.1, the acceptance predicate is path-set equality, not content identity equality. The source commit/tree binding supplies the snapshot identity. If future requirements demand path-plus-object identity, that is a new explicit profile and test family.
- Manifest entries must be unique by raw path identity and stable entry ID.
- Missing manifest path: `MISSING_DECLARED_ENTRY`.
- Manifest path absent from source: `UNEXPECTED_MANIFEST_ENTRY`.
- Duplicate raw identity: `DUPLICATE_RAW_PATH`.
- Duplicate portability key: `PORTABILITY_COLLISION`.
- Invalid path syntax: `INVALID_MANIFEST_PATH`.
- Unsupported schema or field type: `UNSUPPORTED_SCHEMA` or `INVALID_FIELD_TYPE`.
- Source tree unavailable: `SOURCE_OBJECT_UNAVAILABLE`.
- Source identity mismatch: `SOURCE_BINDING_MISMATCH`.
- Enumeration interruption/incompleteness: `ENUMERATION_INCOMPLETE`.
- Unsupported/unsafe entry under scope: `UNSUPPORTED_SCOPE_ENTRY`.
- Malformed raw tree framing/order: stable parser error code specific to the condition.

No result may report PASS or COMPLETE when any required enumeration or validation step is incomplete, unknown, or blocked.

## 6. Deterministic status model

Exactly one top-level status:
- `PASS`: complete enumeration, valid schema, no blocking conditions, exact path-set match, portability policy satisfied.
- `FAIL`: complete evaluation with a definite conformance mismatch such as missing or unexpected manifest entries.
- `BLOCKED`: evaluation cannot safely or authoritatively complete, including unavailable source objects, changed source binding, interrupted enumeration, unsafe scope entries, invalid UTF-8 in an in-scope path under the portable-manifest policy, or portability-key collision.
- `ERROR`: malformed tree framing, unsupported object format/mode, invalid manifest syntax/schema, or internal deterministic evaluator failure.

Only `PASS` may carry `COMPLETE_WITHIN_DECLARED_SCOPE`. FAIL, BLOCKED and ERROR must not carry that claim. A prior PASS is invalidated if its source commit/tree or profile binding changes.

Error arrays are sorted by a defined tuple: severity rank, stable error code, raw path bytes (lexicographic byte order, absent path last), then stable fixture/entry identifier. Do not sort by localized display strings.

## 7. Read-only and no-write assurance

“Offline” is not evidence of “no mutation.” The future acceptance protocol must:
- operate on a pinned immutable object source or disposable copy, never a writable canonical SEI checkout;
- enforce read-only permissions at the filesystem/object-store boundary where supported;
- record target tree/worktree hashes before and after;
- monitor attempted writes where the platform permits;
- include a sentinel proving the harness can detect a deliberate attempted write in a separate control fixture;
- keep all evaluator outputs and temporary files outside the protected target;
- fail or downgrade the no-write claim if attempted-write observation is unavailable.

A before/after equality check alone cannot prove that no transient write was attempted. State the exact observation boundary and its limitations. No network access is required for evaluation after source objects are staged; the harness must demonstrate offline execution.

## 8. Atomic test families to build before implementation

The prior ten-row table is not sufficiently atomic. Retain parent IDs for traceability and create separately observable subcases with raw inputs, exact expected status/code, and oracle rationale.

- DSA-01: exact six-path baseline match.
- DSA-02: one expected path omitted.
- DSA-03: one unexpected manifest path.
- DSA-04a: duplicate raw path; DSA-04b: distinct raw paths with duplicate stable ID; DSA-04c: duplicate portability key.
- DSA-05a: absolute/traversal/dot-segment path; DSA-05b: repeated separator/empty component; DSA-05c: backslash byte; DSA-05d: invalid UTF-8 path bytes; DSA-05e: NFC/NFD collision; DSA-05f: case-fold collision.
- DSA-06a: symlink under scope; DSA-06b: gitlink under scope; DSA-06c: unsupported mode; DSA-06d: directory traversal within pinned tree.
- DSA-07a: malformed JSON; DSA-07b: duplicate JSON key; DSA-07c: NaN/Infinity; DSA-07d: float/exponent; DSA-07e: unsupported schema; DSA-07f: invalid field type.
- DSA-08a: repeated identical evaluation; DSA-08b: semantically equivalent reordered input; DSA-08c: deterministic error ordering.
- DSA-09a: changed commit/tree binding; DSA-09b: unavailable tree/blob object; DSA-09c: interrupted enumeration; DSA-09d: wrong object format.
- DSA-10a: read-only enforcement; DSA-10b: attempted-write detection control; DSA-10c: before/after integrity; DSA-10d: offline execution.

Each subcase must have one primary behavior, an independently reviewable expected result, exact fixture bytes/digest, and explicit setup/teardown. Do not count a harness setup failure as a product result. Preserve failed attempts and corrections in evidence.

## 9. Oracle and review independence

- Current fixtures and expected outcomes are self-authored preparatory material.
- Git 2.47.3 and Python 3.13.5 local observations documented in prior reports are bounded runtime observations, not independent oracle approval.
- The raw tree experiments demonstrated parser behaviors including invalid UTF-8 acceptance, duplicate-name rejection, unsupported-mode rejection, directory-aware ordering, and mode acceptance. These behaviors inform fixtures but do not freeze the DSA policy.
- An independent reviewer must receive the frozen contract and fixtures before seeing the proposer’s expected outcomes, record their own predicted outcomes, then reconcile differences with evidence.
- No Orville review, bilateral agreement, independent oracle approval, or authenticated second-agent authorship is claimed.

## 10. Evidence required for a future qualified run

Retain:
- exact source commit/tree and object format;
- raw tree payloads and fixture digests;
- manifest raw bytes and digest;
- profile/schema version and Unicode database version;
- evaluator source/build identity and runtime;
- expected outcomes and their reviewer provenance;
- per-case raw inputs, actual outputs, exit status and diagnostics;
- canonical report bytes and digest;
- read-only enforcement and attempted-write observation evidence;
- setup failures, retries, and cleanup evidence;
- reviewer challenge and final disposition.

A digest is an integrity reference, not a trust or truth oracle.

## 11. Unresolved decisions before freeze

1. Confirm whether Unicode 15.1.0 is the intended normative portability database version.
2. Confirm the exact scope traversal rule if subdirectories appear in the re-pinned source tree.
3. Review whether invalid UTF-8 or portability collisions should BLOCK the entire declared scope or be reportable exclusions in a future profile.
4. Confirm mode policy and behavior for symlinks/gitlinks under scope.
5. Freeze the complete JSON schema, including exact fields, null/omission rules, arrays and error precedence.
6. Define exact deterministic status/error precedence when multiple conditions coexist.
7. Independently approve every atomic fixture and expected outcome.
8. Specify the platform and mechanism for attempted-write monitoring.
9. Decide whether object metadata remains provenance-only or becomes a conformance predicate in a future revision.

## 12. Current state and non-authorization

- DSA-Minimal-01 remains CANDIDATE ONLY.
- This contract is an integrated draft, NOT FROZEN.
- Atomic fixture matrix remains NOT FROZEN.
- Independent oracle review remains NOT ESTABLISHED.
- Evaluator implementation remains NOT STARTED.
- DSA acceptance tests remain NOT RUN.
- Owner selection, task promotion and assignment remain NOT ESTABLISHED.
- Bilateral qualification and authenticated Orville review remain NOT ESTABLISHED.
- Phase 2 remains PAUSED.
- All work described here is preparatory specification in SEI-Proposals. Canonical SEI and connected application/runtime repositories remain untouched.
