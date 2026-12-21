# DSA-Minimal-01 — Pinned Git Enumeration Adapter Interface 001

**Record ID:** SEI-DSA-MINIMAL-01-GIT-ADAPTER-INTERFACE-001  
**Date:** 2026-12-22  
**Disposition:** PROPOSED INTERFACE; NOT IMPLEMENTED; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Purpose and boundary

This document specifies the proposed boundary between DSA-Minimal-01 and Git's object database. It resolves the parser-ownership proposal in the Manifest Semantics record without writing evaluator code.

The adapter delegates Git object decoding and tree-order validation to one pinned Git executable. DSA remains responsible for validating invocation inputs, preserving byte output, enforcing the declared scope, mapping failures to stable result codes, reconciling the manifest, and producing deterministic reports.

The Git executable is part of the trusted computing base. This interface does not claim an independent implementation of Git's object parser.

## 2. Inputs and preconditions

Required inputs:
- A local, staged, immutable bare Git object database or equivalent immutable object source.
- Expected full 40-character lowercase SHA-1 commit ID.
- Expected full 40-character lowercase SHA-1 root-tree ID.
- Expected repository identity string, used as report metadata only.
- Pinned Git executable path and expected version/build identity.
- DSA profile and scope configuration.

Preconditions:
1. Commit and tree identifiers pass strict ASCII hex syntax checks before process invocation.
2. The object source is local and immutable for the duration of evaluation.
3. No writable canonical checkout is used.
4. No remote fetch, submodule update, checkout, worktree creation, index write, or ref update is permitted.
5. The Git executable path is fixed by the runner; do not resolve an executable from a user-controlled PATH during evaluation.
6. The executable version and binary digest are captured before evaluation and included in the report binding.

The object source must not be a partial clone that can lazily retrieve missing objects. If the runner cannot establish that condition, source readiness is BLOCKED.

## 3. Process invocation contract

Every process is launched directly with an argument vector, never through a shell. Standard input is closed unless a specific command contract requires bytes. Standard output and standard error are captured as bytes. The runner records exit status and does not interpret localized human prose as a stable error code.

### 3.1 Environment

Construct a minimal environment rather than inheriting the caller's environment. Candidate baseline:

~~~text
LC_ALL=C
LANG=C
TZ=UTC
GIT_CONFIG_NOSYSTEM=1
GIT_CONFIG_GLOBAL=<empty controlled config file>
GIT_TERMINAL_PROMPT=0
GIT_OPTIONAL_LOCKS=0
GIT_NO_LAZY_FETCH=1
GIT_NO_REPLACE_OBJECTS=1
HOME=<empty controlled directory>
XDG_CONFIG_HOME=<empty controlled directory>
~~~

The runner must also remove inherited variables that can redirect Git behavior, including repository/worktree/index/object-directory/alternate-object-directory variables, trace variables, config injection variables, and pager/editor settings. The exact denylist must be part of the frozen runner profile.

Use an explicit repository argument for every command, such as --git-dir=<absolute staged object database path>. The path is runtime configuration, not serialized into canonical output. No shell expansion or environment-variable interpolation is permitted.

This is a proposed baseline, not yet a complete platform-independent sandbox specification. The runner must document any platform-specific environment variables and controls before freeze.

### 3.2 Common command prefix

Conceptual argv prefix:

~~~text
<absolute-pinned-git-path>
--no-replace-objects
--git-dir=<staged-bare-object-database>
~~~

The exact accepted global-option ordering must be verified against the pinned Git build. Do not add user-supplied config flags or command fragments.

## 4. Required command sequence

Commands below are shown as argument arrays after the executable. Placeholders are validated fixed values, not arbitrary user strings.

### GIT-01 — Verify executable identity

~~~text
--version
--build-options
~~~

Record exact stdout bytes, exit status, platform identity, executable SHA-256 and file metadata needed to identify the binary. Expected version is the candidate pin Git 2.47.3. A different version or binary digest is unsupported until the profile is deliberately revised and re-reviewed.

### GIT-02 — Verify object format

~~~text
--git-dir=<object-db> rev-parse --show-object-format
~~~

Expected exact stdout token: sha1 followed by one LF. Any other value => BLOCKED as unsupported object format. Malformed command output or unexpected exit behavior => ERROR.

### GIT-03 — Verify commit object type and identity

~~~text
--git-dir=<object-db> cat-file -t <commit_oid>
--git-dir=<object-db> cat-file commit <commit_oid>
~~~

First command must return exactly commit plus LF. Second returns raw commit-object payload bytes. Parse only the header section preceding the first blank LF line; require exactly one syntactically valid tree header and compare its full 40-character lowercase SHA-1 ID byte-for-byte with the expected root-tree ID.

Do not parse author, committer, message, signature text, or locale-formatted output for identity. A missing commit object => BLOCKED. Present object with wrong type or malformed commit header => ERROR. Root-tree mismatch => BLOCKED as source binding mismatch.

### GIT-04 — Verify root tree object

~~~text
--git-dir=<object-db> cat-file -t <root_tree_oid>
~~~

Expected exactly tree plus LF. Missing object => BLOCKED. Wrong object type => ERROR.

### GIT-05 — Enumerate root tree entries

~~~text
--git-dir=<object-db> ls-tree -z <root_tree_oid>
~~~

No -r, no --name-only, no --format, no quoting mode, and no human-readable path rendering. Capture stdout as raw bytes.

Each record is NUL-terminated and has this byte layout:

~~~text
<mode> SP <type> SP <object-id> TAB <raw-basename> NUL
~~~

Split each record at the first TAB only. Parse the metadata prefix as strict ASCII tokens. Preserve all basename bytes exactly. Reject missing NUL terminator, missing/extra metadata tokens, malformed object ID, empty basename, or malformed record framing as ERROR. Do not split the filename on spaces, tabs, newlines, or Unicode characters.

Find exactly one root entry whose raw basename bytes equal ASCII hei_core. It must have Git tree mode 040000, type tree, and a full SHA-1 object ID. Missing entry => BLOCKED as scope unavailable. Duplicate matching raw name, wrong mode/type, or malformed entry => ERROR.

### GIT-06 — Verify scope tree and enumerate direct children

~~~text
--git-dir=<object-db> cat-file -t <hei_core_tree_oid>
--git-dir=<object-db> ls-tree -z <hei_core_tree_oid>
~~~

The first command must return exactly tree plus LF. The second lists only direct children. Do not use recursive listing. Each raw basename is retained and the full path bytes are formed as ASCII hei_core/ plus the raw basename.

The adapter must detect nested tree entries and apply the profile's explicit BLOCKED policy. It must not recurse. This means the v0.1 population cannot silently grow when new subdirectories appear.

### GIT-07 — Verify selected blob objects

For every selected regular Python entry, issue:

~~~text
--git-dir=<object-db> cat-file -t <blob_oid>
~~~

Expected exactly blob plus LF. Missing blob => BLOCKED. Wrong object type => ERROR. A selected entry's ls-tree mode and type must be consistent with the allowed regular blob modes. Preserve mode and object ID as provenance.

No content extraction is required for path-set reconciliation. If later requirements need blob content or size, add a separate versioned command and output contract; do not quietly extend this interface.

## 5. ls-tree record parsing and mode mapping

Git's plumbing output commonly renders regular modes as 100644 and 100755, symlink as 120000, gitlink as 160000, and tree as 040000. The raw tree object stores directory mode in its canonical tree form; the adapter consumes Git's documented plumbing representation.

The adapter must:
- parse record framing as bytes;
- split metadata from pathname at the first TAB;
- validate exact metadata token count and ASCII syntax;
- require full object IDs of the pinned object-format width;
- retain raw path bytes without decode/normalization;
- validate Git's output order by relying on the pinned Git implementation, while separately testing representative directory-aware order fixtures against that executable;
- never follow symlinks or gitlinks;
- distinguish Git tree syntax acceptance from DSA scope-policy acceptance.

The adapter must not infer a path from quoted ls-tree output or parse git status, git log, or other human-facing commands.

## 6. Stable adapter result model

The adapter returns structured internal records, not raw Git diagnostics as product semantics.

| Condition | Adapter outcome | DSA top-level treatment |
|---|---|---|
| Expected object absent | OBJECT_UNAVAILABLE | BLOCKED |
| Object exists but has wrong type | OBJECT_WRONG_TYPE | ERROR |
| Commit tree differs from pinned tree | SOURCE_BINDING_MISMATCH | BLOCKED |
| Unsupported object format | UNSUPPORTED_OBJECT_FORMAT | BLOCKED |
| Git executable/version/binary identity differs from pin | UNSUPPORTED_GIT_RUNTIME | BLOCKED |
| Git rejects malformed object data | MALFORMED_SOURCE_OBJECT | ERROR |
| ls-tree output malformed/truncated | INVALID_PLUMBING_OUTPUT | ERROR |
| Process interrupted or timed out | ENUMERATION_INTERRUPTED | BLOCKED |
| Permission/read failure prevents required object retrieval | SOURCE_READ_UNAVAILABLE | BLOCKED |
| Unknown nonzero exit without a stable classified cause | GIT_COMMAND_FAILED | ERROR |
| Scope tree contains nested directory | UNSUPPORTED_NESTED_SCOPE | BLOCKED |

Standard error is retained in an external diagnostic/evidence record with a byte digest. Do not embed raw stderr, host paths, timestamps, or localized messages in canonical report bytes. Do not map arbitrary stderr substrings to stable outcomes.

A future implementation must define process timeout, output-size limits, memory limits and signal/exit-code normalization. Those limits are currently unspecified and remain a freeze blocker.

## 7. Object closure and no-network behavior

The staged object source must be complete for the required commit, root tree, scope tree and selected blobs. The adapter verifies each required object by direct lookup. It does not assume that a successful root-tree lookup proves all descendant objects are present.

No fetch command is ever invoked. The runner must demonstrate that the environment cannot silently lazy-fetch missing objects. A missing object is BLOCKED, not repaired.

A whole-database git fsck may be useful as a separate source-staging diagnostic, but it is not a substitute for the adapter's explicit required-object lookups and does not authenticate the source or prove repository-wide completeness.

## 8. Test obligations for the adapter boundary

Before evaluator implementation is authorized, the adapter contract needs independent fixture/oracle review for at least:

1. Exact commit-to-root-tree binding.
2. Missing commit object.
3. Commit object with wrong type.
4. Missing root tree.
5. Root object with wrong type.
6. Missing hei_core tree entry.
7. Duplicate/malformed root entry in a raw malformed object fixture.
8. Missing scope tree object.
9. Scope tree object with wrong type.
10. NUL-delimited filenames containing spaces, tabs, and newlines.
11. Invalid UTF-8 filename bytes preserved exactly.
12. Direct-child enumeration does not recurse.
13. Nested directory triggers the declared BLOCKED result.
14. Regular 100644 and 100755 blob entries.
15. Symlink and gitlink classification without following.
16. Missing selected blob.
17. Selected path resolving to a non-blob object.
18. Git executable version mismatch.
19. Git binary digest mismatch.
20. Replace refs and alternates cannot alter the selected source.
21. Partial-clone lazy fetch is disabled and missing objects remain missing.
22. Process interruption and timeout map to BLOCKED.
23. Malformed or truncated plumbing output maps to ERROR.
24. Repeated runs yield identical adapter records for identical inputs/runtime.

Each fixture must include raw bytes, setup, expected adapter result, expected DSA mapping, teardown and independent oracle provenance. A fixture of raw malformed tree bytes may test Git's parser response, but it must be kept distinct from tests of valid-tree scope policy.

## 9. Explicit unresolved issues

1. Confirm exact Git 2.47.3 command behavior and global-option placement in the target runner.
2. Confirm GIT_NO_LAZY_FETCH behavior for the pinned Git build and partial-clone configurations.
3. Specify portable executable binary identity and platform fields.
4. Specify process timeout, resource limits and signal mapping.
5. Specify how the staged bare object database is mounted or otherwise made immutable.
6. Specify whether the root tree and scope tree are independently verified against raw object IDs by Git's cat-file plumbing, and capture exact object format.
7. Validate all output assumptions using an independent reviewer and fixture harness.
8. Specify how object-store corruption differs from a missing object if Git returns the same observable failure.
9. Define whether malformed unrelated root-tree entries block the entire root enumeration; this proposal says yes because ls-tree must parse the whole tree before the scope entry can be trusted.

## 10. Current state

- Adapter interface: PROPOSED, NOT IMPLEMENTED, NOT INDEPENDENTLY REVIEWED, NOT FROZEN.
- Manifest schema: PROPOSED, NOT INDEPENDENTLY VALIDATED, NOT FROZEN.
- Semantic profile: PROPOSED, NOT FROZEN.
- Object-closure fixtures: NOT COMPLETE.
- Independent oracle review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- Acceptance tests: NOT RUN.
- DSA-Minimal-01: CANDIDATE ONLY.
- Owner selection/task promotion/assignment: NOT ESTABLISHED.
- Phase 2: PAUSED.
- Canonical SEI and connected runtime repositories remain untouched.
