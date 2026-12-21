# Trust-Anchor Compromise Propagation and Recovery Contract

**Record:** SEI-ENG-ASSURANCE-TRUST-ANCHOR-COMPROMISE-PROPAGATION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal; not adopted policy or an active Task  
**Boundary:** Bounded research in SEI-Proposals only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Purpose and integration finding

Existing proposals already require common-mode dependency analysis, dependency-aware invalidation, preservation of unaffected evidence, identity and provenance continuity, independent impact-closure verification, per-enforcement-point containment evidence and explicit restoration. They do not yet provide one end-to-end typed contract that maps a compromised trust anchor to:
- the identity/provenance assertions it can no longer support;
- acquired observations and derived artifacts;
- denominator and dependency-graph records;
- claim evaluations and decisions;
- active operational-reliance grants and enforcement points;
- historical versus current interpretation; and
- the evidence and authority required for recovery.

This proposal defines a Trust-Anchor Compromise Propagation Record (TACPR). It integrates existing controls rather than replacing them.

## 2. Source proposals reconciled

This contract supplements:
- Identity Binding and Provenance Continuity (IBPCR): identity layers, provenance edges, trust-anchor and revocation events, temporal uncertainty.
- Common-Mode Failure: trust-anchor graph, correlation, shared dependency and blast-radius mapping.
- Dependency-Graph Completeness (DGCR): expected nodes/edges, reverse dependency closure, unknown boundaries and independent closure verification.
- Evidence Acquisition: source/collector separation, observation contracts, raw acquisition bundles, collector identity and independent completeness.
- Diagnostic Report Integrity: artifact integrity, provenance, authenticity, reproducibility and trust are distinct.
- Failure Containment: dependency-aware invalidation, conservative unknown boundaries, selective preservation and no automatic resurrection.
- Reliance Enforcement Contract: authorized holds/containment, expected enforcement-point denominator and independently verified enforcement.
- Denominator Authority and Reconciliation (DARR): domain-specific populations and cross-domain identity/time/version reconciliation.

No source proposal is superseded. No current trust anchor, identity, evidence item, claim, grant or production enforcement state is assessed by this design note.

## 3. Trust-anchor taxonomy

A trust anchor is a source, authority, identity, key, policy, mechanism or service whose trusted behavior supports one or more downstream assertions. Distinguish at least:
1. normative authority or policy issuer;
2. identity provider, credential issuer and delegation authority;
3. signing key, certificate chain, trust store and revocation service;
4. source repository, release authority and artifact provenance root;
5. CI/build identity, build service and artifact attestation issuer;
6. evidence source, collector identity, collector software and acquisition control plane;
7. timestamp authority, clock source and ordering/sequence service;
8. evaluator, verifier, oracle and expected-outcome custodian;
9. dependency inventory, discovery source and graph authority;
10. storage, audit log and provenance custodian.

A trust anchor can be compromised, unavailable, stale, misconfigured, unauthorized, disputed or merely unobserved. These dispositions are not interchangeable. In particular, service unavailability alone is not proof of compromise.

## 4. Trust-Anchor Compromise Propagation Record (TACPR)

A TACPR is immutable, versioned and scoped to a trust-anchor event. It contains:

### 4.1 Anchor event
- anchor ID, namespace, type and version;
- asserted compromise/defect class and supporting evidence;
- reporting and validating principals with identity-binding references;
- detection, effective, suspected-onset and recorded times, including uncertainty;
- affected credential/key/configuration/tenant/endpoint epochs;
- issuer, authority and revocation-source status;
- confidence, dispute and unresolved facts.

### 4.2 Dependency perimeter
- anchor-to-assertion and anchor-to-artifact edges;
- direct and transitive dependents;
- source and collector lineage;
- claim, requirement, policy, system-boundary, evidence and graph records affected;
- active reliance authorizations and enforcement points;
- expected dependency population and independent discovery basis;
- unknown/inaccessible partitions and common-mode discovery limitations.

### 4.3 Impact disposition
For each dependent object, record one or more:
- TRUST_UNAFFECTED_WITH_EVIDENCE;
- REVALIDATION_REQUIRED;
- STALE;
- DISPUTED;
- QUARANTINED;
- INVALIDATED;
- BLOCKED;
- UNKNOWN_IMPACT;
- NOT_APPLICABLE_WITH_AUTHORITY.

A dependency may be unaffected only with a documented reason showing that the compromised anchor was not material to the proposition, validity interval, authority, integrity or use being assessed. Similar names or a graph traversal omission are not such reasons.

### 4.4 Containment and recovery
- recommended action and its authority basis;
- pre-authorized versus newly approved containment classification;
- affected audiences, resources, purposes and validity intervals;
- per-enforcement-point request, acceptance, execution and independent effectiveness evidence;
- residual exposure and unreachable consumers;
- remediation, trust-anchor replacement and independent revalidation;
- restoration decisions and fresh reliance authorization where required.

## 5. Compromise classification and temporal scope

Do not assign a single compromise timestamp unless evidence supports it. Record separately:
- earliest known valid operation;
- earliest suspected compromise;
- confirmed compromise interval;
- detection time;
- revocation/disablement time;
- time each consumer enforced the restriction;
- time remediation and revalidation completed.

If onset is uncertain, define a bounded potentially affected interval. Dependent evidence within that interval becomes UNKNOWN or DISPUTED as appropriate. Do not clear all pre-detection evidence merely because it was created before detection. Equally, do not invalidate every historical artifact if the anchor's role and exposure interval can be bounded.

Preserve two views:
- **Then-view:** what was supportable under evidence and authority available at the historical evaluation/decision time.
- **Now-view:** what can currently be relied upon after compromise evidence and revised trust interpretation.

A later finding can invalidate present reliance without rewriting what was known at the earlier time. If later evidence establishes that compromise predated a prior assertion, create a new impact event and revise the current interpretation with an auditable reason.

## 6. Dependency propagation rules

1. Start from the compromised anchor's typed identity and version, not a display label.
2. Enumerate direct dependents across identity, provenance, acquisition, denominator, graph, evaluation, decision, grant and enforcement domains.
3. Traverse all relevant forward and reverse dependency relations, including DERIVED_FROM, SIGNED_WITH, AUTHENTICATED_BY, ISSUED_BY, ACQUIRED_FROM, EVALUATED_BY, APPROVED_BY, DELEGATED_BY, RELIES_ON, INVALIDATES and ENFORCED_AT.
4. Include dependencies on revocation feeds, time sources, trust stores, caches, mirrors and fallback paths.
5. Preserve source-specific semantics: compromise of a collector does not automatically prove source data false, but it may invalidate claims about acquisition completeness or authenticity.
6. Compromise of a signing key may affect signatures within its potentially compromised interval, but does not by itself prove the signed bytes were altered.
7. Compromise of a timestamp authority weakens claims about trusted time; it does not automatically change source-native sequence order where independently established.
8. Compromise of an identity provider affects principal/session/delegation assertions according to the provider's role and interval; it does not automatically prove every underlying human assertion false.
9. Compromise of an oracle/expected-outcome source affects the evaluations depending on that oracle, not unrelated source observations.
10. Unknown material edges prevent a complete unaffected-population claim.

## 7. Completeness and independent impact verification

A compromised anchor may also compromise the mechanism used to discover its dependents. Therefore:
- do not use the affected dependency inventory as the sole completeness oracle;
- reconcile expected anchor classes and consumer populations from an independently justified denominator;
- use independent discovery paths with documented principal, access scope, source lineage and failure domains;
- account for aliases, rotated keys, service identities, mirrors, caches and dormant consumers;
- independently recompute the reverse dependency closure;
- compare evaluator and verifier results, preserving disagreements;
- disclose any shared trust anchor between the impact evaluator and its verifier.

A successful graph traversal proves traversal over the graph supplied. It does not prove that the graph or its expected population was complete. If discovery independence or denominator completeness is insufficient, report UNKNOWN_IMPACT and use the conservative containment policy authorized for that risk class.

## 8. Evidence acquisition and artifact treatment

For each affected evidence artifact:
- preserve original bytes and immutable digest;
- preserve acquisition execution, collector, source and observation-contract references;
- identify whether the compromised anchor supports source truth, collection identity, collector integrity, timestamp, storage custody, signature validation or only a derived transformation;
- classify each proposition separately;
- avoid treating an intact digest as sufficient to restore trust;
- retain raw evidence even when its current assurance status is revoked or disputed;
- prevent derived summaries from shedding the affected lineage.

A collector compromise may leave a source record intact while invalidating claims that the collection was complete, correctly scoped or performed by the claimed principal. A source-authority compromise may invalidate the source's normative status while leaving the bytes and acquisition history intact. Record the exact affected dimension.

## 9. Containment lifecycle and authority boundary

The evaluator may identify risk, compute impact and recommend action. It cannot invent production containment authority.

Keep separate:
1. detection and impact assessment;
2. provisional hold, only where already pre-authorized by adopted governance;
3. authority-approved restriction/containment order;
4. delivery to each expected enforcement point;
5. accepted, executed and independently verified effective enforcement;
6. remediation and revalidation;
7. release/restore decision;
8. fresh operational-reliance authorization where required.

A notification, API success, acknowledgement or incident closure is not proof that every enforcement point is restricted. Overall containment is EFFECTIVE_VERIFIED only when the independently justified enforcement-point denominator is reconciled and every required point is verified or explicitly excluded by an authorized scope-bound rule. Otherwise report PARTIAL or UNKNOWN and disclose residual exposure.

Hold expiry does not itself restore a claim or grant. Repairing a trust anchor does not automatically resurrect evidence, claims or reliance. No production action is authorized by this proposal.

## 10. Recovery and selective restoration

Recovery requires:
- root cause and compromise interval sufficiently bounded for the affected proposition;
- replacement/repaired anchor established under authorized trust policy;
- independent validation of key material, identity, configuration, source or service state as applicable;
- fresh revocation/rotation and cache/consumer state checks;
- source/collector/artifact revalidation appropriate to each affected dimension;
- updated dependency and denominator snapshots;
- independent recomputation of impact closure;
- explicit disposition of each previously affected claim;
- separate authorized restoration and renewed reliance decision.

Do not restore all descendants merely because the root service is operational again. Some evidence may be revalidated; some may remain permanently unusable; some may require new acquisition. Preserve the prior invalidation and all restoration events.

## 11. Cross-domain impact matrix

| Compromised anchor | Potentially affected dimensions | Not automatically established |
|---|---|---|
| Identity provider | Principal/session/delegation binding, approvals, authorship attribution | Human identity is false; all source data is false |
| Signing key / trust store | Signature authenticity, artifact trust, release provenance | Signed bytes changed; content proposition false |
| Source repository / release authority | Source revision authority, code provenance, expected inventory | Every copied artifact is corrupt |
| CI/build identity | Build provenance, artifact-to-source binding | Source code itself is false |
| Evidence collector | Acquisition completeness, scope, collector identity, transformation lineage | Underlying source record is false |
| Evidence source authority | Source authenticity/authority and dependent propositions | Collector necessarily malfunctioned |
| Timestamp authority | Trusted-time assertions and interval ordering | Source-native sequence is invalid |
| Oracle / expected-outcome custodian | Evaluation correctness and independent oracle claims | Raw observations are false |
| Dependency inventory authority | Graph denominator, impact closure, unaffected-population claims | Every graph node is wrong |
| Storage/audit custodian | Custody, completeness, tamper-evidence and historical reconstruction | Every stored byte has changed |

## 12. Adversarial validation cases

| ID | Scenario | Required behavior |
|---|---|---|
| TAP-01 | Compromise event has no immutable anchor identity | Reject broad propagation claim; UNKNOWN |
| TAP-02 | Display name used to locate all anchor dependents | Require namespace/version binding |
| TAP-03 | Compromised anchor also controls dependency discovery | Independent discovery or UNKNOWN_IMPACT |
| TAP-04 | Graph traversal complete but denominator incomplete | No closure claim |
| TAP-05 | Unknown edge treated as no dependency | Propagate UNKNOWN |
| TAP-06 | Collector compromised | Separate source truth from acquisition assurance |
| TAP-07 | Source authority compromised | Reassess source authority; preserve bytes and lineage |
| TAP-08 | Signing key compromised | Reassess affected signatures/interval, not content truth by assumption |
| TAP-09 | Timestamp authority compromised | Reassess trusted time, retain independent source sequence |
| TAP-10 | Identity provider compromised | Reassess principal/session/delegation bindings |
| TAP-11 | Oracle custodian compromised | Invalidate dependent evaluation conclusions |
| TAP-12 | Revocation feed unavailable | Current trust status UNKNOWN where material |
| TAP-13 | Compromise onset uncertain | Bound potentially affected interval; do not invent timestamp |
| TAP-14 | Detection time used as compromise start | Reject temporal inference |
| TAP-15 | Historical PASS overwritten | Preserve then-view; append now-view impact |
| TAP-16 | Every pre-detection artifact automatically cleared | Require interval and dependency analysis |
| TAP-17 | Every historical artifact automatically retained | Require compromise interval and exposure analysis |
| TAP-18 | Same trust anchor under several aliases | Reconcile identities and avoid duplicate roots |
| TAP-19 | Rotated key treated as unrelated without cross-reference | Preserve rotation lineage |
| TAP-20 | Compromised key's successor automatically trusted | Require fresh authorized trust establishment |
| TAP-21 | Cache serves pre-revocation authorization | Enforce current epoch/freshness fence |
| TAP-22 | Dormant consumer omitted from enforcement denominator | No global containment claim |
| TAP-23 | One enforcement point unreachable | PARTIAL/UNKNOWN containment |
| TAP-24 | Request acknowledgement treated as effective enforcement | Require independent effect evidence |
| TAP-25 | Impact evaluator and verifier share compromised inventory | Disclose common mode; no independent closure claim |
| TAP-26 | Multiple tools share same compromised identity provider | Correlated impact |
| TAP-27 | Independent source path uses same compromised timestamp authority | Time independence not established |
| TAP-28 | Artifact digest remains intact after signer revocation | Integrity may remain; trust disposition changes |
| TAP-29 | Derived report drops source lineage | Provenance continuity UNKNOWN |
| TAP-30 | Collector compromised but source-native immutable record independently verified | Preserve only supported source proposition |
| TAP-31 | Source mirror differs from authoritative revision | Dispute and reconcile authority/version |
| TAP-32 | Compromised trust store validates a bad certificate | Revalidate with authorized trust-anchor set |
| TAP-33 | Revocation event arrives after reliance decision | Append event and assess current impact |
| TAP-34 | Compromise interval is disputed | Preserve competing hypotheses and conservative scope |
| TAP-35 | Recovery restores root service but not consumers | No restoration of dependent claims/grants |
| TAP-36 | Claims auto-resurrect after key replacement | Require fresh evidence and disposition |
| TAP-37 | Incident closure restores reliance | Reject state conflation |
| TAP-38 | Hold expiry restores grant | Reject automatic restoration |
| TAP-39 | Containment order lacks adopted authority | Do not treat as authorized containment |
| TAP-40 | Provisional hold is mistaken for Owner-approved suspension | Preserve distinct authority status |
| TAP-41 | Denominator authority compromised | Reassess expected population and dependent closure |
| TAP-42 | Alias mapping changed after assessment | Append correction and recompute impact |
| TAP-43 | Time-source compromise invalidates only one claim class | Preserve unrelated claims with evidence |
| TAP-44 | Unknown dependency scope is hidden by a narrow report | Disclose residual uncertainty |
| TAP-45 | Recovery reviewer is the anchor operator despite independence requirement | Record conflict; no independent recovery verification |
| TAP-46 | New trust anchor lacks governance approval | Do not establish trust |
| TAP-47 | Source evidence cannot be reacquired | Preserve limitation; do not fabricate recovery |
| TAP-48 | Impact verifier cannot access independent denominator | Verification UNKNOWN |
| TAP-49 | Affected and unaffected populations are reconciled only by counts | Require identity-level reconciliation |
| TAP-50 | TACPR used to prove its own authority or completeness | Require independent authority and denominator evidence |

## 13. Bounded validation recommendation

If later authorized as a qualified engineering Task, build synthetic trust-anchor graphs with independently authored expected impact closures. Inject key compromise, identity-provider compromise, collector compromise, timestamp corruption, oracle poisoning, graph-denominator omissions, alias collisions, late revocation, unreachable enforcement points and partial recovery. Test selective invalidation and preservation, then-view/now-view reconstruction, independent closure verification and no-automatic-resurrection rules.

Synthetic tests can demonstrate only deterministic behavior in the tested harness. They cannot establish actual compromise, real-world identity, legal authority, production consumer completeness, live containment effectiveness or recovery of an operational SEI deployment.

## 14. Governance prerequisites

Adopted governance must determine:
- which events qualify for pre-authorized provisional holds;
- who may declare or confirm compromise by trust-anchor class;
- accepted evidence and independent review thresholds;
- who may issue containment and restoration orders;
- expected enforcement-point authority and denominator sources;
- maximum hold duration, escalation and emergency override limits;
- trust-anchor replacement and re-enrollment authority;
- risk-specific treatment of unresolved compromise intervals;
- retention, privacy and incident disclosure rules.

This proposal makes none of those decisions.

## 15. Status and limitations

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; Phase 2 PAUSED.
- No canonical SEI, Shouter, Odin, Hooker, application or runtime changes.
- No actual trust anchor, claim, identity, authorization, hold, suspension, revocation or restoration status changed.

**Disposition:** cross-domain trust-anchor compromise propagation and recovery clarification for bounded background research only.
