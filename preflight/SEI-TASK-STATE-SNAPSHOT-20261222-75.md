# SEI Task-State Snapshot — Append-Only Update 75 — 2026-12-22

## 1. Synthetic partial-clone positive-control probe 002

- Path: `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-SYNTHETIC-PARTIAL-CLONE-POSITIVE-CONTROL-PROBE-002.md`
- Commit: `aa8544fe67dbd863f464f026c9f315eac9dfe55b`
- Fetched-back blob: `632ead088b682688a3d9c9cfeedc3abcc8867a4a`
- Fetched-back content length: 4,480 characters.
- Disposition: EXECUTED BOUNDED LOCAL EXPERIMENT; NOT NETWORK-ISOLATION QUALIFICATION; NOT ADAPTER TESTING; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 2. Results

Git 2.47.3; disposable working repository, bare origin and two fresh partial clones; local `file://` transport; blob omitted by `--filter=blob:none`.

Target blob OID: `71497ab6aeb643448140d33ea905a9da9e643f80`.

- Unguarded `git cat-file --batch-check`: Git trace showed one fetch invocation; query returned the blob as present (`blob 23)); object-database file inventory changed.
- Same query in a fresh clone with `GIT_NO_LAZY_FETCH=1`: no fetch invocation appeared in Git trace; query returned `missing`; object-database file inventory did not change.
- Positive control established successful retrieval from a reachable local promisor endpoint, unlike the earlier unreachable-remote test.
- Temporary repositories were removed.

## 3. Limits

No public network, HTTP(S), SSH, DNS, proxy, external network path, kernel-level process monitor, syscall audit, filesystem write monitor, cross-platform test, alternate Git build, or target-runner test was performed. Git trace and before/after object-directory file hashes are bounded observations, not proof of complete process or filesystem isolation.

## 4. Engineering implication

`GIT_NO_LAZY_FETCH=1` is a promising defense-in-depth control in the tested Git 2.47.3 environment. Future qualification still requires exact-build validation, sanitized environment/configuration, a positive-control promisor test, process-level monitoring, and separately enforced operating-system network denial. Do not treat the variable alone as a network sandbox.

## 5. Authoritative state

- Object-database isolation probe 001: EXECUTED bounded local observations; report fetched back.
- Partial-clone lazy-fetch probe 001: EXECUTED bounded local observations; report fetched back.
- Partial-clone positive-control probe 002: EXECUTED bounded local experiment; report fetched back.
- Adapter interface: PROPOSED, NOT IMPLEMENTED, NOT FROZEN.
- Manifest schema and semantics: PROPOSED, NOT FROZEN.
- Independent oracle review: NOT ESTABLISHED.
- DSA evaluator: NOT STARTED.
- DSA acceptance tests: NOT RUN.
- DSA-Minimal-01: CANDIDATE ONLY.
- Owner selection/task promotion/assignment: NOT ESTABLISHED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 6. Protected boundaries

Only SEI-Proposals was modified. Canonical SEI, Shouter, Odin, Hooker, connected applications, runtime and governance baselines remain untouched.

**Disposition:** This snapshot records bounded local evidence only. It does not qualify DSA, establish network isolation, authorize implementation, or promote the candidate to an active task.
