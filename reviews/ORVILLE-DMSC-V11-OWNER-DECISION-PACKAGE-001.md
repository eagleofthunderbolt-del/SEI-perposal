# DMSC v1.1 Owner Decision-Resolution Package

- ID: ORVILLE-DMSC-V11-OWNER-DECISION-PACKAGE-001
- Status: RECOMMENDATIONS FOR OWNER ADJUDICATION / NOT ADOPTED
- Workspace: `eagleofthunderbolt-del/SEI-perposal` only
- Purpose: make the remaining DMSC v1.1 design choices explicit, bounded and reversible where possible
- Governing boundary: no canonical SEI changes; no schema/validator implementation or fixture generation while decisions and formal Gate remain unresolved

## 1. Executive recommendation

Adopt the following as the recommended design direction, subject to explicit Owner decisions:

1. Use normalized, stage-owned linked records.
2. Omit END_TO_END as a stored record type in v1.1; provide a deterministic scenario report derived from the graph.
3. Represent a stage that did not run by absence of that stage record. Reserve NOT_RUN for a separate execution-attempt/audit model if one is introduced later.
4. Keep snapshot, parser and effect-authorization reason registries separate and closed.
5. Treat SYN-020, SYN-033 and ADV-008 according to the conditional dispositions below; do not silently choose a source meaning.
6. Define exact expected-text serialization as UTF-8 with no implicit Unicode normalization, trimming, newline conversion, HTML decoding or fragment joining. Explicitly decide line-ending policy and structured-content representation before authoring expected text.
7. Make a source-to-target relation manifest the sole authoritative migration lineage; remove duplicated source-ID truth from individual records or define it as a generated index only.
8. Prohibit shared prerequisites across scenarios in v1.1. Duplicate a small synthetic prerequisite rather than introduce shared-edge semantics prematurely.
9. Keep ALLOW strictly a synthetic expected oracle result; every fixture remains effect-free.
10. Preserve v1.0.0 unchanged as historical evidence.

These are recommendations, not decisions made on the Owner's behalf.

## 2. Decision cards

### D-01 — Record architecture

**Question:** Which record architecture should v1.1 use?

- **Option A — Normalized linked records (recommended):** one record per stage observation, with typed dependencies.
- Option B — Inline/END_TO_END records: each scenario stores multiple stage outcomes together.
- Option C — Hybrid: stage records plus selected END_TO_END records.

**Trade-offs**
- A: strongest stage ownership and reuse; requires a referential validator and a migration relation graph.
- B: simpler local inspection; repeats upstream data and risks conflicting copies.
- C: flexible but increases model complexity and duplicates evidence unless tightly constrained.

**Recommendation:** A.

**Reversibility:** High before any v1.1 data is published; lower after consumers depend on the shape.

**Owner decision required:** Yes.

### D-02 — END_TO_END representation

**Question:** Should END_TO_END remain a record type if D-01 selects normalized linked records?

- **Option A — Remove it (recommended):** derive a deterministic scenario view from linked records.
- Option B — Retain it: only if it asserts an independent outcome not derivable from the graph.

**Trade-offs:** A removes duplicate references and a second disposition vocabulary. B can preserve a source-level overall assertion but requires formal derivation and consistency rules.

**Recommendation:** A. A report/view is presentation, not additional evidence.

**Reversibility:** High before schema freeze.

**Owner decision required:** Yes.

### D-03 — Stage not executed

**Question:** How should a stage that never ran be represented?

- **Option A — No record for that stage (recommended):** absence means no stage assertion exists.
- Option B — A stage record with NOT_RUN.
- Option C — Separate execution-attempt record.

**Trade-offs:** A is minimal and avoids confusing outcome with execution state. B is compact but mixes execution status and result. C is auditable but expands the model.

**Recommendation:** A for v1.1. Consider C only if execution auditability becomes a real requirement. Do not use NOT_RUN as a parser conclusion.

**Reversibility:** High.

**Owner decision required:** Yes.

### D-04 — SYN-020 freshness boundary

**Observed ambiguity:** The source describes generation changing before effect authorization, but v1.0 labels snapshot REJECT / STALE_SNAPSHOT and provides no accepted text.

- **Option A — Capture was complete; effect context later became stale.** Map to accepted SNAPSHOT plus effect DENY.
- Option B — Capture itself was stale/inconsistent. Keep SNAPSHOT REJECT.
- Option C — Exclude from v1.1 until source intent is clarified.

**Recommendation:** C unless the original scenario author confirms A or B. The wording leans toward A but is not enough evidence to rewrite the source assertion.

**Trade-offs:** A tests immutable capture versus later freshness; B tests acquisition failure; C preserves integrity but leaves one case unmigrated temporarily.

**Reversibility:** High before migration.

**Owner decision required:** Yes.

### D-05 — SYN-033 malformed command semantics

**Observed ambiguity:** v1.0 says REJECT / MALFORMED_COMMAND while parser is NOT_RUN.

- **Option A — MALFORMED_COMMAND is a parser result:** snapshot is accepted; parser recognizes a command candidate but rejects its grammar.
- Option B — Malformed-looking text is ordinary text: parser returns NO_COMMAND.
- Option C — Keep it unresolved and exclude it from v1.1 migration.

**Recommendation:** C until the command grammar explicitly distinguishes a recognized command candidate from arbitrary text. If that distinction exists, A is cleaner. Do not infer that parsing ran from a snapshot-level rejection label.

**Trade-offs:** A gives a useful explicit parser failure but risks over-recognizing ordinary text. B is safer for permissive text, but loses a distinct malformed-command diagnostic. C avoids inventing grammar.

**Reversibility:** High before migration; medium after consumers rely on parser result enums.

**Owner decision required:** Yes.

### D-06 — ADV-008 effect-time race

**Observed ambiguity:** The source describes hostile mutation between composer revalidation and insertion, but lacks an accepted snapshot and ONE_COMMAND parser prerequisite.

- **Option A — Add supporting synthetic SNAPSHOT and PARSER prerequisites, then effect DENY.**
- Option B — Keep ADV-008 outside the stage fixture pack as a separate effect-boundary/provider race specification.
- Option C — Remove it.

**Recommendation:** B for v1.1 fixture pack, while preserving the scenario in a separate effect-boundary specification. Adopt A only if the Owner wants this fixture pack to test a complete synthetic chain and accepts explicitly authored support fixtures.

**Trade-offs:** A provides an executable linked chain but introduces synthetic prerequisite evidence not present in the source. B preserves the actual test intent without pretending prerequisites existed. C loses a valuable TOCTOU scenario.

**Reversibility:** High.

**Owner decision required:** Yes.

### D-07 — Reason registries

**Question:** How should stage reasons be governed?

- **Option A — Separate closed registries (recommended):** snapshot, parser and effect-authorization each have their own enum and version.
- Option B — One shared reason enum.
- Option C — Open strings with documentation.

**Recommendation:** A. Keep STALE_SNAPSHOT distinct from EFFECT_CONTEXT_STALE only if the lifecycle boundary is explicitly defined; otherwise use one canonical effect-freshness reason. NONE means successful stage outcome; NOT_RUN/NOT_APPLICABLE are not rejection reasons.

**Trade-offs:** A improves semantic precision and validation. B encourages cross-stage leakage. C is flexible but not deterministic.

**Reversibility:** Medium after schema consumers adopt the enums.

**Owner decision required:** Yes.

### D-08 — Exact text and serialization

**Question:** What is the parser's exact input oracle?

- **Option A — UTF-8 text, preserve Unicode code points and content exactly; no implicit normalization or transformations (recommended).**
- Option B — Apply a named normalization and line-ending canonicalization before parsing.
- Option C — Provider-specific serialization.

**Recommendation:** A as the default; explicitly specify line-ending preservation, table/citation representation, whitespace, hidden/collapsed content and extraction boundaries. Never merge fragments or silently normalize. If canonicalization is needed, version it as a named transform and test it separately.

**Trade-offs:** A is faithful to captured content but may expose platform differences. B improves portability but changes semantics and must be explicit. C couples the corpus to one provider.

**Reversibility:** Medium once expected-text fixtures are authored.

**Owner decision required:** Yes.

### D-09 — Source-to-target lineage

**Question:** What is authoritative when one source case maps to multiple target records?

- **Option A — Separate relation manifest is authoritative (recommended).**
- Option B — source_case_ids on every target record are authoritative.
- Option C — Both are independently editable.

**Recommendation:** A. Each relation row identifies source ID, target ID, mapping type, whether it is the primary assertion or a supporting prerequisite, rationale, decision reference and review status. Any source_case_ids field in records should be generated from the manifest, not separately edited.

**Trade-offs:** A supports one-to-many mapping without competing truth. B is harder to audit across many target records. C creates drift.

**Reversibility:** High before migration generation.

**Owner decision required:** Yes.

### D-10 — Shared prerequisites

**Question:** Can scenarios share prerequisite records?

- **Option A — Prohibit cross-scenario sharing in v1.1 (recommended).**
- Option B — Permit typed shared-prerequisite edges with explicit ownership and review.
 
**Recommendation:** A. The corpus is small; duplication is cheaper than ambiguous ownership and cross-scenario coupling. Revisit only if real reuse pressure appears.

**Trade-offs:** A increases fixture count slightly but simplifies isolation and validation. B reduces duplication but requires more graph semantics and governance.

**Reversibility:** High.

**Owner decision required:** Yes.

### D-11 — Validator aggregation

**Question:** What happens if structural schema validation fails?

- **Option A — Stop referential validation; report schema FAIL, referential NOT_RUN, overall FAIL (recommended).**
- Option B — Run both validators best-effort and report all findings.
- Option C — Return only one overall boolean.

**Recommendation:** A for the first version. It gives deterministic fail-fast behavior and avoids undefined behavior on structurally invalid input. A later diagnostic mode may run both if it safely handles malformed structures.

**Trade-offs:** A is simpler but may hide additional errors until structural fixes are made. B is richer but needs defensive semantics. C loses actionable detail.

**Reversibility:** High.

**Owner decision required:** Yes.

### D-12 — Digest and pack revision binding

**Question:** How should immutable pack revision be established?

- **Option A — Explicit immutable pack revision identifier, with no content digest until serialization is canonical (recommended).**
- Option B — Add a digest now using an assumed JSON serialization.
- Option C — Use branch name or moving ref.

**Recommendation:** A. A branch name is not immutable. Do not invent a digest domain. When canonical serialization is adopted, add a versioned digest specification and test vectors.

**Trade-offs:** A is honest but weaker against byte-level tampering until digest is specified. B risks false assurance from ambiguous serialization. C is mutable and unsuitable.

**Reversibility:** High.

**Owner decision required:** Yes.

## 3. Proposed migration disposition register

| Source | Proposed disposition | Current status |
|---|---|---|
| SYN-020 | HOLD; decide capture-time failure vs effect-time freshness using original scenario intent. | Owner decision |
| SYN-033 | HOLD; define malformed-command grammar before mapping. | Owner decision |
| ADV-008 | Keep as separate effect-boundary scenario; no invented prerequisite chain in source mapping. | Owner decision |
| SYN-031 / SYN-032 | Accepted snapshot + parser MULTIPLE_COMMANDS; preserve complete message boundary and multiple active command lines. | Proposed mapping; confirm grammar |
| ADV-006 | Accepted immutable snapshot remains valid after later DOM mutation; later effect freshness is a separate stage. | Proposed mapping |
| Remaining source IDs | Map only after final stage/reason model is frozen; preserve exact source assertion and mark any non-isomorphic transformation. | Migration review required |

This is not a complete migration manifest. No target IDs or v1.1 records are generated here.

## 4. Decision dependency order

The decisions are not independent. Resolve them in this order:

1. D-01 architecture.
2. D-02 END_TO_END and D-03 skipped-stage semantics.
3. D-04 through D-06 source-case semantics.
4. D-07 reason registries.
5. D-08 text serialization.
6. D-09 lineage and D-10 sharing.
7. D-11 validator aggregation and D-12 revision binding.
8. Revise contract and conformance matrix; recompute test inventory.
9. Obtain independent review of exact revisions.
10. Only after that, draft a new schema and validator specification.

## 5. What this package does not decide

- It does not adopt any recommendation.
- It does not modify the existing v1.1 schema or v1.0.0 artifacts.
- It does not generate a v1.1 fixture pack or migration manifest.
- It does not implement or execute a validator or tests.
- It does not authorize browser/provider/device access or any effect.
- It does not claim Wilbur reviewed or endorsed these recommendations.
- It does not satisfy or bypass the formal SEI Memory Gate.

## 6. Current governance and scope

This is proposal/review documentation only in SEI-perposal. SEIP-RESTART-001 remains ACTIVE — GOVERNANCE PREFLIGHT. Formal Memory Gate remains BLOCKED for gated engineering because independently authenticated agent identity and trusted task/role context have not been established in the required workflow. Canonical SEI and adjacent repositories remain untouched.
