# Orville Interface Contract — Provider-Neutral Artifact Resolution and Attestation

**Task context:** SEI issue #7 / SEIP-RESTART-001  
**Prepared:** 2026-12-22  
**Status:** PROPOSAL / DESIGN-ONLY / NOT ADOPTED  
**Canonical SEI:** read-only  
**Implementation and conformance tests:** NOT PERFORMED.

## 1. Purpose

This document turns F-ART-01 and the artifact-attestation TOCTOU threat model into a provider-neutral interface contract. It deliberately does not select a Git host, object store, package registry, signing system, archive format or deployment host.

The contract separates four responsibilities:

1. Resolve a caller's artifact reference to an immutable object.
2. Establish completeness and calculate digests over explicitly defined byte domains.
3. Issue and validate an attestation from a trusted provider/host.
4. Bind handoff, Stage 1 packet, verification outputs and Stage 2 decision to the same immutable artifact lineage.

This is not an implementation plan that can safely be executed before the real provider and enforcement point are identified.

## 2. Normative terms

- **MUST / MUST NOT:** required for conformance.
- **SHOULD / SHOULD NOT:** recommended unless a documented threat analysis justifies an exception.
- **MAY:** optional.
- **Artifact reference:** caller-supplied locator; never an immutable identity by itself.
- **Resolved artifact:** immutable object or snapshot plus its complete manifest.
- **Attestation:** authenticated statement by a configured trusted issuer about a resolved artifact and its task/handoff binding.
- **Digest domain:** exact byte representation and canonicalization procedure being hashed.
- **Consumer:** Stage 1 packet generator, Reviewer workspace, verification runner, Stage 2 decision service or read API.

## 3. Trust model and explicit non-goals

The interface MUST receive trusted task, role and principal context from an authenticated host boundary. It MUST NOT trust caller-supplied identity strings, issuer names, task IDs or role labels as proof of authorization.

The provider/host trust configuration MUST define:
- trusted issuer identities and verification keys/channels;
- key rotation and revocation;
- permitted artifact origins;
- resolver and manifest policy versions;
- the enforcement point that blocks protected transitions on failure.

A digest is not a signature. A signature is not proof that the issuer's assertion is true. An immutable object is not proof that the object is authorized or safe.

This interface does not authenticate agents, establish reviewer independence, decide Stage 1 isolation policy, or replace the SEI Memory Gate.

## 4. Conceptual data contracts

The following are logical fields, not a mandated wire format.

### 4.1 ArtifactReference

- `provider_id`: configured provider identifier.
- `repository_or_namespace`: canonical origin/namespace.
- `locator`: caller's reference (branch, tag, URL, object key or package coordinate).
- `requested_artifact_kind`: source tree, archive, binary, packet or other declared kind.

A branch, tag or URL is a locator only. It MUST be resolved before acceptance and MUST NOT be used by consumers as the final identity.

### 4.2 ResolvedArtifact

- `resolved_artifact_id`: immutable resolver-issued ID.
- `provider_id` and canonical origin.
- `immutable_object_id`: provider-native immutable revision/object ID.
- `manifest_digest`: digest of the canonical manifest.
- `artifact_digest`: digest for the declared artifact byte domain.
- `digest_algorithm`, `digest_domain_id`, `canonicalization_version`.
- `manifest`: complete included-object inventory, or immutable retrievable manifest reference.
- `completeness_status`: COMPLETE or REJECTED, with explicit reasons.
- `resolver_policy_version`.

The resolver MUST fail closed for unresolved objects, ambiguous origins, mutable-only identities, incomplete required content, unsupported object types or digest mismatch.

### 4.3 ArtifactAttestation

- `attestation_id`: unique immutable identifier.
- `issuer_id` and `key_id` or authenticated-channel identity.
- `subject`: task ID, Handoff ID and artifact role.
- `resolved_artifact_id`.
- `immutable_object_id`, `manifest_digest`, `artifact_digest`.
- `digest_algorithm`, `digest_domain_id`, `canonicalization_version`.
- `resolver_policy_version`.
- `issued_at`, optional `expires_at`, unique `nonce`.
- `signature_or_channel_binding`.
- `completeness_status` and any approved exclusions.

The attestation MUST be cryptographically or channel-authenticated by a configured trusted issuer. It MUST be bound to one task, one Handoff and one artifact role. It MUST NOT be replayable across tasks or handoffs.

### 4.4 VerificationProvenance

Every Stage 1 packet and verification output bundle MUST carry:
- task ID and Handoff ID;
- attestation ID and resolved artifact ID;
- source manifest/artifact digest;
- consumer identity and version;
- operation type and declared inputs;
- test-suite or packet-generator revision where applicable;
- environment identity and relevant configuration digest;
- start/end timestamps and execution status;
- raw output or packet digest;
- authenticated issuer/collector identity.

A bare PASS value is insufficient. The provenance must make it possible to establish which exact artifact was consumed.

## 5. Logical interfaces

### 5.1 ArtifactResolver.resolve(reference, trusted_context)

Returns a ResolvedArtifact or a typed failure.

MUST:
- authenticate provider origin using configured trust;
- resolve the reference to an immutable object;
- retrieve or securely pin the exact bytes that downstream consumers will use;
- enumerate all in-scope content, including submodules/LFS/external dependencies according to explicit policy;
- compute manifest and artifact digests itself;
- return immutable identifiers and policy versions;
- fail closed on missing, mutable, ambiguous or incomplete content.

MUST NOT:
- accept a caller's digest as proof of content;
- silently omit inaccessible files;
- substitute a later object behind the same locator;
- treat a Git commit ID as proof that generated archives or external dependencies were included.

### 5.2 ArtifactAttestor.issue(resolved_artifact, task_binding, trusted_context)

Issues an immutable attestation only after resolver verification.

MUST:
- derive principal/task/role from trusted context;
- bind task, Handoff and artifact role;
- use a trusted issuer identity;
- include digest-domain and resolver-policy versions;
- include anti-replay data;
- preserve an immutable record for read-back.

The caller MUST NOT be able to choose the issuer identity or sign arbitrary claims using an exposed signing key.

### 5.3 ArtifactAttestor.verify(attestation, expected_binding, trusted_context)

Returns a structured verification result, not a boolean alone.

MUST verify:
- issuer trust and signature/channel binding;
- task/Handoff/artifact-role match;
- attestation ID and nonce/replay status;
- immutable object and digest fields;
- allowed policy/domain versions;
- expiry/revocation status where configured;
- current authorization to consume the artifact.

A verification result MUST include a reason code and the exact verified binding. Failure, timeout, malformed data or unavailable trust configuration MUST block the protected transition.

### 5.4 ArtifactConsumer.open_verified(attestation_id, expected_binding)

Returns bytes or a read-only handle pinned to the attested immutable artifact.

MUST re-check the content digest at the point of use, or use an immutable content-addressed object whose integrity is verified on retrieval. It MUST NOT resolve the original mutable locator again.

The consumer MUST record the attestation ID and artifact digest in its output provenance.

### 5.5 AttestationRevocation.revoke(attestation_id, reason, trusted_context)

Creates an append-only revocation record; it MUST NOT rewrite or delete the original attestation.

The policy must define whether revocation blocks future use only or also invalidates prior review visibility/acceptance. This contract does not choose that Owner policy.

## 6. Workflow binding invariants

1. Handoff acceptance MUST reference one immutable resolved artifact and one attestation.
2. A correction or replacement MUST create a new Handoff/artifact lineage; it MUST NOT overwrite the old identity.
3. Stage 1 packet generation MUST consume the attested artifact and record the same attestation ID and artifact digest.
4. Stage 2 MUST verify that its packet, Handoff and verification outputs all bind to the same artifact lineage.
5. Every test result MUST identify the exact source artifact, test-suite revision and environment/configuration.
6. State transitions MUST use exact Task ID, Handoff ID, attestation ID and expected state/version. Task-only "current Handoff" lookup is insufficient.
7. No PASS/ACCEPT state may be inherited by a different artifact digest or attestation ID.
8. Reads and caches MUST scope projections to immutable artifact/review IDs and authorization context.
9. Revocation and expiry MUST be evaluated under an explicit policy; historical audit retention does not itself grant content access.
10. If any binding is missing or inconsistent, the workflow MUST fail closed without advancing review state.

## 7. Failure taxonomy

Implementations SHOULD expose stable machine-readable failure codes, for example:

- `ORIGIN_NOT_TRUSTED`
- `REFERENCE_UNRESOLVED`
- `REFERENCE_NOT_IMMUTABLE`
- `ARTIFACT_INCOMPLETE`
- `DIGEST_MISMATCH`
- `DIGEST_DOMAIN_UNSUPPORTED`
- `ATTESTATION_INVALID`
- `ATTESTATION_REPLAYED`
- `TASK_BINDING_MISMATCH`
- `HANDOFF_BINDING_MISMATCH`
- `ARTIFACT_ROLE_MISMATCH`
- `ATTESTATION_REVOKED`
- `ATTESTATION_EXPIRED`
- `PROVENANCE_MISMATCH`
- `TRUST_PROVIDER_UNAVAILABLE`
- `CONSUMER_CONTENT_MISMATCH`

Errors MUST NOT include secrets, signing material or unrestricted artifact contents.

## 8. Transaction and distributed-system boundary

The EventStore may atomically persist Handoff/review state and attestation references within its own database. It cannot by itself make an external artifact provider transactional.

The preferred sequence is:
1. Resolve and pin immutable content.
2. Verify completeness and calculate digests.
3. Issue attestation.
4. Persist the Handoff with exact attestation ID and expected state/version.
5. Before each consumer operation, validate the binding and obtain the pinned content.
6. Persist packet/test provenance and review transitions conditionally.

If the provider cannot guarantee immutable retrieval, the host MUST create a content-addressed immutable snapshot before issuing the attestation. A two-phase distributed transaction is not assumed.

## 9. Conformance requirements

These are requirements for a future implementation test suite; they have not been executed.

- Correct immutable artifact resolves and verifies.
- Caller-supplied false digest is ignored/rejected.
- Mutable branch moves after resolution; consumers still use pinned object.
- Second retrieval returns different bytes; consumer rejects.
- Missing submodule/LFS content rejects when required by policy.
- Unknown issuer, bad signature, revoked key or altered claim rejects.
- Replay across task/Handoff/role rejects.
- Packet from a different artifact rejects.
- Test output from a different artifact or test-suite revision rejects.
- Stale Handoff request cannot bind to a newer Handoff.
- Attestation expiry/revocation follows explicit policy.
- Resolver, trust provider, database or consumer failure causes no state advancement.
- Same attestation ID with changed fields rejects.
- Cache cannot transfer acceptance to a different artifact identity.
- Every failure path preserves auditable state and does not expose protected review content.

## 10. Decisions required before implementation

The following cannot be responsibly guessed:

1. Actual artifact provider(s) and canonical origin allowlist.
2. Trusted host/resolver owner and deployment boundary.
3. Provider-native immutable object semantics.
4. Exact digest domains and manifest canonicalization.
5. Inclusion policy for submodules, LFS, generated artifacts and external dependencies.
6. Trusted issuer/key custody, rotation, revocation and verification.
7. Where the enforcement check runs before handoff and review state transitions.
8. Attestation expiry and historical revocation behavior.
9. Evidence retention and access-control policy.
10. Whether an independent reproducible-build or second-resolver check is required.

## 11. Adoption and implementation gate

This proposal MUST NOT be treated as adopted SEI policy or authorization.

Before implementation:
- identify and verify the actual provider and host;
- obtain Owner decisions for unresolved policy items;
- map the interface to the current authoritative SEI default-branch workflow, not an unmerged PR snapshot;
- establish a valid task-specific role assignment and successful Memory Gate;
- define conformance fixtures and independent review requirements;
- implement only in the authorized workspace under the task's risk class.

## 12. Status

- Proposal only; not adopted.
- No code, tests, builds or live integrations performed.
- No canonical SEI, Shouter, Odin, Hooker or Notion modifications.
- No external messages or review requests.
- No claim of independent Wilbur review.
- Memory Gate remains BLOCKED for gated engineering work.
