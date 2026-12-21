# DSA Raw Git Tree Payloads — Git CLI Parser Validation 002

Date: 2026-12-22  
Git version: 2.47.3  
Environment: disposable temporary bare repository, automatically deleted after the experiment.

## Purpose

Repeat the three raw-tree fixture checks with all six referenced synthetic blobs present, then isolate default object validation for the unsupported-mode fixture. This addresses the missing-object confounder in Validation 001.

## Setup integrity

All six blob payloads were fetched from the SEI-Proposals repository and inserted into the temporary bare object database using `git hash-object -w --stdin`.

Expected blob SHA versus Git-computed SHA:
- `0f96f1372211abb13cc80c961f0006b0d8f916f8`: MATCH
- `8d7a725b81ee3cc74d1de58ce8fc8a9e34d7a3a9`: MATCH
- `320c20c6b8d60caeb7095f44b2df415a0c5ba1c0`: MATCH
- `7a74e864362f56df02e3f2af27da192b6acf35f3`: MATCH
- `00d93933737d8bdd5a1006217a56c4b20ab87bbd`: MATCH
- `ae57e957032b4320a88b4baffca4824aab4ea451`: MATCH

All 6/6 referenced blob objects were present and hash-verified before tree validation.

## Fixture results

For each fixture, Python `hashlib.sha1` recomputation matched Git's `hash-object --literally -t tree -w --stdin` object ID. `git cat-file tree <oid>` returned byte-identical payload bytes.

### Invalid UTF-8 path
- Literal storage: PASS.
- Normal `git hash-object -t tree --stdin`: PASS.
- `git fsck --strict --no-reflogs`: exit 0, no diagnostic.
- The raw byte `FF` remained in the path payload.

### Duplicate raw entry
- Literal storage: PASS.
- Normal `git hash-object -t tree --stdin`: REJECT, exit 128, `duplicateEntries: contains duplicate file entries`.
- `git fsck --strict --no-reflogs`: reports `duplicateEntries`.
- Both raw duplicate entries are preserved by literal storage and cat-file.

### Unsupported mode 100664
- Literal storage: PASS.
- Normal `git hash-object -t tree --stdin`: REJECT, exit 128, `badFilemode: contains bad file modes`.
- `git fsck --strict --no-reflogs`: reports `badFilemode`.
- The unsupported mode bytes remain present in the literal object.

## Interpretation

The missing-blob confounder from Validation 001 is removed: all referenced blob objects were present and their Git object IDs matched the expected IDs.

For Git 2.47.3:
1. An invalid UTF-8 pathname byte is accepted by normal tree object validation and produces no fsck diagnostic in this fixture.
2. Duplicate raw names are rejected as `duplicateEntries`.
3. Mode `100664` is rejected as `badFilemode`.

These are version- and fixture-specific observations, not universal claims about all Git versions, downstream consumers, filesystems or DSA semantics.

## Limitations

- Only Git 2.47.3 was tested.
- No second Git implementation/version was tested.
- The fixture corpus is synthetic and narrow.
- This validates Git CLI/object handling, not the DSA evaluator.
- No DSA evaluator implementation or DSA tests were run.
- No independent oracle review was established.

## Cleanup and protected boundaries

The temporary bare repository was deleted after execution. No external repository object database, branch or ref was changed. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified.
