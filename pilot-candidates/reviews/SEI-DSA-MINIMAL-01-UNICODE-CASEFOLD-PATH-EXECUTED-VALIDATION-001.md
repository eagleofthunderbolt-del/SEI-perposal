# DSA Git Path Unicode and Case-Collision Validation — Executed Reproduction 001

Date: 2026-12-22
Status: EXECUTED LOCAL VALIDATION; NOT INDEPENDENT ORACLE APPROVAL.

## Environment and method

- Git 2.47.3 on the available Linux runtime.
- Python 3 standard library.
- Each case used a fresh disposable bare Git repository.
- A valid blob object was inserted; raw tree payloads were constructed with exact UTF-8 filename bytes and bytewise Git ordering.
- Normal `git hash-object -t tree -w --stdin` validation was run.
- Successful tree objects were read back with `git cat-file tree` and compared byte-for-byte.
- Each temporary repository was deleted after the case.

## Results

| Case | Distinct raw UTF-8 names | Git validation | Tree ID / readback |
|---|---|---|---|
| ASCII case-fold pair | `Foo.py`, `foo.py` | Accepted, exit 0 | SHA-1 `6d8e85c46cc62343491d77a7e937088fbdac5db9`; exact roundtrip |
| Unicode NFC/NFD pair | `é.py` (NFC), `e◌́.py` (NFD) | Accepted, exit 0 | SHA-1 `7d9a8c091766a99fc84b9608a7c0d22a4ec742bc`; exact roundtrip |
| Unicode case-fold pair | `Straße.py`, `STRASSE.py` | Accepted, exit 0 | SHA-1 `67ed49f0fe39175ec2e72f09679192a0cf560231`; exact roundtrip |

All expected tree object IDs matched Git's computed IDs.

Python Unicode normalization/case-fold checks confirmed:
- `Foo.py` and `foo.py` collide under `casefold()`.
- NFC(`é.py`) equals NFC(`e◌́.py`).
- `Straße.py`.casefold() equals `STRASSE.py`.casefold().

## Interpretation

Git 2.47.3 preserves these as distinct byte-level tree paths and accepts them. Git object identity therefore does not imply portability to case-insensitive or normalization-insensitive filesystems.

The current DSA candidate matrix proposes strict UTF-8, NFC-only paths, and rejection of case-fold collisions. These experiments show that those are additional DSA portability-policy constraints, not Git tree validity rules.

The available Linux filesystem is case-sensitive. No cross-platform filesystem mount or Windows/macOS runtime was available, so actual collision behavior on those filesystems was NOT TESTED. Unicode behavior can also depend on filesystem, OS, locale, and normalization implementation/version. The report therefore does not claim universal filesystem collision behavior.

## Recommendation for independent review

Keep two separate representations:
1. Exact Git path identity: raw path bytes, preserved losslessly (e.g. lowercase hex), plus Git tree ordering.
2. DSA portable manifest key: a versioned, explicitly chosen normalization and case-fold policy, with both colliding originals reported.

Do not rewrite or normalize the raw Git path in place. Apply the portable-key check as a separate validation layer. Pin the Unicode database/version if Unicode normalization or case-folding is normative.

The proposed NFC-only/case-fold-reject policy remains DRAFT and requires independent oracle review and Owner approval.

## Boundaries

No DSA evaluator or DSA tests were run. No implementation was created. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline, or runtime was modified. Only disposable local bare repositories were used and deleted.
