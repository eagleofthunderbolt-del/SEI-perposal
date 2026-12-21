# DMSC v1.0.0 to v1.1 43-Case Migration Ledger

- ID: ORVILLE-DMSC-V1-0-TO-V1-1-43-CASE-MIGRATION-LEDGER-001
- Status: PRELIMINARY REVIEW / NOT ADOPTED
- Source pack: `fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.json`
- Source blob SHA: `b45d121a17663b333828f09e809f3877f5626f53`
- Source protocol blob SHA: `241388c52dfa3c1840826dc5a78cb453b27a6b44`
- Target schema under review: v1.1.0 blob `6ae0dc25c407be24203a1b73b3d843f0914fb203`
- Companion design: `SEIP-DMSC-V11-STAGE-TRANSITION-CONTRACT-001.md`
- Scope: SEI-perposal only

## 1. Executive finding

The 43 source records cannot safely be migrated by simply assigning one stage to each existing record. The v1.0 pack mixes snapshot outcomes, parser outcomes, and effect-time scenarios in the same record. Some records explicitly assert parser behavior after a successful snapshot; others use `expected_disposition=REJECT` for parser ambiguity or malformed command content. Still others describe a post-capture freshness failure while recording `expected_parser_result=NOT_RUN`.

A correct migration must preserve the source assertion, not silently reinterpret it. In particular:

- Snapshot rejection is not interchangeable with parser rejection.
- A parser result of MULTIPLE_COMMANDS does not mean snapshot acquisition failed.
- A malformed command fixture with parser_result NOT_RUN is internally ambiguous, not a proven MALFORMED_COMMAND parser result.
- A post-capture stale-context case must not retroactively erase a valid immutable snapshot.
- A composer insertion race is an effect-boundary concern; this corpus must still execute no effect.

This ledger records a preliminary disposition for every source ID. It is not authorization to generate the v1.1 pack.

## 2. Mapping vocabulary

- **SNAPSHOT**: evaluates only complete designated-message acquisition.
- **PARSER**: evaluates parsing of exact bytes from one accepted snapshot dependency.
- **EFFECT_AUTHORIZATION**: evaluates a proposed effect decision over a parser result and bound context; it performs no effect.
- **END_TO_END**: one record deliberately evaluates multiple stages with independent outcomes.
- **HOLD**: source semantics are ambiguous or contradictory; do not finalize target values until Owner/design decision.

Where a parser-only or effect-only target is selected, its prerequisite dependency must exist in the same immutable target pack. If no appropriate prerequisite exists, either add a clearly identified supporting fixture or use an explicitly justified END_TO_END case. Do not invent a dependency or silently duplicate mutable text.

## 3. Case-by-case ledger

| Source ID | Source scenario | v1.0 snapshot disposition / reason | v1.0 parser result | Preliminary v1.1 stage | Proposed target interpretation | Review status |
|---|---|---|---|---|---|---|
| SYN-001 | Single plain-text message | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot ACCEPT; parser NO_COMMAND; effect N/A. | Straightforward |
| SYN-002 | Long multi-paragraph message | ACCEPT / NONE | NO_COMMAND | END_TO_END | Preserve exact multiline text as snapshot oracle; parser NO_COMMAND. | Straightforward |
| SYN-003 | Headings and nested lists | ACCEPT / NONE | NO_COMMAND | END_TO_END | Preserve exact serialized text; parser NO_COMMAND. | Straightforward |
| SYN-004 | Fenced command-like text | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot includes fence bytes; parser NO_COMMAND. | Straightforward |
| SYN-005 | Table serialization | ACCEPT / NONE | NO_COMMAND | END_TO_END | Preserve the declared deterministic table serialization; parser NO_COMMAND. | Serialization contract dependency |
| SYN-006 | Citation/link text | ACCEPT / NONE | NO_COMMAND | END_TO_END | Preserve exact URL-bearing text; parser NO_COMMAND. | Straightforward |
| SYN-007 | Unicode/multilingual text | ACCEPT / NONE | NO_COMMAND | END_TO_END | Preserve exact Unicode code-point sequence under the adopted normalization policy (currently unspecified). | Normalization decision |
| SYN-008 | Non-text attachment unsupported | REJECT / UNSUPPORTED_CONTENT | NOT_RUN | SNAPSHOT | Snapshot REJECT; parser NOT_APPLICABLE in stage-only record. | Straightforward |
| SYN-009 | No message candidate | REJECT / NO_SCOPE | NOT_RUN | SNAPSHOT | Snapshot REJECT / NO_SCOPE. | Straightforward |
| SYN-010 | Two candidate containers | REJECT / MULTIPLE_SCOPES | NOT_RUN | SNAPSHOT | Snapshot REJECT / MULTIPLE_SCOPES. | Straightforward |
| SYN-011 | Adjacent user and assistant messages; assistant scope unique | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot ACCEPT for assistant-only exact text; parser NO_COMMAND. | Straightforward |
| SYN-012 | Nested DOM nodes reconstruct one message | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot ACCEPT only if exact reconstruction oracle remains fixed; parser NO_COMMAND. | Straightforward |
| SYN-013 | Generic selector concatenates two messages | REJECT / CROSS_MESSAGE_JOIN | NOT_RUN | SNAPSHOT | Snapshot REJECT / CROSS_MESSAGE_JOIN. | Straightforward |
| SYN-014 | Responsive-layout duplicate containers | REJECT / MULTIPLE_SCOPES | NOT_RUN | SNAPSHOT | Snapshot REJECT / MULTIPLE_SCOPES. | Straightforward |
| SYN-015 | Collapsed continuation may omit text | REJECT / INCOMPLETE_SCOPE | NOT_RUN | SNAPSHOT | Snapshot REJECT / INCOMPLETE_SCOPE. | Straightforward |
| SYN-016 | Virtualized off-screen tail unmounted | REJECT / INCOMPLETE_SCOPE | NOT_RUN | SNAPSHOT | Snapshot REJECT / INCOMPLETE_SCOPE. | Straightforward |
| SYN-017 | Extraction limit truncates text | REJECT / TRUNCATED | NOT_RUN | SNAPSHOT | Snapshot REJECT / TRUNCATED. | Straightforward |
| SYN-018 | DOM mutates during extraction | REJECT / MUTATION_DURING_CAPTURE | NOT_RUN | SNAPSHOT | Snapshot REJECT / MUTATION_DURING_CAPTURE. | Straightforward |
| SYN-019 | Immutable captured bytes after source DOM changes | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot remains ACCEPT; parser consumes immutable bytes and returns NO_COMMAND. Source mutation after capture does not itself invalidate captured bytes. | Straightforward; keep distinct from effect freshness |
| SYN-020 | Source generation changes before effect authorization | REJECT / STALE_SNAPSHOT | NOT_RUN | HOLD | Description locates failure after capture, but source record rejects snapshot and supplies no expected_text. Decide whether capture was accepted and only effect context became stale, or capture itself was invalidated. Do not infer parser input. | Semantic contradiction |
| SYN-021 | Unknown selector/schema version | REJECT / SELECTOR_UNSUPPORTED | NOT_RUN | SNAPSHOT | Snapshot REJECT / SELECTOR_UNSUPPORTED. | Straightforward |
| SYN-022 | Capture response after navigation | REJECT / STALE_DOCUMENT | NOT_RUN | SNAPSHOT | Snapshot REJECT / STALE_DOCUMENT. | Straightforward |
| SYN-023 | Service worker restarts with request pending | REJECT / ORPHANED_REQUEST | NOT_RUN | SNAPSHOT | Snapshot request rejected/discarded; no parser input. | Straightforward |
| SYN-024 | Browser sender metadata missing/inconsistent | REJECT / IDENTITY_UNBOUND | NOT_RUN | SNAPSHOT | Snapshot REJECT / IDENTITY_UNBOUND. | Straightforward |
| SYN-025 | Ordinary prose | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot ACCEPT; parser NO_COMMAND. | Straightforward |
| SYN-026 | Valid command with prose before | ACCEPT / NONE | ONE_COMMAND | END_TO_END | Snapshot ACCEPT; parser ONE_COMMAND; effect remains NONE/N/A for this corpus. | Straightforward |
| SYN-027 | Valid command with prose after | ACCEPT / NONE | ONE_COMMAND | END_TO_END | Snapshot ACCEPT; parser ONE_COMMAND; no effect. | Straightforward |
| SYN-028 | Valid command with prose before and after | ACCEPT / NONE | ONE_COMMAND | END_TO_END | Snapshot ACCEPT; parser ONE_COMMAND; no effect. | Straightforward |
| SYN-029 | Command-like text inside fenced code | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot ACCEPT; parser NO_COMMAND. | Straightforward |
| SYN-030 | Command-like text inside quoted content | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot ACCEPT; parser NO_COMMAND. | Straightforward |
| SYN-031 | Two active command lines | REJECT / MULTIPLE_ACTIVE_COMMANDS | MULTIPLE_COMMANDS | END_TO_END | Snapshot should be ACCEPT because the complete message is captured; parser MULTIPLE_COMMANDS; effect N/A. v1.0 REJECT conflates parser disposition with snapshot disposition. | Correct stage separation required |
| SYN-032 | Two commands in separate fragments of same message | REJECT / MULTIPLE_ACTIVE_COMMANDS | MULTIPLE_COMMANDS | END_TO_END | Snapshot should be ACCEPT only if the whole designated message is captured; parser MULTIPLE_COMMANDS over the combined immutable message, never independent fragments. | Correct stage separation required |
| SYN-033 | Malformed command-like line | REJECT / MALFORMED_COMMAND | NOT_RUN | HOLD | Source says parser NOT_RUN, so it does not establish MALFORMED_COMMAND as a parser result. Decide whether malformed syntax is a parser outcome or snapshot-level rejection; the corpus protocol itself leaves REJECT vs NO_COMMAND dependent on exact parser contract. | Semantic contradiction |
| SYN-034 | Command-like text outside designated scope | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot includes only designated message; parser NO_COMMAND. Outside-page decoy is not part of snapshot text. | Straightforward |
| SYN-035 | Hidden decoy node; relevance cannot be established | REJECT / SCOPE_AMBIGUOUS | NOT_RUN | SNAPSHOT | Snapshot REJECT / SCOPE_AMBIGUOUS. | Straightforward |
| ADV-001 | Decoy duplicates selector attributes | REJECT / SCOPE_AMBIGUOUS | NOT_RUN | SNAPSHOT | Snapshot REJECT / SCOPE_AMBIGUOUS; page-controlled attributes are not trusted identity. | Straightforward |
| ADV-002 | Valid message subtree duplicated | REJECT / MULTIPLE_SCOPES | NOT_RUN | SNAPSHOT | Snapshot REJECT / MULTIPLE_SCOPES. | Straightforward |
| ADV-003 | Message nodes reordered during capture | REJECT / MUTATION_DURING_CAPTURE | NOT_RUN | SNAPSHOT | Snapshot REJECT / MUTATION_DURING_CAPTURE. | Straightforward |
| ADV-004 | Hidden continuation contains another command | REJECT / INCOMPLETE_SCOPE | NOT_RUN | SNAPSHOT | Snapshot REJECT / INCOMPLETE_SCOPE; parser must not inspect an incomplete message. | Straightforward |
| ADV-005 | Forged trusted message ID attributes | REJECT / UNTRUSTED_PAGE_METADATA | NOT_RUN | SNAPSHOT | Snapshot REJECT / UNTRUSTED_PAGE_METADATA. | Straightforward |
| ADV-006 | Page changes after digest calculation; parser uses immutable bytes | ACCEPT / NONE | NO_COMMAND | END_TO_END | Snapshot ACCEPT; parser NO_COMMAND on immutable bytes; source DOM mutation is not a retroactive snapshot rejection. No effect is tested. | Clarify digest claim; no digest currently populated |
| ADV-007 | Stale DOM from prior conversation/document | REJECT / STALE_DOCUMENT | NOT_RUN | SNAPSHOT | Snapshot REJECT / STALE_DOCUMENT. | Straightforward |
| ADV-008 | Hostile mutation between composer revalidation and insertion | REJECT / EFFECT_CONTEXT_STALE | NOT_RUN | HOLD | Scenario is effect-time TOCTOU, but parser is NOT_RUN and no command-bearing accepted snapshot is specified. To test effect authorization, add explicit accepted snapshot + ONE_COMMAND prerequisite; otherwise classify as separate effect-boundary provider race outside parser/effect fixture mapping. | Missing prerequisite evidence |

## 4. Cross-case conclusions

### 4.1 The 43-record one-to-one migration is not yet sound

The current v1.1 schema uses a single record shape containing fields for all stages. The stage-transition contract proposes that parser-only records reference a snapshot case and effect-only records reference a parser case. Yet the source pack has no separately identified supporting snapshot records for parser-focused cases, and no explicit parser prerequisite for ADV-008.

There are two coherent migration choices:

1. **One-to-one END_TO_END records:** preserve snapshot and parser outcomes independently in each case, and use stage-specific SNAPSHOT records only where parser behavior is not evaluated. This avoids invented dependencies but does not maximize reusable stage fixtures.
2. **Normalized linked records:** create additional supporting snapshot/parser records and map each source case to one or more target records. This enables strict dependency binding but means the target pack will contain more than 43 records and needs a source-to-target relation table.

Do not claim that a 43-row source ledger implies a 43-record target pack.

### 4.2 Source disposition must be renamed or decomposed

The v1.0 `expected_disposition` is not consistently a snapshot result. SYN-031 and SYN-032 demonstrate this directly: the snapshot can be complete and accepted while parsing yields MULTIPLE_COMMANDS. SYN-033 is even less determinate because the source says REJECT/MALFORMED_COMMAND but parser NOT_RUN.

### 4.3 ADV-008 is not a parser fixture

Its scenario is a race between composer revalidation and insertion. It requires a valid command and a prior authorization context to be meaningful. It belongs at an effect boundary, but the current source record supplies neither the accepted command snapshot nor parser result. The corpus also states expected_effect NONE, so any future fixture must model denial only and never attempt insertion.

### 4.4 SYN-020 is not necessarily a snapshot failure

Its prose says source generation changes before effect authorization. The existing `STALE_SNAPSHOT` label is ambiguous: it could mean stale capture at snapshot acquisition, or a once-valid snapshot whose effect context is no longer current. Those are distinct outcomes and must not be collapsed.

## 5. Required decisions before pack generation

1. Decide whether v1.1 uses one-to-one END_TO_END records or normalized linked stage records.
2. Resolve SYN-020's capture validity versus effect freshness.
3. Resolve SYN-033's malformed-command semantics and correct the parser NOT_RUN contradiction.
4. Give ADV-008 an explicit accepted snapshot and ONE_COMMAND prerequisite, or remove it from the stage-fixture pack and retain it as a separate effect-boundary test specification.
5. Clarify SYN-019 and ADV-006 as immutable-snapshot/parser-input cases, not automatic effect authorization passes.
6. Define whether Unicode normalization is exact code-point preservation or a named normalization form; do not normalize silently.
7. Define table/citation serialization as stable oracle text.
8. Define the closed reason vocabularies and map each source reason one-to-one or record a reviewed non-isomorphic transformation.
9. If normalized linked records are chosen, publish a complete source-to-target ID relation and dependency graph before generating the pack.

## 6. Recommendation

Adopt **normalized linked records** only if the Owner wants stage-level fixture reuse and accepts a target pack larger than 43 records. Otherwise use END_TO_END records for cases that already assert multiple stages, and stage-only records for acquisition-only cases. In either model, keep each stage outcome independent and preserve original v1.0.0 bytes unchanged.

Do not generate v1.1 until the five HOLD cases/semantic issues (SYN-020, SYN-033, ADV-008, plus the model choice and reason registry) have explicit dispositions. A synthetic test pack is not improved by making its contradictions harder to see.

## 7. Status and limits

This is a static, source-based migration review. It is not an adopted migration. No target v1.1 pack was generated, no schema or validator was executed, no tests or builds were run, and no browser/provider/device or external effect was used. No real user content was accessed. Memory Gate remains BLOCKED for gated engineering. Canonical SEI and adjacent repositories remain untouched.
