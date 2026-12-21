# DSA Raw Git Tree Payloads — Git CLI Parser Validation 001

Date: 2026-12-22  
Git version: 2.47.3  
Execution environment: disposable temporary bare repository created under a temporary directory and deleted automatically at process exit.

## Scope

The three exact payloads from `SEI-DSA-MINIMAL-01-RAW-GIT-TREE-FIXTURE-BUNDLE-001.json` were exercised using local Git CLI commands. The test did not use or modify any connected repository, branch or ref.

## Results

### Python SHA-1 and Git object hashing

All three payloads:
- matched the declared byte length,
- matched the SHA-1 independently recomputed using Python's `hashlib.sha1`,
- matched the SHA returned by Git when stored using `git hash-object --literally -t tree -w --stdin`.

### Git's default object validation

- Invalid UTF-8 path byte: `git hash-object -t tree -w --stdin` accepted the object.
- Duplicate raw entry name: default `git hash-object` rejected it with `object fails fsck: duplicateEntries: contains duplicate file entries`.
- Unsupported mode `100664`: default mode validation was not isolated in the first default-mode run; the raw object was successfully stored only using `--literally`. Do not infer the exact default rejection message from this run.

### Literal storage and object reading

With `--literally`, Git stored all three objects in the disposable object database. For each object:
- `git cat-file -t <sha>` returned `tree`.
- `git cat-file -p <sha>` exited successfully.

This demonstrates Git can store and structurally read these raw payloads when validation is bypassed. It does not mean they are valid repository trees.

### fsck observations

`git fsck --strict --no-reflogs <sha>` reported:
- duplicate fixture: `duplicateEntries: contains duplicate file entries`;
- unsupported-mode fixture: `badFilemode: contains bad file modes`;
- invalid UTF-8 fixture: no invalid-UTF-8-specific diagnostic was observed in the captured output.

The scratch object database intentionally did not contain the six referenced blob objects. Consequently fsck also reported missing blobs/broken links for all three trees. Those connectivity diagnostics are expected from this incomplete scratch setup and must not be confused with the malformed-tree findings.

## Interpretation

1. The invalid UTF-8 path byte survives this Git 2.47.3 object read path; no invalid-UTF-8-specific fsck diagnostic was observed. This is not a guarantee about all Git versions, platforms, filesystems or downstream path consumers.
2. Duplicate raw names are rejected by normal `git hash-object` validation and explicitly diagnosed by `git fsck --strict` after literal storage.
3. Unsupported mode `100664` is diagnosed by `git fsck --strict` as `badFilemode`.
4. `--literally` is a deliberate validation bypass. Successful storage and `cat-file` parsing do not establish repository validity.

## Limitations

- The scratch database lacked the referenced blobs, so fsck output includes unrelated missing-object diagnostics.
- The unsupported mode's normal `hash-object` rejection path was not separately isolated.
- No second Git implementation/version was tested.
- No DSA evaluator was run.
- No DSA tests were run.
- No independent oracle review occurred.
- This is a local parser/tooling experiment, not an approved DSA acceptance oracle.

## Cleanup and protected boundaries

The temporary bare repository was deleted after the run. No branch or ref was created. No external GitHub repository was written. Canonical SEI, Shouter, Odin, Hooker and connected applications were not modified.
