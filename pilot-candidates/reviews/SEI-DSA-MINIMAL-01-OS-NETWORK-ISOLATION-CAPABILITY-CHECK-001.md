# DSA-Minimal-01 — OS Network-Isolation Capability Check 001

**Date:** 2026-12-22  
**Disposition:** ENVIRONMENT CAPABILITY CHECK; NETWORK ISOLATION NOT TESTED; NOT ADAPTER TESTING; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Question

Can this investigation runtime create a separate network namespace for a disposable Git adapter experiment, so that a positive-control network attempt can be compared with an OS-enforced network-denied run?

## 2. Environment observations

- Git executable: `git version 2.47.3`.
- `/usr/bin/unshare` is present.
- `bwrap` is not present.
- `strace` is not present.
- Attempted command: `unshare -n true`.
- Result: exit status 1; stderr: `unshare: unshare failed: Operation not permitted`.

The runtime therefore did not permit creation of a network namespace through this mechanism. No claim is made that other OS-level sandboxing mechanisms are unavailable in every environment.

## 3. Additional harness attempt

A disposable partial-clone/process-observation harness was drafted and invoked to compare unguarded and `GIT_NO_LAZY_FETCH=1` object queries while polling process descendants. The invocation exceeded the execution window and did not produce a completed result record. It is explicitly excluded from evidence. No process-monitoring pass, network-denial pass, or object-store-integrity conclusion is claimed from that attempt.

## 4. Conclusions

1. OS-enforced network denial has **not** been tested or qualified in this runtime.
2. The failure to create a network namespace is an environment capability limitation, not evidence that Git is network-isolated.
3. Git's own trace remains useful diagnostic evidence but is not a substitute for kernel-level process or network monitoring.
4. The prior local `file://` promisor experiments remain bounded local-transport observations only.
5. A future network-isolation test requires a runner with an authorized OS-level sandbox capability, such as a network namespace or an equivalent enforced policy, plus an independent positive-control attempt to demonstrate that the control actually blocks traffic.

## 5. Required future test design

- Use a disposable partial clone and a controlled reachable local/network positive control.
- Demonstrate that the positive control can reach its endpoint without the isolation policy.
- Apply the OS-enforced deny policy to the tested process tree.
- Attempt the same retrieval and assert a denied connection at the OS boundary.
- Capture process-tree and network-denial evidence independently of Git's own trace.
- Compare object-store state before and after using a monitor appropriate to the claim.
- Record sandbox implementation, privileges, runner identity, and exact Git build.
- Keep `GIT_NO_LAZY_FETCH=1` as defense-in-depth, not as the isolation boundary.

## 6. Governance

This capability check did not touch any repository. It does not authorize adapter implementation, promote DSA-Minimal-01, satisfy independent review, freeze any proposal, or resume Phase 2. Canonical SEI remains protected and read-only.
