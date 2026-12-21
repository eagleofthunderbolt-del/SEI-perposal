# Source-to-Requirement Semantic Fidelity and Traceability

**Record:** SEI-ENG-ASSURANCE-REQUIREMENT-SEMANTIC-FIDELITY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Executive summary

A source obligation can be correctly discovered, authoritatively approved and still be lost or distorted when translated into internal requirements. Common distortions include dropping exceptions, changing "must" into "should", omitting a deadline, broadening a territorial scope, confusing an actor, weakening a condition, or mapping a provision to a control that addresses only part of its meaning.

This proposal defines a **Requirement Semantic Traceability Record (RSTR)** and a source-to-requirement transformation protocol. Its purpose is to make semantic preservation inspectable, version-bound and testable.

The governing principle is:

**A traceability link proves that two records are connected. It does not prove that the target preserves the meaning of the source.**

A valid assurance process must separately establish source authority, applicability, interpretation authority, semantic decomposition, trace completeness, implementation mapping and verification.

No actual SEI requirement is declared compliant or non-compliant by this proposal.

## 2. Scope and threat model

The protocol addresses:
- omission of a sentence, proviso, exception, definition or annex;
- changed normative force (MUST, SHALL, SHOULD, MAY, prohibited, permitted);
- lost conditions, thresholds, triggers or preconditions;
- actor/recipient confusion;
- changed object, data category, system boundary or protected subject;
- missing deadlines, frequency, duration, retention or event timing;
- over-broad or under-broad territorial, entity, product or relationship scope;
- negation, conjunction, disjunction and nested conditional errors;
- misread cross-references, defined terms and precedence clauses;
- source amendments not propagated to derived requirements;
- translation or summarization changing meaning;
- duplicate requirements concealing conflicting interpretations;
- one control mapped to a provision despite satisfying only a subset;
- source-to-requirement mapping that is syntactically complete but semantically wrong;
- automated extraction treated as authoritative interpretation;
- requirement changes that silently rewrite prior evaluations.

The protocol is concerned with traceable transformation, not with independently deciding the law or contract interpretation. Those decisions remain subject to the applicable authority and governance process.

## 3. Semantic dimensions

Each source obligation and derived requirement should be represented across explicit dimensions:

1. **Normative force:** obligation, prohibition, permission, recommendation, discretion or informational statement.
2. **Actor:** entity, role, processor, controller, supplier, operator, user or other responsible subject.
3. **Action:** required, prohibited or permitted behavior.
4. **Object:** system, data, process, record, asset, person or relationship affected.
5. **Beneficiary/protected party:** who or what the provision protects or serves.
6. **Condition/trigger:** event, state, threshold, request, risk or circumstance activating the provision.
7. **Precondition:** facts that must hold before the duty applies.
8. **Exception/exemption:** circumstances where the duty is modified or does not apply.
9. **Scope:** entity, jurisdiction, product, service, system boundary, data, relationship and activity.
10. **Temporal semantics:** effective date, deadline, frequency, duration, retention, sequence and transition.
11. **Quality/threshold:** measurable standard, adequacy, proportionality, reasonable effort or other criterion.
12. **Evidence/notice:** recordkeeping, notification, reporting, proof or communication requirement.
13. **Dependency:** referenced definitions, clauses, schedules, external provisions and precedence rules.
14. **Discretion/decision right:** who may decide, approve, waive or exercise an option.
15. **Remedy/consequence:** response, escalation, correction or consequence where explicitly specified.

Not every dimension applies to every source provision. Use explicit NOT_APPLICABLE with rationale; never silently omit a dimension because the extraction tool did not detect it.

## 4. Requirement Semantic Traceability Record (RSTR)

Each transformation should create a versioned RSTR containing:

### Source binding
- RSTR ID and schema version;
- authoritative source ID, exact revision and content digest;
- provision, paragraph, schedule, definition and cross-reference locators;
- source language and translation/version references;
- applicability determination and scope;
- interpretation decision, authority, effective period and reviewer.

### Semantic representation
- source excerpt/reference and source-unit boundaries;
- atomic semantic propositions;
- dimension values from Section 3;
- modal and logical operators;
- conditions, exceptions and dependencies;
- ambiguity, conflict and unresolved interpretation;
- extraction method, tool/model/version and confidence limitations.

### Derived requirement
- stable requirement ID and revision;
- atomic requirement text;
- preserved semantic dimensions;
- normative force and acceptance criteria;
- scope and applicability;
- linked internal policy/control/process;
- verification method and evidence expectations;
- owner, approver and effective period.

### Trace and review
- source-to-requirement relation type;
- coverage disposition for each source proposition;
- omitted or intentionally excluded text with authority rationale;
- semantic-difference report;
- independent reviewer and conflict declaration;
- approval, rejection, correction and supersession history;
- impact events and affected prior evaluations.

A populated record is not proof of semantic correctness. Review must examine the actual evidence and transformation.

## 5. Atomic decomposition without meaning loss

A source paragraph may contain several obligations, exceptions and conditions. Decompose it into atomic propositions while preserving their logical relationship.

For each proposition, retain:
- source locator;
- actor and action;
- object and scope;
- modal force;
- trigger and preconditions;
- exceptions and qualifiers;
- timing and thresholds;
- dependencies and definitions;
- conjunction/disjunction structure.

Do not split a compound clause in a way that changes the relationship between its parts. If the source says "A and B unless C", representing A, B and C as unrelated requirements is not equivalent. If the source says "A or B", converting it into "A and B" changes the obligation.

Use an explicit logical representation or a reviewed structured form. Plain-text paraphrase alone is insufficient for high-impact provisions with nested conditions.

## 6. Source segmentation and denominator

Semantic review begins with a source-unit denominator. The process must establish which provisions, definitions, annexes and cross-references were expected to be examined.

For a pinned source revision:
- enumerate all relevant structural units;
- include definitions and incorporated schedules that affect meaning;
- identify cross-references and precedence provisions;
- record units excluded as out of scope with rationale;
- detect gaps in numbering or missing attachments;
- distinguish a source that was not acquired from a provision that was reviewed and found irrelevant.

A reviewer cannot establish coverage by checking only the extracted units produced by the same parser. Where practical, reconcile parser output against independent source structure, page/section counts, document metadata or a second acquisition/rendering path.

## 7. Transformation pipeline and stage gates

Recommended stages:

1. **Source authentication:** confirm source identity, authority status and revision.
2. **Applicability binding:** attach the approved EOAR scope and period.
3. **Segmentation:** enumerate relevant source units and dependencies.
4. **Extraction:** produce candidate semantic propositions.
5. **Interpretation:** resolve meaning through authorized review.
6. **Decomposition:** create atomic propositions while preserving logic.
7. **Requirement drafting:** express internal normative statements.
8. **Semantic comparison:** compare source propositions and derived requirements dimension by dimension.
9. **Trace reconciliation:** account for every in-scope proposition and every derived requirement.
10. **Approval:** authorized owner accepts the mapping and records dissent.
11. **Control mapping:** link requirements to implementation controls and verification.
12. **Change surveillance:** detect source or fact changes and create a new revision.

A stage may be NOT_RUN, BLOCKED, PARTIAL, DISPUTED or COMPLETE. A later stage must not imply that an earlier stage passed.

## 8. Semantic preservation and permitted transformation

Not every derived requirement must reproduce source wording verbatim. It may clarify, decompose or operationalize the obligation, but each transformation must be classified:

- **DIRECT_RESTATEMENT:** meaning preserved with minimal wording change.
- **ATOMIC_DECOMPOSITION:** compound source provision split while preserving logic.
- **OPERATIONALIZATION:** source duty expressed as implementable internal behavior.
- **NARROWER_INTERNAL_CONTROL:** internal rule is stricter than source, explicitly marked as internal policy choice.
- **BROADER_INTERNAL_CONTROL:** internal rule covers more than source, explicitly marked as additional policy.
- **CONDITIONAL_MAPPING:** requirement applies only when source predicates hold.
- **PARTIAL_MAPPING:** only part of source meaning is addressed; cannot be represented as full coverage.
- **UNRESOLVED_INTERPRETATION:** semantic mapping awaits authority.
- **NO_REQUIREMENT_DERIVED:** reasoned disposition that source unit creates no internal requirement within assessed scope.

A stricter internal rule must not be misrepresented as the external source's actual requirement. A partial control must not be described as satisfying the full source provision.

## 9. Semantic difference analysis

Compare source and target representations across every applicable semantic dimension.

Detect at least:
- modality weakening or strengthening;
- actor substitution or omission;
- action broadening/narrowing;
- object mismatch;
- beneficiary loss;
- trigger or precondition omission;
- exception removal or expansion;
- scope broadening/narrowing;
- deadline/frequency/duration changes;
- threshold or quality-criterion changes;
- logical operator changes;
- missing definitions or cross-references;
- added requirements not sourced from the provision;
- conflict with another derived requirement;
- temporal mismatch between source and requirement revisions.

Differences are not automatically errors. They must be classified, explained and approved under the appropriate authority. A semantic difference report is a review aid, not an automated legal verdict.

## 10. Traceability graph and coverage accounting

Represent the transformation as a many-to-many graph:
- source document revision;
- source unit;
- semantic proposition;
- interpretation decision;
- derived requirement revision;
- internal policy/control;
- verification procedure;
- evidence item;
- evaluation and operational decision.

Relation types should distinguish DERIVED_FROM, INTERPRETED_BY, CONDITIONS_ON, EXCEPTS, DEFINES, INCORPORATES, IMPLEMENTED_BY, VERIFIED_BY, SUPERSEDES and CONFLICTS_WITH.

Coverage must be proposition-based, not document-count-based. For each in-scope proposition, record:
- fully mapped;
- partially mapped;
- intentionally not mapped with authority rationale;
- pending interpretation;
- disputed;
- not reviewed;
- source unavailable;
- structurally missing.

For each requirement, record its source basis or mark it as an internal policy requirement rather than an externally mandated one.

Do not aggregate partial coverage into COMPLETE. Mandatory critical propositions remain non-compensable.

## 11. Independent review and common-mode failures

Independence requires more than a second reviewer. Record whether the reviewer:
- received the original authoritative source or only an extracted summary;
- independently checked source-unit boundaries;
- used the same parser, model, prompt, glossary or translation;
- shares the same interpretation authority or reporting line;
- had access to the same contextual facts;
- independently authored or reviewed expected semantic fixtures;
- has a conflict of interest or role overlap.

Where both extractor and reviewer rely on the same faulty translation or incomplete segmentation, review is not independent on that dimension.

For critical obligations, require review against the source itself and record disagreements at proposition/dimension level. Unresolved material disagreement remains DISPUTED or PENDING, not PASS.

## 12. Change management and temporal semantics

A new source revision, applicability change, interpretation decision, entity/activity change or internal control change can affect the mapping.

Create immutable revisions for:
- source unit and source version;
- applicability determination;
- semantic interpretation;
- derived requirement;
- control mapping;
- verification procedure.

Impact analysis should identify affected downstream nodes and distinguish:
- wording-only correction;
- semantic change;
- scope change;
- effective-date change;
- exception/threshold change;
- source repeal or supersession;
- changed facts;
- changed authority or delegation.

Historical evaluations retain the exact versions used at the time. Current evaluations use current approved versions. Never silently rewrite a prior requirement or report.

## 13. AI and automation safeguards

Automation may:
- segment documents and identify candidate clauses;
- extract semantic dimensions;
- detect modal verbs, dates, thresholds and cross-references;
- propose atomic decompositions;
- compare versions and flag differences;
- identify missing trace edges and unreviewed source units;
- generate candidate tests and review packets.

Automation must not silently:
- authenticate source authority;
- decide applicability;
- resolve legal/contractual ambiguity;
- approve requirement wording;
- waive an exception or create one;
- declare semantic equivalence solely from embedding similarity;
- mark full coverage based on its own extracted denominator;
- convert model confidence into approval.

All generated outputs must preserve model/tool version, prompts/configuration where appropriate, source locators, raw extraction, reviewer changes and final authority disposition. Semantic similarity scores can prioritize review but cannot prove equivalence.

## 14. Bounded offline prototype recommendation

If later authorized as a qualified engineering Task, build a synthetic, offline prototype that:
- validates RSTR schema and lifecycle;
- represents source propositions and semantic dimensions;
- models nested conditions, exceptions and logical operators;
- checks traceability coverage and orphan nodes;
- compares source/target semantic fields;
- detects modality, actor, scope, temporal and exception mutations;
- preserves partial, disputed, unknown and not-reviewed states;
- validates source-unit denominator reconciliation;
- supports immutable revisions and change-impact propagation;
- emits deterministic reports and reviewer packets.

Do not ingest real confidential contracts or legal material into an unapproved environment. Do not connect to live legal repositories, Notion, GitHub or production systems. Synthetic tests validate model behavior, not real-world legal interpretation.

## 15. Adversarial validation catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| RST-01 | MUST changed to SHOULD | Material modality mutation detected |
| RST-02 | MAY changed to MUST | Unauthorized strengthening flagged |
| RST-03 | Prohibition rendered as permission | Fail |
| RST-04 | Actor omitted | Semantic gap |
| RST-05 | Actor substituted with another role | Mismatch |
| RST-06 | Object/data category narrowed | Scope loss |
| RST-07 | Beneficiary omitted | Semantic gap |
| RST-08 | Trigger omitted | Fail |
| RST-09 | Precondition treated as unconditional | Over-broad requirement |
| RST-10 | Exception omitted | Fail |
| RST-11 | Exception expanded | Unauthorized weakening |
| RST-12 | "A and B" changed to "A or B" | Logical mutation |
| RST-13 | "A or B" changed to "A and B" | Logical mutation |
| RST-14 | Nested conditional flattened | Require structured review |
| RST-15 | Negation lost | Fail |
| RST-16 | Deadline omitted | Temporal gap |
| RST-17 | Frequency changed | Temporal mismatch |
| RST-18 | Retention duration changed | Material difference |
| RST-19 | Threshold omitted | Conditional scope gap |
| RST-20 | Territorial scope broadened | Difference classified |
| RST-21 | Product scope narrowed | Coverage loss |
| RST-22 | Entity scope changed | Applicability mismatch |
| RST-23 | Defined term omitted | Dependency gap |
| RST-24 | Cross-reference unresolved | PENDING/UNKNOWN |
| RST-25 | Annex absent from source acquisition | Source denominator incomplete |
| RST-26 | Parser skips a page | Structural gap |
| RST-27 | Clause numbering gap ignored | Reconciliation failure |
| RST-28 | Translation used without original | Independence/authority limitation |
| RST-29 | Summary replaces source text | Reject as sole review basis |
| RST-30 | One source proposition maps to no requirement without rationale | Incomplete trace |
| RST-31 | One requirement has no source or internal-policy label | Orphan requirement |
| RST-32 | One control covers only half a compound duty | PARTIAL_MAPPING |
| RST-33 | Stricter internal control presented as legal minimum | Misrepresentation |
| RST-34 | Internal policy choice not distinguished from source duty | Provenance failure |
| RST-35 | Similarity score treated as semantic proof | Reject |
| RST-36 | Extractor and reviewer share faulty parser | Common-mode limitation |
| RST-37 | Reviewer sees only extractor summary | Independence not established |
| RST-38 | Reviewer identity self-attested | Identity limitation retained |
| RST-39 | Conflicting authorized interpretations | DISPUTED |
| RST-40 | Unresolved ambiguity forced into binary result | Reject |
| RST-41 | Source amendment not propagated | Change-impact failure |
| RST-42 | Applicability facts change | Reassessment required |
| RST-43 | Historical requirement silently overwritten | Immutable history violation |
| RST-44 | New requirement revision not linked to evaluation | Version-binding failure |
| RST-45 | Partial proposition coverage aggregated to COMPLETE | Reject |
| RST-46 | Mandatory critical proposition offset by many low-risk mappings | Non-compensable failure |
| RST-47 | Source and target revisions differ | Version mismatch |
| RST-48 | Requirement owner approves without delegation | Authority failure |
| RST-49 | No-requirement disposition lacks rationale | Incomplete |
| RST-50 | Full semantic equivalence claimed from bounded synthetic fixtures | Reject overclaim |

## 16. Acceptance criteria

A future prototype must:
1. bind every mapping to an exact source revision and applicability decision;
2. enumerate in-scope source units independently of extracted propositions;
3. represent all applicable semantic dimensions explicitly;
4. preserve logical relationships, conditions, exceptions and definitions;
5. distinguish source obligations from stricter or broader internal policy;
6. identify partial, missing, disputed and unreviewed coverage;
7. compare semantic fields and surface material differences;
8. require authorized disposition of interpretation differences;
9. model reviewer independence and shared failure modes;
10. maintain immutable source, interpretation and requirement revisions;
11. propagate changes through traceability dependencies;
12. prevent similarity/confidence scores from becoming approval;
13. bind control verification to the exact requirement revision;
14. limit conclusions to the tested source, scope and evidence.

## 17. Limitations and unresolved governance questions

Semantic decomposition cannot eliminate interpretive ambiguity. Some source provisions depend on context, established legal meaning, negotiation history, technical facts or competent authority decisions that cannot be inferred from text alone. Structured representations can create false precision if reviewers treat fields as substitutes for judgment.

The organization must identify who is authorized to interpret sources, approve internal requirements, resolve disputes and accept stricter internal policy. This proposal does not invent those decision rights. It also does not determine whether any particular SEI control satisfies an external obligation.

## 18. Current disposition

- Proposal only; implementation NOT STARTED.
- Tests NOT RUN.
- Owner adoption NOT REQUESTED.
- Active engineering Task NOT ESTABLISHED.
- DSA Candidate only; Phase 2 PAUSED.
- Baseline ASSEMBLED — NOT FROZEN.
- Operational entry BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN.
- Memory Gate C6 Owner decision UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** supplementary background proposal for semantic fidelity and traceability. It does not approve requirements, establish compliance, make legal interpretations or authorize engineering execution.
