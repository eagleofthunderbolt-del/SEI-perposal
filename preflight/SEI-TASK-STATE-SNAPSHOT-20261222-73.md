# SEI Task-State Snapshot — Append-Only Update 73 — 2026-12-22

## 1. Synthetic object-database isolation probe 001

- Path: `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-SYNTHETIC-OBJECT-DATABASE-ISOLATION-PROBE-001.md`
- Commit: `6478d885d73d849344128653d89761a639d1f601`
- Fetched-back blob: `3182ae8349bb64c9beb6c2d86363e7eafa7fc3a5`
- Fetched-back content length: 6,101 characters.
- GitHub connection used: Little Big man (`testfortester0-star`).
- Disposition: BOUNDED LOCAL EXPERIMENT; NOT ADAPTER TESTING; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 2. Observed results

Using temporary synthetic repositories and Git 2.47.3:

- An `objects/info/alternates` file made a blob stored only in a second object database resolvable from the primary repository.
- `GIT_OBJECT_DIRECTORY` and `GIT_ALTERNATE_OBJECT_DIRECTORIES` each exposed that external blob.
- `GIT_COMMON_DIR` and `GIT_DIR` each redirected object lookup to another repository.
- `HOME` and `GIT_CONFIG_GLOBAL` selected global configuration sources.
- `GIT_CONFIG_COUNT/KEY/VALUE` overrode a repository configuration value.
- Replace refs caused default `git show` and tree resolution to use replacement content/identity; `--no-replace-objects` returned the original content/tree.

Interpretation: object lookup is not constrained by a repository path alone. A future adapter needs a constructed, sanitized environment; explicit configuration policy; alternates/object-store checks; and replacement processing disabled. These are hardening requirements to design, not an approved or complete isolation specification.

## 3. Remaining untested cases

Promisor/partial-clone behavior, lazy fetch, network denial, corrupt objects, config includes, credential helpers, hooks, complete environment-variable coverage, cross-platform behavior, filesystem write monitoring, permissions, interruption, resource limits, and target-runner adapter execution remain untested.

No complete-isolation, no-network, or no-write claim is established.

## 4. Authoritative state

- Object-database isolation probe 001: EXECUTED bounded local observations; report fetched back using Little Big man connection.
- Object-closure probes 001 and 002: EXECUTED bounded local observations; reports fetched back.
- Adapter interface: PROPOSED, NOT FROZEN.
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

**Disposition:** This snapshot records bounded runtime observations only. It does not qualify DSA, authorize implementation, or promote the candidate to an active task.
