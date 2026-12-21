# SEI DSA-Minimal-01 — Synthetic Object-Database Isolation Runtime Probe 003

Date: 2026-12-22
Disposition: BOUNDED LOCAL EXPERIMENT; NOT DSA ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Purpose

Investigate whether Git object lookup can resolve objects outside a declared primary object database, and whether replacement refs can alter the object view used by a validator.

This is a synthetic local experiment. It does not modify the canonical SEI repository or any runtime repository.

## 2. Environment and method

- Git runtime: 2.47.3.
- Three temporary bare repositories were created: primary, alternate, and replacement.
- Distinct blobs were written so that successful resolution could be attributed to the intended object store.
- The primary repository was tested with and without an alternates file, with an alternate-directory environment override, and with an object-directory override.
- Two commits were fetched into the primary repository and a replace ref was installed to compare normal lookup with `--no-replace-objects`.
- A `GIT_CONFIG_COUNT` environment injection was also tested for configuration visibility.
- The temporary repository tree was removed after the experiment.

The experiment used direct subprocess calls and did not invoke a network operation.

## 3. Observations

### 3.1 Alternates file

A blob existing only in the alternate repository was readable through the primary repository after writing the alternate object's directory to:

`primary.git/objects/info/alternates`

The lookup returned exit code 0 and the alternate-only payload. After removing the alternates file, lookup of that same object failed with exit code 1.

### 3.2 Environment alternate override

With the alternates file absent, setting:

`GIT_ALTERNATE_OBJECT_DIRECTORIES=<alternate>/objects`

made the alternate-only blob readable through the primary repository. The lookup returned exit code 0 and the alternate-only payload.

### 3.3 Object-directory override

Setting:

`GIT_OBJECT_DIRECTORY=<alternate>/objects`

redirected the primary repository's object lookup to the alternate object directory. The alternate-only blob was readable with exit code 0.

This is a direct demonstration that a command-line `--git-dir` value alone does not pin the object database when the process environment is uncontrolled.

### 3.4 Replace refs

A replace ref was created so that commit A was replaced by commit B.

- Normal `git show -s --format=%T <commit-A>` returned commit B's tree.
- `git --no-replace-objects show -s --format=%T <commit-A>` returned commit A's original tree.

The observed tree IDs differed. The adapter must explicitly disable replacement-object behavior or prove an equivalent invariant.

### 3.5 Environment-injected Git configuration

A `GIT_CONFIG_COUNT=1` / `GIT_CONFIG_KEY_0` / `GIT_CONFIG_VALUE_0` test successfully injected a Git configuration value. This demonstrates that Git's configuration environment is an input surface that must be controlled.

The specific injected setting was not shown to alter object lookup in this probe. No claim is made that this particular setting bypassed repository isolation.

### 3.6 HOME configuration probe

A HOME-scoped configuration probe was run with `GIT_CONFIG_NOSYSTEM=1`. The queried `core.bare` value was reported from the repository's own config. This did not establish a general policy for all user, system, XDG, or command-scope configuration sources.

## 4. Engineering conclusions

1. An alternates file can make an object outside the primary object directory available to Git.
2. `GIT_ALTERNATE_OBJECT_DIRECTORIES` can produce the same effect without an alternates file.
3. `GIT_OBJECT_DIRECTORY` can redirect object lookup itself.
4. Replace refs change the object view returned by ordinary Git commands unless replacement behavior is disabled.
5. Git configuration environment variables are an additional process-input surface.

Therefore, the proposed adapter must not treat a repository path as sufficient isolation. A hardened invocation needs a deliberately constructed environment, explicit replacement-ref policy, and a declared object-store policy. The adapter must validate these controls rather than merely document them.

## 5. Proposed controls for future adapter qualification

These are recommendations, not implemented or qualified controls:

- Construct an allowlisted child-process environment rather than inheriting the caller's full environment.
- Explicitly remove or set object-location overrides, including `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_COMMON_DIR`, `GIT_DIR`, and related repository-discovery variables.
- Control Git configuration sources, including system, global, XDG, local, worktree, and command-scope configuration. Do not assume one environment flag alone neutralizes all sources.
- Explicitly use `--no-replace-objects` for operations whose semantics must reflect stored object identity.
- Inspect and reject or account for `objects/info/alternates`; also consider alternates reachable through linked worktrees and common directories.
- Provision the declared object database as an immutable, complete local input. Test missing-object behavior without allowing implicit network retrieval.
- Add positive and negative controls for every isolation boundary.

## 6. Not tested

This probe did not test:

- Promisor repositories or partial-clone lazy fetching.
- Whether `GIT_NO_LAZY_FETCH` is supported or effective for the target Git runtime.
- Actual network denial or attempted network access.
- Corrupt object payloads or hash-mismatch behavior.
- All `GIT_CONFIG_*` variables or every Git configuration scope.
- `GIT_COMMON_DIR`, `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_SYSTEM`, or XDG configuration overrides as individual adversarial cases.
- Concurrent object-store mutation, filesystem permissions, process interruption, resource limits, or write-attempt monitoring.
- The complete proposed adapter command sequence.

No network-isolation, no-write, lazy-fetch, or comprehensive environment-sanitization claim is supported by this probe.

## 7. Evidence record

Runtime: Git 2.47.3.
Positive-control outcomes:
- Alternates file: external object resolved.
- Alternate environment variable: external object resolved.
- Object-directory override: external object resolved.
- Replace ref: normal and `--no-replace-objects` tree IDs differed.
- Configuration environment injection: injected value was visible to Git.

The experiment used temporary local repositories and removed them after execution. It did not modify SEI-Proposals, canonical SEI, or runtime repositories during the experiment; publication of this report is a separate documentation action.

## 8. Governance and disposition

- DSA-Minimal-01 remains CANDIDATE ONLY.
- No evaluator implementation was started.
- No DSA acceptance tests were run.
- No independent oracle review or bilateral qualification was established by this experiment.
- The adapter interface remains PROPOSED and NOT FROZEN.
- Phase 2 remains PAUSED.
- Canonical SEI, Shouter, Odin, Hooker, connected applications, runtime, and governance baselines remain outside the scope of this work.

**Disposition:** The probe demonstrates concrete object-database escape paths and replace-ref behavior under the tested conditions. It is preparatory evidence only. It does not qualify the adapter or authorize engineering task promotion.
