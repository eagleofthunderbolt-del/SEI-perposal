# DMSC v1.1 Linked-Record Schema Contradiction Review

- ID: ORVILLE-DMSC-V11-LINKED-RECORD-SCHEMA-CONTRADICTION-001
- Status: STATIC REVIEW / PROPOSAL / NOT ADOPTED
- Workspace: `eagleofthunderbolt-del/SEI-perposal` only
- Reviewed branch: `restart/memory-gate-preflight-001`
- Reviewed schema blob: `6ae0dc25c407be24203a1b73b3d843f0914fb203`
- Reviewed stage-transition contract blob: `f767d7290bb4d1def97974ea7661c78e5509263a`
- Reviewed reason registry blob: `d5a697c5dc3b829824d2519ed515f6ae873077a0`
- Reviewed migration ledger blob: `dedec158f0e762aaa4aba0389442b2a0809302e4`
- Method: static inspection of schema conditionals and contract tables; no validator or tests executed

## 1. Executive finding

The v1.1 stage-transition contract describes normalized linked records:

- PARSER records set their own snapshot fields to NOT_APPLICABLE and reference one accepted SNAPSHOT record.
- EFFECT_AUTHORIZATION records set their own snapshot/parser fields to NOT_APPLICABLE and reference one ONE_COMMAND PARSER record.
- Dependencies provide the upstream evidence.

The current v1.1 JSON Schema instead validates parser/effect outcomes against same-record upstream fields:

- MULTIPLE_COMMANDS requires same-record snapshot_result = ACCEPT.
- ALLOW requires same-record snapshot_result = ACCEPT and parser_result = ONE_COMMAND.
- DENY also requires same-record snapshot_result = ACCEPT and parser_result = ONE_COMMAND.

Therefore, the schema cannot express the contract's intended PARSER or EFFECT_AUTHORIZATION linked-record cases for those outcomes. The schema and contract are not merely incomplete; they are mutually incompatible for central valid cases.

**Disposition:** BLOCK v1.1 fixture generation and schema adoption until the record model is chosen and the schema is aligned to it.

## 2. Blocking findings

### F-01 — PARSER stage cannot represent MULTIPLE_COMMANDS under the contract

Contract §2 says a PARSER record has:
- snapshot fields: NOT_APPLICABLE in this record;
- parser fields: evaluated;
- exactly one accepted SNAPSHOT dependency.

Schema conditional for `parser_result = MULTIPLE_COMMANDS` requires:
- same-record `snapshot_result = ACCEPT`;
- parser reason `MULTIPLE_ACTIVE_COMMANDS`.

These requirements cannot both hold. A conforming PARSER record cannot be NOT_APPLICABLE for snapshot and ACCEPT at the same time.

The schema's `depends_on_case_ids` field does not resolve this contradiction because the conditional never evaluates the referenced record.

### F-02 — EFFECT_AUTHORIZATION stage cannot represent ALLOW or DENY under the contract

Contract §2 says an EFFECT_AUTHORIZATION record has:
- snapshot fields: NOT_APPLICABLE in this record;
- parser fields: NOT_APPLICABLE in this record;
- exactly one PARSER dependency, transitively bound to an accepted SNAPSHOT.

Schema conditionals for both ALLOW and DENY require same-record:
- `snapshot_result = ACCEPT`;
- `parser_result = ONE_COMMAND`.

Again, a record cannot simultaneously satisfy the stage contract and schema. The same-record requirements also duplicate upstream facts rather than validating the referenced dependency chain.

### F-03 — END_TO_END is the only stage with enough local evidence for current ALLOW/DENY rules

The existing same-record ALLOW/DENY conditionals are coherent only for END_TO_END records, where snapshot and parser outcomes are stored inline. The schema does not constrain those conditionals to END_TO_END, however. A stage discriminator therefore does not currently select a distinct validation model.

### F-04 — SNAPSHOT stage permits unrelated later-stage conclusions

A SNAPSHOT record can currently carry `ONE_COMMAND`, `MULTIPLE_COMMANDS`, `ALLOW`, or `DENY` unless it happens to trigger one of the limited conditional branches. There is no general stage-specific rule requiring parser/effect fields to be NOT_APPLICABLE for SNAPSHOT records.

### F-05 — PARSER stage does not require its declared dependency

The schema allows an empty `depends_on_case_ids` array for every stage. It does not require exactly one dependency for PARSER or verify that the dependency:
- exists in the same pack;
- has case_stage SNAPSHOT;
- has snapshot_result ACCEPT;
- is unique by target identity;
- belongs to the same source scenario or approved relation.

### F-06 — EFFECT_AUTHORIZATION stage does not require its declared dependency

The schema does not require exactly one PARSER dependency, does not resolve the target, and does not verify ONE_COMMAND or the parser target's accepted snapshot dependency. Its same-record conditions are not a substitute for referential validation.

### F-07 — END_TO_END rejection/skip combinations are underconstrained

The contract requires:
- rejected snapshot -> parser NOT_RUN and effect NOT_APPLICABLE;
- accepted snapshot -> parser actually evaluated;
- effect ALLOW/DENY only after ONE_COMMAND;
- otherwise effect NOT_APPLICABLE.

The schema does not fully encode these implications. For example, it lacks a general conditional requiring parser NOT_RUN after snapshot REJECT and does not require effect NOT_APPLICABLE for every parser result other than ONE_COMMAND.

### F-08 — Reason vocabulary is internally inconsistent across artifacts

The stage-transition contract's candidate snapshot vocabulary includes WRONG_SURFACE and WRONG_WINDOW, while the newer reason registry uses IDENTITY_UNBOUND and does not include those two exact tokens. The registry adds CROSS_MESSAGE_JOIN, SELECTOR_UNSUPPORTED, ORPHANED_REQUEST and UNTRUSTED_PAGE_METADATA, which the earlier contract list does not include. The effect vocabulary also changes from STALE_DOCUMENT / WRONG_WINDOW / CONTEXT_MISMATCH / POLICY_DENIED / EXPIRED_CONTEXT / REPLAYED_CONTEXT to STALE_SNAPSHOT / EFFECT_CONTEXT_STALE.

These may be legitimate refinements, but no versioned reconciliation or complete source-reason mapping exists yet. Do not combine them silently.

## 3. Stage-by-stage required shape

The following is the minimum coherent local shape if the linked-record model is retained.

| case_stage | snapshot_result | parser_result | effect_authorization | dependency requirement |
|---|---|---|---|---|
| SNAPSHOT | ACCEPT or REJECT | NOT_APPLICABLE | NOT_APPLICABLE | none |
| PARSER | NOT_APPLICABLE | NO_COMMAND / ONE_COMMAND / MULTIPLE_COMMANDS / adopted MALFORMED_COMMAND | NOT_APPLICABLE | exactly one accepted SNAPSHOT |
| EFFECT_AUTHORIZATION | NOT_APPLICABLE | NOT_APPLICABLE | ALLOW or DENY | exactly one ONE_COMMAND PARSER, transitively linked to accepted SNAPSHOT |
| END_TO_END | ACCEPT or REJECT | evaluated if accepted; NOT_RUN if rejected | evaluated only after ONE_COMMAND; otherwise NOT_APPLICABLE | none if evidence is inline; otherwise explicit dependency model |

For linked PARSER and EFFECT_AUTHORIZATION records, upstream result constraints must be evaluated by referential validation, not by requiring upstream fields to be copied onto the dependent record.

## 4. Two coherent repair architectures

### Option A — Inline stage evidence, no normalized linked stage records

- Keep SNAPSHOT, PARSER, EFFECT_AUTHORIZATION and END_TO_END labels only if each stage's meaning is clearly defined.
- For PARSER and EFFECT_AUTHORIZATION, include immutable embedded upstream evidence in dedicated nested objects, or redefine the record as a self-contained observation.
- Do not claim dependency IDs are the authoritative upstream evidence if same-record fields are the actual validation source.
- Schema can enforce local shape and result combinations more completely.
- This is simpler to validate, but duplicates evidence and requires explicit content binding.

### Option B — Normalized linked records

- SNAPSHOT record owns exact snapshot text and snapshot result.
- PARSER record contains only parser result/reason plus exactly one snapshot dependency.
- EFFECT_AUTHORIZATION record contains only authorization result/reason plus exactly one parser dependency.
- END_TO_END can either be a separate assertion over linked stage records or a self-contained inline record, but the model must choose one.
- JSON Schema enforces local record shape.
- A separate referential validator resolves dependency IDs, stages, outcomes, revision identity, source lineage and cycles.
- This avoids duplicate editable text and is closest to the existing stage-transition contract, but requires more complex cross-record validation.

**Recommendation:** Option B is the cleaner fit for the stated immutability and evidence-reuse goals. However, the Owner must explicitly choose it; the recommendation is not an adoption decision.

## 5. Required schema repair if Option B is selected

1. Define per-stage `required` and `properties` rules:
   - SNAPSHOT: snapshot evaluated; parser/effect NOT_APPLICABLE.
   - PARSER: snapshot NOT_APPLICABLE; parser evaluated; effect NOT_APPLICABLE.
   - EFFECT_AUTHORIZATION: snapshot/parser NOT_APPLICABLE; effect evaluated.
   - END_TO_END: explicit independent stage outcomes under the end-to-end matrix.
2. Remove same-record snapshot ACCEPT requirements from PARSER result conditionals. Replace them with referential preconditions in the cross-record validator.
3. Remove same-record snapshot/parser requirements from EFFECT_AUTHORIZATION conditionals. Validate the parser and snapshot dependency chain in the referential validator.
4. Require dependency cardinality by stage: zero for SNAPSHOT; exactly one SNAPSHOT for PARSER; exactly one PARSER for EFFECT_AUTHORIZATION; explicitly chosen for END_TO_END.
5. Define whether `NOT_RUN` is permitted only in END_TO_END or also in a PARSER execution-attempt record. The current contract says it is an execution status but does not fully define this record-model edge.
6. Use closed enums for each stage's reason vocabulary, with explicit `NONE`, `NOT_RUN`, and `NOT_APPLICABLE` compatibility.
7. Add cross-record invariants:
   - unique case IDs;
   - dependency target exists exactly once;
   - dependency target has required stage and result;
   - parser input is the referenced snapshot's exact immutable bytes;
   - effect dependency resolves to ONE_COMMAND and accepted snapshot;
   - dependency graph is acyclic;
   - all records share the same pack revision;
   - source-to-target lineage is complete and non-ambiguous.
8. Make validator output separate structural_schema_result, referential_result, and overall_pack_result.
9. Add positive and negative conformance examples for every stage, especially the exact parser/effect records that are impossible under the current schema.
10. Do not create the v1.1 data pack until those tests and owner-reserved semantic choices are settled.

## 6. Minimal contradiction examples

These are conceptual examples, not validated fixture instances.

### Parser case that the contract requires

```json
{
  "case_stage": "PARSER",
  "snapshot_result": "NOT_APPLICABLE",
  "parser_result": "MULTIPLE_COMMANDS",
  "effect_authorization": "NOT_APPLICABLE",
  "depends_on_case_ids": ["SYN-SNAPSHOT-EXAMPLE"]
}
```

The contract permits this shape when the dependency points to an accepted snapshot. The current schema rejects it because MULTIPLE_COMMANDS requires same-record snapshot_result ACCEPT.

### Effect case that the contract requires

```json
{
  "case_stage": "EFFECT_AUTHORIZATION",
  "snapshot_result": "NOT_APPLICABLE",
  "parser_result": "NOT_APPLICABLE",
  "effect_authorization": "DENY",
  "depends_on_case_ids": ["SYN-PARSER-EXAMPLE"]
}
```

The contract permits this shape when the parser dependency is ONE_COMMAND and transitively references an accepted snapshot. The current schema rejects it because DENY requires same-record snapshot ACCEPT and parser ONE_COMMAND.

## 7. Decision and execution boundary

- Recommended disposition: BLOCK v1.1 schema adoption and fixture generation pending explicit record-model selection and schema-contract reconciliation.
- Owner-reserved decisions remain open: migration architecture; SYN-020; SYN-033; ADV-008; reason-code reconciliation; exact text serialization.
- No schema was changed, no fixture pack generated, no validator or tests executed, no build run, and no browser/provider/extension/device/composer/notification/submission/network effect occurred.
- Formal Memory Gate remains BLOCKED for gated engineering.
- This review and all related work remain confined to SEI-perposal. Canonical SEI, Shouter, Odin, Hooker and other repositories remain untouched.
