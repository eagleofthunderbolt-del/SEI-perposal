# ARIP Adversarial Interoperability Review 001

**Record:** SEI-ENG-ASSURANCE-ARIP-ADVERSARIAL-REVIEW-001  
**Date:** 2026-12-21  
**Status:** Bounded document-level review; proposal/research only  
**Target:** Assurance Record Interchange Profile 001, ARIP 0.1  
**Source commit:** 825dfa8add8de4f6e81ff7f01065ff57a62e0f40  
**Source blob:** f57e3f9e75c2a34a5a6e1d30a4f5815c18be8c08  
**Related sources:** ASRTM 0.1; RAICM 0.1; CIAC 0.1; Integration Consistency Audit 002.  
**Method:** inspect the exact retrieved proposal text and compare its stated rules against source-domain vocabulary and its own adversarial catalogue. No executable schemas, serializers, implementations or tests were run.

## 1. Executive conclusion

**Result: CONCEPTUAL INTEROPERABILITY DESIGN IS SOUND; PROFILE PRECISION IS NOT YET SUFFICIENT FOR IMPLEMENTATION.**

ARIP preserves the important architectural distinctions: domain-owned state, role compatibility versus observed independence, separate denominators, immutable revisions, and non-authoritative projection. It also correctly prevents unknown values from becoming favorable outcomes.

However, several requirements remain prose-level. A future implementer could produce two individually plausible but mutually incompatible ARIP consumers. The main gaps concern relationship semantics, identifier resolution, temporal interval representation, enum mapping governance, projection output vocabulary, and preservation of original payload bytes/canonicalization.

No claim is made that any current implementation is defective. This review is of the proposal contract only.

## 2. Positive controls confirmed

### P-01 — Domain ownership preserved
ARIP explicitly leaves transition semantics to ASRTM/AACR, role compatibility to RAICM, claim-specific independence to CIAC, claim composition to ESCCR, graph completeness to DGCR and identity/provenance semantics to the identity record.

### P-02 — Unknown enum handling is conservative
Unknown values retain source namespace, schema and version; unmappable values cannot be coerced to positive status.

### P-03 — Domain denominators remain distinct
ARIP rejects count equality as population equality and requires typed member-level joins.

### P-04 — Role compatibility and independence remain separate
Permitted compatibility cannot prove actual independence; prohibited compatibility cannot be overridden by favorable independence evidence.

### P-05 — Projection is explicitly non-authoritative
The profile does not derive approval, reliance authorization, restoration or enforcement from technical/evidence/independence results.

### P-06 — Historical revisions and invalidation are preserved
The profile requires immutable revisions and separates then-view from now-view.

## 3. Findings

### F-01 — Relationship predicates lack a normative registry and cardinality contract
**Severity: HIGH — implementer divergence risk**

ARIP gives useful predicate examples such as CLAIM_HAS_SUBCLAIM, EVIDENCE_SUPPORTS_SUBCLAIM and FAILURE_MODE_AFFECTS_DEPENDENCY. It requires stable relationship IDs, exact endpoints, scope, temporal interval, provenance and status. But it does not define a closed or extensible predicate registry, predicate owner, directionality, endpoint type constraints, cardinality, inverse semantics, transitivity, or whether duplicate relationships are equivalent or contradictory.

Two consumers could accept different graphs while both claim ARIP conformance.

**Recommendation:** define a versioned Relationship Type Registry. Each predicate entry should specify owner, stable ID, subject/object type constraints, direction, cardinality, temporal semantics, evidence requirements, inverse rule (if any), duplicate/conflict handling and whether extension predicates are permitted. Unknown predicates must be preserved but cannot satisfy mandatory joins.

### F-02 — Identifier namespace, issuer and collision resolution are underspecified
**Severity: HIGH — identity/reference integrity risk**

ARIP requires stable record and relationship IDs, exact revision references and schema IDs, but does not prescribe globally unique identifier syntax or require issuer/namespace binding. A record_id collision across producers, tenants, repositories or migrated systems could resolve to the wrong record. A revision ID alone may also be ambiguous if detached from record and issuer.

**Recommendation:** require an immutable identifier tuple or globally unique URI:
issuer_namespace + record_type_id + record_id + revision_id.
Bind issuer namespace to provenance and authenticated producer context. Define collision handling as reject/quarantine, never last-write-wins. All cross-record references must resolve against the complete tuple.

### F-03 — Temporal interval serialization and interval algebra are not defined
**Severity: MEDIUM/HIGH — temporal consistency risk**

ARIP distinguishes created, valid, observed, recorded and evaluated times, but the envelope does not define a machine-readable interval type, endpoint inclusivity, open intervals, unknown bounds, timezone normalization, clock uncertainty representation, or overlap/containment comparison rules. The source proposals distinguish several time dimensions and require then-view/now-view; a prose phrase such as "validity interval" is not sufficient for interoperable comparison.

**Recommendation:** define a versioned temporal primitive with UTC instant representation, original offset where available, precision, clock uncertainty bounds, and interval endpoints with explicit inclusive/exclusive semantics. Unknown lower/upper bounds remain unknown. Define comparison outcomes TRUE/FALSE/INDETERMINATE; uncertainty must not be rounded away. Keep domain valid time separate from event/recorded/evaluation time.

### F-04 — Enum mapping authority and effective-time conflict resolution are incomplete
**Severity: MEDIUM — semantic drift risk**

ARIP requires mapping rule ID/version, rationale, lossiness and reviewer reference, and says mappings have effective intervals. It does not define who is authorized to publish a mapping, how competing mappings are resolved, how a retroactive correction affects historical projections, or what happens when the mapping itself is disputed or revoked.

**Recommendation:** bind each mapping to an explicit schema owner/authority reference, immutable revision, validity interval, publication time and supersession chain. Competing or revoked mappings produce UNMAPPED/DISPUTED for current projection. Historical then-view uses the mapping effective and available at that historical time; now-view recomputes using current valid mapping without rewriting the historical record.

### F-05 — Projection result vocabulary is not fully typed
**Severity: MEDIUM — consumer ambiguity**

ARIP says projections may be UNKNOWN/INCOMPLETE and any mandatory non-PASS input prevents PASS. It also states that the profile does not create universal states. However, the projection result type itself is not fully enumerated. Different consumers may emit BLOCKED, INCOMPLETE, FAIL, UNKNOWN, NOT_EVALUATED or INVALID for the same condition, then downstream systems may mishandle the result.

**Recommendation:** define a small profile-owned interchange projection disposition strictly for transport, not domain assurance: PASS_WITHIN_DECLARED_INPUTS, NON_PASS, INCOMPLETE, UNKNOWN, UNSUPPORTED, INVALID. Require a list of blocking reasons and exact input refs. Explicitly prohibit interpreting PASS_WITHIN_DECLARED_INPUTS as claim approval, assurance PASS, reliance or enforcement. Preserve domain-native results alongside it.

### F-06 — Payload canonicalization and integrity binding are underspecified
**Severity: MEDIUM — integrity/reproducibility risk**

ARIP says digests establish byte-level integrity relative to digest input, and that transformations must be recorded. It does not define whether integrity_ref hashes original source bytes, normalized semantic payload, envelope plus payload, or a transport representation. It also does not specify canonicalization version, encoding, duplicate-key handling, Unicode normalization, number representation or signature coverage.

**Recommendation:** distinguish at least:
- source_payload_digest (exact original bytes);
- canonical_payload_digest (only when a named canonicalization profile is used);
- envelope_digest (exact envelope/payload binding);
- transformation record and output digest.
Specify UTF-8, duplicate-key rejection, canonicalization profile/version and signature coverage. Never treat a normalized digest as proof of source authenticity or completeness.

### F-07 — Required versus conditional envelope fields need a machine-readable rule
**Severity: MEDIUM — parser divergence**

ARIP says fields are conceptually required and missing mandatory fields cause incomplete/unknown, but several fields are conditional (claim_ref, actor_ref, session_ref, authority_ref, event refs, temporal fields). The exact rule for when a field is mandatory is left to domain profiles without a profile-level mechanism to declare the condition.

**Recommendation:** require each record type's profile descriptor to define required/conditional/forbidden fields, condition predicates, nullability and missing-field disposition. Distinguish absent, explicit unknown, explicit not-applicable and redacted. A consumer must not infer the reason from a missing field.

### F-08 — Relationship status and domain status namespaces need explicit type isolation
**Severity: LOW/MEDIUM — enum collision risk**

ARIP relationship status includes SUPPORTED, DISPUTED, UNKNOWN, STALE and REJECTED, while RAICM/CIAC and other domains have similarly named values with different semantics. The profile does require a versioned relationship schema, but examples and projection language do not show the mandatory fully-qualified enum identity at every relationship instance.

**Recommendation:** require every status to be encoded as (status_namespace, status_schema_id, status_schema_version, status_value). Display labels alone must never be used for logic. Relationship SUPPORTED is not CIAC independence SUPPORTED_WITHIN_SCOPE and is not evidence admissibility.

## 4. Review of ARIP-01 through ARIP-40

The catalogue is useful and covers many high-value semantic attacks. This document review classifies its coverage, not execution:

- **Conceptually well-covered:** ARIP-01–07, 09, 11–17, 20–27, 29–30, 32–40.
- **Needs stronger oracle/acceptance precision:** ARIP-08 (equal counts but different members), ARIP-10 (endpoint revision binding), ARIP-18 (fabricated time), ARIP-19 (delayed invalidation), ARIP-28 (mutable branch reference), ARIP-31 (join count without member reconciliation).
- **Not adequately covered by the current catalogue:** predicate registry/cardinality divergence; issuer namespace collision; interval endpoint/clock uncertainty semantics; conflicting/revoked enum mappings; payload canonicalization/signature coverage; required/conditional field descriptor ambiguity; status namespace collision.

The labels above do not mean any case passed or failed in software. No test was run.

## 5. Proposed amendment strategy

Do not replace ARIP 0.1 wholesale. Prepare a narrow **ARIP 0.2 Interoperability Precision Addendum** covering F-01 through F-08.

The addendum should:
1. Define relationship type registry semantics and extension handling.
2. Define issuer-bound immutable identifier tuples and collision handling.
3. Define temporal primitives and indeterminate comparisons.
4. Define mapping authority, revision, effective-time and revocation behavior.
5. Define transport-only projection dispositions and prohibit authority inference.
6. Define payload/canonicalization/integrity layers.
7. Define record-type field requirement descriptors.
8. Fully qualify all status namespaces.
9. Add at least 20 new adversarial cases, including cross-consumer differential cases.
10. Include three worked serialization examples and explicit round-trip preservation criteria.

## 6. Limitations and current disposition

- This is a document-level adversarial review only.
- No JSON Schema, protobuf, serializer, parser, adapter or implementation was produced.
- No tests or executable conformance checks were run.
- No current SEI record or assurance claim was evaluated.
- Findings are recommendations, not accepted requirements or Owner decisions.
- No independent Orville review is established.
- No active jointly qualified, selected and assigned engineering Task is established.
- DSA remains Candidate only; baseline ASSEMBLED — NOT FROZEN; operational entry BLOCKED / PREFLIGHT INCOMPLETE; full HV-12 NOT RUN; Phase 2 PAUSED; Memory Gate C6 Owner decision UNRESOLVED.
- SNR full event reconciliation remains incomplete and restart notification remains unpublished in AI Shared Resources.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime was changed.

**Disposition:** ARIP 0.1 is directionally coherent but not yet sufficiently precise for interoperable implementation. Recommend a narrow 0.2 addendum after bounded preparatory review.
