# SEI Task-State Snapshot — Append-Only Update 71 — 2026-12-22

## 1. Bounded synthetic object-closure runtime probe

- Path: `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-SYNTHETIC-OBJECT-CLOSURE-RUNTIME-PROBE-001.md`
- Commit: `d8ebeae7cf30a00c98e023d75f212270d6746239`
- Fetched-back blob: `dfed125184f7856a30b464b0e270ff9b0168038b`
- Fetched content length: 5,974 characters.
- Disposition: BOUNDED LOCAL EXPERIMENT; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 2. Observed results

A temporary synthetic bare Git object database was built and removed after the probe.

- Git runtime: 2.47.3.
- Positive graph: commit -> root tree -> hei_core tree -> selected blob.
- Independent SHA-1 calculation matched all four object IDs.
- Commit type, commit-to-root binding, root/scope NUL-delimited enumeration, and selected blob type were observed as expected.
- Removing the selected blob caused `cat-file -t` to return exit code 128 with generic stderr: `fatal: git cat-file: could not get object info`.
- A tree entry using regular-file mode but pointing to a tree object was rendered by `ls-tree` as a blob entry; a separate `cat-file -t` correctly returned `tree`.

The last observation confirms that tree-entry mode/type rendering alone is insufficient to establish the actual referenced object's type. The adapter needs a separate object-type lookup.

## 3. Harness correction

An initial setup attempt used zero-padded raw tree mode `040000`; Git rejected it as `zeroPaddedFilemode`. The harness was corrected to canonical raw tree mode `40000`, after which the graph was accepted. The failed setup attempt is disclosed in the report and is not counted as a DSA test.

## 4. Limitations

- This was not a DSA adapter run or acceptance test.
- Missing commit/tree, corrupt objects, permissions, interruption, alternates, replace refs, promisor/lazy-fetch behavior, network denial, write monitoring, time/resource caps, and deterministic serialization were not tested.
- No independent reviewer or oracle approval is established.
- No fixture bundle was committed; the report records the runtime observations.
- The local environment was not a qualified network-denied sandbox.

## 5. Current authoritative status

- Object-closure plan: PROPOSED.
- Bounded runtime probe: EXECUTED and report fetched back.
- Adapter interface: PROPOSED, NOT FROZEN.
- Manifest schema/semantics: PROPOSED, NOT FROZEN.
- Independent review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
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

**Disposition:** This update records a bounded Git runtime observation, not qualification, approval, or authorization to begin DSA implementation.
