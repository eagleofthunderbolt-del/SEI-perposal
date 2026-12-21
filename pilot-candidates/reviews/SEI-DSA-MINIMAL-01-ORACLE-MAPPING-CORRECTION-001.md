# DSA-Minimal-01 Oracle Mapping Correction 001

Date: 2026-12-22  
Status: CORRECTION TO DRAFT TRACEABILITY; NOT ORACLE APPROVAL.

## Correction

The prior `ADVERSARIAL-FIXTURE-ORACLE-ADDENDUM-001.md` mapped a raw duplicate Git-tree entry to DSA-04a. That mapping was imprecise.

The original synthetic fixture catalog defines:
- DSA-04a: duplicate manifest entry.
- DSA-04b: duplicate after the declared normalization/case-fold policy.

A duplicate raw Git-tree basename is a distinct source-tree integrity condition. It must not be conflated with either manifest-level duplicate case.

Correct mapping:
- DSA-04a: duplicate manifest path entry.
- DSA-04b: duplicate/collision after the explicitly frozen path policy.
- DSA-04c: duplicate raw Git-tree basename bytes, detected before decoding and before manifest reconciliation.

The invalid UTF-8 raw path also requires a dedicated subcase. It is not merely another separator/normalization example:
- DSA-05e: invalid UTF-8 raw basename, with strict UTF-8 rejection as a proposed DSA policy. Git 2.47.3 accepted the tree object, so this is not Git's object-validity rule.

The mode matrix is now explicitly decomposed:
- DSA-06a symlink 120000.
- DSA-06b gitlink 160000.
- DSA-06c unsupported mode 100664.
- DSA-06d executable regular blob 100755, policy decision unresolved.
- DSA-06e regular blob 100644 positive control.

## Controlling draft matrix

`pilot-candidates/fixtures/SEI-DSA-MINIMAL-01-ATOMIC-FIXTURE-MATRIX-001.json`

Commit: `153c5a084c42d67a23de7560e542858161ef68bb`

The matrix retains the original DSA-01–DSA-10 lineage, adds atomic subcases, and marks supplemental malformed-tree cases separately. It also explicitly leaves the 100755 decision unresolved.

## Status

This correction improves traceability only. The matrix remains draft, self-authored and unexecuted. No independent oracle review, Owner approval, task promotion, implementation or DSA test execution is claimed.
