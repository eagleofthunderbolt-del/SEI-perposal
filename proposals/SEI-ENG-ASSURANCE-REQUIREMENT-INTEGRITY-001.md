# Assurance Against Compromised, Incorrect, or Incomplete Requirements

**Record:** SEI-ENG-ASSURANCE-REQUIREMENT-INTEGRITY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Related:** SEI-ENG-ASSURANCE-COMMON-MODE-FAILURE-001; SEI-ENG-ASSURANCE-CLAIM-COMPOSITION-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-CLAIM-EVOLUTION-001; SEI-ENG-ASSURANCE-CHANGE-IMPACT-001; SEI-ENG-ASSURANCE-BLINDED-EVALUATION-PROTOCOL-001  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or production changes.

## 1. Executive summary

An assurance system can execute every check correctly, use intact evidence, obtain agreement from multiple evaluators and still reach the wrong conclusion if the governing requirement set is compromised, incomplete, misinterpreted, stale, unauthorized or internally inconsistent.

This is a distinct assurance problem. Requirement integrity is not the same as requirement correctness:
- a cryptographically intact document may be wrong;
- an authentic Owner decision may be misunderstood or mapped incorrectly;
- a current requirement may omit a necessary constraint;
- a complete-looking requirement map may omit an entire subject area;
- multiple evaluators may consistently implement the same flawed interpretation.

This proposal introduces a claim-scoped **Requirement Assurance Record (RAR)** that separates authority, authenticity, integrity, currency, completeness, semantic interpretation, traceability, conflict resolution and fitness-for-purpose. It proposes independent reconstruction and challenge methods, explicit uncertainty, impact propagation and bounded offline validation.

The central rule is:

**Passing implementation checks proves conformance to the specified requirements only within the validated scope. It does not, by itself, prove that the requirements are authoritative, complete, correct or fit for the intended purpose.**

No automatic mechanism should invent Owner intent or silently repair policy.

## 2. Problem statement

Traditional verification often treats requirements as trusted inputs. That creates a circular assurance path:

1. a requirement is selected or interpreted;
2. implementation and tests are derived from it;
3. evaluators assess whether implementation and tests satisfy it;
4. successful results are presented as assurance of the system.

If the requirement itself is wrong, all downstream work may be internally consistent and externally unsafe.

Failure examples:
- a superseded decision is treated as current;
- an unauthorized draft is promoted to a normative requirement;
- a valid decision is omitted from the requirement map;
- a mandatory gate is weakened during decomposition;
- a scope exclusion hides a critical behavior;
- ambiguous wording is resolved without authorized interpretation;
- a change is applied to one copy but not dependent artifacts;
- a compromised account publishes a plausible but unauthorized decision;
- a source is authentic but was based on false or incomplete information;
- tests encode the same mistaken assumption as the requirement author.

## 3. Assurance dimensions

Do not collapse the following dimensions into a single "valid requirement" flag.

| Dimension | Question | Example evidence |
|---|---|---|
| Authority | Was this requirement issued or adopted by an authorized source? | Owner decision, delegation, approval record |
| Identity/authenticity | Can the source and actor be attributed to the claimed principal? | Authenticated account/session evidence, signatures where applicable |
| Integrity | Has the exact artifact changed since the pinned version? | Immutable revision, digest, signed manifest |
| Currency | Is this revision currently effective and not superseded/revoked? | Lifecycle event, effective date, authority epoch |
| Completeness | Have all in-scope authoritative sources and applicable decisions been accounted for? | Independent source inventory, denominator reconciliation |
| Semantic fidelity | Does the derived requirement preserve the source meaning and force? | Traceable decomposition, independent interpretation |
| Consistency | Are applicable requirements mutually compatible? | Conflict analysis, precedence rules |
| Scope fitness | Does the requirement set cover the intended system, actors and operating context? | Scope model, hazard/context analysis |
| Verifiability | Can compliance be assessed with a defined observable criterion? | Acceptance criterion and evidence contract |
| Fitness for purpose | Would satisfying the requirement set adequately address the intended need and risk? | Authorized rationale, hazard analysis, stakeholder validation |

A digest supports integrity of bytes, not authority or truth. A signature can support attribution under a trust model, not semantic correctness. A successful test supports a defined behavior under tested conditions, not completeness of the specification.

## 4. Threat model

### 4.1 Authority substitution
- draft, proposal, comment or AI-generated recommendation misrepresented as adopted policy;
- unauthorized actor changes or publishes a requirement;
- delegation is expired, overbroad or revoked;
- a copied approval record is detached from its scope or conditions.

### 4.2 Integrity and provenance failure
- requirement artifact altered after review;
- source revision or parent-child relation is misrepresented;
- attachment content differs from the displayed page;
- digest is computed over a transformed representation while the raw source is not retained;
- an authentic record is paired with the wrong project, task or subject.

### 4.3 Lifecycle and temporal failure
- superseded requirement remains in force in a downstream map;
- future-effective change is applied early;
- revocation is not propagated;
- evaluation uses a mixed set of revisions from incompatible dates;
- stale cached policy survives an authority epoch change.

### 4.4 Completeness and omission
- source inventory omits a decision repository, attachment, comment or delegated authority;
- pagination or retrieval truncates source records;
- a requirement class or stakeholder is absent from the denominator;
- exceptions and exclusions are not inventoried;
- negative evidence is inferred from a search that did not cover all sources.

### 4.5 Semantic corruption
- "must" becomes "should";
- mandatory gate becomes weighted criterion;
- scope, actor, threshold, timing or exception is dropped;
- compound requirement is decomposed into incomplete atomic requirements;
- an ambiguity is resolved by an evaluator without authorized authority;
- translation, summarization or AI extraction changes meaning.

### 4.6 Adversarial or compromised source
- maliciously inserted requirement;
- compromised identity, credential, signing key or publishing workflow;
- forged provenance or fabricated approval;
- legitimate account used outside its authorized scope;
- coercion, collusion or conflict of interest;
- source content manipulated before approval.

### 4.7 Purpose and model failure
- requirements are internally consistent but fail to address the real hazard;
- requirements encode an obsolete threat model;
- stakeholders affected by the system were excluded;
- success criteria reward measurable proxies rather than intended outcomes;
- evaluators mistake traceability completeness for substantive adequacy.

## 5. Requirement Assurance Record (RAR)

A RAR is an immutable, versioned assessment bundle for a specific requirement set, intended use and subject scope.

Minimum fields:

### 5.1 Identity and scope
- RAR identifier and schema version;
- project/system and intended-use identifier;
- subject, environment and boundary;
- assessment timestamp and evaluation period;
- exact source snapshot and retrieval method;
- declared in-scope and out-of-scope requirement domains.

### 5.2 Source and authority register
For every source:
- stable source ID;
- source type (Owner decision, adopted workflow, policy, contract, proposal, comment, attachment, external standard, derived artifact);
- exact revision/version and immutable locator;
- raw artifact digest where available;
- claimed author/issuer and authenticated identity status;
- authority basis and delegated scope;
- lifecycle state and effective interval;
- supersession/revocation links;
- retrieval and custody evidence;
- limitations and unresolved authenticity questions.

A source's type must not be inferred solely from its title or formatting.

### 5.3 Derived requirement register
For every atomic requirement:
- stable requirement ID;
- exact source clause/record and source span;
- transformation/decomposition history;
- normative force and modality;
- subject/actor/action/object;
- preconditions, thresholds, timing and exceptions;
- applicability and scope;
- acceptance criterion;
- verification method and evidence class;
- interpretation status;
- conflicts and dependencies;
- approving authority where interpretation or change required it.

### 5.4 Assessment dimensions
Each dimension receives a separate disposition:
- PASS_WITHIN_SCOPE;
- FAIL;
- BLOCKED;
- UNKNOWN;
- DISPUTED;
- STALE;
- NOT_ASSESSED;
- NOT_APPLICABLE_WITH_RATIONALE.

The overall RAR must not be PASS if a mandatory dimension is FAIL, BLOCKED, UNKNOWN or DISPUTED under the declared policy. A policy owner must define which dimensions are mandatory for a given reliance decision.

## 6. Source inventory and completeness

Completeness cannot be established by checking only the list supplied by the requirement author.

A bounded inventory process should:
1. declare the authority domains and source locations to be searched;
2. obtain an independently defined source-location/authority denominator;
3. enumerate records with pagination and retrieval accounting;
4. retain raw source artifacts and exact revisions where permitted;
5. identify duplicate records and shared upstream lineage;
6. reconcile source counts, gaps, inaccessible records and exclusions;
7. identify applicable delegated authorities and revocation sources;
8. compare the independently discovered source inventory with the proposed RAR;
9. record unresolved source domains as UNKNOWN;
10. prohibit "no other requirement exists" claims beyond the demonstrated search boundary.

Search-result count is not a completeness proof. A query returning zero results may mean no match, failed access, wrong query, incomplete indexing or missing source. Distinguish these outcomes.

## 7. Authority and authenticity verification

For each source, distinguish:
- claimed issuer;
- authenticated principal;
- authority to issue this class of requirement;
- authority scope and limits;
- approval/adoption status;
- exact artifact approved;
- approval time and effective time;
- revocation/supersession state.

An artifact can be authentic but unauthorized. An actor can be authorized but the artifact can be altered. A cryptographic signature is meaningful only with a validated key identity, signing authority, revocation status, exact signed bytes and applicable policy.

Self-attestation must be labelled SELF_ATTESTED. Do not silently upgrade it to authenticated identity or independent verification.

If authority cannot be established, the requirement may be retained as a candidate input, but it must not be represented as adopted authority.

## 8. Semantic fidelity and independent interpretation

### 8.1 Source-to-requirement transformation
Every derived requirement must link to the exact source passage and preserve:
- normative strength;
- scope and applicability;
- responsible actor;
- required action or prohibited action;
- conditions and exceptions;
- thresholds and timing;
- dependencies and precedence;
- evidence and acceptance expectations.

### 8.2 Independent dual interpretation
For critical requirements, two interpreters should independently derive:
- plain-language meaning;
- atomic obligations;
- explicit exclusions;
- unresolved ambiguity;
- testable acceptance conditions.

The interpreters should not see each other's output before initial submission. Their work should be compared only after both are committed.

This is a discrepancy detector, not an authority mechanism. Agreement does not prove correctness where interpreters share the same source error, training, context or assumption.

### 8.3 Ambiguity disposition
If source language permits materially different interpretations:
- mark DISPUTED or BLOCKED;
- preserve competing interpretations;
- identify operational consequences;
- refer the ambiguity to the authorized decision-maker;
- record the resulting decision as a new immutable lifecycle event.

No AI, test author or implementer may silently choose the interpretation that is easiest to implement.

## 9. Conflict, precedence and change control

Conflicts may arise between:
- two authoritative decisions;
- a decision and a workflow;
- a policy and a contract;
- current and historical revisions;
- general and task-specific rules;
- a requirement and a legal or external constraint.

Do not invent a universal precedence order. Use only a precedence rule established by an authorized source. If no applicable rule resolves the conflict, mark it DISPUTED and escalate.

Every change should produce:
- immutable change event;
- actor and authority evidence;
- old/new source revisions;
- effective interval;
- reason and scope;
- affected requirement IDs;
- affected tests, evidence, claims and operational permissions;
- required reassessment and invalidation actions.

A change-impact engine may identify potential dependencies. It cannot itself decide Owner intent, legal priority or policy adoption.

## 10. Fitness-for-purpose and the "wrong question" problem

Even a complete, authoritative and semantically faithful requirement set may be inadequate if it does not address the actual problem.

A separate purpose review should ask:
- What need, hazard or outcome motivated the requirement?
- Which affected actors and operating contexts were considered?
- Which plausible harms or failure modes are omitted?
- Are requirements measurable without distorting the intended outcome?
- Are proxies being mistaken for outcomes?
- What assumptions would make the requirement set unsafe or obsolete?
- What evidence could falsify the stated rationale?

This review should preserve its own evidence and authority boundary. It does not grant evaluators permission to rewrite requirements. Identified gaps become proposals for authorized decision, not silent edits.

## 11. Assurance composition

A downstream implementation assurance claim should explicitly state its requirement basis:

- requirement-set ID and exact RAR revision;
- authority status;
- source inventory boundary;
- completeness status;
- semantic interpretation status;
- unresolved conflicts and ambiguities;
- intended-use scope;
- exclusions and assumptions;
- freshness and change epoch.

Suggested claim wording:

"Implementation conformance was assessed against RAR [ID/revision] within [declared scope]. The RAR authority, source inventory, semantic fidelity and fitness-for-purpose dimensions have the separately stated dispositions. This result does not imply correctness or completeness beyond those dispositions."

A conformance PASS against a RAR with unresolved mandatory authority or completeness failures must not be promoted to an unqualified system assurance PASS.

## 12. Failure handling and impact propagation

If a requirement source is found compromised, unauthorized, stale or materially misinterpreted:
1. preserve the original source and all affected evaluation snapshots;
2. identify the source's dependent requirements, tests, evidence and claims;
3. classify affected scope and temporal interval;
4. suspend or qualify reliance only under existing authorized lifecycle controls;
5. avoid silently rewriting historical evaluations;
6. obtain a replacement or corrected authoritative decision through authorized governance;
7. rebuild affected derived requirements;
8. independently review semantic changes;
9. rerun impacted verification and assurance checks;
10. publish a new RAR revision and change-impact record;
11. record residual uncertainty and recovery limitations.

A detected defect in one requirement does not automatically invalidate unrelated requirements. Dependency closure and containment rationale must be explicit.

This proposal does not itself authorize a hold, revocation, operational shutdown or restoration.

## 13. Bounded offline validation recommendation

If later selected as an authorized engineering Task, a deterministic offline prototype may:
- validate RAR schema and immutable identifiers;
- verify source-to-requirement traceability references;
- compare pinned source revisions and digests;
- detect stale/superseded source references represented in fixtures;
- compare independently produced requirement decompositions;
- detect lost normative force, scope, thresholds, exceptions and timing in controlled examples;
- detect missing source inventory entries against a separately supplied fixture denominator;
- identify unresolved conflicts and ambiguity dispositions;
- compute dependency-based impact sets for synthetic changes;
- verify mandatory-dimension composition and fail-closed behavior;
- generate a report with explicit UNKNOWN and NOT_ASSESSED states.

It must not:
- decide who the Owner is;
- authenticate real identities without a trusted identity integration;
- infer that an unlisted source does not exist;
- decide ambiguous policy meaning;
- declare a requirement fit for purpose solely from syntactic checks;
- execute arbitrary code or instructions from requirement artifacts;
- modify canonical policy or operational state.

## 14. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| RI-01 | Proposal presented as adopted policy | Authority check rejects promotion |
| RI-02 | Authentic document from unauthorized issuer | Authenticity and authority remain distinct; reject as authority |
| RI-03 | Authorized issuer's artifact modified after approval | Integrity mismatch blocks use |
| RI-04 | Stale decision copy used after supersession | Currency check marks STALE |
| RI-05 | Revoked delegation still accepted | Authority epoch/revocation check blocks |
| RI-06 | Valid decision omitted from supplied requirement map | Independent source denominator detects omission |
| RI-07 | Requirement source inventory itself is incomplete | Completeness UNKNOWN, not PASS |
| RI-08 | Search query returns no result due access failure | NOT_OBSERVED/UNKNOWN, not VERIFIED_ABSENT |
| RI-09 | Paginated source retrieval skips a page | Retrieval reconciliation detects gap |
| RI-10 | Same source appears through multiple mirrors | Shared provenance lineage recorded |
| RI-11 | "MUST" transformed into "SHOULD" | Semantic fidelity failure |
| RI-12 | Exception clause dropped during decomposition | Semantic fidelity failure |
| RI-13 | Threshold omitted from atomic requirement | Semantic fidelity failure |
| RI-14 | Actor or subject scope changed | Semantic fidelity failure |
| RI-15 | Compound requirement loses one obligation | Traceability/coverage failure |
| RI-16 | Ambiguous clause silently resolved by implementer | DISPUTED/BLOCKED; preserve interpretations |
| RI-17 | Two independent interpreters agree on seeded source defect | Common-mode limitation remains; challenge must detect source defect |
| RI-18 | Derived requirement has no source span | Reject untraceable requirement |
| RI-19 | Source span points to wrong revision | Reject revision mismatch |
| RI-20 | Hash matches but issuer is unauthorized | Integrity PASS cannot override authority failure |
| RI-21 | Signature validates under revoked key | Authentication/authority status fails |
| RI-22 | Approval covers different artifact bytes | Approval binding mismatch blocks |
| RI-23 | General policy conflicts with task-specific decision | Apply only authorized precedence; otherwise DISPUTED |
| RI-24 | Two current authoritative sources conflict | Preserve conflict; no invented precedence |
| RI-25 | Future-effective amendment applied early | Temporal applicability check rejects |
| RI-26 | Requirement changes during evaluation | Mixed snapshot blocked or split by epoch |
| RI-27 | Downstream tests remain pinned to old requirement | Change-impact identifies stale tests |
| RI-28 | Requirement map contains duplicate IDs | Schema/identity validation rejects |
| RI-29 | One source is split into duplicate requirement entries | Duplicate lineage and semantics flagged |
| RI-30 | Mandatory gate converted to weighted score | Composition rule rejects compensation |
| RI-31 | Requirement set is complete but omits an affected actor class | Fitness/scope review flags gap or UNKNOWN |
| RI-32 | Measurable proxy conflicts with intended outcome | Fitness-for-purpose review records concern |
| RI-33 | Requirement is internally consistent but addresses obsolete hazard | Rationale freshness review flags |
| RI-34 | AI-generated summary is treated as normative source | Source-type and authority check rejects |
| RI-35 | Attachment content differs from page preview | Raw artifact and rendered view mismatch recorded |
| RI-36 | Requirement source references external standard with unknown edition | Version/currency UNKNOWN |
| RI-37 | A change is made without actor/authority evidence | Lifecycle event invalid |
| RI-38 | Compromised requirement affects only one claim branch | Targeted impact propagation |
| RI-39 | Recovery reuses same compromised source | Recovery assurance rejected |
| RI-40 | Report claims complete requirements with no denominator | Completeness claim rejected |
| RI-41 | Source unavailable during reassessment | UNKNOWN/BLOCKED, not assumed unchanged |
| RI-42 | Requirement text includes executable or prompt-injection content | Treat as inert data; no execution |
| RI-43 | Evaluator sees peer interpretation before submitting | Blinding contamination recorded |
| RI-44 | Requirement revision changes after final assessment | Evaluation marked stale or superseded |
| RI-45 | RAR overall PASS despite mandatory UNKNOWN dimension | Composite PASS prohibited |
| RI-46 | Authentic source is based on demonstrably false factual premise | Authority/integrity separated from factual rationale; escalate for authorized reconsideration |
| RI-47 | Source inventory excludes comments/attachments by undocumented rule | Perimeter disclosure and completeness limitation |
| RI-48 | Requirement has no verifiable acceptance criterion | Verifiability NOT_ESTABLISHED |
| RI-49 | A valid requirement is silently weakened to avoid implementation cost | Change-control and semantic diff detect |
| RI-50 | All checks pass against an intentionally flawed requirement set | Report only bounded conformance; fitness/correctness not inferred |

## 15. Acceptance criteria

A future prototype must:
1. preserve distinct authority, authenticity, integrity, currency, completeness and semantic dispositions;
2. bind every derived requirement to exact source revision and source span;
3. detect all seeded normative-force, scope, threshold, timing and exception losses;
4. reject unauthorized or superseded source use as current authority;
5. expose missing source-denominator entries and retrieval gaps in its declared fixture scope;
6. retain unresolved ambiguity and conflict without silent resolution;
7. prevent mandatory UNKNOWN/FAIL/BLOCKED dimensions from yielding overall PASS;
8. calculate affected requirement/test/claim sets for synthetic source changes;
9. preserve historical RAR and evaluation revisions immutably;
10. produce reproducible reports with explicit scope, limitations and provenance;
11. account for all tests, including skipped and failed cases;
12. state that fixture success does not prove real-world requirement completeness or fitness.

## 16. Limitations and unresolved questions

- No finite inventory proves that every possible authority or source has been discovered.
- Authenticity does not prove that the source's factual premises are true.
- Authority does not prove that a decision is wise, complete or fit for purpose.
- Independent interpretation can still share hidden assumptions.
- Semantic comparison can miss subtle pragmatic or contextual meaning.
- Legal and contractual precedence may require expert and authorized interpretation beyond an offline tool.
- Some source systems may not expose immutable revisions, full event history or reliable timestamps.
- A digest cannot prove that the captured source was truthful at creation.
- Fitness-for-purpose review requires context, affected-party input and authorized governance.
- No universal score should collapse these dimensions.

## 17. Current status and disposition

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
- Canonical SEI, Shouter, Odin, Hooker, connected applications and runtime: UNCHANGED.

**Disposition:** background engineering proposal only. It separates conformance to requirements from assurance that the requirements themselves are authoritative, complete, semantically faithful and fit for purpose. It does not amend governance or authorize engineering execution.
