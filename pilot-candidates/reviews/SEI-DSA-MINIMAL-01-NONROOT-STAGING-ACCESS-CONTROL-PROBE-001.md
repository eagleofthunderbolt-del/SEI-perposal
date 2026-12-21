# DSA-Minimal-01 — Non-Root Staging Access-Control Probe 001

**Date:** 2026-12-22  
**Disposition:** BOUNDED LOCAL DAC PERMISSION EXPERIMENT; NOT A READ-ONLY MOUNT TEST; NOT A SECURITY QUALIFICATION.

## 1. Objective

Test whether a distinct non-root evaluator identity can read a staged object store while being denied writes and denied access to the original source path, using ordinary Unix discretionary access-control permissions.

## 2. Harness

- Runner identity: UID 0 (root).
- Evaluator identity: UID 65534 (`nobody`).
- Temporary directory created under `/tmp`, removed by shell cleanup trap.
- Source tree permissions: mode 0700 on source directories.
- Staged store: directory modes 0555, object file mode 0444.
- Staged object content: `staged-object\n`.
- Source sentinel: `source-secret\n`.
- No Git repository, network transport, mount namespace, or production path was involved.

An initial run failed the staged-read check because the temporary root directory remained mode 0700. This was a harness setup error, not a product result. The root directory was changed to mode 0755 and the entire check was rerun. Only the clean rerun is counted below.

## 3. Results

| Check | Result | Observation |
|---|---|---|
| Evaluator reads staged object | PASS | UID 65534 read the staged object |
| Evaluator appends to staged object | DENIED | Write failed |
| Evaluator creates a new staged object | DENIED | File creation failed |
| Evaluator reads original source sentinel | DENIED | Source directory traversal was denied |
| Staged content unchanged | PASS | Byte comparison matched expected content |

The earlier root-privilege experiment had already shown that UID 0 could write despite removed write bits. This remains an important limitation: DAC mode bits do not constrain a privileged root process.

## 4. Interpretation

This establishes a narrow positive/negative control for ordinary Unix DAC permissions in this runner:
- a non-root identity can read a staged file;
- the same identity is denied modification and file creation in the staged directory;
- the same identity cannot traverse the protected source directory.

It does **not** establish:
- a distinct service account or container boundary in a production deployment;
- read-only mount enforcement;
- resistance to capabilities, ACLs, namespace escape, privileged processes, or host compromise;
- process-tree or network isolation;
- immutability against the root stager;
- complete source repository isolation;
- evaluator identity separation in the target runner.

The experiment tested path permissions only. No bind mount or mount namespace was attempted.

## 5. Disposition

Non-root DAC access-control probe: PASS within the narrow tested conditions. Read-only mount qualification: NOT TESTED. Stager/evaluator production separation: NOT ESTABLISHED. Hermetic staging qualification: NOT ESTABLISHED.

No adapter/evaluator was implemented. No DSA acceptance suite was run. DSA-Minimal-01 remains CANDIDATE ONLY. Phase 2 remains PAUSED. Canonical SEI remains untouched.
