# DSA-Minimal-01 — Synthetic Object-Closure Runtime Probe 001

**Record ID:** SEI-DSA-MINIMAL-01-SYNTHETIC-OBJECT-CLOSURE-RUNTIME-PROBE-001  
**Date:** 2026-12-22  
**Disposition:** BOUNDED LOCAL EXPERIMENT; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Objective

Exercise a minimal synthetic Git object graph against the locally available Git 2.47.3 runtime. The probe checks a positive object-closure path, independent object-ID calculation, missing selected-object behavior, and the distinction between tree-entry mode metadata and the referenced object's actual type.

This is not the DSA adapter, not the evaluator, and not a test against the canonical SEI repository.

## 2. Environment and isolation

- Git runtime: `git version 2.47.3`.
- Python runtime used for independent SHA-1 calculation: Python 3.13.5 (runtime observed in this project session).
- Object format: SHA-1.
- Repository: temporary synthetic bare repository created for this probe.
- No checkout or worktree was created.
- No network operation was invoked.
- Temporary repository was removed by the temporary-directory cleanup after the probe.
- Commands used an explicit `--git-dir` and `--no-replace-objects`; this global-option ordering worked in the tested invocation.

The environment was not a qualified network-denied sandbox and no filesystem write monitor or network-attempt positive control was used. Therefore this probe makes no no-network or no-write assurance claim.

## 3. Positive-control graph

The builder created the following graph:

```text
commit ec114471b5a2e4de8885ecafa5f235d39fac99f4
  -> root tree 07c6cd51c2c91005e8b5ff13031377006e09f654
       -> tree hei_core ee9bd8c3dab5f654da64532e0d3bdd88c43e5e62
            -> blob cli.py 7f7471792149a0f76035f7d95740d90d0860fc03
```

Exact payloads were hashed independently using Git's object preimage rule:

`SHA1(type + SP + decimal_payload_length + NUL + payload)`

All four independently computed object IDs matched the IDs returned by Git's `hash-object -w` operation.

Observed:
- Commit lookup returned type `commit`.
- Commit payload's first header line bound the expected root tree.
- Root `ls-tree -z` returned one `hei_core` tree entry.
- Scope `ls-tree -z` returned one regular `cli.py` blob entry.
- Selected blob lookup returned type `blob`.

## 4. Mutation A — missing selected blob

After the positive-control checks, the selected blob's loose-object file was removed from the temporary object database. `git cat-file -t <blob-oid>` returned exit code 128 and stderr:

```text
fatal: git cat-file: could not get object info
```

Observation: the lookup failed as expected, but this stderr is generic. This single observation does not establish that missing and corrupt objects can be distinguished reliably. The adapter must not classify object failures by brittle stderr substring matching.

## 5. Mutation B — mode/type mismatch

A second validly hashed tree object was constructed with a regular-file mode (`100644`) and an object ID that actually resolved to a tree object.

Observed:
- `git ls-tree -z` rendered the entry as `100644 blob <oid>`.
- A separate `git cat-file -t <oid>` returned `tree`.

This is a significant adapter requirement: ls-tree's displayed type is derived from the tree entry mode and is not sufficient evidence of the referenced object's actual object type. The adapter must perform a separate object-type lookup for selected entries and compare it with the required type.

## 6. Results

| Probe | Result |
|---|---|
| Positive synthetic commit/tree/scope/blob graph | PASS for this bounded runtime observation |
| Independent SHA-1 calculation for four objects | 4/4 matched |
| Commit type and commit-to-root binding | Observed as expected |
| Root and scope NUL-delimited enumeration | Observed as expected |
| Missing selected blob lookup | Exit 128; generic stderr |
| Mode/type mismatch | ls-tree reported blob; cat-file identified tree |
| Network denial | NOT TESTED |
| Write-attempt monitoring | NOT TESTED |
| Corrupt-object classification | NOT TESTED |
| Adapter implementation | NOT RUN |
| DSA acceptance tests | NOT RUN |

## 7. Harness correction and limitations

The first fixture-construction attempt used zero-padded raw tree mode `040000`; Git rejected it with `zeroPaddedFilemode`. The harness was corrected to use canonical raw tree mode `40000`, after which the positive graph was accepted. The failed setup attempt is not counted as a DSA test result.

The probe covers only one positive graph and two mutations. It does not exercise missing commit/tree, wrong commit type, wrong root-tree type, absent scope, alternates, replace refs, promisor configuration, lazy fetch, permission failure, interruption, corruption, resource caps, or deterministic adapter result serialization.

## 8. Contract implications

Before fixture freeze:
1. Keep actual object-type lookup separate from tree-entry mode parsing.
2. Do not infer missing-versus-corrupt from stderr text without a stable observable contract.
3. Preserve the distinction between a successful scoped required-object closure and whole-object-database integrity.
4. Verify command invocation and environment behavior in the eventual target runner, not just this local environment.
5. Add a network-denial positive control and filesystem mutation monitor before claiming isolation.

## 9. Current status

- Synthetic positive-control graph: CREATED, EXECUTED, AND TEMPORARY SOURCE REMOVED.
- Independent object-ID calculation: EXECUTED, 4/4 matched.
- Missing-blob mutation: EXECUTED.
- Mode/type mismatch mutation: EXECUTED.
- Fixture bundle committed to repository: NOT CREATED by this probe; observations are recorded here.
- Independent oracle review: NOT ESTABLISHED.
- Adapter: NOT IMPLEMENTED.
- DSA evaluator: NOT STARTED.
- Acceptance tests: NOT RUN.
- DSA-Minimal-01: CANDIDATE ONLY.
- Phase 2: PAUSED.
- Canonical SEI and connected runtime repositories: UNTOUCHED.
