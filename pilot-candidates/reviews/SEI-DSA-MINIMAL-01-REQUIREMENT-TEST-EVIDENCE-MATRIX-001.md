# DSA-Minimal-01 Requirement–Test–Evidence Traceability Matrix 001

- **Record ID:** SEI-DSA-MINIMAL-01-REQUIREMENT-TEST-EVIDENCE-MATRIX-001
- **Status:** PREPARATORY TRACEABILITY BASELINE; NOT NORMATIVE; NOT FROZEN
- **Date:** 2026-12-22
- **Destination:** `eagleofthunderbolt-del/SEI-perposal`
- **Branch:** `proposal/DSA-MINIMAL-01-TRACEABILITY-001`
- **Source specification branch:** `proposal/ORVILLE-CANDIDATE-READ-ISOLATION-002`
- **Source branch head inspected:** `ae72cca07c325dab3bbaa2cdbf3d5a2b0fe19735`
- **Authorization boundary:** documentation only; no implementation, test execution, workflow creation, task promotion, or Phase 2 resumption.

## 1. Purpose and evidence boundary

This matrix consolidates requirement-to-test-to-evidence traceability for DSA-Minimal-01, while keeping evaluator functionality distinct from host-level assurance. It does not amend or supersede the candidate contract, manifest semantics, adapter interface, test adequacy review, fixture bundle, or runner qualification protocol.

The inspected source artifacts are on the source specification branch named above, not on this matrix branch's mainline base. The source branch contains preparatory proposals; it is not canonical SEI mainline and is not Owner-approved.

This matrix is a self-authored cross-document reconciliation aid. It is **not** an independent review, test oracle, implementation specification, or approval.

## 2. Scope and claim boundary

DSA-Minimal-01 is a narrow offline, read-only Git-tree inventory reconciler. Its proposed claim is limited to equality between the manifest's selected Python path set and independently enumerated regular Python file paths among direct children of the declared `hei_core/` tree, at a pinned source commit/tree and profile.

It does not establish:
- whole-repository or whole-system completeness;
- public-symbol, import, runtime, behavioral, or dynamic-code coverage;
- code correctness or security;
- diagnostic false-PASS detection;
- evidence retrieval, authenticity, provenance, or freshness beyond the source-binding fields expressly specified;
- production deployment or agent-application integration;
- host-level no-write or hermeticity merely because the evaluator is designed read-only.

The status `COMPLETE_WITHIN_DECLARED_SCOPE` must never be presented as whole-system completeness.

## 3. Source artifacts and precedence problem

| Artifact | Inspected identity | Intended role | Current standing |
|---|---|---|---|
| Deterministic Input/Output Contract 001 | Blob `3e471f55fc47b93e813ed864d8b73e3be29f42d6` | Normative candidate behavior and atomic test families | Draft; not frozen |
| Manifest Semantics Decision Record 001 | Source branch file | Proposed D-01 through D-08 decisions | Proposed; not Owner-approved |
| Git Adapter Interface 001 | Source branch file | Git invocation, parsing boundary, adapter outcomes | Specification only |
| Test Adequacy Review 001 | Blob `b756e1a373113d98e6fde4567e65c0e4ad1473ec` | Earlier critique and proposed subcase expansion | Review record; not independent approval |
| Raw Git Tree Fixture Bundle 001 | Source branch file | Synthetic raw-tree fixture definitions | Fixture validation incomplete |
| Runner Qualification Protocol 001 | Source branch file | Host/runner capability qualification | Not authorized; not run |

**Precedence is unresolved.** The documents do not yet declare a single adopted normative hierarchy. This matrix provisionally uses the Deterministic Contract's current DSA-01–DSA-10 subcase labels for traceability, while recording contradictions rather than silently resolving them.

## 4. Functional requirements and separate assurance requirements

| Requirement | Proposed behavior | Canonical test(s) in Contract 001 | Required evidence | Owner/component | Current disposition |
|---|---|---|---|---|---|
| REQ-01 Source identity | Bind evaluation to exact repository, commit, root tree and SHA-1 object format | DSA-09a, DSA-09d | Commit/tree IDs, object-format output, source-binding result | Adapter + evaluator | NOT RUN |
| REQ-02 Git runtime identity | Require pinned Git version and binary identity | Adapter GIT-01; related DSA-09 coverage | Version/build output, executable digest, platform record | Adapter/runtime | NOT RUN |
| REQ-03 Root/scope discovery | Resolve exact `hei_core/` root tree and enumerate direct children only | DSA-06d; DSA-09b/c | Raw NUL-delimited output, tree IDs, complete enumeration record | Adapter | NOT RUN |
| REQ-04 Python selection | Select regular blob entries with raw basename ending in exact ASCII `.py` | DSA-01, DSA-06a–d | Raw basename bytes, mode, type, object ID | Adapter + evaluator | NOT RUN |
| REQ-05 Manifest syntax/schema | Reject invalid encoding, JSON, duplicate keys and schema violations | DSA-07a–f | Exact manifest bytes, parser result, stable error code | Evaluator | NOT RUN |
| REQ-06 Manifest semantics | Enforce unique IDs/path bytes, path grammar and display/path consistency | DSA-04a–c, DSA-05a–f | Raw path bytes, semantic validation records | Evaluator | NOT RUN |
| REQ-07 Exact path-set reconciliation | PASS only for complete, valid exact path-set equality; mismatch yields FAIL | DSA-01–03 | Independently enumerated expected set, manifest set, sorted differences | Evaluator | NOT RUN |
| REQ-08 Portability policy | Apply declared Unicode portability profile without changing raw identity | DSA-04c, DSA-05d–f | Runtime Unicode version, raw bytes, normalized/case-fold key and collision result | Evaluator/runtime | NOT RUN |
| REQ-09 Stable status/error model | Apply deterministic phase order and stable outcome codes | DSA-05–09; multi-fault oracle cases still needed | Phase, terminal status, stable codes, deterministic ordering | Evaluator | NOT RUN |
| REQ-10 Deterministic serialization | Produce deterministic canonical semantic output for a fixed evaluation binding | DSA-08a–c | Canonical input/output bytes and digests | Evaluator | NOT RUN |
| REQ-11 Required-object availability | Verify each required commit/tree/selected blob; never fetch missing objects | DSA-09b/c | Per-object type/existence results, no-fetch evidence | Adapter + staging boundary | NOT RUN |
| ASR-01 Host no-write assurance (non-functional) | Separately establish evaluator read-only design and externally enforced/observed no-write property | DSA-10a–d (assurance cases); runner RQ-12 | Enforcement mechanism, attempted-write positive control, before/after integrity, monitor limitations | Host/harness | NOT ESTABLISHED |

## 5. Atomic test inventory

The following IDs are transcribed from the Deterministic Contract 001's current proposed test-family section. They are not independently approved expected outcomes.

| Test ID | Atomic scenario | Primary oracle boundary | Expected-result status |
|---|---|---|---|
| DSA-01 | Exact six-path baseline match | Evaluator reconciliation | Proposed PASS |
| DSA-02 | One expected path omitted from manifest | Evaluator reconciliation | Proposed FAIL |
| DSA-03 | One unexpected manifest path | Evaluator reconciliation | Proposed FAIL |
| DSA-04a | Duplicate raw path bytes | Manifest semantic validation | Proposed ERROR |
| DSA-04b | Duplicate stable entry ID | Manifest semantic validation | Proposed ERROR |
| DSA-04c | Duplicate portability key | Portability policy | Proposed BLOCKED |
| DSA-05a | Absolute/traversal/dot-segment path | Path grammar | Proposed ERROR |
| DSA-05b | Repeated separator/empty component | Path grammar | Proposed ERROR |
| DSA-05c | Backslash path byte | Path grammar | Proposed ERROR |
| DSA-05d | Invalid UTF-8 selected path | Portability policy | Proposed BLOCKED |
| DSA-05e | NFC/NFD collision | Portability policy | Proposed BLOCKED |
| DSA-05f | Case-fold collision | Portability policy | Proposed BLOCKED |
| DSA-06a | Symlink directly under scope | Git parser output + scope policy | Proposed BLOCKED |
| DSA-06b | Gitlink/submodule directly under scope | Git parser output + scope policy | Proposed BLOCKED |
| DSA-06c | Unsupported/invalid mode | Git parser output + scope policy | Contract status conflict; see §6 |
| DSA-06d | Nested directory under declared direct-child scope | Adapter scope traversal | Proposed BLOCKED |
| DSA-07a | Malformed JSON | Manifest parser | Proposed ERROR |
| DSA-07b | Duplicate JSON object key | Manifest parser | Proposed ERROR |
| DSA-07c | NaN/Infinity | Manifest parser | Proposed ERROR |
| DSA-07d | Float/exponent number | Manifest parser/schema | Proposed ERROR |
| DSA-07e | Unsupported schema version | Schema validation | Proposed ERROR |
| DSA-07f | Invalid field type | Schema validation | Proposed ERROR |
| DSA-08a | Repeated identical evaluation | Determinism | Same canonical semantic output |
| DSA-08b | Semantically equivalent reordered input | Canonicalization | Same canonical digest/semantic output; raw digest may differ |
| DSA-08c | Deterministic error ordering | Error serialization | Stable ordered records |
| DSA-09a | Changed commit/tree binding | Source binding | Proposed BLOCKED |
| DSA-09b | Required tree/blob unavailable | Object availability | Proposed BLOCKED |
| DSA-09c | Interrupted/incomplete enumeration | Adapter process boundary | Proposed BLOCKED; never complete PASS |
| DSA-09d | Wrong/unsupported object format | Source binding | **Conflict: Contract §6 says ERROR; Adapter and Semantics D-05 say BLOCKED** |
| DSA-10a | Read-only enforcement | Host/harness | NOT ESTABLISHED until platform-specific evidence |
| DSA-10b | Attempted-write detection positive control | Monitor/harness | NOT ESTABLISHED |
| DSA-10c | Before/after integrity comparison | Host/harness | NOT RUN |
| DSA-10d | Offline execution | Runner/network boundary | NOT RUN |

### Test-ID compatibility note

The earlier Test Adequacy Review 001 uses a less granular grouping for several families. In particular, its DSA-04b label describes a normalization duplicate, while Contract 001 currently uses DSA-04b for duplicate stable entry IDs. This is a historical identifier collision.

**Do not reinterpret old evidence under the new label.** Any future revision should retain the older review unchanged and add an explicit supersession/crosswalk record. The contract's current subcase IDs are used above only as the proposed current matrix labels.

## 6. Confirmed cross-document conflicts and unresolved decisions

| Conflict ID | Documents/sections | Observed inconsistency | Required resolution before freeze |
|---|---|---|---|
| X-01 | Contract §6 vs Adapter §6 and Semantics D-05 | Unsupported object format is ERROR in Contract §6 but BLOCKED in Adapter and D-05 | Choose one normative status and update all sources. BLOCKED is semantically preferable for unsupported environment/profile. |
| X-02 | Contract §3.1 vs Semantics D-01 and Adapter §§4–5 | Contract text implies DSA-owned raw-tree parsing; D-01 delegates object decoding/tree ordering to pinned Git | Explicitly define Git as parser/ordering trust dependency; DSA validates raw plumbing framing and policy. |
| X-03 | Contract test family vs Adapter GIT-05/GIT-06 | Malformed raw-tree fixtures may be rejected by Git before adapter receives plumbing output | Separate Git parser acceptance/rejection tests from adapter-output tests and DSA policy tests. |
| X-04 | Test Adequacy Review TA-05 vs Contract scope | Path-only acceptance is proposed, while mode/blob metadata is retained | Keep object metadata provenance-only in v0.1 unless an explicit new object-identity predicate is approved. |
| X-05 | Contract §7/DSA-10 vs Runner RQ-04/RQ-05/RQ-12 | Evaluator no-write behavior and host-enforced isolation are distinct claims | Keep evaluator correctness, source isolation, staged-store immutability and attempted-write observation as separate evidence domains. |
| X-06 | Contract D-07 vs runtime availability | Unicode 15.1.0 is proposed but actual runtime exposure is not independently verified | Verify runtime database version and algorithm before freeze; mismatch must not silently pass. |
| X-07 | Adapter §6 | Timeouts, output limits, memory limits and signal/exit normalization remain unspecified | Define bounded process contract and test each failure path before implementation authorization. |
| X-08 | Raw fixture bundle | Raw fixture bytes and malformed-tree behavior lack independent parser/oracle validation | Independently validate fixture bytes, object construction and Git 2.47.3 behavior; record exact digests and outcomes. |

No conflict is resolved by this matrix. The suggested BLOCKED treatment in X-01 is a recommendation, not a decision.

## 7. Git parser, adapter and policy oracle separation

Three distinct test layers are required:

1. **Pinned Git parser tests:** establish whether the exact pinned Git binary accepts or rejects each synthetic raw object and how it emits plumbing output.
2. **Adapter contract tests:** feed captured valid plumbing output to the adapter parser and verify byte preservation, record framing, object-type interpretation and stable process outcomes.
3. **DSA policy tests:** feed valid adapter records into scope selection and manifest reconciliation and verify policy dispositions.

Malformed raw Git objects that Git rejects cannot be treated as if they reached the DSA policy layer. Conversely, a DSA policy rejection of a valid symlink/gitlink record does not mean Git considers that object malformed.

The raw fixture bundle is currently a fixture-definition source, not a verified independent oracle. Its byte round-trip, object construction and pinned-Git outcomes remain to be independently established.

## 8. Runner qualification crosswalk

Runner Qualification Protocol 001 is not part of the DSA functional test suite. ASR-01 and DSA-10 are assurance/host-boundary evidence, not evaluator functional conformance requirements.

| Runner test | Property | Must not be conflated with |
|---|---|---|
| RQ-01 | Runner identity capture | Agent identity authentication |
| RQ-02 | Non-root execution | Filesystem isolation |
| RQ-03 | Workspace boundary | Protected source immutability |
| RQ-04 | Source read isolation | Staged-store immutability |
| RQ-05 | Staged-store immutability | Source-read denial |
| RQ-06 | User namespace capability | Mount/network isolation |
| RQ-07 | Mount namespace/bind-mount behavior | Network egress denial |
| RQ-08 | Network namespace capability | Verified egress denial |
| RQ-09 | Landlock capability | Complete process sandbox |
| RQ-10 | Seccomp/restriction visibility | Enforced confinement unless independently evidenced |
| RQ-11 | Network egress enforcement | Mere absence of internet access |
| RQ-12 | No-write invariant | Proof of attempted-write observation unless positive control passes |

Runner qualification remains NOT AUTHORIZED and NOT RUN. A result from one runner image/job would apply only to that exact recorded configuration.

## 9. Evidence package required per atomic case

Each executed case must preserve, at minimum:

- stable test ID and matrix revision;
- fixture ID, exact raw bytes and digest;
- source commit/tree/object-format binding where relevant;
- manifest bytes/digest and schema/profile version where relevant;
- exact pinned Git binary identity and command argv where relevant;
- setup/teardown result and whether the case reached the intended test boundary;
- expected outcome and its provenance;
- actual status, stable code, exit/signal/timeout state and bounded diagnostics;
- canonical output bytes/digest for determinism cases;
- reviewer prediction, independent observation and final disposition.

A digest establishes an integrity reference, not truth, authenticity, completeness or independent review. Setup failure must be recorded as NOT RUN/BLOCKED at the appropriate boundary, not misreported as a product pass or fail.

## 10. Review independence and authorization gates

Before implementation:
1. Freeze the normative source hierarchy and resolve X-01 through X-08.
2. Validate fixture bytes and pinned-Git parser behavior.
3. Have an independent reviewer predict outcomes from the frozen contract and fixtures before seeing proposer expectations.
4. Reconcile reviewer differences with reproducible evidence.
5. Obtain required Owner/task authorization.

Current known state remains:
- DSA-Minimal-01: CANDIDATE ONLY.
- Contract: NOT FROZEN.
- Adapter: NOT IMPLEMENTED.
- Evaluator: NOT STARTED.
- Acceptance tests: NOT RUN.
- Independent oracle/review: NOT ESTABLISHED.
- Runner qualification: NOT AUTHORIZED / NOT RUN.
- Phase 2: PAUSED.
- Canonical `eagleofthunderbolt-del/SEI`: READ-ONLY.

## 11. Non-claims

This record does not claim that:
- the source contract is approved or internally consistent;
- fixture behavior has been independently verified;
- any test has been executed;
- an independent Orville session or authenticated reviewer approved this matrix;
- DSA has been implemented or qualified;
- GitHub Actions is a suitable hermetic evaluator host;
- any production application is integrated;
- Phase 2 has resumed.

No canonical SEI, runtime, workflow, evaluator, adapter, or application repository was modified. This branch contains preparatory documentation only.
