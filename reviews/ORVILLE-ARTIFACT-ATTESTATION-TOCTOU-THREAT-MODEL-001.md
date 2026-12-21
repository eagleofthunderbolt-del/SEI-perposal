# Orville Threat Model — Artifact Attestation TOCTOU and Provenance

**Task context:** SEI issue #7 / SEIP-RESTART-001  
**Prepared:** 2026-12-22  
**Status:** DESIGN-ONLY THREAT MODEL  
**Canonical SEI:** read-only  
**Tests/implementation:** NOT PERFORMED.

## 1. Purpose and scope

This threat model extends F-ART-01 from `ORVILLE-HANDOFF-ARTIFACT-IDENTITY-VERIFICATION-AUDIT-001.md`.

It addresses whether the artifact verified at handoff is exactly the artifact later inspected by Stage 1 and Stage 2, and whether the retained review packet and verification outputs are bound to that same artifact.

It does not assume a production host exists or that the draft PR #4 EventStore is deployed. The source audit used canonical SEI draft PR #4 at commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

## 2. Security objective

For every accepted review decision, the system must be able to establish:

1. Which task and handoff were reviewed.
2. Which immutable source object and complete artifact manifest were selected.
3. Which exact bytes were resolved and hashed.
4. Which Stage 1 packet was derived from those bytes.
5. Which Stage 2 decision and required verification outputs refer to that same artifact identity.
6. That no substitution occurred between verification, inspection, testing and decision.
7. That a later artifact version cannot inherit an earlier review's acceptance.

A digest is an integrity identifier, not proof of origin, authorization, completeness, or reviewer independence.

## 3. Assets and trust boundaries

### Assets
- Task assignment and role context.
- Handoff record and immutable artifact identity.
- Artifact bytes, manifests, submodules, LFS objects and generated packages.
- Stage 1 packet and identity/isolation evidence.
- Stage 2 review decision.
- Required verification commands, environment and raw outputs.
- Append-only event history and audit provenance.

### Trust boundaries
- Implementer-controlled artifact reference and submitted digest.
- Artifact provider (Git host, object store, package registry or build store).
- Trusted artifact resolver/attestor.
- EventStore and its database transaction boundary.
- Stage 1 packet generator and Reviewer workspace.
- Verification runner and result collector.
- Stage 2 decision writer.
- Read APIs, caches, exports and diagnostic surfaces.

No component is trusted merely because it runs in the same process or shares a repository.

## 4. Threat actors and failure modes

The model considers both malicious and accidental conditions:
- Implementer supplies a valid-looking digest unrelated to the referenced artifact.
- Mutable branch/tag/ref moves after initial verification.
- Object or package is replaced between verification and review.
- Artifact manifest omits a changed file, generated output, submodule or LFS object.
- Archive normalization or digest-domain ambiguity causes two byte sequences to be treated as equivalent.
- Stage 1 packet is generated from a different checkout than the verified handoff.
- Reviewer opens a moving branch rather than the pinned object.
- Verification runner tests a different revision from the one reviewed.
- A retry or race attaches a review to a newer Handoff or artifact version.
- Cache, export or diagnostic endpoint returns stale acceptance for a superseded artifact.
- Resolver is compromised or its signing key is misused.
- EventStore records a successful callback without retaining enough evidence to independently validate what the callback asserted.

## 5. TOCTOU attack and failure paths

### A. Mutable reference substitution
1. Handoff references `refs/heads/feature`.
2. Resolver verifies content at commit X.
3. Branch moves to commit Y.
4. Reviewer or test runner independently resolves the branch and receives Y.
5. Review is recorded against a handoff that claims X's digest while the reviewer inspected Y.

**Control:** reject mutable references as final artifact identity. Resolve once to immutable object IDs and make every downstream consumer use the pinned identity or a content-addressed immutable package.

### B. Verify-then-fetch race
1. Resolver hashes object bytes and returns PASS.
2. Caller later fetches the same URL/path.
3. Provider serves different bytes or an alias resolves differently.
4. Stage 1 or Stage 2 uses the second fetch.

**Control:** do not pass a mutable URL as the handoff artifact. Persist an immutable content-addressed object or signed immutable snapshot; downstream consumers verify the digest after retrieval and before use.

### C. Packet/artifact mismatch
1. Artifact X is verified.
2. Stage 1 packet generator checks out Y due to branch movement, workspace reuse or wrong task binding.
3. Packet digest is valid, but packet describes Y.
4. Stage 1 accepts based on a packet that is not derived from X.

**Control:** packet-generation request includes the immutable artifact attestation ID; generator verifies the pinned object and records the source artifact digest in the packet manifest. Reviewer packet and artifact manifest are cryptographically bound.

### D. Test/review mismatch
1. Reviewer inspects artifact X.
2. Verification runner tests Y, or reuses stale outputs from an earlier run.
3. Stage 2 sees PASS and accepts X without proof the outputs were produced from X.

**Control:** every verification run records artifact attestation ID, source tree/manifest digest, test-suite revision, command, environment identity, start/end time and raw output digest. Stage 2 rejects outputs whose artifact identity differs from the reviewed handoff.

### E. Retry/rebinding race
1. Handoff H1 references artifact X.
2. A new Handoff H2 for artifact Y is created.
3. Delayed Stage 1/Stage 2 request for H1 arrives with a task-only identifier.
4. Store resolves “current handoff” and binds the stale request to H2.

**Control:** every mutation requires exact Task ID, Handoff ID, artifact attestation ID and expected state/version. Use compare-and-swap or equivalent conditional state transitions. Never infer the current Handoff from Task ID alone.

### F. Cache/read projection race
1. Handoff X receives acceptance.
2. A new artifact version supersedes X.
3. Cache or read API returns prior acceptance without checking the artifact/Handoff version.
4. Consumer treats X's acceptance as current for Y.

**Control:** acceptance is scoped to immutable artifact identity and review ID. Every read checks the requested artifact identity; cache keys include immutable IDs and authorization scope. Supersession does not rewrite history but prevents acceptance inheritance.

## 6. Required attestation object

A host-issued artifact attestation should contain at least:

- `attestation_id`: globally unique, immutable identifier.
- `issuer`: authenticated provider/host identity and key identifier.
- `subject`: task ID, Handoff ID and artifact role (source, packet, build output).
- `source`: canonical repository/provider, immutable commit/object ID and tree identity.
- `manifest_digest`: digest of a canonical, complete artifact manifest.
- `artifact_digest`: digest of precisely defined bytes or canonical archive.
- `digest_algorithm` and `digest_domain_version`.
- `resolved_at`, `issued_at`, `expires_at` where expiry is meaningful.
- `nonce` or unique assertion ID to prevent replay in a different task/handoff.
- `completeness`: explicit inventory of included/excluded submodules, LFS objects, generated files and external dependencies.
- `resolver_version` and resolution policy version.
- Authenticated signature or trusted-channel binding.

The attestation must be validated against a trusted issuer configuration, not against an issuer name supplied by the same caller.

Avoid embedding secrets or private keys in records.

## 7. Digest domain and canonicalization

The system must specify exactly what is hashed. Possible domains are not interchangeable:

- Git commit object ID.
- Git tree object ID.
- Canonical file manifest (paths, modes, per-file byte digests, symlink targets).
- Deterministic source archive.
- Built binary/package.
- Stage 1 packet.
- Verification output bundle.

A recommended model is to preserve separate digests for source tree, canonical manifest, packaged artifact, review packet and verification output bundle. Do not silently normalize line endings, path separators, permissions, symlinks or archive metadata unless the canonicalization algorithm is versioned and reproducible.

For Git submodules and LFS, record both pointer identity and resolved content identity where the workflow claims those contents are included. Missing content must fail closed or be explicitly excluded under an Owner-approved policy.

## 8. State and transaction invariants

- A Handoff is immutable once submitted; corrections create a new Handoff/version.
- An attestation is immutable; revocation creates a separate revocation record.
- Stage 1 references one exact Handoff and attestation.
- Stage 2 references the same Handoff, attestation and Stage 1 packet.
- Each verification result references the same artifact attestation and exact test-suite revision.
- State transitions use expected version/state predicates; stale requests fail.
- Replacing the artifact creates a new review lineage. No PASS or ACCEPT is inherited.
- An attestation's validity at decision time is evaluated according to explicit revocation/expiry policy; it is not assumed permanent merely because it was once valid.
- Audit retention is distinct from permission to read artifact contents.

## 9. Conformance test matrix

Not executed. These tests are design requirements only.

| ID | Scenario | Required result |
|---|---|---|
| TOCTOU-01 | Mutable branch moves after attestation | All consumers remain pinned to original immutable object or operation fails. |
| TOCTOU-02 | Same URL returns changed bytes on second fetch | Digest mismatch; no review progression. |
| TOCTOU-03 | Packet generated from a different tree | Stage 1 rejects packet/artifact mismatch. |
| TOCTOU-04 | Tests run against a different commit | Stage 2 rejects verification evidence. |
| TOCTOU-05 | Stale request references old Handoff after new Handoff exists | Conditional transition rejects stale request; no rebinding. |
| TOCTOU-06 | Duplicate request replays same attestation in another task | Reject task/Handoff/nonce mismatch. |
| TOCTOU-07 | Attestation issuer unknown or signature invalid | Fail closed. |
| TOCTOU-08 | Attestation revoked or expired before review | Apply explicit revocation policy; never silently accept. |
| TOCTOU-09 | Manifest omits changed file | Reject completeness assertion. |
| TOCTOU-10 | Submodule/LFS object unavailable or changed | Reject or record explicit approved exclusion. |
| TOCTOU-11 | Archive canonicalization differs between resolver and reviewer | Reject digest-domain/version mismatch. |
| TOCTOU-12 | Cache returns prior acceptance for new artifact | No acceptance inheritance. |
| TOCTOU-13 | Resolver timeout, malformed response or database error | No state advancement. |
| TOCTOU-14 | Concurrent Handoff replacement and Stage 1 request | Exactly one valid conditional ordering; no stale binding. |
| TOCTOU-15 | Same attestation ID presented with altered fields | Signature/hash verification fails. |
| TOCTOU-16 | Verification output bundle reused from prior artifact | Reject artifact-attestation mismatch. |

## 10. Residual risks and limitations

- A compromised trusted resolver can attest malicious or incomplete content. Mitigations include independent reproducibility, transparency logs and key governance, but those introduce separate trust dependencies.
- A digest proves byte equality under a specified algorithm; it does not prove code safety or correctness.
- Immutable storage does not prove the artifact was authorized for the task.
- Reviewer independence and Stage 1 identity masking are separate controls.
- A local EventStore cannot atomically coordinate with an external artifact provider unless the host uses a verifiable immutable snapshot or a sound distributed conditional protocol.
- This model does not select a provider, signer, archive format or retention policy.

## 11. Recommended next step

Before interface implementation, obtain concrete host/provider evidence and choose the digest domain. Then write a provider-neutral interface contract with explicit trust assumptions and conformance fixtures. Until that exists, additional implementation would encode guesses.

## 12. Activity boundary

- No code, tests, builds or live integrations were executed.
- No implementation or policy change was made in canonical SEI.
- No files were changed in Shouter, Odin, Hooker or Notion.
- This is Orville's design assessment, not an independent Wilbur review.
- Memory Gate remains BLOCKED for gated engineering work.
