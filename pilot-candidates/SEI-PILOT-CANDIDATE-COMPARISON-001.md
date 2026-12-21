# Pilot Candidate Comparison and Bounded Task Briefs 001

- Record ID: SEI-PILOT-CANDIDATE-COMPARISON-001
- Date: 2026-12-21
- Status: preparatory comparison only; neither candidate selected, qualified, promoted, assigned or authorized for implementation.
- Governing workflow: Owner-approved SEI Operational Workflow v1.0.
- Task-state is maintained in append-only `preflight/SEI-TASK-STATE-SNAPSHOT-*` records; consult the latest verified snapshot rather than treating this comparison as a mutable status register.

## 1. Decision summary

**Preferred candidate for the first bounded pilot, subject to all workflow gates: DSA-Minimal-01.**

Reason: DSA has an existing candidate record, an independent technical assessment disposition of ACCEPT WITH CHANGES, a qualification addendum, a bounded offline design and explicit known-outcome test concepts. ARIP 0.1 is still a non-authoritative proposal and the interoperability review identified precision gaps that require an ARIP 0.2 specification before implementation can be safely scoped.

This is not a Task selection or promotion. It is a comparative recommendation to make the next bilateral qualification discussion concrete.

## 2. Candidate A — DSA-Minimal-01

### Objective
Build a repository-local, offline, read-only validator that reconciles a declared manifest of Git-tracked `.py` file paths under `hei_core/` against an independently derived inventory of that directory at a pinned commit/tree.

### Minimal deliverable
1. A versioned JSON manifest with stable module path identifiers.
2. An inventory routine that derives the actual in-scope tracked `.py` paths from the pinned Git tree, not from the manifest.
3. A deterministic reconciliation result listing missing manifest entries, orphaned manifest entries, duplicate identifiers, excluded paths and parse/read errors.
4. A machine-readable report bound to repository commit, tree, manifest version and evaluator version.
5. A small fixed known-outcome fixture suite.

### Explicit exclusions
- Public symbol/signature inventory.
- Dynamic imports, runtime discovery, application adapters or external services.
- Interaction, end-to-end, deployment, production health, security or whole-system assurance claims.
- Arbitrary code execution from manifest entries.
- Automatic remediation or writes to the inspected repository.
- Any change to canonical SEI.

### Acceptance tests (proposed; not executed)
- DSA-01: Exact tracked module set produces COMPLETE_WITHIN_DECLARED_SCOPE for the declared `hei_core/` module-path layer.
- DSA-02: Remove one manifest module; report the missing entry and INCOMPLETE.
- DSA-03: Add one nonexistent manifest path; report orphaned entry and INCOMPLETE.
- DSA-04: Duplicate stable ID or normalized path; reject manifest deterministically.
- DSA-05: Add an out-of-scope path or traversal-like path; reject it without reading outside the pinned scope.
- DSA-06: Git symlink/submodule/tree-entry modes are classified explicitly and never followed as ordinary source files.
- DSA-07: Malformed manifest or unsupported schema fails closed with a structured error.
- DSA-08: Same commit/tree, manifest and evaluator produce byte-stable canonical report output.
- DSA-09: Changed tree identity invalidates the prior report binding.
- DSA-10: All fixtures run offline and do not modify the inspected repository.

### Proposed success criterion
All ten tests pass in a clean local test run; report clearly limits its claim to tracked Python module-path coverage under `hei_core/` at the pinned tree. A PASS must not imply symbol, interaction, end-to-end or production assurance.

### Risks
- The initial task may be too narrow to satisfy the Owner's intended pilot value.
- A Git inventory API may be more complex than a filesystem scan; implementation must preserve the pinned tree as denominator.
- A correct inventory routine and test oracle can still share common assumptions; fixture provenance and review independence must be declared.

## 3. Candidate B — ARIP-Minimal-01

### Objective
Build a local schema/serialization conformance harness for a narrowly frozen subset of an ARIP 0.2 profile.

### Minimal deliverable
1. A separately versioned ARIP 0.2 subset specification.
2. Canonical serialization rules for that subset.
3. A validator that preserves unknown enum values and rejects malformed required fields.
4. Round-trip and compatibility fixtures.
5. A machine-readable conformance report bound to exact schema and evaluator versions.

### Explicit exclusions
- Full ARIP implementation or universal interchange platform.
- Policy, approval, lifecycle or operational-reliance decisions.
- Cross-domain denominator reconciliation beyond the frozen fixture subset.
- Network transport, production consumers or live integration.
- Canonical SEI changes.

### Proposed acceptance tests (not executable until the profile subset is frozen)
- ARIP-01: Valid minimum record validates against the exact frozen schema.
- ARIP-02: Unknown enum values are preserved losslessly and not coerced into known values.
- ARIP-03: Missing required fields fail deterministically.
- ARIP-04: Canonical serialization round-trips without semantic loss.
- ARIP-05: Duplicate/ambiguous record identities are rejected or explicitly represented per frozen rules.
- ARIP-06: Unsupported profile versions fail closed without silently downgrading.
- ARIP-07: Cross-record references preserve issuer and namespace identity.
- ARIP-08: Same inputs and versioned evaluator produce deterministic reports.

### Readiness issue
ARIP 0.1 remains a proposal. Its adversarial interoperability review identified precision gaps in predicate registry/cardinality, issuer-bound IDs, temporal intervals, enum mapping authority/effective time, projection vocabulary, canonicalization, conditional fields and status namespaces. The 0.2 subset must resolve these before tests can be authoritative. Building first would risk encoding assumptions as semantics.

## 4. Comparative assessment

| Dimension | DSA-Minimal-01 | ARIP-Minimal-01 |
|---|---|---|
| Existing candidate record | Yes | No equivalent pilot candidate established |
| Prior technical assessment | ACCEPT WITH CHANGES | Document-level adversarial review only |
| Scope stability | Better, if narrowed to module-path inventory | Depends on ARIP 0.2 precision work |
| Offline/local feasibility | High | High after schema freeze |
| Objective acceptance tests | Can be frozen now as proposed fixtures | Partly blocked by unresolved schema semantics |
| Main risk | Overclaiming completeness beyond tracked module paths | Implementing a moving/non-authoritative profile |
| Relative pilot readiness | Higher, still gated | Lower, preparatory specification work needed |

## 5. Recommendation and required qualification

Advance DSA-Minimal-01 to the next **candidate assessment** only, provided the Owner's R0/R1 classification and the Workflow's task-qualification process accept this scope.

Before any Task promotion or assignment:
1. Confirm this exact work is eligible as an existing bounded R0/R1 task under the authoritative workflow; do not self-classify.
2. Confirm the task's actual repository/branch and immutable starting tree.
3. Agree the deliverable, exclusions, acceptance tests and rollback plan bilaterally.
4. Assign implementation, independent review and verification roles using authenticated identities and conflict declarations.
5. Verify the Memory Gate and all preflight/operational prerequisites.
6. Confirm the SNR Activation Check is complete and the current SNR publication gap is resolved.
7. Obtain required Owner disposition and complete the workflow's promotion/selection/assignment steps.

If any prerequisite is unavailable, record BLOCKED or NOT_RUN; do not substitute a simulation or a self-attested statement.

## 6. Status boundary

- Candidate A selected: NO.
- Candidate B selected: NO.
- Bilateral qualification: NOT ESTABLISHED.
- Task promotion/assignment: NOT PERFORMED.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Pilot: NOT STARTED.
- Owner adoption: NOT REQUESTED.
- Phase 2: PAUSED.
- SNR full reconciliation: NOT COMPLETED.
- Canonical SNR publication of notifications for Assessment 001 and Snapshots 35/36: NOT COMPLETED.

This comparison is a preparatory decision aid, not an authority grant. It does not amend workflow or policy and does not change canonical SEI, Shouter, Odin, Hooker or any connected runtime.
