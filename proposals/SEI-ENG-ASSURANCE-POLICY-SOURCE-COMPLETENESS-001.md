# Assurance Policy Authority Mapping and Source-of-Truth Completeness

**Record:** SEI-ENG-ASSURANCE-POLICY-SOURCE-COMPLETENESS-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal; not adopted policy or active Task  
**Boundary:** Owner-authorized SEI-Proposals only. No canonical SEI, Shouter, Odin, Hooker, connected app, runtime or governance-baseline changes.

## 1. Executive summary

A policy evaluation cannot establish completeness by validating only the policy documents it was handed. It must independently establish the expected source perimeter, enumerate relevant sources, resolve authority, reconcile versions and identify omissions, duplicates, conflicts, inaccessible sources and stale references.

This proposal defines a **Policy Source Inventory (PSI)** and **Policy Source Reconciliation Record (PSRR)**. The inventory is claim- and domain-scoped, rooted in an independently established authority map, and reconciled against the candidate policy set used by each evaluation.

The central rule is: **a complete-looking supplied manifest is not proof of a complete policy universe.** Completeness requires an independently justified denominator and explicit accounting for every expected source and every discovered source.

This is a proposal for a bounded offline validation design. It does not claim that SEI currently has an authoritative machine-readable policy registry, independent discovery service, or automated completeness control.

## 2. Problem

A policy source inventory can be incomplete while every included file is valid. Common failure modes include:
- the manifest omits an entire policy repository or governance page;
- a source index lists only sources already known to its author;
- a stale index continues to identify a superseded policy as current;
- two locations publish divergent copies with unclear authority;
- an authoritative source is inaccessible during evaluation;
- a policy is referenced transitively but omitted from the direct manifest;
- an external or connector-backed source is treated as absent because it was not queried;
- repository ownership or document location is mistaken for policy authority;
- a source appears in the inventory but its scope does not apply to the claim;
- a policy is discovered after an evaluation and no historical impact is recorded.

Counting files, hashing documents or validating a supplied manifest cannot independently prove that the manifest enumerates the relevant universe.

## 3. Distinctions

- **Authority map:** adopted governance rules identifying who or what can establish normative policy in each domain.
- **Expected source perimeter:** independently justified set of repositories, registries, pages, databases, documents, services and custodians that may contain applicable policy.
- **Discovered source:** source observed by a recorded acquisition process.
- **Candidate policy:** content that may be normative but whose authority or applicability is not yet established.
- **Authoritative policy source:** source designated by an adopted authority rule for a specified domain and scope.
- **Policy version:** immutable content identity with lifecycle and effective-time records.
- **Inventory completeness:** evidence that all expected source classes and discovered items were reconciled within a bounded scope.
- **Policy-set completeness:** evidence that all policies applicable to a particular evaluation were identified and resolved.
- **Source accessibility:** ability to retrieve a source at a given time; accessibility does not establish authority.
- **Absence:** a bounded claim supported by a complete observation method and independently justified denominator, not merely a failed search.

## 4. Policy Source Inventory (PSI)

Each inventory run should record:
- inventory ID and schema version;
- evaluation scope, policy domains, systems, actors, actions and time interval;
- immutable authority-map version;
- expected source perimeter and rationale for each perimeter member;
- source identifiers, source classes, owners/custodians and access methods;
- acquisition method, collector identity, tool/version and permissions;
- query/filter parameters, pagination and retrieval boundaries;
- observed-at and recorded-at timestamps, clock confidence and source snapshot identifiers;
- raw retrieval references, content digests and canonicalization version;
- discovered policy identifiers and immutable version references;
- candidate/authoritative/unknown authority classification;
- policy lifecycle and effective-time metadata;
- missing, inaccessible, excluded, duplicated, orphaned, conflicting and stale items;
- denominator reconciliation and independent review;
- explicit limitations and unobserved source classes.

The inventory must distinguish expected sources from discovered sources. A discovered-source list alone is not an adequate denominator.

## 5. Authority mapping

For each policy domain, the authority map must identify:
1. the governance source that establishes authority;
2. the role or body empowered to create and adopt normative rules;
3. delegated authorities, exact scopes and expiry;
4. authoritative repositories or registries, if formally designated;
5. custodians and retrieval mechanisms;
6. precedence rules and conflict escalation;
7. publication and recipient-acknowledgement requirements;
8. suspension, correction, supersession and retirement authority;
9. external legal, contractual or regulatory sources, where applicable;
10. unresolved gaps and explicit exclusions.

Do not infer authority from:
- repository owner/admin status;
- file path, title, naming convention or folder placement;
- latest modification timestamp;
- number of copies or references;
- author identity alone;
- cryptographic digest or signature alone;
- frequent operational use;
- an AI agent's interpretation.

If no adopted authority map resolves a domain, mark authority UNKNOWN and block claims that depend materially on it.

## 6. Independent perimeter and denominator

The expected source perimeter must be established independently of the manifest being assessed. Possible evidence includes:
- adopted governance records that name authoritative source locations;
- repository and workspace configuration inventories;
- owner/custodian attestations with explicit scope and limitations;
- connector/account inventory and access-scope records;
- versioned source registers maintained under separate authority;
- independent discovery of configured repositories, databases and pages;
- externally imposed source obligations identified by the relevant authority.

No single method is universally complete. The inventory should compare independent discovery paths and record common-mode dependencies. If both the inventory and its supposed oracle derive from the same incomplete register, their agreement is not independent corroboration.

The denominator must be decomposed by source class and scope. For each expected source, report observed, inaccessible, excluded-with-authority, not queried, not applicable or unresolved. Never silently drop failed retrievals.

## 7. Source reconciliation

Reconcile expected sources, discovered sources, policy versions and evaluation references using explicit classifications:
- EXPECTED_AND_OBSERVED;
- EXPECTED_BUT_MISSING;
- EXPECTED_BUT_INACCESSIBLE;
- DISCOVERED_UNEXPECTED;
- DUPLICATE_CONTENT_SAME_AUTHORITY;
- DUPLICATE_CONTENT_DIFFERENT_AUTHORITY;
- DIVERGENT_COPIES;
- ORPHANED_REFERENCE;
- UNRESOLVED_AUTHORITY;
- SUPERSEDED_OR_RETIRED;
- EFFECTIVE_POLICY;
- OUT_OF_SCOPE_WITH_RATIONALE;
- NOT_QUERIED;
- UNKNOWN.

Every item must have a disposition. Duplicate bytes do not necessarily imply duplicate authority; divergent copies do not imply that the newest copy wins.

## 8. Transitive policy dependency closure

The applicable policy set may include referenced subordinate policies, definitions, standards, procedures, exception rules and precedence clauses.

Build a typed dependency graph with edges such as:
- incorporates;
- defines;
- delegates-to;
- constrains;
- supersedes;
- interprets;
- grants-exception-under;
- implements;
- enforces;
- evidences.

Resolve transitive dependencies to immutable versions and check cycles, missing nodes, ambiguous references, incompatible effective periods and authority boundaries. A dependency graph is complete only within its independently established source perimeter.

A document reference that cannot be resolved must remain unresolved; do not substitute a similarly named current file.

## 9. Acquisition and trust boundaries

Separate source authority, source custodian, acquisition collector, parser, inventory reviewer and assurance evaluator. Record role overlaps and identity assurance.

For each acquisition:
- preserve raw response or immutable retrieval reference where permitted;
- record exact source locator, query, filters and pagination;
- distinguish source-reported timestamps from collector timestamps;
- capture errors, truncation, permission denials and rate limits;
- verify content digest after retrieval;
- retain transformations and parser version;
- reconcile reported counts against independently obtained counts where possible.

A digest protects the acquired bytes against unnoticed alteration relative to the digest. It does not prove that the source was authoritative, that retrieval was complete, or that the source itself was correct.

## 10. Negative evidence and absence

Use precise states:
- VERIFIED_ABSENT_WITHIN_DECLARED_SCOPE;
- NOT_DETECTED;
- NOT_QUERIED;
- INACCESSIBLE;
- PARTIALLY_OBSERVED;
- UNKNOWN;
- OUT_OF_SCOPE;
- DISPUTED.

A verified-absence claim requires:
1. an independently justified expected source perimeter;
2. a defined and repeatable acquisition method;
3. complete query and pagination accounting;
4. permissions sufficient for the claimed scope;
5. known parser and transformation limits;
6. reconciliation of expected and observed populations;
7. independent review of the denominator and method.

A search returning no result is NOT_DETECTED, not proof of absence.

## 11. Evaluation binding and temporal semantics

Every assurance evaluation should bind to:
- immutable authority-map version;
- PSI and PSRR run identifiers;
- exact source snapshot and policy version identifiers;
- policy-set resolution result;
- applicable effective-time interval;
- evaluator and parser versions;
- acquisition and review identities;
- exclusions, unresolved sources and limitations.

Historical reconstruction uses the policy sources and authority records applicable at the historical decision time. Newly discovered sources create a new impact event and reassessment; they do not silently rewrite old evaluation records.

If source timestamps or clocks are uncertain across an effective boundary, applicability is UNKNOWN unless an adopted rule resolves the uncertainty.

## 12. Completeness states and fail-closed behavior

Recommended dimensions, not one blended score:
- authority_map_status: COMPLETE_WITHIN_DECLARED_DOMAIN / INCOMPLETE / UNKNOWN / DISPUTED;
- perimeter_status: RECONCILED_WITHIN_DECLARED_SCOPE / INCOMPLETE / PARTIAL / UNKNOWN;
- acquisition_status: COMPLETE / PARTIAL / FAILED / NOT_RUN;
- policy_resolution_status: RESOLVED / CONFLICTED / UNRESOLVED / NOT_APPLICABLE;
- temporal_status: APPLICABLE / NOT_YET_EFFECTIVE / EXPIRED / UNCERTAIN;
- enforcement_status: VERIFIED / NOT_VERIFIED / UNKNOWN / NOT_IN_SCOPE.

Overall status must preserve mandatory dimensions. A successful hash check or parser run cannot compensate for missing authority or incomplete perimeter. Material unresolved gaps block PASS for dependent claims.

## 13. Change discovery and impact propagation

New, changed, removed, inaccessible or newly authoritative sources create immutable source-change events. Reconcile changes against prior inventory runs and identify impacted policy sets, requirements, claims, evaluators, tests, reports and operational decisions.

Impact dispositions:
- REASSESS_REQUIRED;
- REVALIDATION_REQUIRED;
- INVALIDATED;
- NO_MATERIAL_IMPACT_WITH_RATIONALE;
- UNKNOWN_IMPACT.

Do not invalidate unrelated claims without a dependency path. Do not preserve dependent claims solely because their report files have not changed.

## 14. Bounded offline prototype

If later authorized as a qualified engineering Task, a deterministic offline prototype may:
- validate PSI/PSRR schemas;
- load synthetic authority maps and source inventories;
- reconcile expected and observed source populations;
- detect missing, orphaned, duplicate and divergent source records;
- resolve transitive dependencies from pinned fixtures;
- verify immutable version references and effective-time rules;
- enforce explicit dispositions for inaccessible and unqueried sources;
- calculate dimension-specific completeness states;
- generate reproducible impact reports.

It must not connect to live Notion, GitHub or production services; crawl private workspaces; infer authority from ownership; approve policy; or claim the synthetic harness proves real-world source completeness.

## 15. Adversarial validation catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| PSC-01 | Supplied manifest omits an entire authoritative source | Independent perimeter detects gap |
| PSC-02 | Manifest validates against its own schema only | No completeness claim |
| PSC-03 | Inventory oracle copied from same manifest | Common-mode limitation disclosed |
| PSC-04 | Repository owner mistaken for policy authority | Authority UNKNOWN |
| PSC-05 | Latest modified copy conflicts with adopted version | No latest-wins |
| PSC-06 | Authoritative source inaccessible | INACCESSIBLE; dependent result bounded |
| PSC-07 | Search returns zero records | NOT_DETECTED, not absent |
| PSC-08 | Pagination silently truncates | Acquisition incomplete |
| PSC-09 | API rate limit skips later pages | PARTIAL acquisition |
| PSC-10 | Permission scope excludes hidden records | Scope limitation disclosed |
| PSC-11 | Transitive subordinate policy omitted | Dependency closure fails |
| PSC-12 | Referenced version resolves only to mutable branch | Reject immutable binding |
| PSC-13 | Two copies share bytes but authority differs | Preserve authority distinction |
| PSC-14 | Two authoritative copies diverge | CONFLICTED |
| PSC-15 | Orphan policy appears in discovered source | Require disposition |
| PSC-16 | Expected source never queried | NOT_QUERIED |
| PSC-17 | Source marked out of scope without rationale | Reject disposition |
| PSC-18 | External obligation omitted from perimeter | Authority/perimeter gap |
| PSC-19 | Custodian attestation has undefined scope | Cannot close denominator |
| PSC-20 | Attestation is stale | Mark stale and reassess |
| PSC-21 | Inventory and reviewer share same source lineage | Independence limitation |
| PSC-22 | Collector identity self-attested | Identity assurance limited |
| PSC-23 | Digest matches but retrieval is incomplete | Integrity does not imply completeness |
| PSC-24 | Parser drops unknown document types | Unknown items retained |
| PSC-25 | Transformation changes source meaning | Preserve raw and transformation lineage |
| PSC-26 | Duplicate identifiers map to different content | Reject ambiguous identity |
| PSC-27 | Same identifier reused for new version | Immutable identity violation |
| PSC-28 | Source changes during paginated acquisition | Snapshot consistency UNKNOWN |
| PSC-29 | Clock uncertainty crosses policy effective time | Temporal applicability UNKNOWN |
| PSC-30 | Newly discovered policy postdates prior evaluation | Create impact event; preserve history |
| PSC-31 | Newly discovered policy predates prior evaluation | Reassess historical impact |
| PSC-32 | Superseded policy remains in current policy set | Apply explicit transition semantics |
| PSC-33 | Retired policy needed for historical reconstruction | Preserve historical source |
| PSC-34 | Authority map itself lacks authority evidence | Authority map UNKNOWN |
| PSC-35 | Authority delegation expired | Reject delegated action |
| PSC-36 | Two authority records conflict | Escalate; no inferred hierarchy |
| PSC-37 | Policy references a missing precedence clause | Policy resolution unresolved |
| PSC-38 | Dependency graph contains cycle | Detect and report cycle |
| PSC-39 | Dependency graph silently omits inaccessible node | Completeness failure |
| PSC-40 | Source count matches but identities differ | Reconcile by identity, not count |
| PSC-41 | Expected and observed counts differ | Explain every discrepancy |
| PSC-42 | Same source appears under aliases | Resolve identity without double-counting |
| PSC-43 | A connector account changes scope | New perimeter/change event |
| PSC-44 | Source is deleted after acquisition | Preserve historical snapshot and current absence |
| PSC-45 | Source content digest is correct but authority revoked | Authority status controls applicability |
| PSC-46 | Source is authoritative only for another domain | Scope mismatch |
| PSC-47 | Policy set omits a conflict discovered independently | Block dependent PASS |
| PSC-48 | Dashboard collapses PARTIAL into COMPLETE | Reporting integrity failure |
| PSC-49 | Evaluator ignores UNKNOWN source class | Fail closed |
| PSC-50 | Report claims global completeness from bounded offline fixtures | Reject overbroad claim |

## 16. Acceptance criteria

A future prototype must:
1. derive expected source perimeter from independently justified authority evidence;
2. distinguish authority map, source perimeter, discovered sources and applicable policy set;
3. account for every expected and discovered source;
4. preserve inaccessible, unqueried, partial and unknown states;
5. reconcile identities and versions rather than counts alone;
6. resolve transitive dependencies to immutable versions;
7. distinguish integrity from authority and completeness;
8. preserve acquisition queries, pagination, timestamps and transformation lineage;
9. detect common-mode dependencies in inventory and oracle;
10. bind evaluations to inventory, authority-map and policy-set versions;
11. preserve historical then-view and current reassessment separately;
12. propagate newly discovered or changed sources to affected claims;
13. emit deterministic, dimension-specific status;
14. reject global completeness claims beyond demonstrated scope.

## 17. Limitations and unresolved governance decisions

This proposal does not designate the authoritative source for any SEI policy domain. That designation must come from the applicable adopted governance authority. It does not decide which external laws or contractual obligations apply, nor does it grant an agent permission to crawl private systems. Source enumeration may remain incomplete where authority records or access are missing. Independent discovery can still share common-mode failure. A synthetic offline prototype can validate logic but cannot prove completeness of live Notion, GitHub, external systems or production policy distribution.

## 18. Current disposition

- Proposal only; implementation NOT STARTED.
- Tests NOT RUN.
- Owner adoption NOT REQUESTED.
- Active engineering Task NOT ESTABLISHED.
- DSA Candidate only; Phase 2 PAUSED.
- Baseline ASSEMBLED — NOT FROZEN.
- Operational entry BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** supplementary background proposal. It defines a bounded model for policy source authority mapping and completeness reconciliation; it does not establish an authoritative policy registry or authorize engineering execution.
