# SEI DSA-Minimal-01 — Synthetic Git Object-Database Isolation Probe 001

Date: 2026-12-22
Executor: Little Big man GitHub-connected session
Repository scope: SEI-perposal only
Runtime: Git 2.47.3
Disposition: BOUNDED LOCAL EXPERIMENT; NOT ADAPTER TESTING; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Objective

Determine whether ordinary Git object lookup can be redirected beyond a nominal repository path through alternate object databases, environment variables, common-directory redirection, global configuration, or replacement refs.

The experiment used temporary repositories and synthetic objects. Temporary data was removed after each run. No canonical SEI repository or production runtime was accessed or modified.

## 2. Results

### 2.1 Alternate object database file

A blob was written only to a second bare repository's object database. The primary repository's `objects/info/alternates` file was set to the second repository's object directory.

Observed:
- `git --git-dir=<primary> cat-file -t <external-oid>` returned `blob`.
- `git --git-dir=<primary> cat-file blob <external-oid>` returned the external blob content.

Conclusion: an alternates file makes an object outside the primary repository's own object directory visible to normal Git object lookup.

### 2.2 Environment object-directory overrides

With the alternates file removed, the same external blob was resolved through each of:
- `GIT_OBJECT_DIRECTORY=<external-objects>`
- `GIT_ALTERNATE_OBJECT_DIRECTORIES=<external-objects>`

Both `cat-file -t` calls returned `blob`.

Conclusion: the process environment can redirect the primary object store or add an external alternate. A validator must not inherit caller-controlled values for these variables.

### 2.3 Git directory and common-directory redirection

A unique blob was stored in a second bare repository.

Observed:
- `GIT_COMMON_DIR=<second-repository>` combined with `git --git-dir=<first-repository> cat-file -t <oid>` returned `blob`.
- `GIT_DIR=<second-repository> git cat-file -t <oid>` returned `blob`.

Conclusion: repository identity is also affected by Git directory/common-directory environment overrides. Sanitizing only object-directory variables is insufficient.

### 2.4 Configuration injection

Observed:
- An isolated `HOME` containing a `.gitconfig` supplied `user.name=Injected`.
- `GIT_CONFIG_GLOBAL=<file>` selected an explicit global config file even with a different HOME.
- `GIT_CONFIG_COUNT=1`, `GIT_CONFIG_KEY_0=probe.value`, and `GIT_CONFIG_VALUE_0=environment` overrode the repository's `probe.value=repo`; `git config --get probe.value` returned `environment`.

Conclusion: configuration can be influenced through HOME, GIT_CONFIG_GLOBAL, and the GIT_CONFIG_COUNT/KEY/VALUE environment interface. The adapter needs a deliberately constructed environment and explicit configuration policy, not merely a chosen repository path.

### 2.5 Replace refs

A base commit and a replacement commit were created, then a replace ref mapped the base commit ID to the replacement commit.

Observed:
- Default `git show <base>:file` returned `replacement`.
- `git --no-replace-objects show <base>:file` returned `base`.
- Default and `--no-replace-objects` tree resolutions returned different tree IDs.

Conclusion: replace refs can change the object graph Git presents for an object ID. The adapter should invoke Git with replacement processing disabled (for example, global option `--no-replace-objects`) and should also ensure no other ref/object indirection is silently accepted.

## 3. Engineering implications

A future adapter must explicitly control at least:
1. `GIT_DIR`, `GIT_COMMON_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`.
2. `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`.
3. `GIT_CONFIG_SYSTEM`, `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_NOSYSTEM`, `GIT_CONFIG_COUNT` and indexed key/value variables.
4. `HOME`, `XDG_CONFIG_HOME`, and any platform-specific global config locations.
5. Repository-local alternates files and object-store layout.
6. Replace-ref behavior, with `--no-replace-objects` explicitly applied.
7. A fixed, sanitized argv/environment boundary, no shell, and a declared object database whose closure is independently checked.

This is a candidate hardening checklist, not a complete or approved environment specification. The exact allowlist/denylist, config source precedence, object closure policy, and platform-specific behavior remain to be designed and independently reviewed.

## 4. Limitations and untested areas

This probe did NOT test:
- Promisor repositories, partial-clone configuration, or lazy-fetch behavior.
- Network denial or proof that no network request can occur.
- Corrupt object payloads, hash-collision scenarios, or malformed pack/index files.
- Git config includes, conditional includes, credential helpers, hooks, or every possible environment variable.
- Windows/macOS behavior or cross-platform path semantics.
- Filesystem permissions, read-only mounts, write-attempt monitoring, positive controls, process interruption, or resource limits.
- The proposed adapter command sequence against its target runner.

No claim of complete Git isolation, no-network enforcement, or no-write assurance is established by this experiment.

## 5. Reproducibility and cleanup

The experiment used temporary directories and synthetic repositories under the local runtime. The temporary directory was removed by the shell cleanup trap. The only reported Git version was Git 2.47.3. The probe output was observed directly during execution; this report records those observations.

## 6. Disposition

The experiment demonstrates several concrete object-source redirection paths. It does not implement the adapter, freeze the DSA contract, qualify the candidate, or authorize engineering task promotion.

DSA-Minimal-01 remains CANDIDATE ONLY. The evaluator remains NOT STARTED. Acceptance tests remain NOT RUN. Independent oracle review remains NOT ESTABLISHED. Phase 2 remains PAUSED.

Canonical SEI and all protected runtime/governance repositories remain untouched.
