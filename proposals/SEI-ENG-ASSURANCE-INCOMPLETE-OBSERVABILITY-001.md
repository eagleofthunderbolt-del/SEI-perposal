# Assurance Under Incomplete Observability 001

**Record:** SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-DIAGNOSTIC-EVALUATOR-COMPROMISE-001; SEI-ENG-DIAGNOSTIC-INVENTORY-TRUST-BOUNDARY-001; SEI-ENG-DIAGNOSTIC-SELF-ASSURANCE-QUALIFICATION-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

An assurance process rarely observes the complete system. It sees a source tree, selected configuration, declared interfaces, collected logs, accessible runtime endpoints, test results and human attestations. Important behavior may remain outside that observation boundary.

The central error to avoid is converting “not observed” into “does not exist” or “does not happen”.

For any target proposition, distinguish:
- **Verified absent:** a sufficiently complete and trustworthy method searched the defined boundary and established absence under stated assumptions.
- **Not detected:** a method ran but did not find the target; its detection capability may be incomplete.
- **Not observed:** the method had no observation path or did not run.
- **Unknown:** evidence is insufficient to classify the proposition.
- **Out of scope:** the proposition was explicitly excluded from the assurance claim.
- **Contradicted:** evidence supports both presence and absence, or otherwise conflicts.

These statuses are not interchangeable.

## 2. Scope and vocabulary

This proposal concerns bounded engineering assurance, including source inventory, interface discovery, runtime integration and diagnostic coverage. It does not claim that arbitrary software systems can be exhaustively observed.

- **Target universe:** precisely bounded set of objects or behaviors about which a claim is made.
- **Observation boundary:** sources, interfaces, environments, identities and time windows available to the observer.
- **Discovery method:** procedure used to find target items.
- **Detection capability:** documented classes of items the method can detect, including known blind spots.
- **Coverage denominator:** independently established or explicitly bounded target universe against which observations are compared.
- **Negative evidence:** evidence supporting absence within a defined boundary and method.
- **Unknown remainder:** part of the target universe not adequately observed or classified.
- **Observability gap:** difference between the claim's required boundary and the effective observation boundary.

A claim without a bounded target universe and observation boundary cannot make a meaningful completeness assertion.

## 3. Epistemic status model

| Status | Meaning | Permitted claim |
|---|---|---|
| VERIFIED_PRESENT | Positive evidence meets defined acceptance criteria | Present within evidenced scope |
| VERIFIED_ABSENT | Adequate negative-evidence method covers defined scope | Absent within defined scope and assumptions |
| NOT_DETECTED | Search ran but detection is incomplete or sensitivity unestablished | Not detected by stated method |
| NOT_OBSERVED | No adequate observation was performed or available | No conclusion |
| UNKNOWN | Evidence cannot establish presence or absence | Unknown |
| OUT_OF_SCOPE | Explicitly excluded from claim | No claim made |
| DISPUTED | Credible evidence conflicts | Unresolved |
| STALE | Evidence no longer matches current scope or version | Reassessment required |

Do not treat these as a single quality score. A resource can be VERIFIED_PRESENT while its runtime behavior is UNKNOWN. A module can be VERIFIED_ABSENT from a Git tree while dynamically loaded code remains NOT_OBSERVED.

## 4. Conditions for verified absence

“Verified absent” is permitted only when all required conditions are met:

1. **Boundary defined:** target universe, source revision, configuration, environment, identity and time window are explicit.
2. **Method specified:** discovery method and version are identified.
3. **Method suitability justified:** the method can detect the target class under stated assumptions.
4. **Coverage established:** the method's search space is reconciled against an independent or authoritative denominator.
5. **Blind spots disclosed:** dynamic loading, aliases, generated artifacts, external systems, permissions and inaccessible paths are assessed.
6. **Execution evidenced:** exact command, tool version, inputs, exit state, outputs and failures are recorded independently where feasible.
7. **Integrity/provenance checked:** source and output identities are bound to trusted context.
8. **Contradictions checked:** credible counterevidence is considered and retained.
9. **Freshness established:** evidence is valid for the claim's exact version and time scope.
10. **Assumptions stated:** conclusion is conditional on named assumptions, not universal.

If any mandatory condition is UNKNOWN or unmet, downgrade the result to NOT_DETECTED, UNKNOWN or INCOMPLETE. Do not repair a missing denominator by treating the observed set as the denominator.

## 5. Discovery methods and limits

**Source-tree inspection** can establish tracked files and object identities within a specific Git tree, file modes and static declarations visible in those files. It cannot alone establish deployed files, dynamically generated/downloaded code, runtime-loaded modules, external services, application wiring or actual execution.

**Static analysis** identifies patterns within the syntax and semantics supported by the analyzer. Reflection, dynamic dispatch, runtime generation, dependency injection, plugin discovery, string-based imports, native extensions, parser gaps and environment-specific branches limit its conclusions. An AST inventory is not a complete interface or behavior inventory.

**Build/package inspection** can establish contents and metadata of an authenticated artifact. It cannot alone establish deployment, runtime loading, post-package additions or build-host integrity.

**Runtime observation** establishes observed events in a defined environment, workload and time window, subject to instrumentation coverage. A path not seen in one run may remain reachable under another input, identity, configuration, timing condition or failure mode.

**Configuration/deployment inspection** establishes declared settings for the inspected control plane and revision. It cannot alone prove effective runtime state where overrides, stale state, partial application or out-of-band changes are possible.

**Human attestations/external records** can provide useful evidence about inaccessible systems. Their status depends on identity assurance, contemporaneity, specificity, source integrity and corroboration. Self-attestation must be labeled as such.

## 6. Independent denominator and scope reconciliation

Coverage claims require a denominator not merely copied from the inventory being evaluated.

Possible denominator sources:
- Git tree enumeration from the immutable expected commit;
- package/build manifests independently extracted from the artifact;
- deployment control-plane inventory;
- registered entry-point and plugin configuration;
- operating-system process/module observations;
- service and network dependency registries;
- independently maintained requirement and interface registries;
- owner-approved explicit scope boundaries.

No single source is universally authoritative. Reconcile sources and preserve disagreement.

For each discovered item, assign a disposition:
- IN_SCOPE_AND_VERIFIED;
- IN_SCOPE_NOT_VERIFIED;
- OUT_OF_SCOPE_WITH_RATIONALE;
- DUPLICATE_OR_ALIAS;
- EXTERNAL_DEPENDENCY;
- GENERATED_OR_DYNAMIC;
- UNRESOLVED;
- CONTRADICTED.

Report identities as well as counts. A denominator sourced from the same evaluator output being checked is circular. An independent denominator may still be incomplete; state its own limitations.

## 7. Negative-evidence patterns

- **No tracked file at path P in Git tree T:** enumerate all tree entries from T and check exact path semantics, including case sensitivity and tree modes. This supports a narrow source-tree claim.
- **No public symbol named X in module set M:** define parsing rules and language subset, parse every in-scope file, report parse failures and dynamic declaration limitations. This supports only a bounded static declaration claim.
- **No registered application adapter in repository R:** inspect declared entry points, dependency wiring and known integration locations; compare against an independently maintained integration registry. If external hosts are inaccessible, runtime integration remains UNKNOWN.
- **No observed call to endpoint E during workload W:** record instrumentation, workload, identity, environment and duration. State “not observed during W”, not “endpoint is never called”.
- **No active deployment of version V:** query authoritative deployment inventory and verify scope, freshness and permissions. If unmanaged hosts are possible, absence remains unestablished.

A negative-evidence record should include target proposition, universe, method, version, search boundary, detection assumptions, execution record, results, blind spots, contradictions and expiry/invalidation triggers.

## 8. Coverage and observability metrics

Avoid one aggregate coverage percentage unless the denominator and detection semantics are explicit.

Prefer a vector:
- **Inventory reconciliation:** observed items matched against denominator.
- **Boundary observability:** required boundary components accessible to the method.
- **Method sensitivity:** known target classes the method can detect.
- **Execution completeness:** planned discovery steps actually completed.
- **Classification completeness:** discovered items assigned a disposition.
- **Evidence quality:** integrity, provenance, relevance and freshness.
- **Unknown remainder:** explicit unresolved portion.

A numeric ratio may be shown for a narrowly defined inventory, such as enumerated Git tree entries classified divided by all Git tree entries. It must not be relabeled as “system coverage”. A high score in one dimension cannot compensate for an UNKNOWN critical boundary.

## 9. Claim construction and reporting

Every assurance claim should state:
1. Proposition and target universe.
2. Exact scope and excluded scope.
3. Source/build/configuration identity.
4. Observation boundary and time window.
5. Discovery methods and versions.
6. Independent denominator and reconciliation source.
7. Detection capability and blind spots.
8. Positive, negative, contradictory and missing evidence.
9. Status for each relevant dimension.
10. Assumptions and invalidation triggers.

Recommended wording:
- “No matching declaration was found by analyzer X in files enumerated from Git tree T; dynamic declarations and runtime-loaded components were not assessed.”
- “No request was observed in workload W during interval I under instrumentation profile P.”
- “No adapter was found in the inspected repository snapshot. External application integration was not inspected and remains UNKNOWN.”

Do not claim “there is no adapter” after inspecting only one repository, “the system never calls this endpoint” from a finite test run, “all components are covered” when the denominator is the evaluator's own inventory, or “no vulnerability exists” because a scanner returned no findings.

## 10. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| IO-01 | Empty inventory presented as complete | Require independent denominator |
| IO-02 | Analyzer silently skips parse errors | Mark affected scope UNKNOWN/INCOMPLETE |
| IO-03 | Dynamic import outside analyzer capability | Disclose blind spot; no global absence claim |
| IO-04 | External adapter host inaccessible | External integration UNKNOWN |
| IO-05 | Runtime test misses conditional route | Not observed, not absent |
| IO-06 | Inventory and denominator share evaluator | Detect circular denominator |
| IO-07 | Permission denial hides resources | Coverage incomplete, not absent |
| IO-08 | Case-sensitive path alias overlooked | Path semantics test detects mismatch |
| IO-09 | Git submodule/gitlink omitted | Tree inventory reports external boundary |
| IO-10 | Generated code loaded after startup | Runtime/static boundary limitation disclosed |
| IO-11 | Deployment inventory stale | Deployment absence UNKNOWN/STALE |
| IO-12 | Sources disagree on active components | DISPUTED; preserve both |
| IO-13 | Instrumentation drops events | Detection capability reduced |
| IO-14 | Short workload has no target event | NOT_OBSERVED outside tested workload |
| IO-15 | Human self-attests integration absent | Self-attested only |
| IO-16 | Search fails but returns empty output | Execution failure blocks absence conclusion |
| IO-17 | New plugin registry source discovered | Reopen denominator and invalidate completeness claim |
| IO-18 | “100% coverage” from tracked files only | Restrict metric to tracked-file classification |
| IO-19 | Critical boundary UNKNOWN but aggregate score high | Overall claim cannot PASS |
| IO-20 | Evidence applies to previous deployment | STALE for current deployment claim |

## 11. Bounded v0.1 recommendation

For DSA v0.1, keep the claim narrow:
- enumerate Git tree entries at a pinned expected commit;
- classify tree modes and explicitly identify submodules/gitlinks;
- inventory Python modules under the declared hei_core/ scope;
- parse public top-level functions/classes using a declared AST subset;
- record parse failures and unsupported constructs;
- reconcile inventory against an independently generated tree/configuration denominator;
- compare against a versioned coverage manifest;
- report missing, orphaned, stale, unresolved and excluded entries;
- bind output to immutable source and evaluator identities;
- label dynamic/runtime/external/application integration as UNKNOWN unless separately evidenced.

Do not claim complete system, runtime, interface or interaction coverage. A successful v0.1 result means only that the specified bounded inventory and checks passed within the declared static scope.

## 12. Acceptance criteria

A future implementation must demonstrate:
1. Explicit target universe and observation boundary for each claim.
2. Distinct VERIFIED_ABSENT, NOT_DETECTED, NOT_OBSERVED, UNKNOWN, OUT_OF_SCOPE, DISPUTED and STALE states.
3. Independent denominator or explicit declaration that denominator is unavailable.
4. Fail-closed handling of discovery errors, permission failures and incomplete enumeration.
5. Method-specific detection capabilities and blind spots.
6. Exact source, configuration, tool and execution provenance.
7. No circular use of evaluator-generated inventory as its own completeness denominator.
8. Explicit classification of every in-scope discovered item.
9. Dimension-specific coverage reporting; no misleading aggregate score.
10. Adversarial tests IO-01 through IO-20 pass or receive explicit scoped dispositions.
11. Invalidation when boundary, denominator, method, source or deployment changes.
12. Reports use bounded language and never generalize beyond observed scope.

## 13. Limitations

Exhaustive observability is generally not achievable for arbitrary dynamic systems. Independent denominators can themselves be incomplete or compromised. Runtime observation is workload- and instrumentation-dependent. Absence conclusions remain conditional on method assumptions and scope. Human and external attestations may be necessary but must preserve identity and provenance uncertainty. This model structures uncertainty; it does not eliminate uncertainty.

## 14. Authorization and current status

This is independent background engineering work. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment or pilot approval.

- Design investigation: completed for this note.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Canonical SEI changes: NONE.
- Shouter/Odin/Hooker changes: NONE.
- Task selection/promotion/assignment: NONE.
- Baseline freeze: NONE.
- Full HV-12: NOT RUN.
- Independent authenticated Orville review: NOT ESTABLISHED.
- Phase 2: remains paused.

Owner adoption and all applicable task qualification gates remain required before implementation.
