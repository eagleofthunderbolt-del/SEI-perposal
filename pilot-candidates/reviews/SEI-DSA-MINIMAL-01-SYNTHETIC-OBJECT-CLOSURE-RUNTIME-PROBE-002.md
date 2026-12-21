# DSA-Minimal-01 — Synthetic Object-Closure Runtime Probe 002

**Record ID:** SEI-DSA-MINIMAL-01-SYNTHETIC-OBJECT-CLOSURE-RUNTIME-PROBE-002  
**Date:** 2026-12-22  
**Disposition:** BOUNDED LOCAL EXPERIMENT; NOT ACCEPTANCE TESTING; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Objective

Extend runtime observations for missing and wrong-type objects using a temporary synthetic bare Git repository and Git 2.47.3. This probe focuses on commit, root-tree, and scope-tree lookup behavior, scope absence, and whether parent tree enumeration succeeds when a referenced child object is absent or has the wrong type.

## 2. Environment

- Git: `git version 2.47.3`.
- Object format: SHA-1.
- Temporary bare repository, no worktree.
- Object IDs independently recomputed using SHA-1 over `type SP decimal-length NUL payload`; all four positive-control objects matched.
- Temporary repository removed after the run.
- No network-denial sandbox, filesystem write monitor, or network-attempt positive control was used.

## 3. Positive-control graph

```text
commit d283e6da35cf3d30cbc8e45fb9b819e00fcd95f1
  -> root tree f8b5b1b230ced617cb1b7ff118a40e1cfa260b69
       -> hei_core tree cd93b180b4c28b258f0b53fba83e4a45ef611709
            -> cli.py blob c2981a9931b383b5eb128dc5e3505654ab5269b6
```

All four object IDs matched the independent calculation. `cat-file -t` returned the expected types for commit, root tree, scope tree, and selected blob.

## 4. Runtime observations

| Case | Git observation | Interpretation |
|---|---|---|
| Missing commit OID | `cat-file -t` exit 128; generic “could not get object info” | Lookup failure; do not classify by stderr substring |
| Commit OID resolves to blob | Exit 0, output `blob` | Wrong type is distinguishable by successful type lookup |
| Root-tree OID resolves to blob | Exit 0, output `blob` | Wrong type is distinguishable by successful type lookup |
| Commit references missing root tree | Missing tree lookup exit 128 | Commit object can exist while referenced tree is absent |
| Root tree has no `hei_core` entry | `ls-tree -z` exit 0; no matching entry | Scope absence is distinguishable from tree enumeration failure |
| Parent tree contains `hei_core` entry whose OID is missing | Parent `ls-tree -z` exit 0 and lists entry; child lookup fails | Enumeration does not establish child-object availability |
| Parent tree contains tree-mode `hei_core` entry whose OID resolves to blob | Parent `ls-tree -z` exit 0 and lists entry; `cat-file -t` returns `blob` | Entry mode does not prove actual object type |

A missing selected blob was separately observed in Probe 001: `cat-file -t` exit 128 with generic stderr.

## 5. Important distinctions

1. **Absent scope entry** is a successful root-tree enumeration with no exact `hei_core` entry.
2. **Missing scope object** is a successful parent-tree enumeration followed by failed lookup of the referenced OID.
3. **Wrong-type scope object** is a successful parent-tree enumeration followed by successful object lookup returning a type other than `tree`.
4. **Missing root tree** can occur even when the commit object itself is present and parseable.
5. Missing-object stderr was generic across the observed lookups. A stable adapter should use command exit/result structure and explicit type checks, not parse human-readable stderr as a protocol.

## 6. Limitations

Not tested: corrupt object contents, malformed commit headers, alternates, replace refs, promisor configuration, lazy fetch, network denial, write-attempt monitoring, permission failures, interruption, resource limits, or deterministic adapter serialization.

The probe did not implement or execute the proposed DSA adapter. It did not validate a committed fixture bundle, and no independent oracle reviewer approved these cases.

## 7. Disposition

- Positive-control graph: EXECUTED.
- Independent object-ID checks: 4/4 matched.
- Missing commit lookup: EXECUTED.
- Wrong-type commit/root/scope object lookup: EXECUTED as object-type lookup probes.
- Missing referenced root-tree lookup: EXECUTED.
- Absent scope entry: EXECUTED.
- Missing and wrong-type scope-child references: EXECUTED.
- Adapter: NOT IMPLEMENTED.
- DSA acceptance tests: NOT RUN.
- Independent review: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Phase 2: PAUSED.
- Canonical SEI and connected runtime repositories: UNTOUCHED.
