# External and Contractual Obligation Applicability Assurance

**Record:** SEI-ENG-ASSURANCE-EXTERNAL-OBLIGATION-APPLICABILITY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not legal advice, adopted policy, or an active Task  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Executive summary

A technically complete inventory of known policy documents does not establish that the organization has identified every external legal, regulatory, contractual, licensing, customer or sector obligation that may apply. The discovery problem begins before document collection: someone must determine which jurisdictions, activities, entities, products, data flows, relationships and contractual commitments are relevant.

This proposal defines an **External Obligation Applicability Record (EOAR)** and a bounded assurance model for discovering, evaluating, recording and revisiting external obligations without allowing a technical inventory or automated classifier to silently become the legal authority.

The central separation is:

1. **Obligation discovery:** identify candidate external sources and commitments.
2. **Applicability determination:** decide whether a candidate applies to a defined entity, activity, product, relationship, place and time.
3. **Authoritative interpretation:** record who is authorized to interpret or approve that determination.
4. **Requirement translation:** map the approved obligation into internal requirements without changing its meaning.
5. **Implementation verification:** assess evidence that the internal controls meet those requirements.
6. **Change surveillance:** detect source or fact changes that may require reassessment.

These are distinct claims. Evidence that a source was found does not prove it applies. Evidence that it applies does not prove the internal interpretation is correct. Evidence that a requirement is implemented does not prove the source universe or applicability assessment was complete.

No actual external obligation, legal applicability, contractual commitment or jurisdictional perimeter is asserted for SEI by this proposal.

## 2. Problem and threat model

Common failure modes include:
- a technical inventory is mistaken for a complete legal or contractual register;
- the organization assumes only laws explicitly named in current policy documents matter;
- applicability is inferred from company location while ignoring where services, users, data, suppliers or activities occur;
- contractual obligations are missed because they are embedded in order forms, statements of work, security addenda, click-through terms or incorporated documents;
- a framework or standard is treated as law without checking its legal status and adoption route;
- a law is treated as applicable based on title or jurisdiction alone;
- a customer requirement is generalized to all customers or all products;
- an exemption, threshold, territorial rule or effective date is overlooked;
- an amendment or contract renewal changes obligations but does not trigger reassessment;
- source versions are mixed, translated or summarized without preserving the authoritative text;
- an external register and its completeness oracle both derive from the same legal vendor feed;
- a lawyer, contract owner or compliance officer's authority is assumed rather than established;
- a model-generated classification is presented as an approved legal conclusion;
- a source's absence from a search result is treated as proof that no obligation exists;
- internal requirements are mapped to convenient controls while material source language is omitted.

The protocol addresses both omissions and over-inclusion. Incorrectly claiming that an obligation applies can be as harmful as missing one: it can create unnecessary restrictions, inaccurate customer representations or false assurance.

## 3. Obligation classes and source distinctions

Maintain distinct source classes rather than flattening everything into a generic policy list:

- legislation and regulations;
- binding administrative orders, permits, licences and regulator-specific conditions;
- judicial or administrative decisions where an authorized authority determines relevance;
- contracts, amendments, schedules, order forms and incorporated terms;
- procurement and customer flow-down requirements;
- supplier and subprocessor commitments;
- collective, employment or other entity-specific commitments where relevant;
- standards and technical specifications;
- voluntary frameworks, certifications and codes of practice;
- internal policies that implement or voluntarily adopt external material;
- guidance, commentary, FAQs and non-binding interpretations.

For each source, record its legal/contractual character and authority status. A voluntary standard does not become legislation merely because a contract references it. A guidance document is not automatically binding. A contract may make an otherwise voluntary standard contractually relevant for a specific relationship. Preserve the mechanism by which the source becomes relevant.

## 4. External Obligation Applicability Record (EOAR)

Each candidate obligation should have a structured, versioned record containing:

### Identity and provenance
- EOAR ID and schema version;
- source title, issuer/counterparty, source type and stable identifier;
- authoritative publication or execution location;
- source-native version, amendment and effective dates;
- original language and translation references;
- acquisition method, timestamp, collector identity and content digest;
- authoritative-source verification status and limitations.

### Applicability subject
- legal entity or contracting party;
- establishment, branch or relevant territorial nexus;
- product, service, feature and deployment model;
- activities and business processes;
- data categories, processing purposes and data-subject or customer relationships where relevant;
- user/customer/supplier categories;
- jurisdictions, territories and cross-border flows;
- relevant time period and transition arrangements.

### Applicability reasoning
- candidate trigger and factual predicates;
- exclusions, exemptions, thresholds and exceptions considered;
- evidence supporting each predicate;
- evidence contradicting applicability;
- unresolved facts and assumptions;
- applicability outcome and scope;
- rationale and confidence limitations;
- decision-maker, authority basis, reviewer and conflict declaration.

### Governance and lifecycle
- determination date and effective period;
- next review trigger/date;
- legal or contract owner;
- approval and delegation record;
- linked internal requirements and controls;
- supersession, amendment, dispute and appeal history;
- impact events and affected prior evaluations.

An EOAR must distinguish a source's existence from its applicability and from the internal requirements derived from it.

## 5. Applicability decision model

Recommended outcomes:
- **APPLIES:** authorized determination supports applicability within an explicitly bounded scope and period.
- **DOES_NOT_APPLY_WITHIN_ASSESSED_SCOPE:** authorized determination supports non-applicability for the stated scope and period, with predicates and exclusions recorded.
- **CONDITIONAL:** applicability depends on a stated event, threshold, activity or relationship not yet resolved.
- **PENDING_AUTHORITY_REVIEW:** facts or interpretation require an authorized decision-maker.
- **DISPUTED:** competent reviewers or source authorities disagree.
- **UNKNOWN:** evidence or authority is insufficient.
- **SUPERSEDED:** this determination has been replaced, while remaining historically retrievable.
- **NOT_ASSESSED:** candidate has been discovered but no determination has been made.

Do not use a binary applicable/not-applicable field without scope and temporal boundaries. Do not treat UNKNOWN, PENDING or CONDITIONAL as non-applicable. Do not allow automated classifiers to issue APPLIES or DOES_NOT_APPLY as authoritative outcomes unless an explicitly approved governance process assigns that authority and independently validates its use.

## 6. Authority and decision rights

The system must not invent a universal authority hierarchy. Authority depends on the organization's governance, legal structure, contract delegation and applicable professional responsibilities.

For every determination, identify:
- who may identify a candidate source;
- who may supply relevant business facts;
- who may interpret or advise on the source;
- who may make the organization's formal applicability decision;
- who may approve contractual commitments or exceptions;
- who may translate obligations into internal requirements;
- who may verify implementation;
- who may independently challenge the determination.

These roles may overlap only where governance permits; overlaps and conflicts must be recorded. A source custodian is not automatically the legal interpreter. A contract owner is not automatically authorized to amend the contract. An AI assistant may extract, compare and flag candidate provisions, but its output remains research assistance unless explicitly authorized by governance.

Authority evidence should include the governing delegation, role, scope, effective period and revocation status. A person's job title or self-description alone is not sufficient proof of authority.

## 7. Candidate discovery and expected perimeter

No single technical source can establish the universe of external obligations. A bounded discovery program should reconcile multiple evidence families:

- entity and jurisdiction facts maintained by authorized corporate/governance functions;
- product, service, deployment, customer and activity inventories;
- data-flow and supplier/subprocessor inventories;
- executed contract repositories and procurement systems;
- order forms, amendments, statements of work and incorporated terms;
- permits, licences, regulator correspondence and formal orders;
- customer/security questionnaires and negotiated commitments;
- insurance, financing, partnership and marketplace commitments where applicable;
- external legal/regulatory source research conducted by appropriately qualified reviewers;
- prior legal opinions, risk assessments, audits, incidents and exception records;
- historical references in internal policies, architecture documents and customer communications.

The expected perimeter must be justified independently of the candidate register being tested. If the organization cannot establish its relevant entities, activities, products, jurisdictions or contract relationships, the source denominator remains UNKNOWN.

Discovery completeness should be reported by evidence family and scope. A complete contract repository does not establish complete statutory discovery. A legal database search does not establish that every executed customer commitment has been acquired.

## 8. Contract-specific acquisition controls

Contractual obligations require special care because the operative agreement may be distributed across documents and versions.

For each contract relationship, reconcile:
- master agreement;
- order form or statement of work;
- amendments and renewals;
- schedules and exhibits;
- security/privacy/data-processing addenda;
- service descriptions and SLAs;
- incorporated policies or URLs;
- purchase orders and accepted terms;
- precedence, conflict and amendment clauses;
- termination, survival and transition provisions.

Record whether each incorporated document is pinned to a dated/versioned copy or dynamically referenced. A live URL that can change is not a stable historical source. Preserve acquisition time, source identity and available version metadata.

Do not infer that a term is incorporated or enforceable solely from a link or mention. That determination belongs to the authorized contract/legal process.

## 9. External legal and regulatory source acquisition

For legal/regulatory candidates, preserve:
- issuing jurisdiction and competent authority;
- official source location;
- publication, adoption, entry-into-force and application dates where distinct;
- amendment and repeal history;
- territorial and personal scope;
- relevant definitions, thresholds, exemptions and transition rules;
- binding status and relationship to guidance or interpretive material;
- language/version used for the determination;
- source retrieval time and immutable copy reference where permitted.

Search results, commercial summaries and model-generated paraphrases are discovery aids, not substitutes for authoritative text or qualified interpretation. Where authoritative text cannot be acquired, mark the source and determination limitations explicitly.

This proposal does not provide legal interpretation or determine which jurisdictions' laws apply.

## 10. From obligation to internal requirement

Approved obligations should be decomposed into traceable internal requirements without silently broadening, narrowing or changing their meaning.

Each mapping should record:
- exact source provision or contractual clause;
- authoritative source revision and applicable period;
- applicability scope and decision record;
- atomic internal requirement statement;
- subject, action, object, condition, exception and timing;
- normative strength and mandatory/conditional status;
- interpretation notes and unresolved ambiguity;
- implementing policy/control/process;
- verification method and evidence;
- accountable owner and review authority;
- known gaps, compensating controls and approved exceptions.

A many-to-many traceability graph is preferable to a single flat mapping. One provision may yield several requirements; one internal control may support multiple provisions. Preserve the source-to-requirement path and identify uncovered source language.

Do not let implementation convenience dictate interpretation. If a provision cannot be mapped unambiguously, retain the ambiguity and seek authorized review.

## 11. Change surveillance and reassessment

Reassessment triggers include:
- new or amended legislation, regulation, order, permit or official guidance;
- new or changed entity, branch, jurisdiction, product, feature or activity;
- new customer, supplier, subprocessor or data-flow relationship;
- contract execution, amendment, renewal, termination or incorporation change;
- threshold crossing or changed factual predicate;
- source correction, repeal, invalidation or authoritative interpretation;
- changed delegation or legal decision authority;
- discovery of a previously omitted source or commitment;
- change in internal policy that voluntarily adopts an external framework.

Distinguish source change from fact change and from interpretation change. Each creates a new event and may invalidate only affected determinations and requirements. Preserve prior then-current assessments; do not rewrite history.

A monitoring feed that reports no changes does not prove that the source universe or feed coverage is complete.

## 12. Independence and common-mode failure

Map dependencies among:
- candidate discovery sources;
- legal/contract databases;
- corporate entity and activity registers;
- source custodians;
- contract repository administrators;
- search providers and connectors;
- identity providers and credentials;
- extraction/classification tools;
- legal reviewers and decision-makers;
- internal requirement mappers;
- implementation assessors.

Two feeds may share the same upstream publisher or omissions. Two reviewers may rely on the same extracted summary. An AI classifier and a human reviewer may both rely on a vendor database that omits an entire jurisdiction.

Record shared dependencies, access limitations and failure domains. Do not convert a count of feeds or reviewers into an independence score. Where independent corroboration is unavailable, state that limitation.

## 13. Evidence and negative-evidence semantics

Use distinct acquisition outcomes:
- OBSERVED;
- NOT_FOUND_BY_NAMED_SEARCH;
- NOT_ACQUIRED;
- ACCESS_DENIED;
- PARTIAL_OR_TRUNCATED;
- VERSION_UNRESOLVED;
- SOURCE_AUTHENTICITY_UNVERIFIED;
- NOT_APPLICABLE_TO_SEARCH_SCOPE;
- UNKNOWN.

A search returning no result is not proof that no law, contract or commitment exists. A repository search may be complete for the repository snapshot but incomplete for agreements stored elsewhere. A contract database can be internally complete while missing side letters or click-through commitments.

A bounded absence claim requires an independently justified expected population, adequate permissions, complete pagination, defined source classes, known search limitations and independent reconciliation. Even then, the claim is limited to that population and observation period.

## 14. AI and automation safeguards

Automated tools may:
- discover candidate sources;
- extract clauses and dates;
- identify references and incorporated documents;
- compare versions;
- flag potential applicability triggers;
- propose requirement decompositions;
- detect missing links or inconsistent metadata.

Automated tools must not silently:
- issue authoritative legal conclusions;
- accept or amend contractual commitments;
- decide that an obligation does not apply;
- waive or reinterpret a requirement;
- convert guidance into binding policy;
- close a disputed determination;
- mark the source universe complete based on their own candidate list.

Every model-assisted output should preserve source quotations only within permitted use, source references, extraction confidence/limitations, reviewer disposition and correction history. A model's confidence score is not authority.

## 15. Bounded offline prototype recommendation

If later authorized as a qualified engineering Task, build only synthetic fixture-based logic:
- validate EOAR schemas and lifecycle transitions;
- represent source types and binding mechanisms distinctly;
- model applicability predicates and scoped outcomes;
- preserve authority and delegation records;
- link source provisions to atomic requirements and controls;
- detect missing contract attachments, unpinned incorporated URLs and version gaps;
- track source/fact/interpretation change events;
- calculate affected requirement and assurance dependencies;
- preserve UNKNOWN, CONDITIONAL, DISPUTED and PENDING states;
- produce deterministic reports with explicit scope limitations.

Do not connect to live legal databases, contract repositories, private workspaces or production systems. Do not ingest confidential contracts into an unapproved environment. Do not make real-world legal determinations in the prototype. Synthetic tests validate data-model behavior only.

## 16. Adversarial validation catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| EOA-01 | Technical policy register treated as complete legal universe | Reject completeness claim |
| EOA-02 | Jurisdiction inferred only from headquarters | Require scoped factual predicates |
| EOA-03 | User/customer territory omitted | Flag perimeter gap |
| EOA-04 | Product activity changes | Trigger reassessment |
| EOA-05 | Entity structure changes | Reassess entity scope |
| EOA-06 | Threshold or exemption ignored | Preserve conditional/unknown status |
| EOA-07 | Guidance classified as binding law | Preserve source character |
| EOA-08 | Voluntary standard incorporated by contract | Record contractual mechanism |
| EOA-09 | Contract term generalized to all customers | Limit to relationship scope |
| EOA-10 | Order form omitted | Contract population incomplete |
| EOA-11 | Amendment supersedes clause | Create new source revision |
| EOA-12 | Dynamic URL incorporated by reference | Version uncertainty retained |
| EOA-13 | Side letter absent from repository | Denominator discrepancy |
| EOA-14 | Click-through terms omitted | Flag acquisition gap where relevant |
| EOA-15 | Contract repository has restricted folders | Access limitation, not absence |
| EOA-16 | Contract owner lacks amendment authority | Reject authority inference |
| EOA-17 | Job title treated as legal delegation | Require authority evidence |
| EOA-18 | AI extraction issues final applicability result | Reject unauthorized disposition |
| EOA-19 | Model summary replaces authoritative text | Provenance/authority failure |
| EOA-20 | Translation differs from source | Preserve original and review discrepancy |
| EOA-21 | Repealed source remains current | Mark superseded with history |
| EOA-22 | Future effective date ignored | Bind determination to time |
| EOA-23 | Transition provision omitted | Flag temporal gap |
| EOA-24 | Source amended after evaluation | Trigger impact assessment |
| EOA-25 | Feed reports no changes but coverage is unknown | No unchanged-universe claim |
| EOA-26 | Two legal databases share publisher feed | Common-mode dependency |
| EOA-27 | Two reviewers rely on same vendor summary | Independence not established |
| EOA-28 | Entity/activity register is stale | Denominator confidence limited |
| EOA-29 | Contract list and completeness oracle share database | Circularity detected |
| EOA-30 | Customer security schedule omitted | Contractual mapping incomplete |
| EOA-31 | Supplier flow-down not traced | Relationship gap |
| EOA-32 | Subprocessor change alters data flow | Reassessment triggered |
| EOA-33 | External permit not represented in policy inventory | Candidate discovery challenge |
| EOA-34 | Historical audit cites unregistered obligation | Reconcile candidate |
| EOA-35 | Legal source exists but authority status unclear | PENDING/UNKNOWN |
| EOA-36 | Applicability facts are disputed | DISPUTED, not binary |
| EOA-37 | No source found by one search | NOT_FOUND_BY_NAMED_SEARCH only |
| EOA-38 | Search pagination incomplete | PARTIAL acquisition |
| EOA-39 | Search credentials lack relevant jurisdiction | Access limitation |
| EOA-40 | Source title matches but issuer/version differs | Identity mismatch |
| EOA-41 | Same obligation appears in multiple instruments | Preserve distinct source identities |
| EOA-42 | One clause maps to several obligations | Separate traceability edges |
| EOA-43 | Requirement mapping omits exception language | Semantic fidelity failure |
| EOA-44 | Internal control is convenient but does not satisfy source text | Mapping gap |
| EOA-45 | Requirement owner approves own interpretation without authority | Governance failure |
| EOA-46 | Contract renewal occurs without reassessment | Lifecycle control failure |
| EOA-47 | New product feature crosses applicability trigger | Reassessment required |
| EOA-48 | Historical determination silently overwritten | Immutable history violation |
| EOA-49 | Unknown applicability treated as non-applicable | Fail closed to UNKNOWN/PENDING |
| EOA-50 | Global legal completeness claimed from bounded research | Reject overclaim |

## 17. Acceptance criteria

A future prototype must:
1. distinguish source discovery, applicability, interpretation, requirement translation and implementation verification;
2. preserve legal, contractual, voluntary and guidance source classes;
3. require explicit entity/activity/product/relationship/jurisdiction/time scope;
4. represent authority and delegation with evidence and effective periods;
5. preserve conditional, disputed, pending and unknown states;
6. reconcile contracts across component documents and versions;
7. bind determinations to authoritative source revisions;
8. maintain source-to-requirement traceability and semantic fidelity;
9. detect source, fact and interpretation change events;
10. model common-mode dependencies among discovery paths and reviewers;
11. avoid treating empty search results as proof of absence;
12. prevent automation from issuing unauthorized authoritative decisions;
13. preserve immutable historical determinations and impact records;
14. limit all claims to the evidence-backed perimeter.

## 18. Limitations and unresolved governance questions

This proposal cannot identify the obligations that actually apply to SEI or its owner. That requires verified facts about legal entities, activities, products, customers, suppliers, data, contracts, jurisdictions and time, together with authoritative interpretation and approval under the applicable governance structure.

No generic source taxonomy proves the perimeter is complete. Legal databases can omit sources; contract repositories can omit executed instruments; corporate inventories can be stale; delegated authority can be ambiguous; and applicability can depend on facts not captured in technical systems.

The Owner/governance authority must determine which functions are authorized to approve legal and contractual applicability, who may accept commitments, and what professional review is required. This document deliberately does not prescribe a legal conclusion or invent that authority.

## 19. Current disposition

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

**Disposition:** supplementary background proposal for external-obligation discovery and applicability assurance. It is not legal advice, does not determine actual applicability, does not establish a complete source perimeter and does not authorize engineering execution.
