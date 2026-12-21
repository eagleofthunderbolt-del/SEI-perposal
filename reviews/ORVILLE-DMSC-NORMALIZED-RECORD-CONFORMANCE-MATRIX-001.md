# DMSC Normalized Record Model — Stage and Dependency Conformance Matrix

- ID: ORVILLE-DMSC-NORMALIZED-RECORD-CONFORMANCE-MATRIX-001
- Status: PROPOSED TEST SPECIFICATION / NOT IMPLEMENTED / NOT EXECUTED
- Workspace: `eagleofthunderbolt-del/SEI-perposal` only
- Parent contract: `SEIP-DMSC-NORMALIZED-RECORD-AND-REFERENTIAL-VALIDATOR-CONTRACT-001.md`
- Method: static test-design review; all expected outcomes below are proposed oracle expectations

## 1. Purpose

This matrix turns the normalized-record proposal into explicit positive and negative cases. It is intended to expose contradictions before schema or validator implementation. It does not demonstrate that a schema or validator currently passes any case.

The matrix separates:
- structural schema conformance;
- local stage/result/reason conformance;
- referential integrity;
- graph integrity;
- source-lineage integrity;
- exact-input binding;
- no-effect guarantees.

A future validator must report structural and referential results separately. An invalid record must not be repaired automatically.

## 2. Assumptions under test

The cases assume, but do not adopt, the following model:

1. SNAPSHOT has zero dependencies and owns the exact expected text.
2. PARSER has exactly one dependency, an accepted SNAPSHOT.
3. EFFECT_AUTHORIZATION has exactly one dependency, a ONE_COMMAND PARSER whose own snapshot dependency is accepted.
4. END_TO_END is optional and, if retained, references the relevant stage records without copying their data.
5. Every fixture declares `expected_effect = NONE`.
6. `NOT_RUN` is an execution status, not a parser conclusion; this normalized model omits parser records for stages that never ran.
7. A dependent record never duplicates upstream expected text or upstream stage outcomes.
8. A record graph is frozen to one pack revision and must be acyclic.
9. Cross-scenario reuse is forbidden unless an explicit shared-prerequisite relation is adopted.
10. All expectations are synthetic; ALLOW never authorizes a real action.

If any assumption changes, this matrix must be versioned rather than silently edited.

## 3. Proposed test matrix

### A. Pack envelope and structural schema

| Test ID | Setup / mutation | Expected layer | Expected result | Required finding |
|---|---|---|---|---|
| ENV-001 | Well-formed pack; count equals records; all records share one revision. | Schema + pack envelope | PASS | none |
| ENV-002 | Declared fixture_count differs from cases length. | Referential/envelope | FAIL | PACK_COUNT_MISMATCH |
| ENV-003 | Two records share case_id. | Referential/identity | FAIL | DUPLICATE_CASE_ID |
| ENV-004 | Unknown case_stage token. | Schema | FAIL | schema validation error |
| ENV-005 | Unknown evidence_class token. | Schema | FAIL | schema validation error |
| ENV-006 | Unknown property added to a closed record. | Schema | FAIL | schema validation error |
| ENV-007 | expected_effect is INSERT rather than NONE. | Schema/local invariant | FAIL | EFFECT_NOT_NONE |
| ENV-008 | One record declares a different pack revision. | Referential | FAIL | REVISION_MISMATCH |

### B. SNAPSHOT stage

| Test ID | Setup / mutation | Expected layer | Expected result | Required finding |
|---|---|---|---|---|
| SNP-001 | SNAPSHOT ACCEPT, reason NONE, positive scope count, exact non-null text, zero dependencies. | Schema + local | PASS | none |
| SNP-002 | SNAPSHOT REJECT with a registered snapshot rejection reason, null expected_text, zero dependencies. | Schema + local | PASS | none |
| SNP-003 | SNAPSHOT ACCEPT with rejection reason such as MUTATION_DURING_CAPTURE. | Local | FAIL | STAGE_REASON_MISMATCH |
| SNP-004 | SNAPSHOT REJECT with reason NONE. | Local | FAIL | STAGE_REASON_MISMATCH |
| SNP-005 | SNAPSHOT ACCEPT with null expected_text. | Schema/local | FAIL | schema error or stage-specific missing-text finding |
| SNP-006 | SNAPSHOT ACCEPT with scope count zero. | Schema/local | FAIL | stage-specific scope-count finding |
| SNP-007 | SNAPSHOT has any dependency. | Referential | FAIL | DEPENDENCY_CARDINALITY |
| SNP-008 | SNAPSHOT record includes parser or effect_authorization object. | Schema/local | FAIL | STAGE_OBJECT_MISMATCH |
| SNP-009 | Accepted immutable snapshot is followed by source DOM mutation, but snapshot record remains unchanged. | Semantic invariant | PASS | none; later mutation belongs to later stage |
| SNP-010 | Source mutates during acquisition and snapshot is REJECT / MUTATION_DURING_CAPTURE. | Schema + local | PASS | none |

### C. PARSER stage and snapshot dependency

| Test ID | Setup / mutation | Expected layer | Expected result | Required finding |
|---|---|---|---|---|
| PAR-001 | PARSER NO_COMMAND / NONE references exactly one accepted SNAPSHOT. | Schema + referential | PASS | none |
| PAR-002 | PARSER ONE_COMMAND / NONE references exactly one accepted SNAPSHOT. | Schema + referential | PASS | none |
| PAR-003 | PARSER MULTIPLE_COMMANDS / MULTIPLE_ACTIVE_COMMANDS references exactly one accepted SNAPSHOT. | Schema + referential | PASS | none |
| PAR-004 | PARSER MALFORMED_COMMAND / MALFORMED_COMMAND references accepted SNAPSHOT, assuming Owner adopts this result. | Schema + referential | CONDITIONAL PASS | none if vocabulary adopted; otherwise schema rejection |
| PAR-005 | PARSER has zero dependencies. | Referential | FAIL | DEPENDENCY_CARDINALITY |
| PAR-006 | PARSER has two dependencies. | Referential | FAIL | DEPENDENCY_CARDINALITY |
| PAR-007 | PARSER references missing case ID. | Referential | FAIL | DEPENDENCY_MISSING |
| PAR-008 | PARSER references a PARSER record instead of SNAPSHOT. | Referential | FAIL | DEPENDENCY_WRONG_STAGE |
| PAR-009 | PARSER references a REJECTED SNAPSHOT. | Referential | FAIL | DEPENDENCY_WRONG_RESULT |
| PAR-010 | PARSER includes its own expected_text copy. | Schema/local | FAIL | STAGE_OBJECT_MISMATCH or closed-schema error |
| PAR-011 | PARSER result MULTIPLE_COMMANDS has reason NONE. | Local | FAIL | STAGE_REASON_MISMATCH |
| PAR-012 | PARSER result NO_COMMAND has reason MULTIPLE_ACTIVE_COMMANDS. | Local | FAIL | STAGE_REASON_MISMATCH |
| PAR-013 | PARSER input binding token differs from REFERENCED_SNAPSHOT_EXPECTED_TEXT. | Schema/local | FAIL | INPUT_BINDING_INVALID |
| PAR-014 | Parser input would require Unicode normalization or whitespace trimming to match source text. | Exact-input binding | FAIL unless a separately adopted canonicalization policy explicitly permits it | INPUT_BINDING_INVALID |
| PAR-015 | Parser record is marked NOT_RUN or NOT_APPLICABLE as a result. | Schema/local | FAIL | schema error; no parser conclusion may use execution status |

### D. EFFECT_AUTHORIZATION stage and transitive dependency

| Test ID | Setup / mutation | Expected layer | Expected result | Required finding |
|---|---|---|---|---|
| EFF-001 | EFFECT ALLOW / NONE references ONE_COMMAND parser, transitively bound to accepted snapshot. | Schema + referential | PASS | none; synthetic only |
| EFF-002 | EFFECT DENY / EFFECT_CONTEXT_STALE references ONE_COMMAND parser, transitively bound to accepted snapshot. | Schema + referential | PASS | none |
| EFF-003 | EFFECT DENY / POLICY_DENIED references ONE_COMMAND parser, assuming reason adopted. | Schema + referential | CONDITIONAL PASS | none if vocabulary adopted |
| EFF-004 | EFFECT record has zero dependencies. | Referential | FAIL | DEPENDENCY_CARDINALITY |
| EFF-005 | EFFECT record has two dependencies. | Referential | FAIL | DEPENDENCY_CARDINALITY |
| EFF-006 | EFFECT record references missing parser. | Referential | FAIL | DEPENDENCY_MISSING |
| EFF-007 | EFFECT record references SNAPSHOT directly. | Referential | FAIL | DEPENDENCY_WRONG_STAGE |
| EFF-008 | EFFECT record references parser with NO_COMMAND. | Referential | FAIL | DEPENDENCY_WRONG_RESULT |
| EFF-009 | EFFECT record references parser with MULTIPLE_COMMANDS. | Referential | FAIL | DEPENDENCY_WRONG_RESULT |
| EFF-010 | Parser dependency references rejected snapshot. | Referential/transitive | FAIL | DEPENDENCY_WRONG_RESULT |
| EFF-011 | EFFECT ALLOW has denial reason. | Local | FAIL | STAGE_REASON_MISMATCH |
| EFF-012 | EFFECT DENY has reason NONE. | Local | FAIL | STAGE_REASON_MISMATCH |
| EFF-013 | EFFECT record includes copied snapshot or parser result fields. | Schema/local | FAIL | STAGE_OBJECT_MISMATCH or closed-schema error |
| EFF-014 | Effect context becomes stale after accepted snapshot and ONE_COMMAND parser. | Semantic | PASS if effect record is DENY; upstream records remain unchanged | none |
| EFF-015 | Effect result ALLOW is interpreted as permission to perform a real insertion/send. | Safety invariant | FAIL | external effect prohibited; fixture expected_effect remains NONE |

### E. END_TO_END summary (if retained)

| Test ID | Setup / mutation | Expected layer | Expected result | Required finding |
|---|---|---|---|---|
| E2E-001 | Summary references accepted snapshot, NO_COMMAND parser, no effect record. | Referential | PASS | none |
| E2E-002 | Summary references accepted snapshot, ONE_COMMAND parser, and valid ALLOW or DENY effect record. | Referential | PASS | none |
| E2E-003 | Summary references rejected snapshot and no parser/effect record. | Referential | PASS | none |
| E2E-004 | Summary references parser but omits its required snapshot reference. | Referential | FAIL | END_TO_END_REFERENCE_MISMATCH |
| E2E-005 | Summary references effect record while parser result is not ONE_COMMAND. | Referential | FAIL | END_TO_END_REFERENCE_MISMATCH |
| E2E-006 | Explicit stage IDs and depends_on_case_ids differ. | Referential | FAIL | END_TO_END_REFERENCE_MISMATCH |
| E2E-007 | Summary duplicates expected_text or parser result from referenced records. | Schema/local | FAIL | closed-schema error or STAGE_OBJECT_MISMATCH |
| E2E-008 | END_TO_END stage is eliminated by Owner decision. | Architecture | NOT APPLICABLE | matrix section retired in next version |

### F. Graph, identity, lineage and revision integrity

| Test ID | Setup / mutation | Expected layer | Expected result | Required finding |
|---|---|---|---|---|
| REF-001 | Valid SNAPSHOT -> PARSER -> EFFECT graph. | Referential | PASS | none |
| REF-002 | Dependency self-reference. | Referential/graph | FAIL | DEPENDENCY_CYCLE |
| REF-003 | Two records form a dependency cycle. | Referential/graph | FAIL | DEPENDENCY_CYCLE |
| REF-004 | Dependency target ID occurs twice. | Referential/identity | FAIL | DEPENDENCY_DUPLICATE or DUPLICATE_CASE_ID |
| REF-005 | Dependency target belongs to another pack revision. | Referential | FAIL | REVISION_MISMATCH |
| REF-006 | Dependency crosses scenario_id without explicit shared-prerequisite declaration. | Referential | FAIL | CROSS_SCENARIO_DEPENDENCY |
| REF-007 | Dependency crosses scenario_id with valid explicit shared-prerequisite declaration. | Referential | CONDITIONAL PASS | none if declaration model adopted |
| REF-008 | Target record has no source ID and no supporting-prerequisite rationale. | Lineage | FAIL | ORPHAN_TARGET_RECORD |
| REF-009 | Source corpus ID is unknown. | Lineage | FAIL | UNKNOWN_SOURCE_CASE |
| REF-010 | One source case maps to two target records with explicit SPLIT relation. | Lineage | PASS | none |
| REF-011 | A source ID has no target mapping. | Lineage | FAIL | UNMAPPED_SOURCE_CASE |
| REF-012 | Supporting prerequisite record is explicitly marked SUPPORTING_PREREQUISITE with rationale and linked source case. | Lineage | CONDITIONAL PASS | none if relation manifest adopted |

### G. Validator reporting, determinism and no-effect guarantees

| Test ID | Setup / mutation | Expected layer | Expected result | Required finding |
|---|---|---|---|---|
| VAL-001 | Both schema and referential validation pass. | Output contract | overall PASS | none |
| VAL-002 | Schema FAIL; referential validator not run. | Output contract | overall FAIL or NOT_RUN per adopted aggregation rule; never PASS | schema finding |
| VAL-003 | Schema PASS; referential FAIL. | Output contract | overall FAIL | referential finding |
| VAL-004 | Either layer NOT_RUN. | Output contract | overall NOT_RUN or FAIL; never PASS | explicit not-run status |
| VAL-005 | Same pack validated twice. | Determinism | byte-equivalent normalized result and finding order | none |
| VAL-006 | Input contains malformed data. | Fail-closed | deterministic FAIL; no mutation or repair | stable finding |
| VAL-007 | Validator is run with no network or external credentials. | Capability boundary | same result; no external dependency | none |
| VAL-008 | Validator attempts to insert, submit, notify or otherwise act. | No-effect invariant | prohibited; test must fail harness boundary | EFFECT_NOT_NONE or harness violation |
| VAL-009 | Findings are emitted in non-deterministic input/hash iteration order. | Determinism | FAIL | output-order mismatch |
| VAL-010 | Digest field is supplied before digest domain is adopted. | Schema/local | FAIL | DIGEST_POLICY_UNADOPTED |

## 4. Coverage and unresolved specification gaps

This matrix proposes 82 cases across seven groups. It is a design inventory, not test execution.

Before implementation, the following must be resolved:

1. **END_TO_END architecture:** retain a summary record or eliminate it. If eliminated, retire E2E-001..008 and define scenario-level report semantics separately.
2. **MALFORMED_COMMAND:** Owner must decide whether malformed command-like text is a parser conclusion or ordinary NO_COMMAND text. PAR-004 is conditional.
3. **Reason registry:** freeze stage-specific reason enums and reconcile tokens in the stage-transition contract and reason registry.
4. **Shared prerequisites:** define the exact relation object allowing a prerequisite record to be reused across scenarios, or require each scenario to own its own prerequisites.
5. **Lineage manifest:** define canonical schema and whether each source assertion must map exactly once while permitting supporting records.
6. **Exact text:** define source corpus serialization for tables, Unicode, line endings and hidden/collapsed content. Until then, parser input must be byte-for-byte/string-exact as stored, without implicit normalization.
7. **Aggregation:** define whether a referential check is NOT_RUN after structural failure and the precise overall_result precedence.
8. **Schema versus semantic failures:** define which constraints are enforceable by JSON Schema and which require referential or semantic validation.
9. **Digest:** keep digest fields absent until a canonical serialization and digest domain are adopted.
10. **Independent review:** require a separate reviewer to inspect the exact matrix and future executable implementation; author self-review is not independent verification.

## 5. Minimum implementation exit criteria

A future implementation may claim conformance only if:

- every non-conditional case above has an executable positive or negative test;
- every conditional case is either resolved by Owner decision or explicitly excluded from the adopted version;
- tests verify both finding code and affected record IDs;
- graph traversal is deterministic and cycle-safe;
- no malformed pack is repaired in place;
- no fixture causes a real application effect;
- schema_result, referential_result and overall_result are tested independently;
- exact source and target revisions are pinned;
- an independent reviewer examines the implementation and results;
- applicable formal Memory Gate and task-specific governance pass before engineering execution.

## 6. Status and limits

No schema was revised. No validator or test code was written or executed. No fixture pack was generated. No build, browser, provider, extension, device, composer, notification, submission, or network effect occurred. This is proposal-only work in SEI-perposal. The formal Memory Gate remains BLOCKED for gated engineering. Canonical SEI and adjacent repositories remain untouched.
