# DSA Raw Git Tree Fixture Verification — Executed Reproduction 003

Date: 2026-12-22
Status: EXECUTED LOCAL VALIDATION; NOT AN INDEPENDENT ORACLE REVIEW.

## Purpose

Reproduce the observations recorded in Git CLI Parser Validation 001/002 using the exact published raw-tree fixture bundle and referenced synthetic blobs. This execution establishes a concrete local tool transcript where the earlier project record did not retain direct shell-execution evidence.

## Inputs

- Fixture bundle: `pilot-candidates/fixtures/SEI-DSA-MINIMAL-01-RAW-GIT-TREE-FIXTURE-BUNDLE-001.json`
- Bundle blob SHA: `c6fba59c964ec095ebbaf8397c70acecb98f0268`
- Six referenced synthetic blobs fetched by exact Git object ID from SEI-Proposals.
- Git executable: `git version 2.47.3`
- Python: local Python 3 runtime using `hashlib.sha1`.

## Method

1. Created a disposable temporary bare Git repository.
2. Inserted the six referenced synthetic blob payloads using `git hash-object -w --stdin`.
3. Compared each Git-computed blob ID with the fixture's referenced object ID.
4. Decoded each published raw payload hex string to exact bytes.
5. Checked declared payload length.
6. Recomputed the Git tree object ID using SHA-1 over `tree <length> NUL <payload>`.
7. Stored each tree using `git hash-object --literally -t tree -w --stdin`.
8. Compared Git's object ID with the declared ID.
9. Read each tree using `git cat-file tree` and compared exact bytes.
10. Attempted normal `git hash-object -t tree --stdin` validation.
11. Ran `git fsck --strict --no-reflogs <tree-oid>`.
12. Deleted the temporary bare repository.

The scratch repository was not connected to any remote and no branch/ref was created or updated.

## Results

### Referenced blobs

All six expected blob IDs matched Git-computed IDs: 6/6 MATCH.

### Raw tree payloads

All three payload lengths matched; all three Python SHA-1 values matched declared tree IDs; all three literal Git tree object IDs matched; all three `cat-file tree` outputs were byte-identical to source payloads.

| Fixture | Bytes | Tree SHA-1 | Normal Git validation | fsck --strict |
|---|---:|---|---|---|
| Invalid UTF-8 basename byte FF | 279 | `7c36cde3b1e578c6be14aee2bc8180b9b2741f7b` | Accepted, exit 0 | Exit 0, no diagnostic |
| Duplicate raw basename | 323 | `3cbec1af500508697fe52496c1d1df654a87ed7a` | Rejected, exit 128, `duplicateEntries` | Exit 1, `duplicateEntries` |
| Unsupported mode 100664 | 285 | `f4925bdbf3ad98d64dcdd7f6dc8912e38666a390` | Rejected, exit 128, `badFilemode` | Exit 1, `badFilemode` |

For the invalid UTF-8 fixture, the raw byte `FF` was preserved through exact tree readback. For duplicate and unsupported-mode fixtures, literal storage bypassed validation as intended; normal validation rejected them.

### Cleanup

The temporary repository directory was deleted. The execution confirmed that the path no longer existed after cleanup.

## Reconciliation with prior records

- Validation 001 accurately described an incomplete scratch object database, including missing referenced blobs. Its limitations remain.
- Validation 002's reported complete-object-closure results are reproduced by this actual execution.
- The earlier project summaries had treated the shell execution as not substantiated because the runtime transcript was unavailable in the carried-forward context. This report supplies direct execution evidence now; it does not retroactively alter the historical provenance of those earlier records.
- The addendum's Git 2.47.3 observations are now locally reproduced for the exact published fixture bundle.

## Interpretation and boundaries

These are version- and fixture-specific observations about Git 2.47.3. They do not prove behavior across other Git versions, platforms, filesystems, or downstream path consumers. They do not validate the DSA evaluator, establish expected DSA outcomes, or provide independent oracle approval.

No DSA evaluator implementation or DSA tests were run. No Owner policy decision, task promotion, bilateral qualification, or independent Orville review is established.

No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline, or runtime was modified. Only a disposable local repository was used and deleted.
