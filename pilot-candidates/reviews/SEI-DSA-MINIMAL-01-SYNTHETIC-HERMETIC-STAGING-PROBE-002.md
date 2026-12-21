# DSA-Minimal-01 — Synthetic Hermetic Staging Probe 002

**Date:** 2026-12-22  
**Disposition:** BOUNDED LOCAL EXPERIMENT; OBSERVATIONS RECORDED; NOT AN IMPLEMENTATION; NOT AN ACCEPTANCE TEST; NOT INDEPENDENTLY REVIEWED.

## 1. Environment and controls

- Git: 2.47.3.
- Disposable synthetic repositories under a fresh temporary directory.
- Temporary fixture root removed by shell cleanup trap.
- System/global Git configuration disabled; controlled HOME.
- No external network endpoint was configured. The partial-clone positive control used a local `file://` transport only.
- No production repository, canonical SEI, or connected runtime was touched.

## 2. Results

### STG-08 — Reachable local promisor remote: PASS (lazy-fetch reproduction)

A local bare source repository was configured to allow filtering. A `--filter=blob:none --no-checkout` partial clone was created. The test deliberately avoided using `git cat-file -e` as a pre-check because that command itself can trigger lazy fetching. Instead, the test inspected the partial clone's object files before requesting the promised blob.

Observed:
- `remote.origin.promisor=true`
- `remote.origin.partialclonefilter=blob:none`
- Trace2 recorded one child-start event containing `fetch` when `git cat-file -p <blob>` was invoked.
- The blob was available after the command.

This reproduces lazy retrieval from a reachable local promisor endpoint. It does not establish behavior for arbitrary transports or network-isolation enforcement.

### STG-09 — Alternate-only object visibility: PASS (exposure reproduced)

A blob was written only to a second bare repository. The primary bare repository's `objects/info/alternates` file referenced the second repository's object directory.

Observed: `git cat-file -p <alternate-only-oid>` through the primary repository returned the alternate-only content.

This demonstrates that an object lookup against a primary repository can resolve data outside its own object directory when alternates are configured. A production stager must reject or explicitly account for alternates before object traversal.

### STG-10 — Environment object-directory redirection: PASS (redirection reproduced)

With `GIT_OBJECT_DIRECTORY` set to a separate temporary object directory, `git hash-object -w` wrote the new object to that redirected directory. The object was absent from the primary repository's object directory.

This demonstrates that repository path alone does not determine the object store when process environment is uncontrolled.

### STG-11 — Read-only lookup inventory stability: PASS (bounded observation)

A commit was fetched into a fresh staged bare repository. A filesystem inventory of files under its object directory was recorded before and after a read-only `cat-file -e <commit>^{tree}` lookup. The inventories were identical.

This only shows that this particular lookup did not change the object-file inventory. It does not prove the store is immutable or that all read paths are side-effect-free.

### STG-12 — chmod immutability attempt: FAIL (expected privilege limitation)

The staged repository object directory was recursively changed to remove write permission bits. A subsequent `touch` write probe still succeeded because the harness ran with root privileges.

Conclusion: mode-bit removal alone did not enforce immutability in this environment. No immutability claim is made.

## 3. Important measurement correction

The first draft of the promisor experiment used `git cat-file -e` to check blob absence before tracing the fetch. That check itself fetched the object and invalidated the measurement. The contaminated measurement was discarded. The reported STG-08 result comes from a clean rerun that inspected the filesystem before issuing the traced object lookup.

## 4. Limitations

Not tested: OS-level network denial; kernel-level process/network monitoring; arbitrary remote transports; hostile environment matrix beyond `GIT_OBJECT_DIRECTORY`; alternates enforcement in a production stager; staged-store immutability under a non-root isolated evaluator; read-only mount or namespace enforcement; independent object-graph oracle; corrupt objects; shallow/SHA-256 repositories; cross-platform repeatability; independent review; Owner approval.

The local `file://` positive control is not a network isolation test. Trace2 is Git-level instrumentation, not kernel-level proof.

## 5. Disposition

STG-08 lazy-fetch reproduction: PASS. STG-09 alternate-only visibility: PASS. STG-10 environment redirection: PASS. STG-11 read-lookup inventory stability: PASS, narrow scope. STG-12 chmod immutability: FAIL under root privilege.

No adapter/evaluator was implemented. No DSA acceptance suite was run. DSA-Minimal-01 remains CANDIDATE ONLY. Phase 2 remains PAUSED. Canonical SEI remains untouched.
