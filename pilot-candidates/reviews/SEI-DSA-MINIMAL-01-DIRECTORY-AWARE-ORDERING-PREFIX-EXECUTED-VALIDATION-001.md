# DSA Git Tree Directory-Aware Ordering and Prefix Validation — Executed Reproduction 001

Date: 2026-12-22
Status: EXECUTED LOCAL VALIDATION; NOT INDEPENDENT ORACLE APPROVAL.

## Environment

Git 2.47.3. Each test used a fresh disposable bare repository, with valid referenced blob/tree objects. The temporary repositories were deleted after execution.

## Directory-aware ordering

Git compares a directory entry as though its basename has a trailing slash for tree ordering.

Tested entries:
- Regular file `a.c`
- Directory `a` (mode `40000`, referencing a valid empty tree object)

Results:
- `a.c` followed by directory `a`: accepted; `git fsck --strict` exit 0.
- Directory `a` followed by `a.c`: rejected by normal `git hash-object -t tree` as `treeNotSorted`.

This demonstrates why a validator cannot sort all entry names as plain strings without accounting for directory type.

## Prefix-related regular filenames

Tested regular file names `a` and `a.c`, both referencing a valid blob:
- `a` followed by `a.c`: accepted.
- `a.c` followed by `a`: rejected as `treeNotSorted`.

## Interpretation

For Git tree ordering, the comparison key is type-aware: a directory's comparison name includes a synthetic trailing slash. This differs from a naive lexical sort over raw basenames. Prefix-related names also follow the bytewise Git tree ordering rule.

The results are specific to Git 2.47.3 and these exact cases. They do not settle case-folding, Unicode normalization, platform filesystem equivalence, or DSA's manifest policy. DSA should preserve raw Git path identity and separately define any portable-path collision policy rather than silently normalizing Git paths.

No DSA evaluator or DSA tests were run. No implementation was created. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline, or runtime was modified.
