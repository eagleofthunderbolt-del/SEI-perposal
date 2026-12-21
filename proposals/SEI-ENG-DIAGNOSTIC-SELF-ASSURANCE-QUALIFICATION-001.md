# Diagnostic Self-Assurance v0.1 — Technical Qualification Addendum 001

**Record:** SEI-ENG-DIAGNOSTIC-SELF-ASSURANCE-QUALIFICATION-001  
**Prepared:** 2026-12-21  
**Status:** Engineering refinement proposal; not an approved Task, implementation authorization, or policy  
**Candidate relationship:** Refines the AI B independent technical assessment of Diagnostic Self-Assurance v0.1 (ACCEPT WITH CHANGES)  
**Repository boundary:** Canonical SEI source inspected read-only. This addendum is published only in SEI-Proposals.  
**Protected boundary:** No canonical SEI, Shouter, Odin, Hooker, runtime, workflow, Owner decision, or pilot record was modified.

## 1. Decision summary

Retain the bounded direction: a repository-local, offline diagnostic coverage auditor and known-outcome self-test harness.

The first version must not claim general SEI assurance. It should answer two separate questions:

1. **Auditor assurance:** did the auditor and its registered checks execute correctly against independently reviewed known-outcome fixtures?
2. **Declared-scope coverage:** what modules, public interfaces, checks, tests and local evidence are covered, missing, stale, unknown or explicitly excluded?

A successful answer to question 1 is not a successful answer to question 2.

Recommended result fields:

- assurance_status: PASS, FAIL, BLOCKED, or NOT_RUN.
- coverage_status: COMPLETE_WITHIN_DECLARED_SCOPE, INCOMPLETE, UNKNOWN, or NOT_RUN.
- scope_id, scope_version, repository_commit, repository_tree, manifest_id, manifest_version, inventory_method_version, and evaluator_version.
- Per-layer status for COMPONENT, INTERFACE, INTERACTION, END_TO_END and META.
- Explicit exclusions, blind spots, missing entries, orphaned entries, stale bindings and unavailable evidence.

The CLI must never print an unqualified SEI PASS.

## 2. Source baseline and verified gap

The inspected source snapshot is branch reconciliation/workflow-v0.3, resolved by the connector to commit 3fef0d93d0438209a50f014eb65cf5cddd349c1c.

Exact source files and blob identities inspected:

| File | Blob SHA | Finding |
|---|---|---|
| hei_core/diagnostics.py | a25333b8b886d7e47d3a881c232376f2dc99504c | evaluate_benchmark(cases) computes supplied-case metrics; no discovery, manifest, check execution or evidence resolution |
| tests/test_diagnostics.py | 012cc87d73ea7fc684fea6d5c9fe6d53eefe1428 | Three test functions cover metric arithmetic and basic input validation |
| hei_core/cli.py | 02488046a28cd9d1218f0b1da3a142e482a26fe6 | Existing validate-memory command; no diagnostic audit command |
| README.md | e692add43ebf6e8e1f4257e6f437303644fb7fd5 | Explicitly says diagnostics is not a runner or evidence collector; live app integration incomplete |
| STATUS.md | 5d0b8aec9d07df4fb07be4f03b529183db36d5aa | Repository remains IN PROGRESS / NOT OPERATIONALLY COMPLETE |

This is source inspection, not a fresh test run. No tests were executed in this qualification step.

The current metric function has no PASS disposition. The known false-PASS scenario belongs to the future registered-check runner, not to the existing evaluate_benchmark API. Preserve the existing metric API unless a separate compatibility case justifies extension.

## 3. Bounded v0.1 scope

### Included

- Git-tracked Python modules under hei_core/ at an exact repository commit.
- Public top-level functions and classes parsed from those modules.
- Deterministic AST-based public signature representation.
- Versioned JSON coverage manifest.
- Manifest schema, identifier, duplicate and path validation.
- Mapping from discovered modules/symbols to registered diagnostic checks, tests and local evidence.
- Missing, orphaned and stale coverage detection.
- Local evidence path and SHA-256 verification.
- Deterministic execution of registered checks against fixed known-outcome fixtures.
- JSON and concise human-readable reports.
- Read-only operation; no network access, runtime telemetry, external service access, scheduling or mutation.

### Explicitly excluded or UNKNOWN

- External services, Notion, GitHub transport behavior, AI application adapters and host runtime.
- Runtime-loaded or dynamically generated interfaces.
- Semantic interaction discovery.
- End-to-end workflow reconstruction.
- Production health, availability, reliability, security or system-wide assurance.
- Any component outside the declared hei_core/ scope.
- Continuous monitoring, automatic remediation, adaptive learning and manifest self-rewriting.

All five architecture layers must remain visible. In v0.1, the inventory can meaningfully cover COMPONENT and a declared subset of INTERFACE. INTERACTION, END_TO_END and META should be UNKNOWN or NOT_IMPLEMENTED unless separately demonstrated. An entry in a manifest does not prove that a layer was tested.

## 4. Independent inventory contract

The manifest cannot certify its own completeness.

The auditor must derive an inventory independently from the repository tree, then compare it with the manifest:

1. Resolve the expected commit and tree from Git.
2. Enumerate tracked hei_core/**/*.py paths using Git's tracked-file inventory at that commit.
3. Read source bytes from that exact tree, not from an unverified mutable working directory.
4. Parse each Python module using ast.
5. Discover public top-level functions and classes under a deterministic naming rule; record private names as out of public-symbol scope, not as undiscovered modules.
6. Generate a stable symbol/signature representation that excludes line numbers, formatting and other irrelevant source-position details.
7. Compare inventory entries with manifest entries.
8. Report every discovered module/symbol without a mapping as MISSING.
9. Report every manifest subject absent from the source inventory as ORPHANED.
10. Mark entries stale when a bound subject, signature, check, test or required evidence digest differs.

The inventory algorithm itself is trusted code and must have independent adversarial review. This approach reduces manifest self-certification; it does not prove that AST discovery captures every runtime behavior.

### Determinism requirements

- Stable ordering of paths, modules, symbols, manifest entries and report findings.
- Explicit Python/parser/inventory-method versions.
- Stable canonical serialization before hashing.
- Explicit treatment of __all__, decorators, overloads, aliases, conditional definitions and parse errors.
- Parse errors fail closed for the affected module.
- A module outside the declared package scope must not be silently included or excluded.

Do not attempt to infer semantic API behavior from an AST signature.

## 5. Manifest and binding contract

Suggested top-level fields:

- schema_version
- manifest_id
- manifest_version
- scope_id
- declared_scope
- validated_repository_commit
- validated_repository_tree
- inventory_method and inventory_method_version
- entries
- explicit_uncovered_layers
- known_limitations

Each entry should include:

- stable entry_id
- layer and subject kind
- subject_path, subject_id, optional public symbol
- canonical signature digest where applicable
- subject source digest
- expected invariant
- registered check ID and trusted registry key
- check source digest and version
- test IDs and test source digest
- local evidence references and expected SHA-256
- freshness/binding information
- explicit owner/custodian
- status: COVERED, NOT_IMPLEMENTED, UNKNOWN, or EXCLUDED_WITH_REASON
- blind spots and exclusion rationale

A repository commit change alone need not stale every entry if the exact bound subject/check/test/evidence digests are unchanged. The report must nevertheless identify the new evaluated commit. A change to any bound artifact must invalidate that entry until revalidated.

## 6. Check execution and evaluator trust boundary

Do not allow a manifest to name arbitrary Python import paths or execute arbitrary code. The manifest is data, not an execution authority.

Use a small, statically declared registry of permitted check identifiers implemented in trusted repository code. Validate that each manifest check ID exists in that registry. Keep the runner offline, synchronous and bounded. If timeouts require subprocess isolation, define that as a separately reviewed execution boundary rather than silently spawning arbitrary commands.

Expected-outcome fixtures require a declared author/custodian and independent review. The check author must not be the sole authority certifying the fixture's expected label.

The runner must distinguish:
- PASS: check produced the expected result for the fixture.
- FAIL: check produced an incorrect result or a required integrity condition failed.
- BLOCKED: execution or evidence was unavailable, malformed or unsafe.
- NOT_RUN: no execution occurred.

Exceptions, missing fixtures, timeout, malformed output or missing evidence must never be converted into PASS.

## 7. Mandatory adversarial tests

| ID | Adversarial case | Required result |
|---|---|---|
| DA-01 | Tracked in-scope module added without manifest entry | MISSING, coverage INCOMPLETE |
| DA-02 | Public function/class added without mapping | MISSING, coverage INCOMPLETE |
| DA-03 | Public signature changes | Affected entry STALE |
| DA-04 | Referenced subject removed or renamed | ORPHANED |
| DA-05 | Referenced check removed from trusted registry | FAIL |
| DA-06 | Referenced test absent | FAIL |
| DA-07 | Duplicate entry ID or subject mapping | Manifest rejected |
| DA-08 | Unknown schema version, missing required field or invalid enum | Manifest rejected |
| DA-09 | Path traversal, symlink escape or path outside repository root | Rejected, fail closed |
| DA-10 | Required local evidence missing | BLOCKED or UNKNOWN, never PASS |
| DA-11 | Evidence digest mismatch | FAIL |
| DA-12 | Broken check returns PASS for known failing fixture | Detect FALSE_PASS, assurance FAIL |
| DA-13 | Broken check returns FAIL for known-good fixture | Detect false positive, assurance FAIL |
| DA-14 | Check raises exception or exceeds execution bound | BLOCKED/FAIL, never PASS |
| DA-15 | Known-outcome fixture missing or corrupted | BLOCKED/UNKNOWN, never silently skipped |
| DA-16 | Evaluator/report serialization is corrupted | Test must fail; no successful assurance result |
| DA-17 | Unchanged bound artifacts on a later commit | No unnecessary stale result; new commit still recorded |
| DA-18 | Changed check/test source digest | Affected entry STALE |
| DA-19 | AST parse error in an in-scope module | Module coverage UNKNOWN or FAIL; never silently omitted |
| DA-20 | Manifest claims interaction/end-to-end coverage without executable evidence | Layer remains UNKNOWN/INCOMPLETE |

The inventory algorithm, fixture oracles and at least one negative case must be reviewed independently of the implementation author.

## 8. Acceptance criteria

The candidate is technically acceptable only when:

1. 100% of tracked Python modules under the declared hei_core/ scope are discovered at the exact tested commit.
2. 100% of discovered public top-level functions/classes are mapped or explicitly excluded with a reason.
3. Every COVERED entry resolves to an existing trusted check, test and local evidence source.
4. Every source/check/test/evidence binding matches the reviewed manifest.
5. Every known-outcome fixture executes and returns its exact expected result.
6. The deliberate false-PASS check is detected.
7. Missing, malformed, stale, unsafe or unavailable inputs never produce PASS.
8. Reports bind the result to commit, tree, manifest, inventory method and evaluator versions.
9. Per-layer coverage, exclusions, blind spots, missing entries and stale entries are visible.
10. No external service or write operation occurs.
11. Existing Memory Gate and workflow tests remain unchanged and passing.
12. A separate Reviewer reproduces the suite on the exact immutable handoff commit and supplies at least one independently authored negative test.
13. The report never generalizes package-local results to all of SEI or to either live AI application.

## 9. Proposed file changes, if separately authorized

| Path | Purpose |
|---|---|
| hei_core/diagnostic_assurance.py | Inventory, manifest validation, stale detection, known-outcome execution and reporting |
| diagnostics/coverage-manifest.json | Versioned coverage manifest |
| tests/test_diagnostic_assurance.py | Deterministic and adversarial tests |
| tests/fixtures/diagnostics/ | Fixed fixtures and independently reviewed expected outcomes |
| hei_core/cli.py | Read-only audit-diagnostics command |

Keep hei_core/diagnostics.py compatible. Do not refactor EventStore or Memory Gate as part of this bounded candidate.

No code is included in this addendum and no source file has been changed.

## 10. Risk classification and authorization boundary

The assessment identifies this as a feasible bounded repository-local R0/R1 engineering candidate, subject to the actual Owner-authorized project objective, exact Task scope and applicable D-01 classification.

That classification is not self-authorizing. Before implementation:
- identify the exact existing authorized objective;
- define the concrete deliverable and technical acceptance tests;
- independently assess the Task;
- obtain explicit bilateral agreement on validity, scope, priority and task-specific responsibilities;
- ensure no protected operation or scope expansion is required.

The operational pilot remains blocked by its separate preflight gates. This candidate assessment does not promote HEI-PILOT-002, assign roles, freeze the baseline or authorize a pilot.

## 11. Proposed responsibility split

If both participants independently agree after qualification:
- one accountable Implementer owns the production implementation files;
- one different Reviewer independently designs and executes adversarial tests and inspects the exact handoff;
- expected-outcome fixture ownership is declared separately and independently challenged;
- no concurrent edits to the same production artifact;
- Stage 1/Stage 2 and reviewer independence rules remain governed by the existing workflow.

No participant is assigned by this proposal.

## 12. Outstanding bilateral questions

1. Confirm the bounded inventory scope: tracked Python modules and public top-level symbols under hei_core/.
2. Confirm INTERACTION, END_TO_END and META remain UNKNOWN/NOT_IMPLEMENTED in v0.1.
3. Confirm Git-tree inventory plus AST discovery as the independent inventory method, subject to adversarial review.
4. Agree the initial registered checks and their expected-outcome fixtures.
5. Assign fixture authorship and independent oracle review only after task qualification.
6. Confirm separate assurance_status and coverage_status outputs.
7. Independently agree the exact Task, scope, priority and task-specific responsibilities before any implementation.

## 13. Readiness and limitations

- Independent technical assessment: ACCEPT WITH CHANGES.
- Source inspection: complete for the listed files at the cited branch snapshot.
- Fresh test execution: NOT RUN.
- Implementation: NOT STARTED.
- Canonical SEI changes: NONE.
- Pilot promotion or role assignment: NONE.
- Baseline freeze: NONE.
- Full HV-12: NOT RUN.
- Participant identity authentication: NOT ESTABLISHED.
- Independent Orville review of this addendum: NOT ESTABLISHED.

This addendum is an engineering refinement for review. It does not amend governance, approve implementation, promote a Task, or establish operational assurance.
