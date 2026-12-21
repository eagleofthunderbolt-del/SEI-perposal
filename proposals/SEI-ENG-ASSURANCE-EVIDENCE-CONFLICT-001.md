# Assurance Conflicts and Contradictory Evidence

**Record:** SEI-ENG-ASSURANCE-EVIDENCE-CONFLICT-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Related:** Claim Composition, Claim Evolution, Common-Mode Failure, Evidence Acquisition, Evidence Freshness, Requirement Integrity and Dependency Graph proposals.  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or production changes.

## 1. Executive summary

Assurance systems encounter evidence that appears individually credible yet conflicts. A signed inventory may disagree with a live observation; two authoritative systems may report different states; a recent source may contradict an older but more authoritative record; reviewers may reach different conclusions from the same packet; or apparently independent sources may share a hidden upstream dependency.

A safe process must not choose the latest statement automatically or average incompatible claims into a reassuring score. It must preserve competing assertions, characterize authority, scope, temporal applicability and independence, and withhold affected conclusions until the conflict is resolved or explicitly bounded.

This proposal defines a **Conflict Assessment Record (CAR)** and claim-scoped conflict protocol. It separates contradiction detection from resolution; source credibility from authority; recency from temporal applicability; authenticity from correctness; independent corroboration from repeated common-source reporting; factual disagreement from semantic or scope mismatch; unresolved conflict from absence of evidence; adjudication from evidence mutation; and historical disagreement from current disposition.

**Core rule:** A material unresolved contradiction is not resolved by selecting the newest, loudest, most numerous, or most convenient source. Preserve competing evidence and block or qualify only claims whose support depends on the disputed fact.

No live SEI conflict adjudication service or automated conflict-resolution capability is asserted to exist.

## 2. Problem statement

Conflicts arise because sources update at different times, describe different scopes, use different definitions, have incomplete collection, share upstream dependencies, or differ in authority. A source may be authentic but mistaken. Requirements may be ambiguous or inconsistent. Evaluators may interpret identical evidence differently.

Naive strategies fail:
- Latest-wins ignores authority, valid-time and replay/backdating.
- Majority vote rewards duplicated or correlated sources.
- Weighted scoring can let weak sources outweigh a mandatory authoritative constraint.
- Manual override without provenance erases the basis of the decision.
- Silently dropping a source destroys auditability.
- Treating all disagreement as generic UNKNOWN loses the fact that credible contradictory evidence exists.

## 3. Definitions

- **Assertion:** typed statement about a subject, property, value, scope and time interval.
- **Evidence item:** source artifact or observation supporting or challenging an assertion.
- **Contradiction:** assertions that cannot all be true under the same semantics, subject, scope and overlapping temporal interval.
- **Conflict:** material disagreement among evidence, assertions, interpretations or authority records requiring disposition.
- **Conflict candidate:** possible disagreement not yet established as a true contradiction.
- **Source authority:** documented right to establish a particular fact within a defined scope.
- **Source credibility:** provenance, integrity and competence; not equivalent to authority.
- **Independence:** absence of material shared dependencies relevant to the specific assertion.
- **Adjudication:** authorized recorded decision about conflict impact.
- **Resolution:** evidence-supported closure under a defined rule. Risk acceptance is not factual resolution.
- **Supersession:** authoritative record explicitly replacing an earlier record for defined scope and effective time.
- **Scope mismatch:** apparent disagreement caused by different subjects, populations, boundaries or definitions.
- **Temporal mismatch:** apparent disagreement caused by different valid-time intervals.

## 4. Conflict Assessment Record (CAR)

Each CAR is immutable and bound to relevant claim revisions and evaluation context.

Required fields:
- CAR identifier and schema version;
- conflict class and materiality rationale;
- affected subject, property, claim IDs and immutable claim revisions;
- exact scope and population for each assertion;
- assertion IDs and normalized semantics;
- evidence IDs, immutable digests and provenance;
- source identity and authority domain;
- observed-at, source-valid-time, recorded-at and ingested-at where available;
- source version, sequence/cursor and timestamp confidence;
- authenticity, integrity, freshness and completeness assessments;
- common dependencies and independence assessment;
- contradiction predicate and rationale;
- candidate explanations, including scope, temporal and semantic mismatch;
- resolution rule and governing policy version;
- adjudicator authority, identity assurance and conflict declaration;
- decision, rationale, rejected alternatives, residual uncertainty and dissent;
- claim-impact references and reopening triggers.

Original source artifacts must be preserved. Normalization may create derived assertions but must not overwrite source evidence.

## 5. Conflict taxonomy

Classify at least:
1. Value conflict.
2. Existence conflict.
3. Scope conflict.
4. Temporal conflict.
5. Semantic or unit conflict.
6. Authority conflict.
7. Provenance conflict.
8. Completeness or population conflict.
9. Evaluator interpretation conflict.
10. Requirement conflict.
11. Freshness conflict.
12. Independence/common-mode conflict.
13. Correction, retraction or supersession conflict.
14. Policy-version conflict.

Do not label assertions contradictory until subject, property, units, semantics, scope and temporal overlap have been checked.

## 6. Detection and normalization

Compare typed assertions, not arbitrary text alone. Bind each assertion to subject, property, scope and valid-time. Preserve original units and exact source values. Use explicit versioned normalization rules. Identify partial temporal overlaps and incompatible intervals.

Preserve distinctions among VERIFIED_ABSENT, NOT_DETECTED, NOT_OBSERVED, UNKNOWN and OUT_OF_SCOPE. Do not equate absence of observation with verified absence. Record detector version and rationale. If semantic mapping is unsafe, classify the relationship UNKNOWN or DISPUTED rather than forcing equivalence.

## 7. Source authority versus credibility

Authority is fact-specific and scope-specific. A policy should state which properties a source can authoritatively establish, covered subjects and scope, valid-time semantics, correction/supersession rules, identity requirements, known limitations and failure domains.

A source may be highly credible but not authoritative for a particular property. A signature can support issuer identity and integrity, but does not prove that the contents are true. If authority is undefined or competing, do not invent a hierarchy. Record the authority gap and block or qualify affected claims according to policy.

## 8. Independence and corroboration

Count independent evidence lineages, not documents, endpoints or reviewers. Assess shared upstream databases, identity providers, credentials, collectors, libraries, event buses, caches, copied reports, datasets, requirement authors, oracles, evaluators, human review chains and administrative control planes.

Independence is claim- and failure-mode-specific. Two sources may be independent for one failure mode and correlated for another. If dependency information is incomplete, independence is UNKNOWN. Repeated copies of one source do not become independent corroboration.

## 9. Resolution protocol

1. Preserve all source artifacts and initial assertions.
2. Establish common subject, property, units, population and time interval.
3. Classify conflict and materiality.
4. Validate provenance, identity, integrity and collection lineage.
5. Assess documented fact-specific authority.
6. Assess freshness, valid-time and correction state.
7. Assess independence and common dependencies.
8. Acquire missing authoritative records or independent observations.
9. Apply predeclared resolution rules and mandatory gates.
10. Obtain required authorized and independent adjudication.
11. Propagate impact to dependent claims and reliance decisions while preserving history.
12. Define triggers for reopening.

A resolution must cite exact evidence and rule. It must not merely state that one source was preferred.

## 10. Permitted dispositions

- **RESOLVED_FOR_SCOPE:** resolved for precisely bounded subject, property, interval and claim.
- **SUPERSEDED:** authoritative source explicitly replaced an earlier assertion under its defined rule.
- **SCOPE_MISMATCH:** assertions were not about the same scope; preserve both.
- **TEMPORAL_MISMATCH:** assertions applied to different intervals; preserve both.
- **SEMANTIC_MISMATCH:** incompatible definitions prevent direct comparison.
- **SOURCE_INVALID:** provenance, integrity or authority requirement failed for the relevant use.
- **UNRESOLVED:** material conflict remains.
- **DISPUTED:** resolution itself is challenged or authorized interpretations remain.
- **ACCEPTED_WITH_RESIDUAL_UNCERTAINTY:** authorized risk acceptance permits bounded reliance without claiming factual resolution.
- **NOT_MATERIAL_TO_CLAIM:** documented analysis shows no impact on the specific claim.
- **NOT_ASSESSED:** no valid assessment performed.

Do not convert UNRESOLVED into RESOLVED_FOR_SCOPE because an operational deadline has arrived.

## 11. Claim impact and containment

For each affected claim, identify whether the disputed assertion is mandatory, optional or contextual; map direct and transitive dependencies; assess independent alternative evidence; check threshold, condition and scope impact; and preserve unaffected claims only with an explicit independence/materiality rationale.

A conflict about one tenant need not invalidate another if independence is demonstrated. An identity or trust-anchor conflict shared across tenants may require broader containment. Unknown dependency edges prevent confident independence claims.

## 12. Adjudication authority and independence

Record decision-maker identity and authentication level, delegated authority, applicable policy, role conflicts, prior involvement, authorship of disputed evidence or requirements, independent-review requirements, dissent and evidence available at decision time.

A technical evaluator may classify a conflict without authority to authorize operational reliance. A risk owner may accept bounded residual risk only where governance permits. Neither role may rewrite source evidence.

## 13. Reopening and claim evolution

Reopen when a source corrects or retracts a record, authority or independence changes, a hidden common dependency is discovered, a trust anchor is revoked, scope or requirements change, a timestamp/sequence gap is found, or prior adjudication used incomplete evidence.

Create a new CAR revision or linked conflict event. Never overwrite historical disposition. Reassess dependent claims using claim-evolution and change-impact controls.

## 14. Bounded offline validation recommendation

If later selected as an authorized engineering Task, a deterministic offline prototype may validate CAR schemas and immutable references; compare typed synthetic assertions; detect value, scope, temporal, semantic and completeness conflicts; apply fixture authority matrices; calculate common dependency overlap; distinguish independent from copied/correlated evidence; enforce explicit dispositions; block unresolved mandatory conflicts from PASS; propagate claim impact; preserve adjudication history; reopen conflicts on synthetic correction/revocation events; and produce deterministic reports.

It must not connect to production sources, infer authority from domain names or signatures alone, use majority voting as universal resolution, auto-resolve by recency, erase source evidence, authorize risk acceptance, or claim synthetic tests establish truthfulness of real sources.

## 15. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| EC-01 | Two authoritative sources disagree on same value and interval | UNRESOLVED pending evidence/rule |
| EC-02 | Newest source lacks authority | Reject latest-wins |
| EC-03 | Older authoritative record explicitly superseded | Apply bounded supersession |
| EC-04 | Assertions refer to different tenants | SCOPE_MISMATCH |
| EC-05 | Different units | Versioned conversion or UNKNOWN |
| EC-06 | NOT_DETECTED conflicts with VERIFIED_PRESENT | Preserve semantics; investigate |
| EC-07 | VERIFIED_ABSENT versus NOT_OBSERVED | Not automatically contradictory |
| EC-08 | Two reports copy one database row | One evidence lineage |
| EC-09 | Two APIs share collector and cache | Disclose correlation |
| EC-10 | Signed evidence contains false content | Authenticity does not prove correctness |
| EC-11 | Source timestamp is backdated | Do not rank by timestamp alone |
| EC-12 | Event sequence reveals later change | Apply valid-time policy |
| EC-13 | Population totals disagree | Reconcile denominator |
| EC-14 | Pagination omits final page | Completeness UNKNOWN |
| EC-15 | Evaluators disagree on same packet | Interpretation conflict |
| EC-16 | Requirements are mutually inconsistent | Block arbitrary selection |
| EC-17 | Policy versions yield different results | Record policy conflict |
| EC-18 | Source identity cannot be authenticated | SOURCE_INVALID or UNKNOWN |
| EC-19 | Authority registry has no owner | Authority gap |
| EC-20 | Sources share administrator | Assess common control |
| EC-21 | Different administrators share provider | Assess failure-mode independence |
| EC-22 | Correction arrives after adjudication | Reopen; preserve old decision |
| EC-23 | Conflict affects mandatory premise | Claim BLOCKED/UNKNOWN |
| EC-24 | Conflict affects optional context only | Scope impact narrowly |
| EC-25 | Risk owner accepts unresolved conflict | Preserve UNRESOLVED separately |
| EC-26 | Deadline expires first | No automatic resolution |
| EC-27 | Adjudicator authored disputed evidence | Disclose conflict; independent route |
| EC-28 | Adjudicator lacks delegated authority | Reject adjudication |
| EC-29 | Dissent omitted from report | Integrity failure |
| EC-30 | Resolution cites no evidence or rule | Reject disposition |
| EC-31 | Shared dependency affects several claims | Propagate impact |
| EC-32 | Independent alternative evidence exists | Reassess claim materiality |
| EC-33 | Dependency graph incomplete | Independence UNKNOWN |
| EC-34 | Source majority shares one upstream | No false corroboration |
| EC-35 | Source scope exceeds observed sample | No unjustified extrapolation |
| EC-36 | Assertions overlap only partly in time | Split intervals |
| EC-37 | Semantic mapping ambiguous | UNKNOWN/SEMANTIC_MISMATCH |
| EC-38 | Fresh source is compromised | Trust failure overrides freshness |
| EC-39 | Stale source describes immutable history | Apply claim-specific temporal policy |
| EC-40 | Evidence deleted after resolution | Historical integrity failure |
| EC-41 | Same CAR adjudicated under different policies | Preserve both versions |
| EC-42 | Hidden common dependency discovered | Reopen independence assessment |
| EC-43 | Correction changes one field | Selective impact |
| EC-44 | Dashboard labels unresolved conflict resolved | Reject lossy mapping |
| EC-45 | Authority confused with credibility | Policy/schema failure |
| EC-46 | Multiple documents mirror one source | Count one lineage |
| EC-47 | Exclusivity depends on scope interpretation | Scope analysis first |
| EC-48 | Adjudication mistaken for operational approval | Separate authorities |
| EC-49 | Reopening overwrites prior disposition | Append-only violation |
| EC-50 | Material unresolved conflict but claim shown PASS | Critical fail-closed failure |

## 16. Acceptance criteria

A future prototype must:
1. bind assertions to subject, property, scope, units and valid-time;
2. preserve original evidence and immutable digests;
3. distinguish authority, credibility, authenticity and correctness;
4. classify conflicts without silently normalizing semantic differences;
5. assess freshness and temporal overlap;
6. identify shared dependencies and count lineages rather than copies;
7. require explicit versioned resolution rules;
8. prevent recency or majority as universal authority;
9. preserve unresolved and disputed states;
10. block affected mandatory claims while retaining justified unaffected claims;
11. record adjudicator authority, conflicts, dissent and rationale;
12. preserve historical decisions and support reopening;
13. keep risk acceptance separate from factual resolution;
14. generate deterministic reports with scope and residual uncertainty;
15. disclose synthetic-only validation limits.

## 17. Limitations and unresolved questions

Some domains lack a single authoritative source. Authority changes over time and by property. Semantic normalization can encode hidden assumptions. Independence is difficult to prove where infrastructure is opaque. Some conflicts cannot be resolved and require policy for residual uncertainty. Human adjudication may introduce bias. Signed or immutable records can still be false. The model does not define domain-specific evidentiary law or authorize risk acceptance. Synthetic fixtures cannot establish truthfulness of real external sources.

## 18. Current status and disposition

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

**Disposition:** supplementary background proposal only. It defines a bounded approach to detecting, classifying, adjudicating and preserving contradictory evidence. It does not assert live conflict-resolution capability, amend governance or authorize engineering execution.
