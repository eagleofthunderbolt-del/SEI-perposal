# DSA-Minimal-01 — Hermetic Object-Database Staging Design Note 001

**Date:** 2026-12-22  
**Disposition:** DESIGN PROPOSAL ONLY; NO STAGING EXPERIMENT EXECUTED; NOT IMPLEMENTED; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Purpose

Define a candidate staging boundary for converting a supplied Git source into a disposable bare object database containing the object graph reachable from one pinned commit. The evaluator would read only the staged database, not the supplied checkout or source object store.

This responds to two observed facts: Git read-only object queries can trigger lazy retrieval in a partial clone, and the current investigation runtime did not permit creation of a network namespace. OS-level network isolation therefore remains unqualified.

Staging may reduce exposure to source-repository configuration and external object stores. It does not itself prove network isolation.

## 2. Proposed trust boundary

Separate the workflow into two processes and two storage domains:

1. **Stager:** receives the source repository/object database, validates source conditions, enumerates the requested commit's reachable object graph, writes a pack stream, and imports it into a newly created disposable bare repository.
2. **Evaluator:** receives only the staged bare object database, the pinned commit/tree IDs, and the declared profile. It has no reference to the original checkout, source object database, credentials, remotes, or staging workspace.

The staged database is the evaluator's only Git object source. The original source is never passed to evaluator commands.

The stager is a larger trust boundary than the evaluator and must be tested separately. A malicious or incomplete source must not cause the stager to fetch objects silently or import objects from unapproved alternates.

## 3. Candidate staging sequence

This is a proposed sequence, not a verified command contract:

1. Resolve and pin the source Git executable and record version/build identity and executable digest.
2. Construct a minimal environment. Remove inherited Git redirection, config injection, tracing, pager, editor, alternate-object, object-directory, worktree, index, and repository-selection variables. Use a controlled empty HOME and global config. Disable system config.
3. Inspect source metadata without modifying it:
   - reject an objects/info/alternates file;
   - reject promisor pack markers (*.promisor);
   - reject partial-clone/promisor configuration, including extensions.partialClone and promisor remote settings;
   - reject or explicitly neutralize replacement refs;
   - reject shallow repositories unless a separately reviewed policy supports them;
   - reject unsupported object formats.
4. Run source traversal and pack generation with replacement objects disabled and lazy fetch disabled. The precise command sequence and missing-object behavior must be verified with positive and negative fixtures before adoption.
5. Stream the resulting pack into a newly initialized empty bare object database. Do not copy source refs, config, hooks, alternates, worktree metadata, or remote definitions.
6. Verify the staged database independently:
   - expected object format;
   - no alternates file;
   - no promisor pack markers or partial-clone configuration;
   - no replacement refs;
   - expected commit object type and exact commit-to-root-tree binding;
   - required root tree, scope tree, and selected blob object types;
   - object closure for the exact required graph.
7. Seal the staged database read-only using a runner-enforced mechanism. File permission bits alone are not sufficient evidence of immutability against a process with the same owner privileges.
8. Run evaluator commands with GIT_NO_LAZY_FETCH=1, replacement objects disabled, a minimal environment, fixed Git binary, and explicit --git-dir path.
9. Destroy the staging area after evidence capture, preserving only deterministic reports and required digests.

## 4. Critical design decisions and caveats

### 4.1 Source alternates

Git can resolve objects from alternate object databases. Merely creating a new target repository does not establish that the source pack-generation process read only the intended source store. Reject source alternates and clear inherited alternate-directory variables before traversal. Include a positive control proving an alternate-only object is not imported.

### 4.2 Promisor and lazy-fetch behavior

The prior positive-control probe demonstrated successful lazy retrieval from a reachable local promisor remote when unguarded. With GIT_NO_LAZY_FETCH=1, the tested Git 2.47.3 command reported the object missing and did not show a fetch invocation in Git trace.

The stager must use the guard, but must not rely on it alone. Reject promisor metadata and test a reachable local promisor positive control. The stager must fail closed when required objects are unavailable; it must never repair the source by fetching.

### 4.3 Replacement refs

Replacement refs can alter object traversal and interpretation. Use the pinned Git executable's replacement-disable mechanism in both staging and evaluation. Also inspect and reject replacement refs in the staged database. Test a source where a replacement commit/tree differs from the pinned original.

### 4.4 Pack closure and identity

A successfully imported pack does not by itself prove that it contains exactly the intended graph or that the source was complete. Verify the pinned commit and tree identities after import, then explicitly look up every object required by the declared scope. Define whether extra reachable objects are acceptable and whether unrelated objects in the staged pack are prohibited. Record the pack digest and staged object inventory digest as provenance, not as proof of source authenticity.

### 4.5 Immutability

A read-only mount or equivalent runner-enforced immutable view is preferred. A chmod-only approach is inadequate where the evaluator has privileges to change permissions. The current runtime has not demonstrated a suitable OS-level mount or sandbox boundary; this remains a runner capability gate.

### 4.6 Stager/evaluator separation

The evaluator should not inherit the stager's environment, file descriptors, working directory, or access to the original source. A separate process identity or sandbox is preferable. If the runner cannot enforce this separation, report staging as reduced-risk preparation, not hermetic isolation.

## 5. Required experiment matrix before implementation

| ID | Fixture | Required observation |
|---|---|---|
| STG-01 | Complete ordinary repository | Expected commit/tree/blobs imported and readable |
| STG-02 | Missing required object | Staging fails closed; no retrieval attempted |
| STG-03 | Reachable local promisor remote with omitted blob | Unguarded positive control retrieves; guarded stager does not fetch and fails closed |
| STG-04 | Source alternates file with alternate-only object | Source rejected before traversal, or alternate object demonstrably excluded |
| STG-05 | Inherited GIT_ALTERNATE_OBJECT_DIRECTORIES | Variable removed; alternate-only object unavailable |
| STG-06 | GIT_OBJECT_DIRECTORY redirection | Variable removed; source selection remains pinned |
| STG-07 | Replacement ref changes target tree | Original pinned object identity preserved; replacement cannot affect staging |
| STG-08 | Shallow repository | Explicit rejection or separately approved semantics |
| STG-09 | SHA-256 repository | Explicit unsupported-format result under the SHA-1 profile |
| STG-10 | Corrupt pack/object | Staging fails with stable classified result |
| STG-11 | Extra unrelated refs and unreachable objects | Not imported unless profile explicitly allows them |
| STG-12 | Staged DB mutated after verification | Read-only enforcement prevents mutation or test fails qualification |
| STG-13 | Evaluator attempts to access original source path | Access denied by runner boundary |
| STG-14 | Repeated staging of identical source | Deterministic semantic inventory; byte-identical pack is not assumed without a separate deterministic-pack contract |

Each case requires raw fixture provenance, exact commands/argv, controlled environment, expected result, independent oracle, teardown, and captured evidence. A Git trace is diagnostic only; it is not a kernel-level process monitor or network-denial proof.

## 6. Acceptance gates

Do not call the staging design hermetic until all of the following are demonstrated on the target runner:

- source alternates and promisor metadata are rejected or safely neutralized;
- positive controls prove the tests would detect a fetch/alternate lookup if enabled;
- negative controls show no retrieval in guarded staging;
- evaluator has no access to source paths, remotes, credentials, or inherited redirection variables;
- staged object database is immutable under the evaluator's actual privilege level;
- required object closure and commit/tree binding are verified;
- process and network restrictions are independently enforced and observed;
- all failure cases map to stable outcomes;
- an independent reviewer validates the fixtures and oracle.

If network denial cannot be enforced, the result must be labelled **staged-object isolation only; network isolation unqualified**.

## 7. Current status and governance

- This note is a design proposal only. No staging experiment was executed for this note.
- No evaluator or adapter was implemented.
- No DSA acceptance tests were run.
- No independent review or Owner approval is established.
- DSA-Minimal-01 remains CANDIDATE ONLY.
- Phase 2 remains PAUSED.
- Only SEI-Proposals is an authorized publication target.
- Canonical SEI, Shouter, Odin, Hooker, connected applications, runtime and governance baselines remain protected and untouched.

**Disposition:** Use this design to scope a future bounded staging experiment on a runner capable of controlled filesystem and process isolation. Do not promote the candidate or describe the design as an implemented security boundary.
