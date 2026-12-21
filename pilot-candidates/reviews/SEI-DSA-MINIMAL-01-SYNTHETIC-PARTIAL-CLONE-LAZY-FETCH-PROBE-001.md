# SEI DSA-Minimal-01 — Synthetic Partial-Clone Lazy-Fetch Probe 001

Date: 2026-12-22
Runtime: Git 2.47.3
Executor: bounded local synthetic experiment
Disposition: EXECUTED LOCAL PROBE; NOT ADAPTER TESTING; NOT NETWORK-DENIAL TESTING; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Objective

Determine whether Git object lookup in a promisor/partial-clone configuration can initiate lazy fetching for a missing object, and observe the behavior of GIT_NO_LAZY_FETCH in the tested runtime.

## 2. Harness

A temporary bare repository was initialized. Its repository configuration included:
- extensions.partialClone=origin
- remote.origin.promisor=true
- remote.origin.url=file://<temporary-directory>/nonexistent-remote.git

The configured file transport target was deliberately nonexistent and local. A syntactically valid but absent SHA-1 object ID was queried. GIT_TRACE=1 captured child-process behavior. A cleanup trap removed the temporary directory.

## 3. Observations

### 3.1 cat-file -p

Command class: `git --git-dir=<promisor-repo> cat-file -p <missing-oid>`

Observed:
- Exit status 128.
- Trace showed a child Git fetch invocation:
  `git -c fetch.negotiationAlgorithm=noop fetch origin --no-tags --no-write-fetch-head --recurse-submodules=no --filter=blob:none --stdin`
- Trace showed local `git-upload-pack` invocation for the configured nonexistent file path.
- Fetch failed because the local path did not exist; Git then reported the object name invalid/unavailable.

### 3.2 cat-file --batch-check

Command class: `printf '<missing-oid>\n' | git --git-dir=<promisor-repo> cat-file --batch-check`

Observed:
- Exit status 0 for the batch command.
- Output classified the object as `missing`.
- Trace nevertheless showed the same fetch subprocess and local upload-pack attempt.
- Therefore, a successful batch command exit status did not mean that no fetch had been attempted.

### 3.3 GIT_NO_LAZY_FETCH=1

The same `cat-file -p` request was repeated with `GIT_NO_LAZY_FETCH=1`.

Observed:
- Git returned the missing/invalid-object failure.
- The trace contained the cat-file process but no fetch child process or upload-pack invocation.

Interpretation: in this Git 2.47.3 runtime, setting GIT_NO_LAZY_FETCH=1 suppressed the lazy-fetch subprocess for this tested missing-object lookup. This is a runtime observation, not a claim about every Git version, every command, or every fetch path. The variable's behavior must be verified against the exact pinned Git build and target runner before it becomes a normative adapter requirement.

## 4. Engineering implications

1. Promisor configuration can cause object queries to attempt lazy fetching.
2. Read-only command semantics do not imply network-free behavior.
3. Batch-query exit status alone is not a no-fetch oracle; subprocess/process tracing is needed to observe the attempt.
4. The candidate adapter should reject partial-clone/promisor configurations unless a reviewed policy explicitly supports them.
5. GIT_NO_LAZY_FETCH=1 is a candidate defense-in-depth control for the tested runtime, but it must not replace an offline execution boundary, sanitized environment, and positive-control tests.
6. A future qualification test should use a controlled local promisor endpoint and prove both: (a) the unguarded command attempts retrieval, and (b) the guarded command does not. A separate OS-level network-denial test is required to establish network isolation.

## 5. Limitations

This probe did NOT establish:
- Internet or network denial.
- Behavior against a reachable remote, HTTP(S), SSH, or arbitrary transport helper.
- Behavior across Git versions/builds or operating systems.
- Coverage of every Git command or every promisor-object access path.
- Whether every configuration route for partial clone/promisor state is rejected.
- Process sandboxing, filesystem isolation, write-attempt monitoring, or immutable object-store guarantees.
- Adapter-level behavior or DSA acceptance.

The remote was a nonexistent local file path. The trace showed an attempted local fetch, not an outbound network connection.

## 6. Disposition

A lazy-fetch attempt was reproduced for both cat-file -p and cat-file --batch-check. GIT_NO_LAZY_FETCH=1 suppressed the fetch subprocess in the tested Git 2.47.3 runtime.

This is bounded runtime evidence only. It does not qualify the adapter, establish network isolation, freeze the contract, or authorize task promotion.

DSA-Minimal-01 remains CANDIDATE ONLY. Evaluator NOT STARTED. Acceptance tests NOT RUN. Independent oracle review NOT ESTABLISHED. Phase 2 remains PAUSED. Canonical SEI and protected runtime/governance repositories remain untouched.
