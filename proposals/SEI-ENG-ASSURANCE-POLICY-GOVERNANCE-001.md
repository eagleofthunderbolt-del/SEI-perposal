# Assurance Policy Governance and Change Control

**Record:** SEI-ENG-ASSURANCE-POLICY-GOVERNANCE-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Related:** Requirement Integrity, Claim Composition, Claim Evolution, Change Impact, Evidence Freshness, Evidence Conflict, Lifecycle Authority and Dependency Graph proposals.  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or production changes.

## 1. Executive summary

An assurance result is only as defensible as the policy that defines its requirements, evidence rules, evaluation semantics, authority and permitted dispositions. A perfectly reproducible evaluator can consistently apply an invalid, obsolete, incomplete, unauthorized or internally inconsistent policy. Reproducibility is not legitimacy.

This proposal defines a **Policy Governance Record (PGR)** and a controlled policy lifecycle. It separates policy authority from document location, policy integrity from legitimacy, approval from technical enforcement, effective date from publication date, policy version from evaluator version, and prospective changes from historical reinterpretation.

The central rule is:

**Every assurance evaluation must identify the exact policy set and versions it applied, establish that those policies were authoritative and effective for the evaluation scope and time, and preserve the decision basis. A policy change must not silently rewrite prior evaluations or acquire authority merely through repository presence, recency, signature, or repeated use.**

No live SEI policy registry, policy enforcement gateway, cryptographic approval mechanism, or automated policy-change control is asserted to exist.

## 2. Problem statement

Policy defects can invalidate assurance even where evidence collection and evaluation code behave exactly as designed. Examples include:
- a technically intact policy file with no authorized adoption record;
- two active policies that prescribe incompatible outcomes;
- a newer draft accidentally treated as effective;
- an approval that exceeds the approver's delegated authority;
- a policy change applied retroactively without an explicit governance decision;
- an evaluator using a different policy version than the report declares;
- an emergency override with no expiry or review;
- an obsolete policy remaining operationally referenced after supersession;
- a policy whose requirements are impossible to verify or whose scope is ambiguous;
- a valid policy whose enforcement is merely assumed from documentation.

Naive controls fail:
- “latest file wins” confuses chronology with authority;
- a Git commit or file hash proves neither adoption nor authority;
- a signature may authenticate an approver but not prove that the approver had authority;
- approval does not prove implementation or enforcement;
- successful conformance tests do not establish that the policy itself is correct or complete;
- updating a policy document without impact analysis can invalidate claims, tests, reports and operational reliance;
- retroactive edits destroy the ability to reconstruct what rule governed a past decision.

## 3. Definitions

- **Policy:** normative rule set governing requirements, evidence, evaluation, decisions or permitted actions.
- **Policy source:** artifact or record that states or carries a policy.
- **Policy authority:** documented authority to establish, amend, interpret, suspend or retire a policy within a defined domain and scope.
- **Policy adoption:** recorded decision by an authorized authority making a specific policy version normative.
- **Policy publication:** making a policy artifact available; publication alone does not establish adoption.
- **Policy version:** immutable identity for a specific policy content and schema.
- **Policy set:** the complete set of policy versions applicable to a defined evaluation scope.
- **Policy applicability:** whether a policy governs a subject, scope, actor, action and time.
- **Policy conflict:** incompatible active requirements, authorities, interpretations or lifecycle records.
- **Policy exception:** explicitly authorized, bounded deviation from a policy requirement where the governing policy permits exceptions.
- **Waiver:** authorized disposition that a specified requirement need not be met for a bounded scope; it is not evidence that the requirement was met.
- **Emergency override:** time-limited authority to contain an urgent situation under a predefined procedure; it is not a silent policy amendment.
- **Enforcement evidence:** evidence that a control actually applies the policy in the relevant execution surface.
- **Historical evaluation:** evaluation reconstructed under the policy and evidence available at the recorded decision time.
- **Current reassessment:** new evaluation using current policy and current evidence, without rewriting historical results.

## 4. Policy Governance Record (PGR)

Each policy version and each lifecycle decision must be represented by immutable, linked records.

### 4.1 Policy-version record

Required fields:
- globally unique policy ID and immutable version ID;
- schema version and canonical content digest;
- complete content or resolvable immutable artifact reference;
- title, policy domain, owner and scope;
- normative status: DRAFT, PROPOSED, ADOPTED, EFFECTIVE, SUSPENDED, SUPERSEDED, RETIRED, REJECTED or DISPUTED;
- authority basis and source decision references;
- approving authority, identity assurance and delegated-authority scope;
- approval decision ID, date and evidence;
- publication time, adoption time, effective-from and effective-until;
- predecessor, successor and supersession relationships;
- dependencies, referenced policies and precedence clauses;
- requirements and machine-readable rule identifiers where available;
- exceptions, waivers and emergency provisions;
- enforcement surfaces and verification status;
- review cadence, expiry and review triggers;
- known limitations, unresolved ambiguity and dissent;
- change rationale and impact assessment reference.

### 4.2 Lifecycle-decision record

Each proposal, adoption, amendment, suspension, exception, waiver, override, interpretation or retirement is a separate immutable event. It records:
- decision ID and event type;
- exact policy version(s) affected;
- proposer and decision-maker identities;
- authority and delegation evidence;
- conflict-of-interest declarations;
- required reviewers and actual review evidence;
- decision, rationale, rejected alternatives and dissent;
- scope, effective time and expiry;
- conditions, rollback or restoration criteria;
- impact assessment and affected assurance claims;
- publication and recipient-retrieval evidence;
- enforcement verification status.

A mutable status field may be presented as a derived view, but it must be reconstructible from the append-only lifecycle history.

## 5. Authority and policy hierarchy

Policy authority must be explicit, domain-specific and bounded. A registry should not invent a universal hierarchy from document location, file names, authorship, timestamps or technical format.

For each policy domain, the governance baseline must identify:
1. the authority empowered to establish the governing rule;
2. the authority empowered to approve amendments;
3. any required consultation or independent challenge;
4. the scope and limits of delegated authority;
5. the precedence rule for conflicts;
6. how ambiguity or missing authority is escalated;
7. whether emergency action is permitted and under what constraints.

Where two apparently authoritative rules conflict and no adopted precedence rule resolves them, classify the policy set as CONFLICTED or UNKNOWN for the affected scope. Do not select the newest, most convenient or most frequently cited rule.

A policy may delegate technical interpretation but cannot silently delegate Owner-level governance authority. Technical evaluators may report ambiguity or nonconformance; they do not acquire policy-making authority through implementation.

## 6. Policy lifecycle and state transitions

Recommended lifecycle:
1. DRAFT: editable working material; no normative effect.
2. PROPOSED: immutable candidate submitted for review.
3. REVIEWED: required challenge and disposition evidence recorded; not yet adopted.
4. ADOPTED: authorized governance decision recorded.
5. EFFECTIVE: the version is applicable from its effective time and scope.
6. SUSPENDED: temporary non-reliance under an authorized action; prior history preserved.
7. SUPERSEDED: replaced under an explicit successor rule.
8. RETIRED: no longer applicable prospectively, subject to historical retention.
9. REJECTED: proposal not adopted.
10. DISPUTED: authority, integrity, applicability or interpretation is under material challenge.

State transitions require explicit guards. In particular:
- DRAFT or PROPOSED cannot be treated as EFFECTIVE.
- ADOPTED does not automatically mean technically enforced.
- EFFECTIVE requires a valid adoption, authority, scope and effective-time record.
- SUSPENSION requires an authorized reason, scope, start time, review deadline and restoration or retirement path.
- SUPERSEDED requires an identified successor and explicit transition semantics.
- RETIRED policies remain available for historical reconstruction.
- DISPUTED policy status must prevent unsupported reliance where the disputed issue is material.

No state transition may erase prior events or overwrite the exact content previously evaluated.

## 7. Change classification and control

Classify changes before approval:
- **Editorial:** wording/layout change demonstrably not altering meaning.
- **Clarifying:** resolves ambiguity without changing normative effect; still requires recorded interpretation authority.
- **Semantic:** changes requirement meaning, thresholds, evidence criteria, scope or outcomes.
- **Authority:** changes who may approve, interpret, waive or enforce.
- **Scope:** changes covered subjects, systems, actors, environments or use cases.
- **Temporal:** changes effective dates, expiry, retention or retroactivity.
- **Enforcement:** changes implementation surfaces, controls or evidence required to demonstrate enforcement.
- **Emergency:** bounded temporary action under a pre-existing emergency rule.

The classification must be justified, not selected to evade review. A change that affects a mandatory requirement, authority boundary, safety/security control, evaluation outcome or scope must not be labelled editorial.

Minimum change process:
1. identify exact baseline and proposed version;
2. produce a structured diff and semantic change summary;
3. map affected requirements, claims, evaluators, fixtures, reports, controls and dependent policies;
4. assess conflicts, compatibility, migration, rollback and historical impact;
5. obtain required review and approval from authorized actors;
6. record adoption and effective time separately from publication;
7. publish immutable artifact and lifecycle receipt;
8. verify recipient retrieval where dependent work requires it;
9. verify implementation/enforcement on each relevant surface;
10. monitor post-change behavior and trigger reassessment where needed.

## 8. Effective time, retroactivity and historical interpretation

Store at least:
- proposed-at;
- approved-at;
- adopted-at;
- published-at;
- effective-from;
- effective-until;
- observed-at for evidence that policy was applied;
- recorded-at for the lifecycle event.

Do not infer effective time from Git commit time, Notion edit time or upload time.

Default rule: policy changes apply prospectively from their explicitly recorded effective time. Retroactive effect is prohibited unless the governing authority explicitly authorizes it, defines the affected scope and period, records rationale, and specifies how prior decisions are handled.

Even where a retroactive correction is authorized:
- preserve the original historical evaluation and its then-effective policy;
- create a distinct corrected or retrospective assessment;
- identify which decisions are reconsidered;
- preserve the original and revised outcomes and rationale;
- do not rewrite old reports to imply that the new policy was known at the time.

## 9. Policy-set resolution and conflicts

An evaluation must bind to a complete policy set, not just one convenient policy document. The set includes applicable policies, referenced subordinate rules, explicit precedence rules, waivers and active exceptions.

Before evaluation:
- resolve all required policy references to immutable versions;
- verify authority and adoption;
- establish scope and temporal applicability;
- check for incompatible active requirements;
- check for missing or expired dependencies;
- validate that exceptions are authorized and bounded;
- record unresolved ambiguity and policy conflicts.

If a material policy conflict remains unresolved, the affected evaluation is BLOCKED, UNKNOWN or DISPUTED according to its semantics. Do not produce PASS by arbitrarily selecting one policy.

A policy conflict may be immaterial to a particular claim only when a documented scope and dependency analysis demonstrates that it cannot change the result.

## 10. Exceptions, waivers and emergency overrides

Exceptions and waivers must be separate, explicit records, never edits to the policy itself.

Each record must specify:
- exact requirement and policy version;
- authorized approver and authority basis;
- subject, system, environment and scope;
- reason and evidence;
- start and expiry;
- compensating controls;
- prohibited actions;
- monitoring and review requirements;
- revocation triggers;
- residual risk and acceptance authority.

A waiver means “requirement not required for this bounded case,” not “requirement passed.” Reports must preserve that distinction.

Emergency overrides must be permitted by a pre-existing rule, narrowly scoped, time-limited and reviewable. An emergency override cannot create permanent authority by precedent. Expiry without renewal must fail closed for continued reliance.

## 11. Enforcement and conformance assurance

Policy adoption, policy publication and policy enforcement are separate claims.

For every relevant enforcement surface, record:
- the policy version expected to govern;
- the deployed control or application boundary;
- the mechanism that prevents or detects nonconforming action;
- configuration and deployment identity;
- bypass paths and known limitations;
- negative tests demonstrating prohibited actions are blocked;
- positive tests demonstrating permitted actions remain possible;
- evidence freshness and monitoring limits;
- independent verification and residual risk.

A policy document, checklist, CI test, CLI validator or successful unit test does not by itself prove enforcement at the actual AI application or production action boundary.

Where the enforcement surface is not inspected or tested, report NOT_VERIFIED or UNKNOWN rather than claiming compliance.

## 12. Policy-to-claim traceability and impact propagation

Create a traceability graph linking:
- policy version;
- atomic requirement;
- interpretation;
- evidence rule;
- evaluator/check;
- test fixture and expected outcome;
- assurance claim;
- operational decision;
- enforcement surface.

A policy change triggers impact analysis across direct and transitive dependencies. The impact assessment must classify affected artifacts as:
- REASSESS_REQUIRED;
- REVALIDATION_REQUIRED;
- INVALIDATED;
- NO_MATERIAL_IMPACT_WITH_RATIONALE;
- UNKNOWN_IMPACT.

Do not invalidate unrelated claims automatically. Equally, do not preserve a claim merely because its report remains byte-for-byte unchanged. If a changed policy requirement is a mandatory premise, its dependent claim must be reassessed.

## 13. Independence, conflicts of interest and review

Review independence is multidimensional. Record separate identities and roles for:
- policy author;
- requirement owner;
- authority/approver;
- semantic reviewer;
- implementation owner;
- enforcement verifier;
- assurance reviewer.

Where roles overlap, disclose the overlap and apply an explicit compensating review rule. A self-review cannot be represented as independent challenge.

Identity assurance must be stated honestly. A name or self-attributed account is not proof of distinct application identity. A signed approval can establish integrity/authentication only within the trust model; it does not independently establish delegated authority, policy correctness or freedom from conflict.

## 14. Integrity, storage and distribution

Policy content and lifecycle records should be append-only and content-addressed. A digest detects content change relative to a trusted digest; it does not prove authority or correctness.

Recommended safeguards:
- immutable version identifiers;
- canonical serialization and digest algorithm version;
- trusted source and artifact provenance;
- access control over proposal, approval and publication actions;
- separation of author and approver where required;
- explicit revocation and key-rotation handling if signatures are used;
- independent inventory of active policies;
- detection of missing, orphaned, duplicated and conflicting versions;
- publication receipt and recipient retrieval acknowledgement;
- retention of superseded, rejected and withdrawn versions.

A repository is a storage and collaboration surface, not automatically the authoritative policy registry. The governance baseline must identify the actual authority source for each domain.

## 15. Bounded offline validation recommendation

If later selected as an authorized engineering Task, a deterministic offline prototype may:
- validate PGR and lifecycle-event schemas;
- resolve immutable policy-set references from synthetic fixtures;
- verify lifecycle transition guards;
- detect missing, orphaned, duplicate and conflicting policy references;
- check authority and delegation matrices supplied as trusted fixtures;
- validate effective-time and expiry logic;
- distinguish adoption, publication and enforcement states;
- classify policy changes and calculate traceability impact;
- preserve historical and prospective evaluations separately;
- reject unauthorized waivers and expired overrides;
- emit deterministic reports with explicit UNKNOWN and NOT_VERIFIED states.

It must not connect to production policy sources, infer authority from repository ownership or signatures alone, approve policies, issue waivers, alter governance records, or claim synthetic validation proves real-world enforcement.

## 16. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| PG-01 | Newest file is an unapproved draft | Do not treat as effective |
| PG-02 | Hash-valid policy lacks adoption receipt | Integrity does not confer authority |
| PG-03 | Approver lacks delegated authority | Reject adoption |
| PG-04 | Adoption exists but effective date is future | Not yet applicable |
| PG-05 | Publication precedes approval | Preserve distinct timestamps |
| PG-06 | Two active policies conflict | CONFLICTED; no arbitrary winner |
| PG-07 | Precedence rule is absent | Authority gap; block affected scope |
| PG-08 | New policy silently overwrites old version | Append-only violation |
| PG-09 | Editorial change alters a threshold | Reclassify as semantic |
| PG-10 | Semantic change labelled clarification | Require substantive review |
| PG-11 | Retroactive date added without authority | Reject retroactivity |
| PG-12 | Retroactive correction authorized | Preserve then-view and new reassessment |
| PG-13 | Superseded policy used for current evaluation | Reject unless transition rule permits |
| PG-14 | Retired policy needed for historical report | Retain and resolve historically |
| PG-15 | Waiver presented as PASS | Reject semantic conflation |
| PG-16 | Waiver has no expiry | Reject or mark invalid |
| PG-17 | Emergency override never reviewed | Expiry/review failure |
| PG-18 | Emergency exception becomes precedent | Reject permanent authority inference |
| PG-19 | Policy reference resolves to mutable branch | Require immutable version |
| PG-20 | Required subordinate policy missing | Policy set incomplete |
| PG-21 | Policy set omits a conflicting active rule | Independent inventory detects omission |
| PG-22 | Signature valid but signer authority absent | Reject authority claim |
| PG-23 | Policy owner also sole reviewer | Disclose non-independence |
| PG-24 | Approval identity is self-attested only | Limit identity assurance |
| PG-25 | Policy is adopted but runtime enforcement absent | Separate adoption from enforcement |
| PG-26 | Unit tests pass but application adapter untested | Enforcement NOT_VERIFIED |
| PG-27 | Policy change affects mandatory claim premise | Reassess/invalidate dependent claim |
| PG-28 | Policy change affects unrelated domain | Preserve with traceability rationale |
| PG-29 | Impact graph has missing edges | UNKNOWN impact; no completeness claim |
| PG-30 | Evaluator version differs from declared policy semantics | Block result |
| PG-31 | Historical result recomputed under current policy | Label as new reassessment |
| PG-32 | Old report rewritten after policy change | Historical integrity failure |
| PG-33 | Policy expires during evaluation | Apply explicit time semantics |
| PG-34 | Clock uncertainty crosses effective boundary | UNKNOWN applicability |
| PG-35 | Exception scope broader than approval | Reject excess scope |
| PG-36 | Exception approved by technical evaluator without risk authority | Reject approval |
| PG-37 | Policy is disputed after prior adoption | Apply bounded suspension/review rule |
| PG-38 | Policy correction arrives after decision | Preserve old decision; reassess |
| PG-39 | Repository ownership mistaken for governance authority | Reject inferred authority |
| PG-40 | Multiple copies of policy disagree | Resolve authoritative source and preserve variants |
| PG-41 | Missing lifecycle event creates impossible transition | Fail closed |
| PG-42 | Revoked signing key used for new approval | Reject under trust policy |
| PG-43 | Key rotation breaks historical verification | Preserve historical trust context |
| PG-44 | Approval record cites wrong content digest | Reject version binding |
| PG-45 | Required recipient did not retrieve changed policy | Dependent phase BLOCKED |
| PG-46 | Policy status dashboard drops DISPUTED state | Reporting integrity failure |
| PG-47 | Policy set includes expired waiver | Reject exception applicability |
| PG-48 | Emergency override is renewed repeatedly | Require renewed authority and scrutiny |
| PG-49 | A rule is impossible to verify | Mark unverifiable; do not infer conformance |
| PG-50 | Policy registry is incomplete but reports COMPLETE | Critical completeness failure |

## 17. Acceptance criteria

A future prototype must:
1. bind every evaluation to an immutable complete policy set;
2. distinguish authority, adoption, publication, effectiveness and enforcement;
3. validate approver authority and delegation within scope;
4. preserve immutable policy versions and lifecycle events;
5. enforce explicit, auditable state transitions;
6. classify semantic changes accurately;
7. require impact analysis before approval and effectiveness;
8. preserve effective-time and historical then-view semantics;
9. prevent unauthorized retroactivity;
10. detect missing, orphaned and conflicting policy dependencies;
11. keep waivers and exceptions distinct from conformance;
12. enforce expiry and review of emergency overrides;
13. map policy changes to affected claims, tests and controls;
14. disclose reviewer independence and identity assurance;
15. report unverified enforcement as NOT_VERIFIED or UNKNOWN;
16. produce deterministic reports and retain rejected/superseded history.

## 18. Limitations and unresolved questions

This proposal does not determine the domain-specific constitutional or legal hierarchy of SEI governance. It requires the Owner-approved baseline to identify authority and precedence. It does not decide which policies require signatures, which roles may approve each policy class, or what emergency powers exist. Those are governance decisions, not implementation defaults.

Policy semantics may remain ambiguous even after formalization. A machine-readable schema can encode an incorrect interpretation. Independent inventory can itself be incomplete. Cryptographic integrity does not prove authority or correctness. Synthetic fixtures cannot establish actual application enforcement. Historical reconstruction may be limited by missing source artifacts or unavailable trust material.

## 19. Current status and disposition

- Proposal authored in Owner-authorized SEI-Proposals.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Owner adoption: NOT REQUESTED.
- Active engineering Task: NOT ESTABLISHED.
- DSA: Candidate only.
- Phase 2: PAUSED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED; restart notification remains NOT PUBLISHED.
- Canonical SEI, Shouter, Odin, Hooker, connected applications, governance baseline and runtime: UNCHANGED.

**Disposition:** supplementary background proposal only. It specifies a policy lifecycle and assurance model; it does not amend governance, establish an authoritative policy registry, or authorize engineering execution.
