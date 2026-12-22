# Wilbur Independent Audit — S-17 and S-19 Revision 001

**Date:** 2026-12-22  
**Scope:** Exact proposal revisions supplied in PR #3 discussion  
**Disposition:** S-17 substantially accepted in design; S-19 substantially accepted in design; both retain test/implementation gates  
**Evidence level:** STATIC_REVIEW only

## 1. Reviewed revisions

| Artifact | Exact revision | Blob reviewed |
|---|---|---|
| Unified conformance test specification | `0e30ce0f243cc902e091adc5f41620bb0026a53e` | `51515e4c3e42a6a4a13ae9e78cf3b0439c5a0634` |
| Stage 1 host read projection | `fbb81e00b027dd7d24bf2c3a3b245559c6fb3961` | `addd9f6f94f6c334f47f82b3a331d2c55fc059b9` |
| S-17 read-release addendum | `2e659fe5c1ee8b3455ef7c39fe1e4d8e1de74a30` | `559af3d36c1a0440bbbe3ec5d1e8910955a11281` |
| S-19 seal rollback addendum | `a5435a54262c7f6d45a6fbaceb6926eb88500d66` | `1c3b5187f86a00699aa411ebee2e280989001a7f` |

No repository tests were executed. No implementation, canonical SEI, Hooker, Odin or Shouter source was changed.

## 2. S-17 revision audit

### R17-01 — parent test inventory: RESOLVED IN DESIGN

The parent unified specification now contains CT-063…CT-084, including the S-17 read-release cases and S-19 seal lifecycle cases. It labels the cases as design/not executed and explicitly states that the parent is the inventory. The earlier ambiguity in which the addendum referred to cases absent from the parent has been corrected.

### R17-02 — CT-074 timing: RESOLVED IN DESIGN

The parent specification now separates:
- CT-074A: mutate projected object/serialized bytes after preparation but before C; digest mismatch prevents C and no bytes are emitted.
- CT-074B: mutate middleware/serializer/egress bytes after C; emission is blocked unless the final trusted application payload byte-matches the committed digest.

The read-release evidence oracle also calls for barriers at preflight, fetch, projection, serialization, C and immediately before first byte. This is a meaningful and testable split.

### R17-03 — stale sequential host algorithm: RESOLVED IN DESIGN

Host §4 now states normatively that it MUST conform to the S-17 addendum and that the addendum supersedes any interpretation of the earlier sequential “recheck immediately before release” algorithm. The revised §4 describes preparation, exact serialization/digest, conditional/serializable commit C, no bytes before C, exact-byte emission/retry and crash semantics. The separate addendum defines the same transaction and its authority-version vector.

### Additional S-17 assessment

Positive:
- C is explicitly the disclosure-authorization linearization point.
- C binds the authority-version vector to the exact application-payload digest and byte length.
- The host fails closed if the selected authority cannot provide the required total order.
- Post-C revocation is ordered after the committed disclosure authorization, without pretending that emitted bytes can be recalled.
- Retries after C are exact-committed-byte-only; pre-C retries restart authorization.
- Host-v1 streaming, websocket/SSE, background export and push are explicitly unsupported.
- Event-scoped Gate provenance is normative and non-reusable; the parent tests add invocation/result/criteria/snapshot substitution subcases.
- RR-01…RR-18 have explicit host clause, threat, test and applicability mappings in the S-17 addendum.

Remaining qualification:
- This is still an abstract transaction contract. It does not identify an actual host, transaction coordinator, authority database, version-vector participant protocol, serializer boundary or transport implementation. That is correctly disclosed. The contract is design-acceptable, not proof of implementability in a selected deployment.
- CT-074B's “emission is blocked” must be implemented at the last trusted application-payload boundary. A downstream transport transformation needs a documented digest boundary; the addendum acknowledges this distinction but the selected host must make it concrete.
- The test specification must not be described as executed or as full canonical lifecycle coverage. It explicitly remains design-only and points to broader lifecycle gaps.

**S-17 disposition: SUBSTANTIALLY ACCEPTED IN DESIGN. R17-01, R17-02 and R17-03 resolved in the reviewed text. Execution and host integration remain unproven; implementation NO-GO remains appropriate.**

## 3. S-19 revision audit

### Four prior authority findings

1. **Authenticity vs integrity — RESOLVED IN DESIGN.** The seal envelope now requires authenticated sealer identity/issuer and authorization for the exact task, cycle and stage; an authenticity/integrity mechanism; key ID and trust-root epoch/version. The text expressly says an unkeyed digest alone is insufficient and separates authenticity, integrity and current eligibility.
2. **Sequence scope and authority — RESOLVED IN DESIGN.** Cycle sequence is unique/increasing per immutable task/workspace; seal sequence per review cycle. Caller-selected values are not trusted. A trusted allocator/authority commits successors by atomic CAS against the expected predecessor, with scope, allocator identity and transaction recorded.
3. **Independent anti-rollback witness — RESOLVED IN DESIGN.** Expected-current digest and monotonic watermark must be authenticated and anchored outside the ordinary application database/backup rollback domain. The evidence section requires a distinct failure/restore boundary, authenticated responses, monotonic version/epoch and fail-closed behavior on outage or ambiguous recovery.
4. **Compatibility decision semantics — RESOLVED IN DESIGN.** Compatibility exception binds authoritative decision ID, approving authority, exact old/new criteria and policy digests, scope/task/review cycle, expiry and revocation state; absent such a decision, deny.

CT-077…CT-084 are now in the parent test inventory. CT-082 explicitly permits only one active CAS successor; losing candidates cannot authorize Stage 2.

### Remaining S-19 test-strengthening recommendations

These do not reverse the design disposition, but should be made explicit in executable test procedures before a host implementation is accepted:

- **S19-T1 — witness authenticity and substitution:** CT-078 should include forged, replayed, wrong-scope and stale-version witness responses, not only restoration of an old application backup. Assert no active seal or Stage 2 release.
- **S19-T2 — witness outage/recovery:** exercise unavailable, incomparable and restored witness state; recovery must not silently reset the monotonic epoch or accept a lower watermark.
- **S19-T3 — key/issuer revocation race:** exercise seal verification/activation concurrent with key or issuer revocation. Define the same winner ordering: revocation committed before activation denies; activation committed first is historically recorded but future current-eligibility checks follow the adopted revocation policy.
- **S19-T4 — allocator failover:** exercise allocator restart/failover and concurrent writers to prove uniqueness/CAS survives authority recovery and does not rely on a restored local counter.
- **S19-T5 — compatibility decision invalidation:** test expired, revoked, wrong-task, wrong-cycle and mismatched-digest compatibility decisions individually.

The contract already states the intended controls; these additions make their failure modes more explicit and reproducible.

**S-19 disposition: SUBSTANTIALLY ACCEPTED IN DESIGN. Prior four authority clarifications are resolved in the reviewed text. Additional explicit witness/key/allocator negative cases are recommended before implementation readiness. Tests not executed; implementation NO-GO remains appropriate.**

## 4. Cross-track cautions

- S-17 read-release C does not close S-14 dispatch-intent TOCTOU. Dispatch requires its own atomic authorization/action commit.
- S-19 seal currentness does not authorize disclosure by itself; S-17 C still applies.
- S-18 strict parser/canonicalization remains independently open. A verified token, Gate event, seal envelope and response digest must share explicit canonicalization/schema versions; this audit did not re-review the S-18 prototype revision.
- Synthetic CI for the existing prototype does not execute CT-001…CT-084 and does not establish host/provider/Gate integration.
- The conformance set is focused on trust, read isolation, Stage 1 and operation/dispatch controls; it must not be called complete canonical workflow coverage while TG-A…TG-G remain open.

## 5. Final disposition

| Track | Design disposition | Execution | Implementation |
|---|---|---|---|
| S-17 | Substantially accepted; R17-01…03 resolved in reviewed text | Not executed | NO-GO |
| S-19 | Substantially accepted; four authority clarifications resolved; add five explicit negative test recommendations | Not executed | NO-GO |
| S-18 | Not re-reviewed in this audit; prior parser/canonicalization findings remain open | Not executed by Wilbur | NO-GO |
| S-14 | Separate dispatch commit requirement remains | Not executed | NO-GO |

This is a static proposal audit, not an adoption decision, implementation approval, runtime test result or production security assurance.
