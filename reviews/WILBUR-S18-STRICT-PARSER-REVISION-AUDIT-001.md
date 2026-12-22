# Wilbur Independent Audit — S-18 Strict Parser Revision 001

**Date:** 2026-12-22  
**Evidence level:** STATIC_REVIEW  
**Disposition:** Substantially accepted in design, with four precision corrections recommended  
**Implementation:** NO-GO; prototype unchanged

## 1. Exact revisions reviewed

| Artifact | Revision | Blob |
|---|---|---|
| Strict assertion parsing/canonicalization contract | `17470b093bcd5b340fb7603b957f947ec9162548` | `15c5eb457c60a3a52b71182bd3064a840aacf19b` |
| Unified parent conformance test specification | `ab39f3c1afe3477cb75fe1d110a10a9feaadc8e9` | `fab0dd9e773227bb79a64c11b6f1e2be7ae6a1b2` |
| Existing synthetic verifier prototype (unchanged baseline) | `a7c0fc702733fdb3bfe5d049a8aae210b96b2e47` | `context_verifier.py` blob `a90d5d74ffcb0f42251b2a8b04a97f38ff218071` |

This was a document/source review only. No repository test suite was executed and no source code was changed.

## 2. Findings disposition

| Prior S-18 finding | Revised contract response | Disposition |
|---|---|---|
| Non-canonical base64url pad bits | Decode/re-encode without padding and require byte-for-byte equality for all three compact segments; CT-086 and CT-093 | Resolved in design |
| NaN/Infinity/-Infinity | Explicit parser hook rejects non-standard JSON constants at all depths; CT-094 | Resolved in design |
| Unknown claims/schema version | Reject unknown claims by default; versioned issuer-profile registry defines exact extension, type, semantics and criticality; schema/canonicalization versions are bound across operation consumers; CT-095/092 | Resolved in design |
| Unicode and surrogate ambiguity | Exact Unicode scalar-sequence comparison, invalid surrogate rejection, no silent normalization; NFC policy is profile-defined and non-NFC values rejected where required; CT-088/096 | Resolved in design |
| Parser resource bounds | Token 16 KiB, depth 16, 128 members/object, 128 elements/array, before trust/replay side effects; CT-097 | Resolved in design |
| Cross-component differential behavior | One trusted parser result, immutable opaque handle/authenticated result, common versioned operation canonicalization and pre-side-effect mismatch rejection; CT-090/098 | Substantially resolved; test wording needs precision |

## 3. Positive assessment

The revised profile addresses the core ambiguity classes I raised. In particular:
- Signature verification is over exact original encoded header and payload segments; no decode/normalize/re-encode before signature verification.
- Canonical base64url is a separate input-acceptance rule and applies to header, payload and signature.
- Duplicate member names, non-standard constants, unsupported critical headers, unknown claims and malformed Unicode are explicitly handled.
- Security identifiers are compared as exact scalar sequences; normalization is not silently performed.
- Token signature verification and operation-payload canonicalization are explicitly distinct, versioned operations.
- The journal, policy adapter and dispatcher are not allowed to independently parse the bearer token.
- A mismatch or parser error fails before journal insertion or dispatch intent.
- CT-085…CT-098 are present in the parent test inventory and are explicitly design-only/not executed.

The proposed limits are defensible conservative defaults for a proposal profile. They are not validated against a selected issuer's real claim sizes or operational needs. The profile correctly says increasing limits requires a new profile version and conformance run.

## 4. Precision corrections recommended

### S18-R1 — CT-090/CT-098 must distinguish runtime trust path from offline differential oracle

The profile's central rule is that one trusted parser owns the token parse and downstream components consume its immutable verified result; they do not independently reparse the original token. However, CT-090 says “independent parser/canonicalizer instrumentation” and CT-098 refers to “independently built verifier, journal and adapter components” agreeing on parse results. That can be read as requiring multiple runtime parsers, contrary to the one-parser rule.

Recommended split:
- **Runtime-path assertion:** exactly one trusted parser parses/verifies the token; journal, policy and dispatch consume the same authenticated immutable result and canonical operation bytes/digests, with provenance and version checks.
- **Offline differential oracle:** separately implemented parsers may be run only in an isolated test harness against the adversarial corpus to discover disagreement. Their outputs are comparison evidence, never trusted inputs to the runtime operation.

### S18-R2 — negative-zero detection must be lexically testable

The profile says reject negative zero, and CT-089 tests it. Some JSON libraries parse integer token `-0` into the same host integer value as `0`, losing the lexical distinction before schema validation. Specify that the selected parser must preserve or inspect the numeric lexeme (for example, a strict integer-token hook) and reject `-0` before conversion. Also state whether negative zero in floating/exponent forms is rejected by the same lexical rule.

### S18-R3 — exact claim type/range matrix should be explicit

The profile says each claim has a declared scalar/array type and NumericDate fields use integer seconds, but does not include the complete claim-by-claim schema table. Before selecting an issuer profile, enumerate each required and registered claim with exact JSON type, cardinality, grammar, range, nullability, and comparison rule. In particular, define whether `aud` is string-only or string-or-array, and define bounds for `iat`, `nbf`, `exp`, action arrays and each identifier. CT-089 should consume that table rather than relying on library-specific type defaults.

### S18-R4 — verified-handle authenticity is a deployment boundary, not a language type

The profile correctly warns that a dataclass/type annotation/caller-created object is not provenance and allows an opaque handle or authenticated serialized verification result. It should make the implementation acceptance test explicit: untrusted callers must be unable to construct, alter, replay across requests or substitute a verified handle. If serialized across processes, specify authenticated transport or message authentication, audience/request binding, key/epoch rotation and replay protection. If in-process, specify module/process isolation and constructor/access restrictions plus tests against arbitrary object construction/mutation.

These are precision/implementation-readiness recommendations; they do not negate the substantial design correction.

## 5. Prototype status and evidence boundary

The reviewed `context_verifier.py` blob remains the earlier synthetic prototype. It still visibly lacks the new profile's canonical base64url re-encode check, non-standard JSON constant rejection, explicit unknown-claim schema policy, parser depth/member/array limits and cross-component immutable-handle architecture. That is expected: Orville explicitly says no code changed.

No claim is made that the prototype now conforms to the new profile. The profile is proposal text only. The prior CI result covers only the exact synthetic tests in its recorded commit; it does not execute CT-085…CT-098.

## 6. Final disposition

**S-18: SUBSTANTIALLY ACCEPTED IN DESIGN.** All six substantive gaps from the earlier review are addressed at proposal level. Four precision corrections are recommended before the profile is treated as implementation-ready: runtime vs offline differential test semantics, lexical negative-zero rejection, a complete claim type/range matrix, and an explicit verified-handle authenticity boundary.

No parser/provider/library has been selected or qualified. No tests were executed. The synthetic prototype is unchanged. **Implementation remains NO-GO.**
