# DSA Git Tree Ordering and Malformed-Entry Validation — Executed Reproduction 001

Date: 2026-12-22
Status: EXECUTED LOCAL VALIDATION; LIMITED FIXTURE SCOPE; NOT INDEPENDENT ORACLE APPROVAL.

## Environment and method

- Git 2.47.3.
- Python 3 runtime for exact tree object SHA-1 calculation.
- Each case used a fresh disposable bare Git repository.
- A single referenced blob was inserted, then raw tree payloads were built and stored with `git hash-object --literally -t tree -w --stdin`.
- Normal validation used `git hash-object -t tree -w --stdin`.
- Each case was checked with `git fsck --strict --no-reflogs <tree-oid>`.
- Each temporary repository was deleted after its case.

## Results: ordering and duplicate entries

| Case | Normal validation | fsck --strict |
|---|---|---|
| Two flat file entries sorted lexicographically: a.py, b.py | PASS, exit 0 | PASS, exit 0 |
| Same entries reversed: b.py, a.py | Rejected, exit 128, `treeNotSorted` | Rejected, exit 1, `treeNotSorted` |
| Duplicate identical raw basename: a.py, a.py | Rejected, exit 128, `duplicateEntries` | Rejected, exit 1, `duplicateEntries` |

The isolated repositories ensure each fsck result relates only to the fixture under test.

## Results: malformed entry boundaries

Separate disposable repositories tested:
- Missing NUL terminator before object ID: rejected as `too-short tree object` / `badTree`.
- Truncated object ID (7 bytes rather than 20): rejected as `too-short tree object` / `badTree`.
- Empty basename: rejected as `empty filename in tree entry` / `badTree`.
- Non-octal mode text `1006x4`: rejected as `malformed mode in tree entry` / `badTree`.
- Missing separator between mode and basename: rejected as `malformed mode in tree entry` / `badTree`.

These malformed-input cases were stored literally to permit parser testing, then rejected by normal Git validation. Their fsck outputs were also inspected. The exact diagnostic for each case is recorded in the execution transcript; malformed cases were not treated as valid tree objects.

## Interpretation and limits

Git 2.47.3 enforces flat-entry sort order, rejects duplicate names, and rejects the tested malformed framing cases. This is evidence about Git 2.47.3 only.

The ordering experiment covers flat file names only. It does not yet test Git's directory-aware ordering rule (where directory names are compared with a trailing slash), prefix-related names, case-fold collisions, Unicode normalization collisions, or platform-specific path semantics. Those remain separate cases.

This does not decide the DSA manifest policy or establish that DSA must simply delegate validation to Git. DSA still needs a versioned, deterministic parser contract and its own adversarial tests. No DSA evaluator was run.

No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline, or runtime was modified. Only disposable local bare repositories were used and deleted.
