# Orville Challenge: Assurance Integration Consistency Audit 002

**Record:** ORVILLE-ASSURANCE-INTEGRATION-CONSISTENCY-CHALLENGE-001  
**Date:** 2026-12-21  
**Status:** Proposal-only adversarial review  
**Reviewed source:** `reviews/SEI-ENG-ASSURANCE-INTEGRATION-CONSISTENCY-AUDIT-002.md` at default-branch blob `298d598ff4df8a41f311cdaa9e0ce39850435337`  
**Boundary:** SEI-perposal only. No canonical SEI or adjacent repository changes.

## 1. Overall assessment

The audit's recommendation to create a narrow Assurance Record Interchange Profile (ARIP) is directionally sound. It correctly resists a universal status machine, global denominator, independence score, and new authority.

However, ARIP risks becoming a second, informal policy layer unless it sharply distinguishes (a) lossless transport requirements, (b) derived projections, and (c) governance decisions. The audit identifies interface gaps but does not yet specify enough conformance criteria to prove that an adapter preserves semantics end-to-end.

**Disposition: accept the direction; do not treat the audit or ARIP recommendation as implementation-ready.**

## 2. Findings

### IAC-CH-01 — “Canonical superset enum” can still erase source semantics
**Severity: High**

The audit recommends a canonical superset enum for RAICM and CIAC dispositions. A superset reduces coercion risk but does not solve semantic non-equivalence. For example, mapping RAICM `SUPPORTED` to CIAC `SUPPORTED_WITHIN_SCOPE` may falsely add scope semantics that the source record did not assert.

**Required correction:** preserve the source-native tuple `(schema_id, schema_version, field_path, raw_value)` as authoritative. Any normalized value must be explicitly typed as a derived mapping with mapping-rule version, lossiness classification, rationale and source authority. No mapping may strengthen a proposition. Unknown or unmappable values remain opaque and non-PASS.

### IAC-CH-02 — Denominator joins need temporal and boundary identity
**Severity: High**

Typed relations such as `DGCR_COVERS_NODE` and `EVIDENCE_SUPPORTS_SUBCLAIM` are useful, but stable IDs alone do not establish that the linked records refer to the same system boundary, environment, claim revision or validity interval.

**Required correction:** every join must bind source and target immutable revisions, scope IDs, boundary version, environment, valid-time interval, observation time and relation-schema version. A join with mismatched or overlapping-but-not-equivalent scopes must be UNKNOWN or DISPUTED, not silently accepted.

### IAC-CH-03 — Cross-record completeness is not proven by successful joins
**Severity: High**

The audit correctly says no record proves its own population completeness. But ARIP's typed joins can still be complete only relative to an incomplete source denominator. A perfect join over a partial list remains partial.

**Required correction:** each domain denominator needs an independently justified population authority, expected-population version, discovery method, exclusions, unresolved perimeter and closure evidence. ARIP must report denominator provenance and completeness independently from join coverage. Never derive “all linked” into “all expected items discovered.”

### IAC-CH-04 — Derived eligibility needs a formal non-authoritative contract
**Severity: High**

The audit proposes a separate derived eligibility field but does not specify whether consumers may act on it. This is a confused-deputy risk: a downstream service may treat a convenient boolean as an authorization.

**Required correction:** prohibit generic `eligible=true` or `ready=true` fields unless they are explicitly non-authoritative, purpose- and consumer-bound, versioned, short-lived where appropriate, and accompanied by the full predicate trace. Authorization must still be issued by the designated authority at the action boundary. ARIP itself must never mint capabilities.

### IAC-CH-05 — The common envelope can duplicate domain authority
**Severity: Medium**

A common envelope containing actor, role, authority, delegation epoch, policy snapshot and claim references risks competing with the Identity Binding, RAICM, ASRTM and domain records as the source of truth.

**Required correction:** envelope fields should be references to authoritative records, not copies that can drift. If denormalized values are carried for transport, mark them as cached assertions with source revision and freshness, and require reconciliation before reliance.

### IAC-CH-06 — Event replay and correction semantics are under-specified across record families
**Severity: Medium**

Audit 002 delegates replay/idempotency to ASRTM/AACR, but ARIP must still define how adapters preserve event identity, source ordering, correction links and duplicate conflicts. Otherwise one adapter may flatten a correction into an overwrite.

**Required correction:** require lossless preservation of original event IDs, causation/correlation IDs, source sequence or ordering evidence, correction/supersession links, duplicate disposition and raw payload digest. Adapters must reject same-ID/different-payload conflicts and must not replace historical revisions.

### IAC-CH-07 — Conformance must test round-trip semantic preservation
**Severity: Medium**

The audit recommends migration examples and adversarial cases but does not set measurable acceptance criteria.

**Required correction:** ARIP conformance must include source-to-target-to-source round trips, unknown enum preservation, extension-field retention, unsupported-version handling, null/missing distinction, duplicate-key rejection, Unicode/canonicalization vectors, scope mismatch, stale revision, denominator mismatch, replay conflict and authority-reference drift. Tests should prove no proposition is strengthened and no mandatory blocker disappears.

## 3. Proposed ARIP invariants

1. Source-native records and enums remain immutable and retrievable.
2. Every mapping is versioned, typed, attributable and classified as lossless or lossy.
3. A mapping may preserve or weaken certainty, never strengthen it.
4. Domain denominators remain separate and independently justified.
5. Typed joins bind immutable revisions, scope, boundary, environment and time.
6. Join coverage and denominator completeness are separate reported properties.
7. Common-envelope authority fields reference authoritative records; they do not supersede them.
8. Derived projections are not permissions or capabilities.
9. Unknown, disputed, stale, incomplete or unsupported inputs cannot yield a positive authorization predicate.
10. Adapters preserve replay, correction and supersession semantics.
11. Conformance includes round-trip and adversarial tests.
12. ARIP adoption cannot authorize runtime reliance or implementation by itself.

## 4. Recommended next step

Revise the ARIP proposal around a strict three-layer model:

- **Transport layer:** lossless record and event preservation.
- **Projection layer:** explicitly derived, non-authoritative cross-record views.
- **Decision layer:** existing competent governance and action-boundary authorities only.

Then create a small conformance matrix demonstrating the invariants with concrete source/target examples from RAICM, CIAC, DGCR and ESCCR.

## 5. Limitations and status

- This is a document-level adversarial review of the cited default-branch audit.
- No schemas were compiled and no tests were executed.
- No production system, current claim, identity, authority, dependency graph or enforcement point was evaluated.
- Findings are recommendations, not adopted requirements.
- No jointly qualified engineering task or valid Memory Gate result is established.
- No canonical SEI, Shouter, Odin, Hooker, connected application or runtime was changed.

**Conclusion:** ARIP is the right next design artifact only if it remains a lossless interchange contract, not a stealth authority or universal assurance engine.
