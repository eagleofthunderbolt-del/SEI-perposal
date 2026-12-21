# DSA Regular-File Mode Validation — Executed Reproduction 002

Date: 2026-12-22
Status: EXECUTED LOCAL VALIDATION; NOT AN INDEPENDENT ORACLE REVIEW.

## Purpose

Reproduce the candidate treatment of Git regular-file modes `100644` and `100755` using an actual disposable local bare Git repository.

## Method

- Git executable: `git version 2.47.3`.
- Created a disposable bare repository.
- Inserted one synthetic Python-like blob with `git hash-object -w --stdin`.
- Constructed two raw tree payloads referencing that exact blob, one with mode `100644`, one with `100755`.
- Computed expected tree IDs using Python SHA-1 over the Git tree object header and exact payload.
- Submitted each payload to normal `git hash-object -t tree -w --stdin`.
- Read each object with `git cat-file tree`.
- Ran `git fsck --strict --no-reflogs`.
- Deleted the temporary repository.

## Results

| Mode | Normal validation | Object ID match | cat-file byte-identical | fsck |
|---|---|---|---|---|
| `100644` | PASS, exit 0 | PASS | PASS | Exit 0, no diagnostic |
| `100755` | PASS, exit 0 | PASS | PASS | No mode diagnostic; only an unrelated dangling-tree notice for the earlier unreferenced test object |

The blob ID was `8fcacffd180b26077854e609d570b113deb5eaae`. The tree IDs were:
- `100644`: `38f2fcd08502341f28b1c3561f424ff5c7e51483`
- `100755`: `adcb4efb76823b06cf8bdba1639001a18a0ea482`

The temporary repository was deleted.

## Interpretation

This independently reproduces the Git 2.47.3 observation that both modes are accepted as regular-file blob entries. It supports the candidate path-only policy to include both modes while retaining the exact mode as metadata. It does not decide whether DSA should include executable files in its declared scope; that remains a policy/Owner decision and requires independent review.

No DSA evaluator or DSA tests were run. No implementation was created. No external repository or ref was changed.
