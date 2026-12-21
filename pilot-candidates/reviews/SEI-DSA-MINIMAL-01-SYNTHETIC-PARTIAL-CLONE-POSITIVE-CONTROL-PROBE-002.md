# DSA-Minimal-01 — Synthetic Partial-Clone Positive-Control Probe 002

**Date:** 2026-12-22  
**Disposition:** EXECUTED BOUNDED LOCAL EXPERIMENT; NOT NETWORK-ISOLATION QUALIFICATION; NOT ADAPTER TESTING; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Question

Can a real, reachable local promisor remote demonstrate lazy retrieval of an omitted blob, and does `GIT_NO_LAZY_FETCH=1` suppress that retrieval in the tested Git build?

## 2. Controlled setup

- Git: `git version 2.47.3`.
- A temporary working repository contained one commit and `hei_core/a.py`.
- A temporary bare origin was configured with `uploadpack.allowFilter=true`.
- A partial clone was created using `--filter=blob:none` over a local `file://` transport.
- The target blob was omitted from the partial clone's initial promisor pack.
- Two fresh partial clones were used: one unguarded and one with `GIT_NO_LAZY_FETCH=1` for the object query.
- Global/system Git configuration was disabled or redirected to a temporary empty location.
- All temporary repositories were removed at experiment completion.

Target blob OID: `71497ab6aeb643448140d33ea905a9da9e643f80`.

## 3. Results

| Check | Unguarded | `GIT_NO_LAZY_FETCH=1` |
|---|---|---|
| Query | `git cat-file --batch-check` | Same |
| Reported result | `<oid> blob 23` | `<oid> missing` |
| Git trace showed lazy-fetch subprocess | 1 matching fetch invocation | 0 matching fetch invocations |
| Object-database file inventory changed | Yes | No |

The positive control demonstrated that the blob was initially omitted and then retrieved by the unguarded query from the reachable local promisor remote. The guarded query reported the same OID as missing and did not change the guarded clone's object-database file inventory.

The trace included Git's fetch invocation in the unguarded case. This is stronger than testing against an unreachable remote because retrieval actually succeeded. The guarded case was a separate fresh clone, preventing the unguarded fetch from contaminating the guarded result.

## 4. Interpretation

1. A real partial-clone/promisor setup can cause `git cat-file --batch-check` to retrieve a missing blob as a side effect of an apparently read-only query.
2. In this Git 2.47.3 local test, `GIT_NO_LAZY_FETCH=1` suppressed that lazy retrieval: the query reported `missing`, no fetch invocation appeared in Git trace, and the object-database file inventory remained unchanged.
3. The environment variable is therefore a useful candidate control for this pinned build. This experiment does not establish that it is sufficient by itself, portable to other Git builds, or enforced by a target runner.
4. The test reinforces that command success and read-only intent do not establish absence of retrieval or object-store mutation.

## 5. Limits

- The promisor endpoint was a local `file://` repository. No public network, HTTP(S), SSH, DNS, proxy, or external network path was exercised.
- Git's `GIT_TRACE` output was used to observe the fetch subprocess. No kernel-level process monitor or syscall audit was used.
- The object-database comparison was a file inventory with SHA-256 file hashes, not a filesystem-level write monitor. It establishes observed before/after file-state change or non-change for the tested object directory, not absence of transient writes elsewhere.
- No Windows/macOS portability, alternate Git build, adversarial config injection, promisor pack corruption, concurrent mutation, interruption, or resource-limit behavior was tested.
- No adapter code, DSA evaluator, or acceptance tests were implemented or run.

## 6. Engineering implications

For any future adapter qualification, use a positive-control partial clone with a reachable isolated promisor endpoint; assert the expected fetch attempt in the unguarded control; assert no fetch attempt and no object-store change in the guarded run; and separately enforce network denial at the operating-system boundary. Validate the exact Git executable/build and sanitize environment/configuration. Treat `GIT_NO_LAZY_FETCH=1` as defense-in-depth, not as a substitute for network isolation or independent process monitoring.

## 7. Governance

This was a disposable local experiment. Only the SEI-Proposals repository is in scope for publication. It does not authorize DSA implementation, promote DSA-Minimal-01, satisfy independent review, freeze any proposed contract, resume Phase 2, or modify the canonical SEI repository.
