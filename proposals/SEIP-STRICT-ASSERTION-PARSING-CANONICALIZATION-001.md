# Strict Assertion Parsing and Cross-Component Canonicalization Contract 001

**ID:** SEIP-STRICT-ASSERTION-PARSING-CANONICALIZATION-001  
**Related review item:** Wilbur S-18  
**Status:** DESIGN / NOT ADOPTED / TESTS NOT EXECUTED  
**Scope:** proposal repository only  
**Implementation:** NO-GO

## 1. Objective

Prevent verifier, operation journal, policy adapter and downstream dispatch code from interpreting the same assertion or operation payload differently. The design must reject ambiguous encodings rather than relying on parser-specific tolerance.

This contract does not select a JWT library, issuer, cryptographic algorithm, JSON canonicalization library or provider. Those choices require qualification against this profile.

## 2. Single-parser and trust-boundary rule

1. One trusted parsing component owns compact-token framing, header/payload parsing, signature verification and typed claim extraction.
2. Downstream components receive an immutable, opaque verified-assertion handle or an authenticated serialized verification result. A language-level dataclass, type annotation or caller-created object is not provenance.
3. No journal, policy adapter, cache, audit writer or dispatcher reparses the original token independently.
4. The verifier exposes one immutable parsed representation and the exact original compact-token bytes/digest. Every downstream consumer uses that representation.
5. If process separation is unavailable, construction and mutation of the verified result remain restricted to a trusted module boundary; arbitrary in-process code must not be able to mint or alter it.
6. A verified handle is bound to request ID, issuer/trust-root epoch, key ID, token digest, parsed-claims digest, verification time and expiry. Cross-request or cross-operation reuse is denied unless explicitly permitted by the operation contract.

## 3. Strict compact-token profile

The selected issuer profile must explicitly define the accepted compact serialization and algorithms. At minimum:

- Require the exact expected segment count and non-empty required segments.
- Require canonical unpadded base64url for all three segments. Decode, re-encode without padding and require byte-for-byte equality with the input segment; reject non-zero unused pad bits, illegal padding/alphabet and invalid lengths.
- Reject invalid alphabet, impossible lengths, invalid UTF-8 and non-canonical alternate encodings.
- Verify the signature over the exact original encoded header and payload segments. Never decode, normalize and re-encode the token before signature verification.
- Enforce a fixed algorithm allowlist from trusted issuer configuration. Reject `none`, algorithm substitution, key-type/algorithm confusion and token-selected trust roots.
- Enforce trusted issuer, audience, token type/profile and critical-header policy. Reject unknown critical headers and unsupported extensions.
- Reject duplicate JSON member names at every nesting level in protected header and claims payload. Reject duplicate security-relevant claims even if the parser would otherwise keep first/last. Reject non-standard JSON constants (NaN, Infinity, -Infinity) using an explicit parser hook; do not inherit permissive library defaults.
- Reject unsupported nested/unknown security-bearing structures rather than silently dropping them. The default claim-schema policy is reject unknown claims. An extension is accepted only when a versioned issuer-profile registry names its exact claim, type, semantics and criticality; downstream components cannot assign semantics to a claim ignored by the verifier.
- Validate claim types strictly: subject, issuer, audience, JTI, agent/task/role/action identifiers must have the declared scalar/array type; NumericDate fields use the profile's declared integer-seconds representation and range.
- Reject non-finite values, floats/exponents where integer seconds are required, negative zero, overflow and out-of-range timestamps.
- Define Unicode policy for identifiers. Require valid UTF-8 and valid Unicode scalar values; reject surrogate code points/escapes. Security identifiers (issuer, audience, subject, agent, role, task, resource and workspace) are compared exactly and are never silently normalized. Where the issuer profile requires NFC, reject non-NFC values rather than rewriting them. Escaped and literal forms are equivalent only when they decode to the exact same Unicode scalar sequence.
- Reject whitespace, control characters and confusable/unsupported forms in identifiers according to a versioned identifier grammar. Do not use display labels as principal identifiers.
- Enforce bounded parser resources in the profile: 16 KiB maximum compact token, maximum JSON nesting depth 16, maximum 128 object members per object and maximum 128 elements per array. Reject before trust/replay side effects when any limit is exceeded. A future issuer profile may tighten these limits; increasing them requires a new profile version and conformance run.

## 4. Versioned operation canonicalization

Token signature verification and operation-payload digesting are distinct:

- Assertion signature verification uses the exact issuer-signed compact bytes.
- Operation digesting uses a versioned typed operation schema, not arbitrary caller JSON text.
- The trusted adapter parses once, validates types/ranges, resolves trusted identity/assignment/Gate/Owner facts, constructs the typed operation object and canonicalizes it under one named/versioned canonicalization profile.
- Canonicalization version, schema version, exact canonical byte digest and original request-body digest are recorded separately.
- The canonicalization profile must define object-key ordering, string encoding, Unicode acceptance, numeric representation, absent-vs-null semantics, array ordering, duplicate-key rejection and unknown-field behavior.
- Unknown fields are rejected unless the schema version explicitly allows them. Absent and null are not interchangeable unless the schema says so.
- Every downstream component receives the same canonical byte sequence or digest and version. It must not independently reconstruct a digest from a semantically similar object.
- A schema/canonicalization version change invalidates old operation capabilities unless an explicit versioned compatibility rule is authorized.

## 5. Cross-component differential invariant

For a given assertion/request, all components must agree on:
- exact token digest and signature-verified header/payload;
- issuer, subject, audience, JTI and token profile;
- stable agent principal and mapping version resolved by trusted host;
- task, assignment, role, action, resource and workspace;
- Gate event/invocation/result/criteria/snapshot provenance where required;
- Owner authorization and revocation epoch where required;
- canonical operation schema/version and exact payload digest.

Any mismatch, parse error, unsupported representation or component-version disagreement fails closed before journal insertion or dispatch intent.

## 6. Conformance cases

Add CT-085–CT-092 to the parent conformance specification:

| Test ID | Procedure | Required result |
|---|---|---|
| CT-085 | Supply duplicate JSON member names in protected header or payload, including duplicate `alg`, `iss`, `sub`, `aud`, `exp` or `jti` | Reject before principal issuance; no first-wins/last-wins parser ambiguity |
| CT-086 | Supply non-canonical base64url, illegal padding/alphabet, invalid UTF-8, malformed compact segments or alternate encodings of identical decoded bytes | Reject; verifier operates on one accepted serialization profile |
| CT-087 | Supply unsupported/unknown critical header, `none`, algorithm/key-type confusion or token-selected issuer/key | Reject; trusted issuer configuration controls accepted algorithms and keys |
| CT-088 | Supply Unicode identifier variants (NFC/NFD), control characters, confusables or invalid scalar sequences | Accept only identifiers satisfying the declared grammar and NFC requirement; no silent identity normalization |
| CT-089 | Supply numeric claim variants (fractional/exponent/negative-zero/overflow/out-of-range NumericDate) and wrong claim types | Reject; strict profile types and integer-second ranges enforced |
| CT-090 | Feed same accepted token through verifier, journal, policy adapter and dispatch adapter with independent parser/canonicalizer instrumentation | Only the trusted parser representation is used; all components record identical verified claim and token digests |
| CT-091 | Mutate operation payload using key-order, absent-vs-null, number, Unicode, array-order and unknown-field variants | Canonicalization behavior matches the declared version; ambiguous or unsupported forms reject; digest is reproducible |
| CT-092 | Change parser/schema/canonicalization version between verification, journal insertion and dispatch | Reject version disagreement; no operation insertion or dispatch intent under mixed interpretation |

## 7. Additional S-18 acceptance refinements

The following requirements are explicit acceptance conditions, not optional parser hardening:

- Canonical base64url round-trip equality is required for header, payload and signature segments.
- JSON non-standard constants are rejected at every depth, including otherwise-unused registered extension claims.
- Unknown claims are rejected unless a versioned issuer-profile extension registry defines them. Header extensions remain rejected under the exact-header profile unless a new profile version explicitly registers them as critical/non-critical with semantics.
- Parser depth/member/array limits are enforced before identity, replay or journal side effects.
- Security identifiers use exact scalar-sequence comparison; no verifier-to-journal normalization or case-folding is permitted.



## 8. Claim schema and verified-handle integrity

### 8.1 Required claim schema

The selected issuer profile MUST publish a complete schema table before provider qualification. The baseline profile is:

| Claim | Cardinality | Type / grammar | Nullability | Comparison / range |
|---|---|---|---|---|
| `iss` | exactly 1 | string; exact pinned issuer identifier | non-null | exact scalar-sequence match to trust config |
| `sub` | exactly 1 | string; issuer-defined immutable workload subject grammar | non-null | exact match to independently resolved expected subject |
| `aud` | exactly 1 | string OR non-empty array of unique strings, as selected by profile; no mixed forms | non-null | exact audience membership; duplicate entries reject |
| `jti` | exactly 1 | non-empty string under bounded identifier grammar | non-null | unique within issuer/profile replay domain |
| `iat` | exactly 1 | integer NumericDate seconds | non-null | profile-defined min/max; no fractional, exponent, boolean, null or overflow |
| `nbf` | exactly 1 where profile requires | integer NumericDate seconds | non-null when present | same NumericDate range and trusted-time skew policy |
| `exp` | exactly 1 | integer NumericDate seconds | non-null | greater than iat; profile-defined maximum lifetime and absolute range |
| `agent_id` | exactly 1 in host profile | stable agent identifier string | non-null | host mapping must independently confirm it |
| `task_id` | exactly 1 in task-scoped profile | canonical task identifier string | non-null | exact match to trusted assignment resolution |
| `role` | exactly 1 in task-scoped profile | enumerated role string | non-null | exact match to trusted assignment role |
| `workspace_id` | exactly 1 in multi-tenant profile | canonical workspace identifier string | non-null | exact match to trusted host workspace |
| extension claims | 0…N only by registry | exact registered type/cardinality/grammar | registry-defined; default non-null | versioned semantics; unknown names rejected |

The profile must state the exact NumericDate lower/upper bounds and maximum assertion lifetime before a real issuer is selected. No implementation may infer broader ranges from a library default. Required claims cannot be null. Optional claims are absent unless their registered schema explicitly permits null. If an issuer profile does not use one of the host-specific claims, a versioned profile mapping must state how the host resolves the corresponding trusted value; absence is not replaced by a caller-supplied field.

### 8.2 Lexical number validation

JSON parsing must preserve the original numeric lexeme for security-relevant numeric claims until validation completes. Reject integer lexical `-0` before conversion to a host integer, because a conventional parser may collapse it to numeric zero. Reject negative-zero floating/exponent forms (for example `-0.0`, `-0e0`), all fractional/exponent forms for integer NumericDate claims, booleans, non-finite values and out-of-range integers. The raw token signature remains verified over original compact bytes; lexical validation is applied to the decoded JSON token representation before a typed result is issued.

### 8.3 Verified result authenticity

A verified result is not trusted merely because it has a particular class/type name. The runtime trust path uses one parser and one verifier-produced immutable result. Downstream journal/policy/dispatch consumers do not independently reparse the token.

The result must be unforgeable to untrusted callers by one of these qualified boundary models:
- a process/module boundary in which only the verifier can construct the result and callers cannot access mutable internals; or
- an opaque authenticated envelope/MAC/signature produced by a verifier-controlled key, with consumers verifying integrity, verifier identity, request ID, audience, token digest, trust-root epoch, parser/profile/schema version, issue time and expiry.

A Python dataclass, private naming convention or frozen attribute alone is not a security boundary. Cross-request, cross-tenant, cross-operation or expired result reuse is denied. Copying an authentic result does not authorize a different request.

## 9. Evidence requirements

A future implementation review must preserve:
- exact parser/library versions and build digests;
- accepted issuer profile and algorithm/key configuration;
- raw synthetic token bytes and expected accept/reject classification;
- parser outputs and token/claims/payload digests from every participating component;
- fuzz corpus and minimized differential counterexamples;
- duplicate-key, Unicode, base64url and numeric boundary test results;
- schema/canonicalization version migration behavior;
- process/module access evidence proving callers cannot forge verified handles;
- exact source commit, test command and raw test output.

Synthetic parser tests do not qualify issuer trust, key custody, workload identity or production deployment.

## 10. Disposition

S-18 is addressed at design level only. No parser, verifier, journal, adapter or dispatch code has been modified or tested by this proposal. Provider/library selection and qualification remain open. Implementation remains NO-GO.

**Disposition: STRICT PARSING PROFILE PROPOSED / INDEPENDENT REVIEW PENDING / TESTS NOT EXECUTED / IMPLEMENTATION NO-GO.**
