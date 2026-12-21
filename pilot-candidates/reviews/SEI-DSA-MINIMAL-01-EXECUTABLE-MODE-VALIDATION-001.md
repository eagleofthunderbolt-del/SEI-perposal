# DSA-Minimal-01 Executable Regular-Blob Mode Validation 001

Date: 2026-12-22  
Environment: local Git CLI, disposable temporary bare repository; deleted automatically after experiment.

## Question

For a path-only inventory of tracked `.py` files, should Git mode `100755` be treated as an unsupported entry or as a regular file?

## Experiment

A temporary bare Git repository was initialized. A small synthetic blob was written, then a tree was constructed with:

`100755 blob <blob-id>\tfixture.py`

Observed:
- Blob object was created successfully.
- `git mktree` accepted the tree entry.
- Tree object was created with SHA-1 `a0791165f3091fa0d561695c1f2ad9cfa52ffd56`.
- `git cat-file -p` reported `100755 blob <blob-id> fixture.py`.
- `git fsck --strict --no-reflogs <tree-id>` produced no diagnostic.
- The object type remained `tree`; the entry type remained `blob`.

The temporary repository was removed after the experiment. No external repository was modified.

## Candidate policy recommendation

Accept both:
- `100644`: regular non-executable blob.
- `100755`: regular executable blob.

For DSA-Minimal-01's stated path-only inventory, both are tracked regular-file paths. Mode should be preserved in source evidence and report metadata, but must not change path-set membership. The validator must not execute either file.

Continue to reject or separately classify:
- `120000`: symlink.
- `160000`: gitlink.
- `100664`: unsupported/noncanonical mode, confirmed by prior Git 2.47.3 experiment as `badFilemode`.

This recommendation is intentionally narrow. If a future task claims permission semantics, executable-policy conformance or content integrity, mode must become a separately evaluated property.

## Matrix update

The atomic fixture matrix was updated:
- `DSA-06d` expected result: PASS.
- Coverage: COMPLETE_WITHIN_DECLARED_SCOPE for the path layer.
- Mode allowlist candidate: `100644`, `100755`.
- Mode metadata must be retained; target code must never be executed.

Updated matrix commit: `2e5163aef6616812a965acd9a6d42c0f981a97b5`  
Updated matrix blob: `c548b227b4346158bd40beb9ed1c474abfffd9f4`

## Limitations

- One local Git version/environment was used.
- This is not an independent review or Owner-approved policy.
- No DSA evaluator was implemented.
- No DSA test suite was executed.
- The broader matrix remains draft and unapproved.
