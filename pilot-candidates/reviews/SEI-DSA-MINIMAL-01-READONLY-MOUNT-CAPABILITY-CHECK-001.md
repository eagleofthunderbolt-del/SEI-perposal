# DSA-Minimal-01 — Read-Only Mount Capability Check 001

**Date:** 2026-12-22  
**Disposition:** RUNNER CAPABILITY CHECK BLOCKED; NO READ-ONLY MOUNT WAS CREATED; NO MOUNT-ISOLATION CLAIM.

## 1. Objective

Determine whether this execution runner permits a disposable mount namespace and a read-only bind mount, prerequisites for the proposed staging immutability experiment.

## 2. Environment observations

- Effective UID/GID: 0/0.
- `mount`, `unshare`, `setpriv`, `runuser`, and `findmnt` executables are present.
- Effective capability mask: `00000000800405fb`.
- `unshare -m true`: exit 1; stderr: `unshare: unshare failed: Operation not permitted`.
- A disposable bind-mount attempt from a temporary source directory to a temporary destination directory failed with exit 32; stderr reported `permission denied`.
- No mount was established and no remount-read-only operation was attempted.
- The temporary directories were removed.

## 3. Result

| Check | Result |
|---|---|
| Mount namespace creation | BLOCKED |
| Bind mount creation | BLOCKED |
| Read-only bind remount | NOT ATTEMPTED |
| Evaluator write-denial positive/negative control on mount | NOT RUN |
| Stager-vs-mount immutability test | NOT RUN |

## 4. Interpretation

The current runner does not permit the required mount operations in this execution context, despite UID 0 and the presence of the relevant command-line tools. Command availability and root UID do not imply mount capability.

This is an environment capability limitation, not evidence that read-only bind mounts are ineffective in a suitably configured runner. No read-only mount was created, so no claim is made about its enforcement behavior.

## 5. Next valid path

Run the planned test in a separately provisioned environment that explicitly grants mount-namespace and bind-mount permissions, or supplies a pre-created read-only mount to the evaluator. The test must include:
1. a writable positive-control location;
2. evaluator read success on the staged object;
3. evaluator write/create denial on the read-only mount;
4. stager write behavior measured separately;
5. mount options and mount identity recorded before and after;
6. byte/digest comparison and cleanup verification.

Do not substitute DAC mode bits for mount enforcement.

## 6. Governance disposition

No adapter/evaluator was implemented. No DSA acceptance suite was run. DSA-Minimal-01 remains CANDIDATE ONLY. Phase 2 remains PAUSED. Canonical SEI remains untouched; only this SEI-Proposals report and its task-state snapshot are intended publication targets.
