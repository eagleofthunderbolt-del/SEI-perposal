# SEI Task-State Snapshot — Append-Only Update 74 — 2026-12-22

## 1. Synthetic partial-clone lazy-fetch probe 001

- Path: `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-SYNTHETIC-PARTIAL-CLONE-LAZY-FETCH-PROBE-001.md`
- Commit: `2fbea246c07e1ce6879ecbb0b439271f71406e15`
- Fetched-back blob: `b1b2bfc4b868d9026d11f838c205eb1a32f8a865`
- Fetched-back content length: 4,690 characters.
- Disposition: EXECUTED LOCAL PROBE; NOT ADAPTER TESTING; NOT NETWORK-DENIAL TESTING; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 2. Observations

Git 2.47.3, temporary bare promisor repository, deliberately nonexistent local file:// promisor remote:

- `cat-file -p <missing-oid>` initiated a fetch subprocess and local upload-pack attempt, then failed.
- `cat-file --batch-check` returned exit status 0 and classified the object as missing, but its trace also showed the fetch subprocess and local upload-pack attempt.
- `GIT_NO_LAZY_FETCH=1` suppressed the fetch subprocess in the tested `cat-file -p` case.

Interpretation: read-only object queries can initiate lazy-fetch attempts, and batch command exit status alone is not evidence that no fetch occurred. GIT_NO_LAZY_FETCH=1 is a candidate runtime control observed in this one pinned local environment, not a universal guarantee or substitute for a network sandbox.

The test used a nonexistent local file transport. It did not establish internet/network denial or behavior against reachable HTTP(S)/SSH remotes.

## 3. Current engineering implications

- Reject or explicitly constrain promisor/partial-clone configurations unless supported by a reviewed policy.
- Use a constructed environment and fixed Git executable.
- Verify GIT_NO_LAZY_FETCH behavior on the exact target Git build.
- Test absence of child fetch processes using positive controls.
- Qualify network denial separately at the operating-system boundary.
- Keep object availability, object type, and source isolation as distinct checks.

## 4. Authoritative state

- Object-database isolation probe 001: EXECUTED bounded local observations; report fetched back.
- Partial-clone lazy-fetch probe 001: EXECUTED bounded local observations; report fetched back.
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

## 5. Protected boundaries

Only SEI-Proposals was modified. Canonical SEI, Shouter, Odin, Hooker, connected applications, runtime and governance baselines remain untouched.

**Disposition:** This snapshot records bounded local observations only. It does not qualify DSA, establish network isolation, authorize implementation, or promote the candidate to an active task.
