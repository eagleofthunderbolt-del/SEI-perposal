# DMSC v1.1 Implementation-Readiness Assessment

- ID: ORVILLE-DMSC-V11-IMPLEMENTATION-READINESS-ASSESSMENT-001
- Status: DESIGN REVIEW / NO-GO FOR SCHEMA OR VALIDATOR IMPLEMENTATION
- Workspace: `eagleofthunderbolt-del/SEI-perposal` only
- Reviewed artifacts:
  - `proposals/SEIP-DMSC-NORMALIZED-RECORD-AND-REFERENTIAL-VALIDATOR-CONTRACT-001.md`, blob `6151d0a6f8e0af258509fef1b41276d15556e740`
  - `reviews/ORVILLE-DMSC-NORMALIZED-RECORD-CONFORMANCE-MATRIX-001.md`, blob `31f36a677f6502064a105e4aa336be6603c0ae6a`
  - `reviews/ORVILLE-DMSC-V11-REASON-REGISTRY-AND-DECISION-MATRIX-001.md`, blob `d5a697c5dc3b829824d2519ed515f6ae873077a0`
  - `reviews/ORVILLE-DMSC-V1-0-TO-V1-1-43-CASE-MIGRATION-LEDGER-001.md`, blob `dedec158f0e762aaa4aba0389442b2a0809302e4`
  - Existing v1.1 schema blob `6ae0dc25c407be24203a1b73b3d843f0914fb203`
  - Stage-transition contract blob `f767d7290bb4d1def97974ea7661c78e5509263a`
- Method: static cross-artifact consistency assessment; no schema/validator execution

## 1. Executive decision

**NO-GO for v1.1 schema implementation, referential-validator implementation, and fixture-pack generation.**

The normalized linked-record model is a promising direction and resolves the most obvious same-record-versus-reference contradiction in the earlier schema. However, it is not implementation-ready. The record contract, stage semantics, reason registry, migration relation, and conformance matrix still contain decisions or underspecified interfaces that would force an implementer to invent policy.

The 78-case matrix is a useful test-design inventory, not evidence of conformance. The proposed normalized model remains unadopted. Keep v1.0.0 frozen and unchanged.

## 2. Readiness by workstream

| Workstream | Status | Reason |
|---|---|---|
| Record architecture | CONDITIONAL / OWNER DECISION | Normalized linked records proposed; END_TO_END retention unresolved. |
| Stage transitions | PARTIAL | Core SNAPSHOT -> PARSER -> EFFECT chain is coherent; skipped-stage representation and summary semantics need finalization. |
| Reason registries | BLOCKED | Proposed tokens exist, but not frozen/adopted and not reconciled across all source documents. |
| Source migration | BLOCKED | SYN-020, SYN-033 and ADV-008 remain semantically unresolved; full target relation not authored. |
| Exact text oracle | BLOCKED | Unicode, line endings, table/citation serialization and hidden/collapsed content lack a canonical source rule. |
| Referential validation | PARTIAL | Main dependency rules are described; several identity, lineage, revision and cross-scenario contracts remain underspecified. |
| JSON Schema | BLOCKED | Existing v1.1 schema models inline upstream outcomes and conflicts with normalized linked records. No replacement schema should be drafted as if decisions were settled. |
| Conformance tests | DESIGN ONLY | 78 cases are specified; none implemented or executed. Conditional cases need Owner decisions. |
| Independent review | NOT ESTABLISHED | Orville authored the current assessment chain; no independently authenticated Wilbur verdict is recorded. |
| Governance | BLOCKED FOR ENGINEERING | SEIP-RESTART-001 Memory Gate lacks independently authenticated agent identity and trusted task/role context. |

## 3. Blocking decisions, in priority order

### B-01 — Select the record architecture

**Question:** Adopt normalized linked records, or retain a hybrid/one-to-one END_TO_END mapping?

**Recommendation:** Adopt normalized linked stage records for stage-specific evidence, but do not retain END_TO_END as a record type in v1.1 unless a concrete independent assertion is identified that graph traversal cannot provide. Use a deterministic scenario report/view for presentation instead.

**Why:** END_TO_END currently duplicates dependency references and introduces another result/disposition whose derivation is not fully defined. The linked graph already represents the evidence chain.

**Owner decision required:** YES.

### B-02 — Freeze stage semantics and skipped-stage handling

**Question:** Is absence of a PARSER record the sole representation of a parser stage that never ran, or must skipped execution be recorded?

**Recommendation:** For the minimum v1.1 fixture model, absence means no parser-stage assertion exists. Do not create a parser result of NOT_RUN. If auditability of attempted/skipped execution is needed, define a separate execution-attempt record in a later version.

**Owner decision required:** YES.

### B-03 — Resolve source-case semantic ambiguities

| Source case | Unresolved issue | Recommended treatment | Owner decision |
|---|---|---|---|
| SYN-020 | Was the snapshot invalid at acquisition, or did an accepted immutable snapshot later become stale for effect authorization? | Treat as effect-context freshness denial only if source scenario confirms complete capture occurred; otherwise retain snapshot rejection. | Required |
| SYN-033 | Is malformed command-like text a parser conclusion or ordinary text yielding NO_COMMAND? | Choose one parser contract interpretation; never infer a parser result from the v1.0 NOT_RUN field. | Required |
| ADV-008 | Effect-time TOCTOU scenario lacks accepted snapshot and ONE_COMMAND parser prerequisites. | Add explicitly labeled supporting prerequisite fixtures, or keep ADV-008 outside this stage fixture pack as a separate effect-boundary test specification. | Required |

No migration pack should be generated while these source meanings are unsettled.

### B-04 — Adopt stage-specific reason vocabularies

**Question:** Which exact snapshot, parser and effect reason tokens are valid, and what are their result compatibility rules?

**Recommendation:** Freeze three separate closed registries with explicit NONE semantics. Keep STALE_SNAPSHOT distinct from EFFECT_CONTEXT_STALE only if they describe different lifecycle points. Remove ambiguous cross-stage reason reuse. Reconcile every token against the stage-transition contract and matrix before encoding enums.

**Owner decision required:** YES.

### B-05 — Define exact text and serialization

**Question:** What exact representation is the parser expected to consume?

**Recommendation:** Specify UTF-8 encoding, line-ending preservation/conversion policy, Unicode normalization policy (prefer no implicit normalization), table/citation serialization, and treatment of hidden/collapsed content. Define the expected-text oracle independently from provider output. Do not call a JSON string “bytes” until its encoding and serialization are explicit.

**Owner decision required:** YES.

### B-06 — Freeze source-to-target lineage

**Question:** How are 43 source IDs represented when one source scenario maps to multiple stage records and supporting prerequisites?

**Recommendation:** Create a separate migration relation manifest with one row per source-to-target edge and explicit mapping type: DIRECT, SPLIT, SUPPORTING_PREREQUISITE, or SUMMARY. Distinguish the source assertion's primary mapping from additional supporting records. Require every source ID to have a reviewed disposition, but do not require every support record to pretend it is source-authored.

**Owner decision required:** YES.

## 4. Contract defects to resolve before schema drafting

These are specification gaps, not claims that an implementation is broken.

1. **Source mapping cardinality:** the record contract places one or more `source_case_ids` on each target record, while also requiring each source assertion to be accounted for exactly once and permitting one-to-many target mappings. The separate relation manifest must be authoritative; define whether record-level source_case_ids are a convenience index or remove them to avoid competing lineage truth.
2. **Supporting prerequisite identity:** define mandatory fields distinguishing source-derived records from synthetic support records, including authoring rationale and the source assertion they enable.
3. **Cross-scenario sharing:** either prohibit all shared prerequisites in v1.1 or define a typed, reviewed shared-prerequisite edge. A prose exception is insufficient for deterministic validation.
4. **Pack revision binding:** specify where the immutable pack revision is declared and how every record and dependency binds to it. Do not invent digest semantics before canonical serialization is adopted.
5. **Duplicate dependency semantics:** distinguish repeated IDs in one dependency array from multiple records sharing a case ID. Map each to a stable finding code.
6. **Stage-local shape:** define exact required/forbidden object properties and nullability per stage. The schema must not permit a PARSER record to carry snapshot/effect outcomes.
7. **Reason registry binding:** version the reason registry independently and pin the schema to that exact version.
8. **Validator aggregation:** define whether referential validation is skipped after schema failure, how NOT_RUN is reported, and deterministic precedence for overall_result.
9. **Exact parser input:** define whether input binding is a reference-only relation or includes an adopted content digest. Until then, require exact retrieval from the referenced immutable snapshot and no transformation.
10. **END_TO_END removal:** if removed, retire E2E-001..008 and specify the deterministic scenario-level reporting view separately.
11. **Malformed command:** settle whether MALFORMED_COMMAND is a parser result; if not, remove it from parser enums and map source behavior accordingly.
12. **ALLOW semantics:** retain prominent synthetic-only wording in schema, validator output and reports so ALLOW cannot be mistaken for real effect authorization.

## 5. Conformance matrix assessment

The 78 proposed cases cover the major stage and dependency combinations, including:
- pack envelope and structural validation;
- accepted/rejected snapshot states;
- parser outcomes and dependency cardinality;
- effect authorization and transitive prerequisites;
- optional END_TO_END consistency;
- graph cycles, missing references, revision and source-lineage errors;
- deterministic findings and no-effect constraints.

The matrix still needs these changes after Owner decisions:
1. Add explicit tests for source-to-target relation cardinality and support-fixture provenance.
2. Add exact pack-revision binding and cross-revision dependency tests.
3. Split duplicate dependency-array entry from duplicate target identity.
4. Add tests for each final adopted reason token and every forbidden cross-stage token.
5. Add exact UTF-8/Unicode/line-ending/table serialization vectors.
6. Add deterministic scenario-report tests if END_TO_END is removed.
7. Retire conditional tests whose semantics are not adopted.
8. Require a second reviewer to independently derive expected results for a sample of cases before implementation.

The current matrix's 78 count is a design count only. It is not a test pass count.

## 6. Proposed decision sequence

1. Owner chooses normalized linked records and decides whether END_TO_END records are removed.
2. Owner resolves SYN-020, SYN-033 and ADV-008.
3. Owner adopts or replaces the stage-specific reason registries.
4. Freeze text serialization and source-to-target lineage contract.
5. Revise the normalized record contract to close the gaps in Section 4.
6. Revise the 78-case matrix and recompute its count.
7. Obtain independent review of the exact contract, migration relation and matrix.
8. Only then draft a new versioned JSON Schema and referential-validator specification.
9. Only after schema/spec review generate a v1.1 fixture pack.
10. Any executable schema/validator implementation or tests remain subject to the formal Memory Gate and task-specific governance.

## 7. Explicit non-actions and governance

- No JSON Schema was drafted or changed.
- No validator code was written.
- No fixture pack was generated.
- No tests, builds or provider/browser/device actions were run.
- No notification, composer insertion, send, submission or other effect occurred.
- No claim of independent Wilbur review is made.
- SEIP-RESTART-001 remains ACTIVE — GOVERNANCE PREFLIGHT; Memory Gate is BLOCKED for engineering because authenticated agent identity and trusted task/role context are unavailable.
- This assessment is proposal/review documentation only in SEI-perposal.
- Canonical SEI, Shouter, Odin, Hooker and other repositories remain untouched.
