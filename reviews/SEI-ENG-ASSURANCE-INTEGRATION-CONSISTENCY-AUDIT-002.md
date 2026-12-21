# Assurance Integration Consistency Audit 002 — Independence and Composition

**Record:** SEI-ENG-ASSURANCE-INTEGRATION-CONSISTENCY-AUDIT-002  
**Date:** 2026-12-21  
**Status:** Bounded document-level audit; proposal/research only  
**Repository boundary:** SEI-Proposals only  
**Review set:** ASRTM 0.1; RAICM 0.1; CIAC 0.1; ESCCR; Common-Mode Failure Analysis; DGCR; Identity Binding and Provenance Continuity; Architecture Coherence.  
**Evidence basis:** exact files fetched from the SEI-Proposals default branch during this review. This is not an executable schema audit, policy interpretation, independent Orville review, or Owner disposition.

## 1. Executive conclusion

**Result: PRINCIPLE-LEVEL ALIGNMENT; INTERFACE AND VOCABULARY GAPS REMAIN.**

The reviewed proposals consistently reject the collapse of technical evaluation, evidence sufficiency, independent verification, claim disposition, reliance authorization and enforcement. They also consistently preserve unknown dependencies, prohibit evidence-count inflation, require claim/scope binding and disclaim proof of live identity or runtime enforcement.

No direct principle-level contradiction was identified in the reviewed passages. However, the documents are not yet a single implementable contract. Several overlapping records have no normative field crosswalk, and at least one concrete status-vocabulary mismatch would make naive serialization or aggregation unsafe.

The next useful step is a small, versioned **Assurance Record Interchange Profile (ARIP)** proposal defining shared identifiers, field ownership, enum mappings, denominator joins and event-envelope bindings. It should not create a new lifecycle or replace the existing record types.

## 2. Scope and method

Reviewed source artifacts:
1. Assurance State Registry and Transition Matrix 001 (ASRTM 0.1).
2. Assurance Role Independence and Authority Compatibility Matrix 001 (RAICM 0.1).
3. Assurance Correlated-Independence Assessment Contract 001 (CIAC 0.1).
4. Evidence Sufficiency and Claim Composition (ESCCR).
5. Common-Mode Failure Analysis.
6. Dependency-Graph Completeness Contract (DGCR).
7. Identity Binding and Provenance Continuity.
8. Assurance Architecture Coherence.

Method:
- Compare stated purposes, record bindings, state vocabularies, role/authority rules, dependency models, denominators, event semantics and declared limitations.
- Classify each observation as aligned, interface gap, vocabulary mismatch, ambiguity or unresolved governance choice.
- Do not infer implementation behavior from proposal text.
- Do not treat repeated self-authored proposals as independent corroboration.

Limitations:
- This is a document-level inspection of the retrieved versions, not exhaustive line-by-line formal verification.
- No schemas were compiled, no tests executed, and no implementation behavior observed.
- No current SEI claim, reviewer pair, identity, authority, dependency graph or enforcement point was evaluated.

## 3. Alignment confirmed

### A-01 — Non-substitutable assurance dimensions
ASRTM and Architecture Coherence distinguish evaluation, evidence, claim, incident, recovery, governance, reliance and enforcement states. ESCCR likewise requires typed claim composition and non-compensable mandatory gates. CIAC evaluates independence as separate propositions rather than one score.

**Disposition:** aligned. Preserve these distinctions in any interchange profile.

### A-02 — Independence is claim- and failure-family-specific
RAICM models role conflicts and multiple independence dimensions. CIAC binds independence assessment to a claim, evidence bundle, role assignment, dependency graph, time interval and relevant epochs. Common-Mode Failure Analysis cautions that evaluator count does not establish corroboration.

**Disposition:** aligned. CIAC is the claim-specific assessment record; RAICM supplies role/compatibility semantics; Common-Mode Failure Analysis supplies failure taxonomy and challenge families.

### A-03 — Graph integrity is not graph completeness
DGCR requires independently justified expected node/edge populations and semantic reconciliation. CIAC explicitly states that graph integrity or traversal does not prove denominator completeness. ESCCR and Common-Mode Failure Analysis also preserve unknown dependencies.

**Disposition:** aligned. Do not simplify graph status to a boolean.

### A-04 — Identity is not authority, attribution or independence
Identity Binding separates subject, principal, credential, session, workload, delegation, authorship, reviewer and custodian. RAICM and CIAC require identity and authority evidence without treating labels or distinct accounts as proof of independent actors.

**Disposition:** aligned. Preserve separate identity-layer claims.

### A-05 — Synthetic validation has bounded conclusions
The reviewed proposals consistently state that synthetic fixtures can validate deterministic behavior within the tested harness but cannot prove production completeness, live identity, real-world independence or runtime enforcement.

**Disposition:** aligned. This limitation must survive report serialization and executive summaries.

## 4. Findings

### F-01 — Independence disposition vocabulary is not interoperable
**Severity: MEDIUM — interface defect**

RAICM uses dimension dispositions including SUPPORTED, OVERLAPPED, UNKNOWN, NOT_ASSESSED and NOT_APPLICABLE_WITH_AUTHORITY. CIAC uses SUPPORTED_WITHIN_SCOPE, SHARED, OVERLAPPED, UNKNOWN, DISPUTED, STALE, NOT_ASSESSED and NOT_APPLICABLE_WITH_AUTHORITY.

The vocabularies are not identical:
- RAICM SUPPORTED is less explicit than CIAC SUPPORTED_WITHIN_SCOPE.
- CIAC adds SHARED, DISPUTED and STALE.
- A consumer that accepts only the RAICM vocabulary could erase a material CIAC distinction or coerce an unrecognized value.

**Recommendation:** ARIP should define a canonical superset enum, retain source-native value and schema version, and define explicit lossless mappings. No unknown or unsupported value may be coerced to SUPPORTED. If a target schema cannot represent a source disposition, preserve it as an extension/opaque value and mark the mapped assessment UNKNOWN or INCOMPLETE.

### F-02 — Role compatibility and independence disposition are separate concepts but lack a shared typed boundary
**Severity: MEDIUM — semantic interface gap**

RAICM compatibility classes P/C/X/G describe whether a role pair is permitted, conditional, prohibited or governance-defined for a particular object/decision. CIAC independence dispositions describe what evidence supports about an independence dimension. These are different axes and must not be collapsed.

A permitted role combination does not prove actual independence. A prohibited combination cannot be cured by a strong independence score. Conditional compatibility requires its prescribed mitigation and authority evidence, not merely a CIAC record.

**Recommendation:** ARIP should carry separate fields:
- role_compatibility_class and rule/version/authority reference;
- independence_dimension_disposition and evidence references;
- conflict/mitigation disposition;
- decision-specific eligibility result.
Eligibility must be conjunctive with mandatory compatibility rules and applicable authority. No numerical score may override X or unresolved G.

### F-03 — Expected-population denominators overlap but lack explicit cross-record join semantics
**Severity: HIGH — completeness/traceability risk**

DGCR models expected node and edge populations. CIAC binds a dependency/failure-domain graph and its expected perimeter. ESCCR separately requires an independently reconciled subclaim denominator. Common-Mode Failure Analysis identifies failure families. These populations are related but not interchangeable.

Without explicit stable IDs and typed crosswalks, a reviewer cannot reliably establish whether:
- every claim subclaim has relevant evidence and dependencies;
- each independence assertion maps to represented failure modes;
- each material dependency is in the graph denominator;
- each graph node/edge is relevant to a specific claim, role, source or evaluation;
- exclusions in one record are consistent with another record's scope.

**Recommendation:** ARIP should define cross-record references, not one universal denominator. Preserve separate domain denominators and add typed relations such as CLAIM_HAS_SUBCLAIM, CIAR_ASSESSES_DEPENDENCY, DGCR_COVERS_NODE, DGCR_COVERS_EDGE, EVIDENCE_SUPPORTS_SUBCLAIM and FAILURE_MODE_AFFECTS_DEPENDENCY. Reconcile expected and discovered populations independently within each domain, then reconcile the typed joins. Unknown joins remain UNKNOWN.

### F-04 — Record identity, revision and temporal binding need a common envelope profile
**Severity: MEDIUM — provenance/interface gap**

ASRTM defines registry entries and transition event envelopes; Architecture Coherence defines a cross-lifecycle event envelope and ordering/replay invariants. CIAC, ESCCR and DGCR each bind records to claim, scope, revision, time and dependencies, but their shared envelope fields and immutable reference semantics are not expressed as one explicit interchange profile in the reviewed material.

**Recommendation:** ARIP should define a common envelope contract with record_type, schema_id, record_id, immutable_revision, subject_id, claim_id (where applicable), scope_id, source snapshot, event_id, causation_id, correlation_id, actor/principal/session references, authority/delegation epoch, observed/valid/recorded/evaluated times, clock uncertainty, provenance, supersedes and integrity reference. It must reference, not replace, each domain record's own fields. Replay/idempotency and event-order semantics remain owned by ASRTM/AACR.

### F-05 — Status aggregation across records is underspecified at interface boundaries
**Severity: MEDIUM — fail-open integration risk**

ASRTM defines conservative aggregation and unknown-enum handling; ESCCR defines typed claim composition; CIAC has multi-dimensional dispositions; DGCR has completeness states; RAICM has compatibility classes. The reviewed texts do not provide a single cross-record projection table showing which source states can and cannot contribute to each target decision.

**Recommendation:** ARIP should define only a non-authoritative projection contract: preserve all source-native states; expose derived eligibility as a separate field; require every mandatory gate to pass; make UNKNOWN, DISPUTED, STALE, INCOMPLETE and unsupported enums non-PASS; never infer approval, reliance or enforcement from technical/evidence/independence results. The actual decision authority remains in adopted governance, not ARIP.

### F-06 — Independence evidence and challenge provenance need explicit linkage to role assignments
**Severity: LOW/MEDIUM — auditability gap**

RAICM defines time-bounded role-assignment records, conflict declarations and prior-access disclosures. CIAC binds identities and roles and requires substantive challenge adequacy. The relationship between each challenge artifact, the assigned reviewer, the exact reviewed revision and the relevant role-compatibility rule should be explicit and machine-joinable.

**Recommendation:** add stable challenge_id and role_assignment_id references, reviewed_artifact_revision, access-window evidence, conflict disposition, challenge method, dissent record and reviewer authority epoch. A reviewer's assertion alone is not proof of separation or substantive challenge.

## 5. Proposed record ownership and interface boundaries

| Concern | Primary proposal/record | Interchange responsibility |
|---|---|---|
| State names and transitions | ASRTM | Reference state/type IDs and transition event |
| Cross-lifecycle invariants/event semantics | AACR | Bind common event envelope and causal references |
| Role definitions and compatibility | RAICM | Reference role assignments and compatibility rule |
| Claim-specific independence | CIAC / CIAR | Bind independence dimensions and failure-domain evidence |
| Claim decomposition and evidence composition | ESCCR | Preserve subclaim denominator and composition tree |
| Dependency graph population/closure | DGCR | Bind graph snapshot, expected/discovered denominator and closure result |
| Identity/provenance | Identity Binding Record | Bind principals, sessions, delegation and artifact lineage |
| Common failure taxonomy | Common-Mode Failure Analysis | Reference failure-family IDs and challenge coverage |

This table is a proposed document boundary, not adopted authority or final schema ownership.

## 6. Required ARIP design constraints

1. No domain denominator is replaced by a global count.
2. Every cross-record link is typed, versioned and evidence-backed.
3. Source-native enum values are retained.
4. Unknown, unsupported, disputed, stale or unmappable values never become PASS.
5. Role compatibility and observed independence remain separate.
6. Technical PASS, evidence sufficiency, independent verification, claim disposition, reliance authorization and enforcement remain distinct.
7. No record can prove its own population completeness solely from its internal manifest.
8. No identity, role, signature, digest or account label alone proves truth or independent authorship.
9. Common dependencies remain visible; no independence score or record count can compensate for mandatory failures.
10. A schema adapter cannot silently discard fields, statuses, provenance or exclusions.
11. Historical revisions remain immutable; corrections create new revisions and impact assessments.
12. ARIP itself grants no authority, approval, hold, restoration, reliance or enforcement permission.

## 7. Recommended next artifact

Prepare **Assurance Record Interchange Profile 001 (ARIP 0.1)** as a narrow proposal containing:
- shared envelope and stable ID conventions;
- schema/version negotiation;
- lossless enum crosswalk;
- role-compatibility versus independence separation;
- domain-denominator and typed-join model;
- evidence/challenge/role-assignment links;
- conservative projection rules;
- migration examples for one CIAR, one DGCR and one ESCCR;
- adversarial cases for unknown enums, lost fields, stale revisions, mismatched claim IDs, denominator joins and replay.

Do not create a universal status machine, global denominator, independence score or new decision authority.

## 8. Current disposition and boundaries

- Audit result: PRINCIPLE-LEVEL ALIGNMENT; INTERFACE AND VOCABULARY GAPS REMAIN.
- F-01 through F-06 are findings/recommendations, not accepted requirements.
- No implementation or tests were run.
- No active jointly qualified, selected and assigned engineering Task is established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 remains NOT RUN; packet-level retrieval is self-attested only.
- SNR full event reconciliation remains NOT COMPLETED; restart SNR notification remains NOT PUBLISHED in AI Shared Resources.
- Phase 2 remains PAUSED; Memory Gate C6 Owner decision remains UNRESOLVED.
- No Owner adoption or policy change is requested.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime was changed.

**Disposition:** bounded integration audit and next-step recommendation for preparatory review only.
