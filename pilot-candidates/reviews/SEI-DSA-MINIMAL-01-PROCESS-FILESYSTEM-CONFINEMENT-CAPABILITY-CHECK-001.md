# DSA-Minimal-01 — Process Filesystem-Confinement Capability Check 001

**Date:** 2026-12-22  
**Disposition:** ALTERNATIVE CONFINEMENT CAPABILITIES NOT AVAILABLE OR NOT EXPOSED; NO SANDBOX QUALIFICATION.

## 1. Objective

After mount namespace and bind-mount operations were blocked, inspect whether this runner exposes an alternative process-level filesystem confinement mechanism suitable for a staging/evaluator boundary.

## 2. Observations

- Kernel release: `6.18.64`; architecture: `x86_64`.
- Effective UID/GID: `0/0`.
- Direct `landlock_create_ruleset` syscall probe (syscall 444, version-query flag): returned `ENOSYS` / `Function not implemented`.
- `systemctl is-system-running`: `offline`; no active systemd manager.
- `/sys/kernel/security/landlock`: absent.
- No securityfs, AppArmor, or SELinux mount was visible in `/proc/mounts`.
- `/sys/module/apparmor/parameters/enabled` and `/sys/fs/selinux/enforce`: unavailable.
- `/proc/self/attr/current` reported `kernel`; this alone is not proof of an AppArmor policy.
- Current process seccomp mode: 0; seccomp filter count: 0.
- `bwrap`, `firejail`, and standalone Landlock helpers were not found.
- `aa-exec`, `chroot`, `setpriv`, `nsenter`, and `unshare` binaries exist, but binary presence alone does not establish a configured policy or usable isolation boundary.
- No process sandbox was launched and no filesystem write-denial test was attempted.

## 3. Result

| Mechanism | Result |
|---|---|
| Landlock syscall | UNAVAILABLE (`ENOSYS`) |
| systemd transient sandbox | BLOCKED (manager offline; no unit attempted) |
| AppArmor / SELinux policy interface | NOT EXPOSED in inspected environment |
| Existing seccomp filter | NONE on current process |
| bubblewrap / firejail | NOT INSTALLED |
| Read-only mount namespace | BLOCKED in prior capability check |
| Actual alternative filesystem confinement test | NOT RUN |

## 4. Interpretation

The current runner does not expose a usable Landlock interface, active systemd manager, visible AppArmor/SELinux policy interface, or installed bubblewrap/firejail helper. This is a bounded environment capability inventory, not a general claim that these mechanisms are unavailable on Linux.

The presence of `chroot`, `setpriv`, or namespace command binaries is not evidence of a security boundary. No chroot or identity/capability confinement experiment was attempted. No filesystem isolation, evaluator sandbox, or hermeticity claim is made.

## 5. Next valid path

Use a separately provisioned runner with at least one deliberately enabled and testable confinement mechanism:
- a read-only bind mount in a permitted mount namespace; or
- a tested Landlock policy applied to the evaluator process; or
- a managed sandbox such as a configured systemd unit or container runtime with explicit filesystem restrictions.

Require positive and negative controls, effective policy readback, evaluator identity, staged-object digest comparison, and a separately tested stager boundary.

## 6. Governance disposition

No adapter/evaluator was implemented. No DSA acceptance suite was run. DSA-Minimal-01 remains CANDIDATE ONLY. Phase 2 remains PAUSED. Canonical SEI remains untouched; only this SEI-Proposals report and its task-state snapshot are intended publication targets.
