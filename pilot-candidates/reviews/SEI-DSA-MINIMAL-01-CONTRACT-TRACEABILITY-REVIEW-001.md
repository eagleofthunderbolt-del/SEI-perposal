# DSA-Minimal-01 — Contract-to-Fixture Traceability and Challenge Review 001

**Record ID:** SEI-DSA-MINIMAL-01-CONTRACT-TRACEABILITY-REVIEW-001  
**Date:** 2026-12-22  
**Disposition:** AUTHOR SELF-REVIEW; CHALLENGE DRAFT; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Purpose and evidence boundary

This review compares:
- Qualification packet `SEI-PILOT-DSA-MINIMAL-01-QUALIFICATION-001.md`.
- Integrated deterministic contract `SEI-DSA-MINIMAL-01-DETERMINISTIC-CONTRACT-001.md`.
- Prior test-adequacy review and the raw Git / JSON experiment reports.

The qualification packet contains ten proposed acceptance cases. The integrated contract proposes atomic subcases. This review does not assert that a separate 35-case matrix was retrieved or reconciled; the available source records do not establish that exact matrix file/revision. No fixture execution is performed here.

## 2. Traceability matrix

| Qualification case | Contract subcases | Coverage disposition | Remaining challenge |
|---|---|---|---|
| DSA-01 exact match | DSA-01 | PARTIAL | Pin exact manifest bytes/schema and the independently enumerated six-path oracle. |
| DSA-02 missing path | DSA-02 | PARTIAL | Define whether multiple missing paths produce one aggregated FAIL or ordered per-path errors. |
| DSA-03 unexpected path | DSA-03 | PARTIAL | Define interaction with traversal/out-of-scope paths and whether validation stops before reconciliation. |
| DSA-04 duplicate ID/path | DSA-04a/b/c | EXPANDED | Stable ID syntax/uniqueness scope and precedence between duplicate identity and portability collision remain unspecified. |
| DSA-05 unsafe paths | DSA-05a/b/c/d/e/f | EXPANDED | Define byte-level grammar, slash handling, invalid UTF-8 treatment, and whether all path checks run before any tree traversal. |
| DSA-06 modes | DSA-06a/b/c/d | EXPANDED | Define whether symlink/gitlink anywhere under scope blocks, including non-Python entries, and pin exact tree traversal/error precedence. |
| DSA-07 malformed manifest | DSA-07a/b/c/d/e/f | EXPANDED | Complete JSON schema, maximum sizes/depth, BOM handling diagnostics, and exact parser error codes are not frozen. |
| DSA-08 determinism | DSA-08a/b/c | PARTIAL | Define whether semantically equivalent reordered manifests must yield identical report bytes including manifest digest/provenance fields. |
| DSA-09 source binding | DSA-09a/b/c/d | EXPANDED | Define immutable object-source API and how interruption is injected without conflating setup failure with product behavior. |
| DSA-10 offline/no-write | DSA-10a/b/c/d | PARTIAL | Define platform-specific write monitor, threat boundary, and whether read-only enforcement can detect writes attempted by privileged processes. |

**Coverage summary:** all ten parent cases have at least one proposed child mapping. This is traceability only, not evidence that the atomic fixtures exist, are correct, are frozen, or have run.

## 3. Cross-contract issues requiring resolution before freeze

### CR-01 — Raw tree parser boundary is not pinned

The contract specifies raw Git tree framing and malformed-entry rejection, but does not say whether the evaluator itself parses raw tree object bytes or delegates parsing to a pinned Git executable/library and validates the resulting records. Those are materially different implementation and assurance boundaries.

Required decision:
- **Option A:** evaluator owns a raw object parser; pin object format, framing grammar, tree comparator, and parser tests.
- **Option B:** evaluator delegates to a pinned Git implementation; record executable/library identity and version, invoke in a constrained environment, and test the adapter/error mapping. Malformed object behavior then belongs partly to the Git implementation.
- Do not combine both approaches without defining which component is authoritative.

### CR-02 — Tree enumeration completeness and object closure

The contract says independently enumerate the pinned tree, but the fixture plan does not yet define the full object-closure test: root tree, nested tree objects, referenced blobs, missing objects, wrong object types, and cycle/impossible graph handling. Git tree objects are content-addressed and a valid tree graph is acyclic in ordinary construction, but malformed or incomplete stores still need deterministic handling.

Required decision: pin the object source model (complete bare object database, immutable pack, or exported tree closure), then define exact missing-object and wrong-type behavior for every required traversal step.

### CR-03 — Scope boundary ambiguity

The reference inventory observed six Python files directly under `hei_core/` and no recursive subdirectories in that snapshot. The contract says paths beneath `hei_core/` and also says the observed rule is direct-child paths. These should not be conflated.

Required decision: v0.1 should explicitly say either:
- direct children only, with any nested directory treated as an out-of-scope/blocked structure; or
- recursive traversal, with a new independently enumerated denominator and fixtures for nested paths.

The six-file observation alone does not authorize recursive interpretation.

### CR-04 — Non-Python entries under scope

The contract says symlink/gitlink anywhere under scope blocks, but the candidate outcome is specifically tracked `.py` file paths. It is unclear whether an unrelated README, data file, symlink or gitlink under `hei_core/` should block the Python inventory or merely be classified as outside the declared population.

Required decision: define the treatment of every non-Python entry by mode and extension. If policy intentionally blocks any symlink/gitlink regardless of extension, say this is a scope safety rule, not a Python inventory mismatch.

### CR-05 — Status/error precedence

The proposed status model has ERROR for malformed tree/mode/schema, BLOCKED for unsafe scope or incomplete source, and FAIL for completed mismatches. A single input may trigger multiple classes. The draft sorts error records but does not fully define the top-level status precedence.

Required decision: define a decision table, for example:
1. deterministic evaluator/harness internal failure => ERROR;
2. invalid manifest/schema or malformed source object => ERROR;
3. incomplete/unavailable/mismatched source binding or unsafe scope => BLOCKED;
4. complete valid evaluation with conformance mismatch => FAIL;
5. complete valid match => PASS.
Confirm whether a malformed manifest prevents source enumeration or whether both independent diagnostics are collected.

### CR-06 — Manifest digest versus canonicalized semantics

DSA-08b proposes semantically equivalent reordered input. The report binds a manifest digest, but it is unclear whether the digest covers original raw manifest bytes or canonicalized semantic content. If original bytes are hashed, reordered inputs necessarily produce different provenance digests even if canonical report semantics otherwise match.

Required decision: retain both `manifest_raw_sha256` and `manifest_canonical_sha256`, or explicitly select one and weaken the byte-stability claim. The canonical report must not erase evidence of the actual submitted bytes.

### CR-07 — Determinism includes environment and failure paths

The draft excludes timestamps, absolute paths and host exception strings, but lacks a complete runtime/locale/environment contract and a deterministic treatment of resource-limit failures.

Required decision: pin interpreter/runtime and relevant library versions, locale-independent byte ordering, path separator semantics, maximum object/manifest size, recursion/depth limits, and stable resource-exhaustion outcomes. If an OS-level failure cannot be normalized, return a bounded stable code and preserve raw diagnostics outside canonical bytes.

### CR-08 — No-write oracle is not yet executable

A sentinel test is proposed, but no concrete monitor, expected event, or blind control has been specified. Read-only permissions, filesystem auditing, syscall tracing and before/after hashing prove different things.

Required decision: choose the execution platform and monitor; include a positive-control attempted write that must be observed, a negative-control clean run, and a documented blind spot. Do not claim “no writes occurred” if only final hashes are equal.

### CR-09 — Unicode policy scope and version pin

Unicode 15.1.0 was observed in Python 3.13.5, not independently selected as a normative profile. Default case-fold behavior and NFC are profile policy, not Git identity.

Required decision: choose Unicode version and define exactly which manifest/source fields are eligible for portability keys. The current rule should not case-fold every component indiscriminately without a reviewed collision policy.

### CR-10 — Scope of positive claim

`COMPLETE_WITHIN_DECLARED_SCOPE` can be misread as a broad completeness claim. The contract does qualify it, but the machine-readable schema should encode the exact scope root, selection predicate, tree identity, traversal policy and exclusions alongside the claim.

Required decision: require these fields in the report and make the human summary display the bounded scope verbatim.

## 4. Proposed review protocol for an independent assessor

1. Provide the reviewer the qualification packet, integrated contract, raw fixtures and source commit/tree.
2. Give the reviewer a clean copy of the fixture inputs **without proposer expected outcomes**.
3. Ask the reviewer to independently predict parser acceptance, DSA status, error codes, and whether the fixture is a Git validity test or an added DSA policy test.
4. Collect their signed/attributed results and environment details before revealing the proposer oracle.
5. Compare disagreements case-by-case. Resolve by pinned Git documentation/runtime evidence or an explicit Owner policy decision; do not silently edit expected outcomes.
6. Freeze exact fixture bytes, expected outputs, schema/profile versions and reviewer disposition only after reconciliation.
7. Preserve dissent and unresolved cases. Do not label self-review as independent review.

No reviewer has completed this protocol. No Orville review or authenticated second-agent contribution is claimed.

## 5. Immediate priority order

1. Resolve CR-01 through CR-06; these affect the core evaluator contract and expected outcomes.
2. Resolve CR-07 through CR-10 before freezing the matrix.
3. Produce a versioned schema and exact input/output examples.
4. Produce raw atomic fixture bytes and oracle files as separate artifacts.
5. Obtain independent blind prediction and reconciliation.
6. Only then seek Owner selection/task promotion under the active workflow.

## 6. Current state

- This is author self-review only.
- The integrated contract remains DRAFT, NOT FROZEN.
- Fixture matrix remains DRAFT, NOT FROZEN.
- Independent oracle review is NOT ESTABLISHED.
- Evaluator implementation is NOT STARTED.
- Acceptance tests are NOT RUN.
- DSA-Minimal-01 remains CANDIDATE ONLY.
- Owner selection, promotion and assignment remain NOT ESTABLISHED.
- Phase 2 remains PAUSED.
- Only SEI-Proposals was used; canonical SEI and connected runtime repositories remain untouched.
