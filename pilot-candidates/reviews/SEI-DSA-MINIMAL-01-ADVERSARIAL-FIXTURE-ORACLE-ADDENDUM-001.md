# DSA-Minimal-01 Adversarial Fixture Oracle Addendum 001

Date: 2026-12-22  
Disposition: EVIDENCE-BASED CANDIDATE CLARIFICATION; NOT AN APPROVED OR FROZEN ORACLE.

## 1. Sources inspected

- Qualification packet blob: `2af47eb503010f48a045373092992e99b370cfb7`.
- Test adequacy review blob: `b756e1a373113d98e6fde4567a65c0e4ad1473ec`.
- Raw fixture bundle blob: `c6fba59c964ec095ebbaf8397c70acecb98f0268`.
- Git CLI parser validation 002: `0ca5329efeb32833c073aac48381962c9a46784f`.

The test adequacy review is self-authored and explicitly not independent Orville review. This addendum is also self-authored.

## 2. New observed Git 2.47.3 behavior

With all six referenced synthetic blobs present and hash-verified in a disposable bare object database:

| Raw fixture | Git default validation | fsck --strict | Candidate interpretation |
|---|---|---|---|
| Invalid UTF-8 byte FF in basename | Accepted | Exit 0; no diagnostic | Git object validity does not imply the application's path-encoding policy. DSA must explicitly choose byte-preserving path identity or reject non-UTF-8 paths before filesystem access. |
| Duplicate raw basename | Rejected: duplicateEntries | duplicateEntries | Duplicate raw names must be a distinct negative case; reject before manifest reconciliation. |
| Mode 100664 | Rejected: badFilemode | badFilemode | Unsupported mode must be a distinct negative case; never coerce to regular blob. |

These observations apply only to Git 2.47.3 and the recorded synthetic fixtures.

## 3. Mapping to existing qualification cases

### DSA-04a — duplicate raw path
- Input: raw Git tree contains two identical basename byte sequences.
- Expected validator disposition: REJECT / INVALID_SOURCE_TREE.
- Required observable: duplicate path identity reported; no deduplication, last-write-wins behavior, or manifest comparison proceeds.
- Evidence: Git 2.47.3 default hash-object rejected the fixture with `duplicateEntries`; literal storage plus cat-file preserved both entries.

### DSA-05 — path encoding and normalization
- Input: basename includes raw byte FF.
- Expected validator disposition: REJECT / UNSUPPORTED_PATH_ENCODING if v0.1 selects UTF-8-only manifest paths.
- Alternative: if byte-preserving paths are intentionally supported, the manifest schema must define lossless byte encoding and prohibit lossy Unicode decoding/normalization.
- Required observable: no replacement-character conversion, silent omission, path aliasing, or filesystem access before validation.
- Important distinction: Git 2.47.3 accepts this tree. Therefore rejection is an explicit DSA input-contract decision, not a claim that Git considers the object malformed.

### DSA-06c — unsupported mode
- Input: raw tree entry mode text `100664`, referencing an existing blob object.
- Expected validator disposition: REJECT / UNSUPPORTED_TREE_MODE.
- Required observable: mode is preserved in diagnostic evidence; no coercion to `100644`; no source-file inclusion.
- Evidence: Git 2.47.3 normal hash-object rejected with `badFilemode`; fsck reported `badFilemode`.

## 4. Required oracle contract refinements

Before freezing the fixture set, specify:

1. **Raw Git path identity:** Git tree names are byte sequences. The validator must not assume a decoded host-language string is the identity.
2. **Manifest path encoding:** choose UTF-8-only with strict decoding (recommended for this bounded Python-path validator), or define a reversible byte encoding. Never silently replace invalid sequences.
3. **Duplicate detection:** detect duplicates on raw basename/path bytes before decoding or normalization; separately detect normalized collisions if the manifest policy requires them.
4. **Mode allowlist:** enumerate accepted modes for this exact path-only inventory task. At minimum, only regular blob entries with mode `100644` (and `100755` only if explicitly in scope) can represent tracked Python source files. Symlink, gitlink and unknown modes are not regular source files and must be explicitly classified.
5. **Failure precedence:** malformed tree structure, duplicate raw paths, unsupported modes and invalid path encoding must prevent a COMPLETE_WITHIN_DECLARED_SCOPE result.
6. **No lossy diagnostics:** preserve offending raw path bytes as hex/base64 in machine-readable diagnostics.

The allowlist is a proposed candidate contract, not yet Owner-approved or independently reviewed.

## 5. Remaining fixture work

- Add explicit raw path invalid UTF-8 expected outcome to the frozen candidate matrix.
- Ensure duplicate raw names are tested at raw-byte level and duplicate normalized paths are a separate case.
- Add a mode matrix for regular blob 100644, executable blob 100755 (if supported), symlink 120000, gitlink 160000 and unsupported 100664.
- Verify malformed/truncated entry boundaries and object-ID length errors in the evaluator test harness.
- Preserve the existing DSA-06a symlink and DSA-06b gitlink cases separately.
- Have an independent reviewer approve each raw fixture, expected result and failure precedence.

## 6. Status and limitations

- This addendum does not freeze or approve the test oracle.
- No DSA evaluator was implemented.
- No DSA tests were run.
- No task was promoted or assigned.
- No independent Orville review is established.
- DSA-Minimal-01 remains Candidate only; Phase 2 remains paused.
- Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected app or runtime was modified.
