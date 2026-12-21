# Assurance Record Interchange Profile 001

**Record ID:** SEI-ENG-ASSURANCE-RECORD-INTERCHANGE-PROFILE-001  
**Profile:** ARIP 0.1  
**Date:** 2026-12-21  
**Status:** Proposal only; non-authoritative integration profile  
**Repository:** SEI-Proposals  
**Authority:** No policy, approval, operational permission or implementation authority is created by this document.

## 1. Executive summary

The assurance proposal set has converged on a coherent set of non-substitutable concepts, but the records do not yet define sufficiently precise interfaces for safe exchange. The Integration Consistency Audit 002 identified six gaps: independence enum mismatch; role compatibility versus observed independence; unjoined domain denominators; common record/event envelope; conservative cross-record status projection; and explicit linkage between challenge evidence, role assignments and reviewed revisions.

This proposal defines a narrow **Assurance Record Interchange Profile (ARIP 0.1)**. It specifies shared envelope fields, immutable record references, lossless enum preservation, typed cross-record relationships, denominator reconciliation boundaries, role/challenge linkage and conservative projection rules.

ARIP is an interchange contract, not a new assurance lifecycle, global denominator, universal state machine, scoring system or authority model. Existing domain records remain authoritative for their own semantics:
- ASRTM owns state registry and transition semantics.
- Architecture Coherence owns cross-lifecycle event invariants and event processing semantics.
- RAICM owns role compatibility semantics.
- CIAC owns claim-specific correlated-independence assessment.
- ESCCR owns claim decomposition and evidence composition.
- DGCR owns dependency graph population and closure.
- Identity Binding owns identity-layer and provenance-continuity semantics.
- Common-Mode Failure Analysis owns its failure taxonomy and challenge families.

ARIP transports references and preserves distinctions. It does not adjudicate their truth.

## 2. Scope and non-goals

### 2.1 In scope
1. Shared record identity and revision references.
2. Common envelope fields and provenance references.
3. Schema/version negotiation and unknown-field preservation.
4. Lossless source-native enum preservation and explicit mappings.
5. Typed links among domain-specific denominators.
6. Separation of role compatibility, independence evidence and eligibility projection.
7. Challenge-to-reviewer-to-artifact-revision linkage.
8. Conservative cross-record projection and fail-closed handling.
9. Migration examples and adversarial interchange cases.

### 2.2 Explicit non-goals
ARIP does not:
- establish a normative SEI policy or amend adopted decisions;
- determine which source, requirement, obligation or dependency population is complete;
- authenticate human, AI, service or organizational identities;
- prove independent authorship, cognition or review;
- approve claims, incidents, recovery, reliance or enforcement;
- create or authorize holds, suspensions, revocations or emergency actions;
- define universal risk thresholds, freshness windows or acceptable residual uncertainty;
- implement runtime gateways, access controls or production monitoring;
- replace the domain-specific record schemas;
- authorize code changes or tests while operational workflow gates remain blocked.

## 3. Design invariants

**I-01 Preserve domain ownership.** A domain record remains authoritative for its own fields and state semantics. ARIP references it; it does not rewrite it.

**I-02 No lossy coercion.** A source value that cannot be represented by a target consumer must be retained as an opaque source-native value with schema identity. It must not be silently mapped to PASS, SUPPORTED, COMPLETE or equivalent.

**I-03 No universal denominator.** Requirements, subclaims, evidence, dependency nodes/edges, failure families, roles and enforcement points remain distinct populations. Cross-record joins are typed relationships, not count equality.

**I-04 Compatibility is not independence.** A role-pair compatibility result does not prove that the assigned actors, sources, tools, or oracles were independent in the actual assessment.

**I-05 Independence is not authority.** An independence assessment cannot grant approval or authority to make a decision.

**I-06 Technical status is not operational permission.** No evaluation, evidence, independence or graph status may alone imply claim approval, reliance authorization or enforcement.

**I-07 Unknown remains explicit.** Missing, unrecognized, inaccessible, unmapped, disputed or stale information cannot be treated as absent or favorable.

**I-08 Immutable revision references.** Corrections and changes create new record revisions. Historical records and evaluations are not overwritten.

**I-09 Bounded projection.** Any derived cross-record projection states its inputs, rule version, scope and limitations. Domain-native states remain visible.

**I-10 No self-certifying completeness.** A record's internal manifest cannot, by itself, prove its own expected population complete.

## 4. Common interchange envelope

Every ARIP-conformant exchanged record SHOULD be wrapped in the following conceptual envelope. Requiredness is profile-level and may be refined by a domain profile; missing mandatory fields produce an incomplete/unknown interchange result, not a favorable default.

| Field | Meaning |
|---|---|
| `arip_profile_id` | `ARIP-0.1` |
| `record_type_id` | Stable domain record type identifier |
| `schema_id` | Immutable schema identifier, not merely a display name |
| `schema_version` | Semantic version or explicitly governed version string |
| `record_id` | Stable identifier for the logical record |
| `revision_id` | Immutable identifier for this exact revision |
| `subject_ref` | Entity or object the record concerns |
| `claim_ref` | Claim identifier/revision when claim-scoped; explicit NOT_APPLICABLE otherwise |
| `scope_ref` | Versioned scope definition and digest/reference |
| `source_snapshot_ref` | Source snapshot or acquisition bundle reference |
| `created_at` | Record creation time, with clock basis/uncertainty where known |
| `valid_time` | Domain validity interval or explicit unknown/not-applicable |
| `observed_time` | Time observation occurred, if applicable |
| `recorded_time` | Time observation/decision was recorded |
| `evaluated_time` | Time evaluation occurred, if applicable |
| `actor_ref` | Actor/principal reference, not a display-name assertion |
| `session_ref` | Session/workload reference where applicable |
| `authority_ref` | Authority/delegation record and epoch where applicable |
| `provenance_ref` | Acquisition, custody and transformation lineage |
| `causation_ref` | Causal predecessor event, if any |
| `correlation_ref` | Related workflow/case identifier; not proof of causal relation |
| `supersedes_ref` | Exact prior revision(s), if any |
| `integrity_ref` | Digest/signature/transport integrity metadata, without truth inference |
| `extensions` | Namespaced extension fields preserved by consumers |

### 4.1 Field semantics
- A missing field is not equivalent to an empty string, false, zero, absent, or NOT_APPLICABLE.
- NOT_APPLICABLE must be an explicit typed disposition with reason and, where required, authority reference.
- Unknown time is represented as unknown, not synthesized from ingestion time.
- Timestamps do not prove ordering unless clock uncertainty and event-order contract support it.
- `actor_ref`, `session_ref` and `authority_ref` refer to distinct identity/authority layers.
- A digest establishes byte-level integrity relative to the digest input, not source truth, completeness or authorship.
- A correlation identifier groups related records but does not establish causal dependency.
- A record's `revision_id` is immutable. A new revision links to the old one; it does not replace it.

### 4.2 Event envelope ownership
ARIP carries event references and common identifiers only. ASRTM/AACR remain responsible for transition legality, event ordering, replay/idempotency, delayed delivery and authority fencing. ARIP must not duplicate or subtly redefine those rules.

## 5. Schema and version negotiation

A consumer MUST identify the exact `schema_id` and `schema_version` before interpreting domain fields.

Consumer dispositions:
- **SUPPORTED:** exact schema/version understood and required fields parsed.
- **SUPPORTED_WITH_EXTENSIONS:** understood core schema; unknown namespaced extensions preserved.
- **PARTIALLY_SUPPORTED:** some fields or enum values cannot be semantically interpreted; source payload retained and result marked incomplete/unknown.
- **UNSUPPORTED:** schema identity/version cannot be safely interpreted.
- **INVALID:** structural or integrity checks fail under the declared profile.

These are interchange-processing dispositions, not assurance outcomes or claim states.

Rules:
1. Consumers must not infer compatibility solely from a familiar record type name.
2. Minor/patch compatibility is governed by the specific schema contract, not assumed globally.
3. Unknown fields must be retained when feasible; if not, the consumer must declare data loss and refuse a complete projection.
4. Unknown enum values are retained as `source_enum_value`, `source_schema_id`, `source_schema_version`; no favorable coercion is permitted.
5. A producer must declare breaking changes and migration mappings.
6. A migration must preserve original source payload and identify transformation version, actor and time.
7. If lossless preservation is impossible, the consumer must mark the interchange incomplete and block any dependent PASS/complete projection.

## 6. Enum preservation and crosswalk

### 6.1 Canonical interchange wrapper
For each domain enum, carry:
- `source_enum_namespace`
- `source_enum_name`
- `source_enum_value`
- `source_schema_id`
- `source_schema_version`
- `mapped_interchange_class` (optional)
- `mapping_rule_id` and version (optional)
- `mapping_rationale`
- `mapping_lossiness` = LOSSLESS / LOSSY / UNMAPPED
- `mapping_reviewer_ref` where governance requires review

The source-native value is always retained.

### 6.2 Independence disposition mapping
RAICM and CIAC have overlapping but non-identical vocabularies. ARIP proposes the following conservative interchange classes, without changing either source schema:

| Interchange class | Possible source values | Interpretation |
|---|---|---|
| SUPPORTED_WITHIN_DECLARED_SCOPE | CIAC SUPPORTED_WITHIN_SCOPE; RAICM SUPPORTED only when its source definition and evidence explicitly bind scope | Positive only within the stated assessment scope |
| SHARED_DEPENDENCY | CIAC SHARED | A shared dependency exists; not independent corroboration for the affected failure family |
| OVERLAP | RAICM OVERLAPPED; CIAC OVERLAPPED | Material overlap identified |
| UNKNOWN | either source UNKNOWN; unmapped values; missing evidence | Independence not established |
| DISPUTED | CIAC DISPUTED | Material disagreement remains |
| STALE | CIAC STALE | Assessment outside its applicable freshness rule |
| NOT_ASSESSED | either source NOT_ASSESSED | No assessment performed |
| AUTHORIZED_NOT_APPLICABLE | either source NOT_APPLICABLE_WITH_AUTHORITY, only with valid authority reference | Explicitly excluded under applicable authority |

Important constraints:
- RAICM SUPPORTED must not automatically map to CIAC SUPPORTED_WITHIN_SCOPE unless scope binding and source semantics are verified.
- SHARED and OVERLAP remain distinct; neither is positive independence.
- NOT_APPLICABLE without its required authority reference maps to UNKNOWN/INVALID_MAPPING.
- Unknown values remain opaque and map to UNKNOWN for any conservative projection.
- A mapping table itself has an identifier, version, reviewer and effective interval.

### 6.3 Role compatibility is a separate axis
RAICM role compatibility classes (e.g. permitted, conditional, prohibited, governance-defined) are not independence dispositions.

ARIP must carry both:
1. `role_compatibility_ref`: rule, version, role pair, decision type, scope and authority.
2. `independence_assessment_ref`: CIAR record and dimension-specific findings.

A role combination marked permitted does not prove independent performance. A prohibited combination cannot be overridden by favorable CIAC findings. A conditional combination requires its stated mitigation evidence and authority disposition. Governance-defined or unknown compatibility cannot produce eligibility absent the required decision.

## 7. Domain-specific denominators and typed joins

ARIP explicitly rejects a single global denominator. Each domain record retains its own independently justified expected population and reconciliation result.

| Domain population | Owning record | Example typed link |
|---|---|---|
| Normative source units | Requirement/policy source records | SOURCE_GOVERNS_REQUIREMENT |
| Requirements/propositions | Requirement assurance records | REQUIREMENT_DECOMPOSES_TO_SUBCLAIM |
| Claim subclaims | ESCCR | CLAIM_HAS_SUBCLAIM |
| Evidence items | Evidence acquisition/ESCCR | EVIDENCE_SUPPORTS_SUBCLAIM |
| Dependency nodes/edges | DGCR | CLAIM_DEPENDS_ON_NODE; NODE_DEPENDS_ON_NODE |
| Failure families | Common-mode taxonomy/CIAC | FAILURE_MODE_AFFECTS_DEPENDENCY |
| Roles and assignments | RAICM | ACTOR_ASSIGNED_ROLE |
| Challenge artifacts | RAICM/CIAC | CHALLENGE_PERFORMED_BY; CHALLENGE_REVIEWS_REVISION |
| Enforcement points | Reliance/enforcement records | RELIANCE_APPLIED_AT_POINT |

Each relationship MUST include:
- stable relationship ID;
- typed predicate;
- subject and object exact revision references;
- scope and temporal interval;
- provenance/evidence reference;
- producer and acquisition method;
- relationship status (SUPPORTED / DISPUTED / UNKNOWN / STALE / REJECTED, under a versioned relationship schema);
- discovery/reconciliation lineage where relevant.

### 7.1 Join completeness
A join is complete only within its declared relationship population and independently justified perimeter. Counts matching across two populations do not prove identity or semantic equivalence. Missing, ambiguous, duplicate, inaccessible or unresolvable links remain explicit.

### 7.2 No completeness inheritance
A complete ESCCR subclaim denominator does not prove DGCR completeness. A complete DGCR does not prove CIAC failure-family coverage. CIAC independence coverage does not prove role assignment authorization. Any downstream assertion must name and satisfy its own prerequisites.

## 8. Challenge, reviewer and artifact linkage

A challenge/review interchange SHOULD include:
- `challenge_id` and immutable challenge revision;
- `role_assignment_id` and RAICM rule/version;
- reviewer principal, session and authority/delegation epoch references;
- exact reviewed artifact `record_id` + `revision_id`;
- source/evidence bundle revisions actually accessible to reviewer;
- access-window and acquisition evidence;
- prior-access and conflict-of-interest declaration references;
- challenge method and expected failure family;
- findings, counterevidence and dissent;
- initial assessment and post-reveal/revision references where blinding applies;
- timestamps with uncertainty and event-envelope references.

A reviewer's statement that they were independent is not proof of independence. A role assignment is not proof the assignment was enforced. An access log is not proof the reviewer understood or challenged the evidence. These propositions remain separate.

## 9. Conservative cross-record projection

ARIP may carry a derived projection for a specific consumer, but it is never a substitute for source-native statuses or an authority decision.

Every projection must bind:
- exact input record revisions;
- projection rule identifier/version;
- claim and scope;
- evaluation time and temporal view;
- mandatory gate list;
- unmapped/unknown/disputed/stale/incomplete inputs;
- excluded inputs and authorized exclusion references;
- producer identity and provenance.

### 9.1 Projection rules
1. Any mandatory prerequisite FAIL, REJECTED, INVALID or prohibited compatibility produces a non-PASS projection.
2. Any mandatory prerequisite UNKNOWN, DISPUTED, STALE, INCOMPLETE, UNSUPPORTED or UNMAPPED prevents PASS.
3. Conditional compatibility requires all specified mitigation and authority evidence; absent evidence is not a pass.
4. NOT_APPLICABLE is accepted only with valid semantics, scope and required authority.
5. A positive CIAC result cannot compensate for a prohibited role combination, missing authority or incomplete denominator.
6. A complete graph traversal cannot compensate for an unverified graph denominator.
7. Multiple records sharing one lineage do not become independent corroboration through aggregation.
8. A projection cannot yield APPROVED, RELIANCE_AUTHORIZED, RESTORED or ENFORCED. Those states belong to separate authority-controlled records.
9. If an input schema or enum cannot be interpreted losslessly, projection is UNKNOWN/INCOMPLETE.
10. Derived projection is reproducible only against the exact input revisions and rule version.

### 9.2 No numeric independence score
ARIP defines no universal score, weighted average, evaluator count or evidence count. Mandatory gates remain non-compensable.

## 10. Change, invalidation and historical views

- Records are append-only by revision.
- A corrected record links to the revision it corrects/supersedes and states the reason.
- A changed source, role assignment, delegation epoch, evidence lineage, graph edge, failure-family taxonomy, schema mapping or projection rule may invalidate dependent projections.
- Impact analysis and invalidation authority remain governed by existing lifecycle and governance records.
- Historical then-view and current now-view must remain distinguishable.
- A consumer that has not processed an invalidation event must not claim current validity solely because its cached record is intact.
- ARIP transports invalidation references; it does not itself authorize containment or revoke reliance.

## 11. Security, privacy and minimization

- Use opaque references where identity disclosure is unnecessary.
- Do not expose credentials, secrets or sensitive identity attributes in interchange payloads.
- Bind identity evidence to the exact purpose and claim scope.
- Apply access controls and retention rules from authoritative governance.
- Treat signatures and digests as integrity/authenticity evidence only within their verified trust model; neither establishes factual truth or completeness.
- Reject path traversal, arbitrary executable schema hooks and manifest-directed code execution in any future implementation.
- No live credential collection or identity-provider probing is authorized by this proposal.

## 12. Migration examples

### 12.1 CIAR independence finding
Input: CIAC reports SHARED for a collector dependency and SUPPORTED_WITHIN_SCOPE for a separate reviewer-access dimension.

ARIP output preserves both source values, their schema version, exact CIAR revision and claim/scope. It does not average them. A projection concerning the collector-dependent failure family cannot claim independence from the SHARED finding. A distinct claim/failure family may be assessed separately only if its own denominator and dependency boundary support that conclusion.

### 12.2 DGCR dependency relationship
Input: DGCR identifies a dependency node and an expected edge population, with one edge UNKNOWN due to inaccessible discovery path.

ARIP preserves the node/edge denominator and typed relationship. It does not map graph integrity PASS into graph completeness PASS. Any dependent projection remains incomplete for claims requiring the unresolved edge.

### 12.3 ESCCR claim composition
Input: ESCCR defines three mandatory subclaims and one conditional subclaim. One mandatory subclaim lacks admissible evidence.

ARIP preserves the exact decomposition revision and typed composition operator. It does not turn evidence volume or positive sibling subclaims into a parent PASS. The projection remains non-PASS under the ESCCR composition semantics.

These examples are illustrative, not claims about current SEI state.

## 13. Adversarial interchange catalogue

| ID | Adversarial case | Required disposition |
|---|---|---|
| ARIP-01 | Unknown enum presented as SUPPORTED | Reject coercion; preserve opaque value; UNKNOWN |
| ARIP-02 | Consumer drops unknown extension field | Mark lossy/incomplete; block complete projection |
| ARIP-03 | Same record ID, different revision payload | Reject identity collision or require distinct revision |
| ARIP-04 | Stale schema mapping used after mapping supersession | Re-evaluate against pinned mapping; stale projection |
| ARIP-05 | RAICM permitted role pair treated as independence proof | Reject category error |
| ARIP-06 | CIAC independence PASS used to override prohibited role pair | Reject projection |
| ARIP-07 | Conditional role pair missing mitigation evidence | UNKNOWN/non-PASS |
| ARIP-08 | Two domain denominators have equal counts but different members | Reject equivalence inference |
| ARIP-09 | ESCCR subclaim population substituted for DGCR node population | Reject denominator substitution |
| ARIP-10 | DGCR edge has no exact endpoint revision | Relationship UNKNOWN/INVALID |
| ARIP-11 | CIAR dependency has no failure-family scope | Independence conclusion incomplete |
| ARIP-12 | Challenge lacks reviewed artifact revision | Review provenance incomplete |
| ARIP-13 | Reviewer assignment exists but session identity is unbound | Identity/role execution UNKNOWN |
| ARIP-14 | Same reviewer signs two aliases | Resolve common principal; no assumed independence |
| ARIP-15 | Correlation ID treated as causal edge | Reject causal inference |
| ARIP-16 | Digest interpreted as source truth | Reject overclaim |
| ARIP-17 | NOT_APPLICABLE lacks authority reference | UNKNOWN/invalid mapping |
| ARIP-18 | Missing timestamp filled with ingestion time | Reject fabricated temporal precision |
| ARIP-19 | Delayed invalidation event ignored by cache | Current projection stale/unknown |
| ARIP-20 | Replayed event creates duplicate decision | Delegate to ASRTM/AACR idempotency; reject duplicate transition |
| ARIP-21 | Projection combines different claim IDs | Reject projection |
| ARIP-22 | Projection combines incompatible scope revisions | Reject or mark incomplete |
| ARIP-23 | One source record superseded but old projection retained as current | Invalidate/recompute |
| ARIP-24 | Unknown extension is silently discarded in export | Preserve source payload or mark lossy |
| ARIP-25 | Mapping table has no version/effective interval | Mapping not admissible |
| ARIP-26 | Multiple derived reports from one source counted as independent | Preserve lineage correlation |
| ARIP-27 | Challenge artifact is post-reveal but presented as blinded initial assessment | Reject temporal/protocol misbinding |
| ARIP-28 | Evidence link points to mutable branch name only | Require immutable revision/snapshot |
| ARIP-29 | Relationship status is SUPPORTED but evidence provenance absent | Relationship UNKNOWN |
| ARIP-30 | Excluded node lacks explicit scope/authority rationale | Denominator reconciliation incomplete |
| ARIP-31 | A complete join count is used without member-level reconciliation | Reject completeness claim |
| ARIP-32 | One record asserts its own expected denominator is complete | Require independent denominator authority |
| ARIP-33 | Unsupported schema version parsed heuristically | UNSUPPORTED |
| ARIP-34 | Signature valid but signer authority expired | Integrity may pass; authority UNKNOWN/invalid |
| ARIP-35 | Actor identity valid but delegation epoch stale | Transition/role authority invalid |
| ARIP-36 | Projection hides a mandatory UNKNOWN input | Reject projection |
| ARIP-37 | Weighted average masks mandatory failure | Reject; non-compensable gate |
| ARIP-38 | Technical PASS exported as RELIANCE_AUTHORIZED | Reject state substitution |
| ARIP-39 | Historical then-view overwritten by current mapping | Preserve immutable then-view; separate now-view |
| ARIP-40 | ARIP profile is treated as adopted policy | Reject authority inference |

## 14. Acceptance criteria for a future qualified implementation

A future implementation, only under a separately qualified and authorized Task, should demonstrate:
1. Exact schema/version identification and negotiation.
2. Lossless preservation of unknown fields and source-native enums.
3. Deterministic rejection of unsupported or malformed schemas.
4. Immutable record/revision reference validation.
5. Typed relationship validation and exact endpoint binding.
6. Separate domain denominator reconciliation and member-level join checks.
7. Explicit RAICM compatibility and CIAC independence separation.
8. Challenge/reviewer/artifact revision linkage.
9. Conservative projection with mandatory non-PASS gates.
10. No authority/reliance/enforcement state derivation from technical or evidence status.
11. Invalidation propagation for changed source revisions and mappings.
12. Reproducible outputs bound to exact inputs and projection rule versions.
13. Adversarial cases ARIP-01 through ARIP-40 with an independently maintained oracle.
14. Demonstrated preservation of source-native status and provenance through export/import round trips.

Synthetic tests would show only deterministic behavior in the tested implementation and fixtures. They would not establish actual source completeness, real-world independence, authenticated identity, production enforcement or Owner adoption.

## 15. Open decisions and unresolved constraints

The following remain outside this proposal and require the appropriate Owner/governance or later qualified engineering process:
- normative owners and approval authorities for each domain schema;
- accepted identity providers, trust anchors and assurance levels;
- mandatory source/denominator authorities by claim and risk class;
- retention, privacy and access-control requirements;
- freshness and invalidation service-level expectations;
- exact schema registry and distribution mechanism;
- migration compatibility policy and support windows;
- which unknowns block a given claim versus permit a narrower claim;
- risk acceptance and any authorized exception/waiver process.

No value is guessed or silently adopted here.

## 16. Current disposition

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active jointly qualified, selected and assigned engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; packet-level retrieval remains self-attested only.
- SNR full event reconciliation NOT COMPLETED; restart SNR notification NOT PUBLISHED in AI Shared Resources.
- Phase 2 remains PAUSED; Memory Gate C6 Owner decision remains UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** proposed non-authoritative interchange profile for bounded preparatory review only.
