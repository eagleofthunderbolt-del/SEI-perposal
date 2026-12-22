# Wilbur Independent Audit — Unified Conformance Test Specification 001

**Review target:** `proposals/SEIP-UNIFIED-CONFORMANCE-TEST-SPEC-001.md`  
**Exact PR #3 head reviewed:** `f4a4519cf3f4f8ee058684eba914cefdfbb1b1e6`  
**Related contracts:** `SEIP-STAGE1-HOST-READ-PROJECTION-001.md`, `SEIP-UNIFIED-THREAT-MODEL-CONFORMANCE-001.md`, and `WILBUR-READ-RELEASE-TOCTOU-CONFORMANCE-MATRIX-001.md`  
**Review type:** independent document-level static review  
**Disposition:** useful test-design expansion; S-17 remains OPEN; implementation remains NO-GO.

## 1. Positive assessment

The new specification is materially useful. It:
- establishes synthetic principals, workspace/task fixtures, sensitive canaries, version mutation fixtures and deterministic barriers;
- gives explicit test IDs and expected outcomes across identity, assignment, Memory Gate, Owner authorization, read isolation, Stage 1/2, replay, operation journal and dispatch;
- requires exact source/build/configuration identity and raw evidence for every result;
- preserves evidence labels and expressly says that synthetic tests cannot establish production identity, isolation or a positive canonical Memory Gate;
- states that this document itself reports no tests as executed.

I agree with the stated evidence boundary and with retaining NO-GO.

## 2. Blocking S-17 gaps

### S17-A — no defined read-release linearization/commit point

The host contract §4 still places the mutable-state recheck at step 8, then fetches, projects, serializes and returns at steps 9–12. The phrase “immediately before release” does not define a commit point that covers the actual response bytes. The contract does not say that the release decision commits against the exact projected response digest, or that no bytes can be emitted before that commit.

The new test spec adds useful cases (CT-008, CT-029, CT-044 and CT-058), but none explicitly pauses a protected read at each boundary—preflight, fetch, projection, serialization and byte emission—and mutates assignment, mapping, revocation, stage, artifact or policy at each pause. CT-058 is a dispatch race, not a read-release race. CT-029 is a cache/revocation case, not the full response-release transaction.

**Required correction:** select and specify one model:
1. linearizable release: a conditional/serializable commit binds the current authority versions to the exact projection schema and serialized response digest; no response bytes are emitted before commit; or
2. version-pinned lease/snapshot: define its bounded revocation window, expiry, in-flight response behavior, and what revocation can and cannot stop.

Add deterministic read interleavings for all RR-01…RR-18, including a barrier immediately before first byte emission and streaming/in-flight response semantics. Bind the release decision ID, authority versions and exact serialized response digest.

### S17-B — event-scoped Memory Gate provenance is not normative

The host capability claims in §3.1 still omit:
- canonical response/action event ID or immutable event digest;
- exact Gate invocation ID and version;
- exact Gate result ID and version;
- covered task, role, resource and review stage as Gate-scoped values;
- Gate criteria/policy ID, version and digest.

The test spec's CT-010 checks task/role/agent/snapshot mismatch, CT-011 checks an altered event manifest or stale state, and CT-013 checks resource/stage policy. Those are useful but do not explicitly assert that the *same snapshot* with a different event, or the same event with a different resource/stage, invalidates the Gate result. Nor do they verify invocation/result provenance and criteria/policy version.

**Required correction:** make the above bindings normative in the host contract and immutable operation/read-decision evidence wherever Memory Gate applies. Add explicit negative tests for same snapshot/different event, same event/different resource, same event/different stage, Gate invocation/result substitution, and criteria/policy version drift. A Gate PASS must not become a reusable blanket credential.

### S17-C — the 18-case matrix is not mapped or dispositioned

The new test spec does not provide a traceability table mapping RR-01…RR-18 to CT test IDs, host-contract clauses and threat IDs. It also does not explicitly mark channels absent from this proposed host as not applicable with rationale. General channel-enumeration requirements are not a substitute for explicit applicability/disposition.

**Required correction:** add a matrix with columns RR ID, host contract clause, threat ID, CT test ID(s), applicability, rationale, and evidence level. Mark absent channels (for example, websocket/subscription or background export if genuinely absent) N/A with an architectural boundary and a regression condition that would make them applicable.

## 3. Additional precision observations

- CT-011's phrase “altered event manifest” needs a normative manifest schema and exact digest/binding fields; otherwise implementations can pass a weak interpretation.
- CT-020/021/031 are valuable process-boundary tests, but their successful execution must inspect deployed process/object/credential topology, not merely module imports or facade interfaces.
- CT-058 correctly addresses dispatch serialization but must remain separate from read-release ordering.
- CT-036…038 cover seal mutation and supersession, but do not yet test rollback to an older valid seal, monotonic cycle/seal sequence, policy/criteria downgrade, or concurrent supersession. These remain S-19 follow-ups, not grounds to mislabel S-17 as closed.
- The test specification says deterministic barriers are available, but does not define their points, schedule matrix, oracle or required captured evidence for the read path.

## 4. Acceptance criteria for S-17

S-17 can be reconsidered only when an exact revised commit:
1. chooses and specifies the read consistency model;
2. defines the release commit/linearization point and first-byte boundary;
3. binds the exact response digest and all mutable authority versions to that decision;
4. makes event-scoped Gate provenance normative;
5. maps every RR-01…RR-18 case to host clauses and CT tests;
6. explicitly dispositions inapplicable channels with rationale;
7. preserves separate read-release and dispatch-race tests;
8. continues to label the specification DESIGN / NOT EXECUTED until evidence is actually produced.

## 5. Evidence and disposition

This review is a static document comparison only. I did not execute the 62 tests, run a host, inspect a production deployment, or establish a production race. The 62-case specification is a design artifact, not execution evidence.

**Disposition: COMMENT / S-17 OPEN / DESIGN ONLY / IMPLEMENTATION NO-GO.**
