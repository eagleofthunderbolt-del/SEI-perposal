# Wilbur Independent Audit — S-18 Follow-up and Integrated Mapping 002

**Date:** 2026-12-22  
**Evidence level:** STATIC_REVIEW  
**Disposition:** S-18 materially improved; two precision gates remain partially open. Orville's mapping is useful but requires corrections before it can serve as the current integrated acceptance index.  
**Implementation:** NO-GO; tests not executed

## 1. Exact revisions reviewed

| Artifact | Branch head / revision | Blob |
|---|---|---|
| Strict assertion parsing/canonicalization contract | PR #3 head eb5739598d854e22bc41b46be7b3f5682ebfc18d | d6dd2c1fc723cef2458453cfb1223cfcd936d8b6 |
| Unified conformance test specification | PR #3 head eb5739598d854e22bc41b46be7b3f5682ebfc18d | 821a0fc4f89e97c3b54edf0a0f040335a3419068 |
| Orville integrated acceptance mapping | PR #3 head eb5739598d854e22bc41b46be7b3f5682ebfc18d | 24741a306e2cecdf349180cf1a1a0ed82be038d7 |

The PR branch is three commits ahead of the previously reviewed S-14/S-20…S-22 baseline. The changed files are the S-18 contract, parent test specification and Orville mapping. The S-14 dispatch contract itself was not changed in those three commits.

## 2. S-18 follow-up audit

### S18-R1 — runtime parser vs offline differential oracle: PARTIALLY RESOLVED

Positive: §2 continues to require one trusted runtime parser and prohibits journal/policy/dispatch reparsing. CT-130 now explicitly distinguishes the runtime path from separately implemented parsers used only as offline differential-test oracles.

Remaining precision: CT-090 still says “independent parser/canonicalizer instrumentation” without explicitly limiting that instrumentation to an offline harness. CT-098 still describes independently built verifier, journal and adapter components agreeing on parse results. The later CT-130 helps, but the parent inventory should state directly that CT-090/098 do not authorize multiple runtime parsers. Recommended correction: amend CT-090/098 procedure and expected result, or add a normative precedence note that CT-130 controls interpretation.

### S18-R2 — lexical negative zero: RESOLVED IN DESIGN

§8.2 now requires preserving the numeric lexeme and rejecting integer -0 before host conversion, and also rejects negative-zero floating/exponent forms. CT-127 covers these variants. This resolves the earlier parser-collapse concern at design level.

### S18-R3 — complete claim schema and numeric ranges: PARTIALLY RESOLVED

§8.1 adds a useful claim-by-claim table for cardinality, type/grammar, nullability and comparison. It explicitly distinguishes issuer claims from host-resolved values and says absent claims cannot be replaced by caller input.

However, the baseline table still leaves material profile values unresolved:
- exact NumericDate lower/upper bounds;
- maximum assertion lifetime;
- exact nbf requiredness per issuer profile;
- exact aud form selected for a concrete profile (string vs array);
- concrete grammar and length/range bounds for identifiers and extension claims.

The document says these must be published before provider qualification. That is a valid sequencing gate, but it means the schema is a template rather than a fully instantiated profile today. Keep S-18 open for provider qualification until a versioned issuer profile fills these values and CT-128 exercises that exact profile.

### S18-R4 — verified-handle authenticity: SUBSTANTIALLY RESOLVED IN DESIGN

§8.3 rejects a language-level dataclass/type as proof and requires either a protected process/module construction boundary or an authenticated envelope bound to request, audience, token digest, trust epoch, versions, time and expiry. CT-129 now covers caller minting, mutation, cross-request/tenant copy and replay.

Remaining implementation gate: if the selected design chooses the in-process/module option, the implementation review must demonstrate that untrusted code cannot import/call constructors, mutate internals, obtain raw verifier references or bypass the module. If the design chooses cross-process serialization, authenticated transport/MAC key custody and request binding must be tested. A prose assertion of “trusted module” is not itself evidence.

**S-18 disposition:** Materially improved. Negative-zero requirement resolved; verified-handle contract substantially resolved in design; runtime/offline test wording and instantiated issuer schema remain partially open. No parser/provider has been selected or tested. Implementation NO-GO.

## 3. Orville's integrated mapping — positive findings

The mapping is useful and largely directionally correct:
- It links I-01…I-07 to proposal clauses and CT ranges.
- It keeps S-14 C_d distinct from S-17 read-release C.
- It records host-v1 channel exclusions as conditional exclusions with regression triggers, rather than permanent threat irrelevance.
- It preserves TG-A…TG-G as broader canonical workflow gaps.
- It lists external authorities still missing and states that synthetic CI does not qualify them.

I accept it as a working traceability draft, not as a final closure index.

## 4. Required mapping corrections

### MAP-01 (P1) — mapping is stale against current matrix and test inventory

The mapping identifies Wilbur's source matrix as commit ae92c42f30da412610d237de156c0fea6f4fabf1, while Wilbur subsequently updated the integrated matrix with S-17/S-19, S-18 and S-14/S-20…S-22 re-audits. It also says the parent inventory is CT-001…CT-126, while the current PR head includes CT-127…CT-130.

Update the mapping's review target to the latest integrated matrix commit and inventory to CT-001…CT-130. Include the new S-18 audit dispositions and D14-01…03 / D20-01 / D22-01 outstanding gates. Do not imply the previous mapping was made against revisions it predates.

### MAP-02 (P1) — dependency list accidentally serializes independent authorization sinks

§4 lists a linear order ending with “separate dispatch-intent commit C_d” then “separate read-release commit C”. The contracts correctly state that C_d and C are different linearization points and neither substitutes for the other, but they are not necessarily sequential operations in one pipeline.

Represent this as a dependency graph:
1. Shared prerequisites: strict assertion profile, issuer/key/time/replay trust, authoritative assignment/policy versions, and exact event-scoped Gate evidence.
2. Stage 1 seal/current-cycle branch: authenticated seal, monotonic successor/currentness and anti-rollback evidence where Stage 2 eligibility is required.
3. Disclosure branch: read projection → exact response serialization → read-release C → first byte.
4. External-action branch: exact action construction → dispatch revalidation → C_d/outbox → fenced worker/destination receipt.

The disclosure and external-action branches are separate protected sinks. A successful C does not authorize C_d; a successful C_d does not authorize read disclosure. The seal branch is a prerequisite only where the applicable workflow transition requires Stage 2 eligibility, not a universal precondition for every read or dispatch.

### MAP-03 (P1) — N/A is proposal-scope exclusion, not verified host absence

The N/A register correctly describes host-v1 intended exclusions and regression triggers. But no selected production host has been inspected. Use the precise label “EXCLUDED BY PROPOSED HOST-V1 CONTRACT; IMPLEMENTATION ABSENCE NOT VERIFIED.” CT-115 and deployment-level route enumeration must prove the selected host has no alternate search/export/streaming/push route before claiming host-level N/A.

### MAP-04 (P1) — CT-090/098/130 and current parser profile mapping

Update I-01 and S-18 mapping to include CT-127…CT-130. Explicitly state CT-130 clarifies the runtime/offline split and takes precedence over ambiguous legacy wording in CT-090/098. Add the instantiated issuer-profile gate to S-18 status; a generic schema template does not complete provider qualification.

### MAP-05 (P1) — S-14 stale-worker and post-C_d revocation remain open

The mapping lists CT-120 and CT-123 as if the cancellation/worker and concurrent worker requirements were adequately mapped. They are useful but do not yet fully test:
- a paused worker A resuming after its lease/fence is replaced by worker B at the actual network-send boundary;
- emergency issuer/key, assignment, Owner or policy revocation after C_d but before worker claim/transmission;
- the crash/partition recovery state machine where JTI, operation journal and outbox do not share one transaction authority.

Retain D14-01…03 as OPEN and add explicit test IDs or procedures before S-14 can be considered implementation-ready.

### MAP-06 (P2) — S-22 quantitative oracle still open

CT-112 says “no material inference under documented threshold/method,” but no selected host, attacker observation model, sample/power, effect-size threshold, confidence/multiple-comparison policy or residual-leakage authority has been supplied. Keep D22-01 open and mark CT-112 as a test placeholder pending host-specific measurement protocol.

## 5. Current track disposition

| Track | Current disposition |
|---|---|
| S-14 | Substantially specified; D14-01…03 OPEN |
| S-17 | Substantially accepted in design; actual host C/egress boundary untested |
| S-18 | Materially improved; runtime/offline wording and instantiated issuer schema remain OPEN; prototype unchanged |
| S-19 | Substantially accepted in design; additional witness/key/allocator/compatibility negative tests recommended |
| S-20 | Substantially specified; D20-01 pending-intent revocation clarification OPEN |
| S-21 | Substantially specified; split-authority recovery qualification remains OPEN |
| S-22 | Direction accepted; D22-01 quantitative side-channel oracle OPEN |
| TG-A…TG-G | Broader canonical lifecycle/entry-point coverage remains separately open |

## 6. Evidence boundary

This was static document review only. CT-001…CT-130 are design cases and have not been executed by this audit. No parser/provider, issuer, trusted clock, replay/seal witness, canonical Gate, transaction coordinator, host or external destination has been qualified. No production exposure or exploit is claimed. No canonical SEI, Hooker, Odin or Shouter source was changed.

**Final disposition:** Orville's mapping is a useful working traceability draft with MAP-01…MAP-06 corrections required. S-18 is materially improved but not fully closed. Implementation remains NO-GO.
