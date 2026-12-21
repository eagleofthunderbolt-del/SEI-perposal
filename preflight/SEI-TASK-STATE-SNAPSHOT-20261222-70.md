# SEI Task-State Snapshot — Append-Only Update 70 — 2026-12-22

## 1. Object-closure fixture plan created

- Path: `pilot-candidates/fixtures/SEI-DSA-MINIMAL-01-OBJECT-CLOSURE-FIXTURE-PLAN-001.md`
- Commit: `6eb841a93f970afaf5410d9a726be34db838b70b`
- Fetched-back blob: `1d1fa2318b476644a4ba321a4840653a4f26d7b9`
- Fetched content length: 10,287 characters.
- Disposition: FIXTURE PLAN ONLY; NOT EXECUTED; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 2. Fixture design

The plan defines a tiny synthetic commit -> root tree -> hei_core tree -> selected blob graph and 20 single-mutation cases:
- missing commit, root tree, scope tree and selected blob;
- expected OID resolving to wrong object type;
- absent scope and mismatched commit/tree binding;
- replace refs and alternate-object-directory isolation;
- partial-clone/promisor behavior and network denial;
- interrupted or unreadable source;
- corrupt object bytes and hash mismatch;
- unrelated unreachable object boundary.

It separates three oracles: independent object-ID calculation, pinned Git runtime acceptance, and adapter/DSA expected outcomes. The cases distinguish required object closure from whole-database integrity.

## 3. Interface issues surfaced

The plan requires the adapter interface to be tightened before freeze:
1. Determine whether the pinned Git version can reliably distinguish missing, corrupt and unreadable objects.
2. Clarify that cat-file type lookup is not proof of whole object-database completeness.
3. Specify whether malformed unrelated root-tree entries block scope evaluation.
4. Explicitly exclude or detect alternates, replace refs, grafts, promisor remotes and environment overrides.
5. Add a network-denial positive control.
6. Confirm unrelated unreachable objects are outside the required closure.
7. Define process timeout and resource caps.

These are review findings, not implemented corrections.

## 4. Current status

- Object-closure fixture plan: PROPOSED.
- Concrete fixture object databases: NOT CREATED IN THIS STEP.
- Independent hash oracle: NOT RUN.
- Pinned Git runtime checks: NOT RUN IN THIS STEP.
- Adapter interface: PROPOSED, NOT FROZEN.
- Manifest schema/semantics: PROPOSED, NOT FROZEN.
- Independent review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- Acceptance tests: NOT RUN.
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

**Disposition:** The fixture plan is a reviewable test-design artifact fetched back by blob identity. It is not a fixture execution result and does not qualify or authorize DSA implementation.
