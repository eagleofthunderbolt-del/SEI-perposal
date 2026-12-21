# Orville Workflow Integration Map — Artifact Attestation Across Handoff and Review

**Task context:** SEI issue #7 / SEIP-RESTART-001  
**Prepared:** 2026-12-22  
**Status:** DESIGN-ONLY INTEGRATION ANALYSIS / NOT ADOPTED  
**Canonical SEI:** read-only  
**Implementation, tests and runtime verification:** NOT PERFORMED.

## 1. Purpose and evidence boundary

This map identifies where the proposed ArtifactResolver/ArtifactAttestor contract would need to connect to the SEI handoff and review lifecycle. It is an integration design, not proof that the proposed components or host callbacks currently exist.

Source observations are limited to the prior exact-source audit of canonical SEI draft PR #4 at head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`. PR #4 was unmerged. Its EventStore is a reference implementation, not evidence of deployed production behavior.

The source audit established:
- `submit_handoff()` accepts caller-supplied artifact reference and digest, validates digest syntax, persists them and emits the event; it does not itself resolve artifact bytes, establish immutable revision identity or recompute the digest.
- `record_stage1_review()` constructs an attestation containing the stored artifact reference/digest and invokes an injected `stage1_access_verifier`.
- The EventStore does not establish that the injected verifier resolves bytes or checks the digest. The inspected test fake checks field presence/truthiness rather than artifact content.
- Missing Stage 1 verifier fails closed, but the inspected tests did not establish that a present-but-inadequate verifier is rejected.
- The workflow contract requires exact artifact identity verification and a review bound to one immutable artifact version.

These findings describe the reviewed PR #4 snapshot only. The current canonical default-branch workflow and actual production host integration have not been established by this map.

## 2. End-to-end integration map

| Lifecycle point | Existing source evidence / current assurance | Required integration | Enforcement point and failure behavior |
|---|---|---|---|
| 0. Task activation and Memory Gate | SEI governance requires task, role and trusted context before gated work. This is separate from artifact integrity. | Obtain authenticated principal, task ID, assigned role, authoritative snapshot and Gate result from trusted workflow host. | Gate before protected engineering actions. Artifact attestation MUST NOT be treated as a Memory Gate substitute. |
| 1. Artifact selection | Handoff accepts a caller reference and digest in the reviewed PR #4 source. | Treat the reference as an untrusted locator. Resolve to immutable object and complete manifest before handoff acceptance. | Resolver rejects mutable-only, ambiguous, untrusted or incomplete objects. |
| 2. Content verification | `submit_handoff()` checks digest syntax but does not hash resolved bytes in the audited source. | Resolver retrieves/pins bytes, enumerates in-scope content, computes manifest and artifact digests using declared digest domains. | Resolver returns immutable identity and computed digests; caller-supplied digest is not authoritative. |
| 3. Attestation issuance | No trusted artifact attestor was established in the inspected EventStore source. | Trusted host issues a task/Handoff/artifact-role-bound attestation after successful resolution. | Issuer identity comes from configured trust, not caller fields. No attestation on failure. |
| 4. Handoff persistence | EventStore persists supplied reference/digest and emits Handoff event in the reviewed snapshot. | Persist exact resolved-artifact ID, attestation ID, immutable object ID, manifest digest, artifact digest and expected state/version. | One conditional transaction persists Handoff plus attestation references. No “current artifact” lookup by task alone. |
| 5. Stage 1 authorization and packet creation | `record_stage1_review()` calls an injected verifier; adequacy of the production callback is unknown. | Verify issuer, task, Handoff, artifact role, digest domain, revocation and exact binding. Packet generator opens content by attestation ID, not mutable locator. | Missing, weak, timed-out or mismatched verifier blocks Stage 1. Packet manifest records same attestation and source digest. |
| 6. Reviewer inspection | Workflow contract requires exact artifact version; no proof in the audited source that every Reviewer surface is pinned to it. | Reviewer workspace receives a read-only content handle pinned to resolved artifact ID and displays immutable revision/digest. | UI/API refuses branch/tag re-resolution and exposes artifact identity alongside review packet. |
| 7. Verification execution | The audit did not establish an integrated verification runner or artifact-bound outputs. | Runner consumes same attested object; records artifact ID, manifest digest, test-suite revision, command, environment/config digest and output digest. | Result collector rejects stale or mismatched artifact/test provenance. |
| 8. Stage 2 decision | Full Stage 2 binding to the same artifact lineage was not demonstrated by the inspected callback/test evidence. | Decision writer verifies Handoff, attestation, Stage 1 packet and all required verification outputs share the same immutable lineage. | Conditional decision transition fails closed on any mismatch or missing provenance. |
| 9. Reads, caches and exports | The source audit did not establish artifact-scoped cache/read enforcement. | Key projections by task, Handoff, attestation, review ID and authorization scope. Preserve historical records without implying current acceptance. | A newer artifact never inherits an older artifact's PASS/ACCEPT. Unauthorized content reads remain denied. |
| 10. Replacement, expiry and revocation | Policy choices were not resolved in the reviewed source. | Create new Handoff lineage for replacement; append revocation/expiry records and apply explicit Owner policy. | Never mutate old attestation or silently transfer acceptance. Historical visibility/revocation semantics require policy decision. |

## 3. Proposed control-plane sequence

1. **Trusted context:** host authenticates the principal and supplies task/role/Gate context. This is an independent prerequisite.
2. **Resolve:** ArtifactResolver resolves the submitted locator to an immutable object and complete manifest.
3. **Hash:** resolver computes the manifest and declared artifact digests over explicit, versioned byte domains.
4. **Attest:** trusted ArtifactAttestor issues a task-, Handoff- and role-bound assertion.
5. **Persist Handoff:** EventStore persists exact immutable IDs and attestation references under a conditional state/version transition.
6. **Stage 1:** verifier validates attestation and packet generator opens the same pinned object; packet records provenance.
7. **Inspect and verify:** Reviewer and test runner consume that same artifact identity; each output records provenance.
8. **Stage 2:** decision writer validates lineage equality and conditional workflow state before recording its decision.
9. **Project and retain:** reads/caches enforce artifact and authorization scope; replacements create new lineage; revocation follows explicit policy.

The external provider and local EventStore do not share an assumed atomic transaction. Resolve and pin immutable content before committing Handoff; if immutable retrieval is unavailable, create a content-addressed snapshot first.

## 4. Enforcement placement: avoid decorative checks

The critical control is not merely adding an `artifact_digest` column or calling a verifier once.

Required enforcement points:
- **Before Handoff acceptance:** trusted resolver and attestor must have succeeded.
- **At Stage 1 packet creation:** revalidate exact binding and open pinned bytes.
- **At every consumer boundary:** reviewer and runner must not independently resolve mutable locators.
- **Before Stage 2 acceptance:** compare Handoff, attestation, packet and verification provenance.
- **At read/projection boundaries:** prevent stale acceptance inheritance and unauthorized artifact access.

A check that returns PASS but whose result is not bound to the subsequent operation is vulnerable to the same TOCTOU problem it is intended to prevent.

## 5. Integration seams and ownership questions

| Seam | Needed owner/capability | Evidence currently available | Unresolved question |
|---|---|---|---|
| Workflow host | Trusted principal/task/role provider and protected-action dispatcher | No concrete provider identified in connected-repository discovery. | Which deployed host authenticates Orville/Wilbur and enforces task roles/Gate? |
| Artifact provider | Immutable object resolution and complete content retrieval | GitHub repository access is available through Owner's connected account; this does not authenticate an agent principal or prove a production artifact-provider role. | Is GitHub the only source, and how are LFS, submodules, generated packages and external dependencies handled? |
| Attestation issuer | Trusted key/channel and key lifecycle | No issuer or key custody system identified. | Who operates the issuer and how are trust roots rotated/revoked? |
| EventStore adapter | Atomic persistence of immutable IDs and conditional transitions | Reviewed PR #4 reference store accepts reference/digest and delegates Stage 1 verifier. | What current default-branch API/schema is authoritative, and where does the host adapter live? |
| Stage 1 packet generator | Consumer that opens pinned content and records provenance | Workflow contract requires artifact identity; no integrated generator binding established in the audit. | Is packet generation inside the host, a separate service or a manual Reviewer procedure? |
| Verification runner | Isolated execution and authenticated result collection | No artifact-bound runner established by the audit. | What runner and environment produce trusted evidence? |
| Stage 2 decision service | Enforced lineage comparison and conditional write | Exact integration point not established. | Which service blocks Stage 2 when packet/test lineage differs? |
| Read/cache layer | Authorization-aware artifact/review projection | No complete cache/read map established. | Which APIs, exports and caches can expose stale review state or artifact contents? |

## 6. Minimal conformance seams

Future tests should be organized around the boundaries, not only unit tests of the resolver:

- **Handoff boundary:** false caller digest, mutable locator, incomplete manifest, resolver outage; no Handoff acceptance.
- **Persistence boundary:** duplicate/replayed attestation, stale expected version, concurrent replacement; no rebinding.
- **Stage 1 boundary:** permissive verifier, wrong task/Handoff, packet generated from different object, verifier timeout; no Stage 1 progression.
- **Consumer boundary:** second fetch returns changed bytes, reviewer opens mutable branch, runner tests another commit; consumer rejects.
- **Stage 2 boundary:** packet or test provenance differs, old result replayed, attestation revoked; no acceptance.
- **Projection boundary:** cached PASS for old artifact requested as current for new artifact; no inheritance or unauthorized disclosure.

These are future test requirements only. None were executed.

## 7. Design risks and non-goals

- Adding a verifier callback without constraining its contract and independently testing its behavior creates a decorative security boundary.
- A host-signed assertion can still be wrong if the host resolves incomplete or attacker-controlled content.
- A commit/tree digest does not cover generated outputs, external dependencies or build environment unless those are separately included.
- A trusted artifact attestation does not prove reviewer independence, code safety or test correctness.
- Artifact integrity controls do not authenticate agents or satisfy Memory Gate.
- A local database transaction cannot atomically commit an external object-store operation; immutable snapshots and idempotent conditional transitions are needed.
- The proposal does not choose providers, cryptographic algorithms, key storage, archive canonicalization, retention, expiry or historical revocation policy.

## 8. Decisions needed before implementation

1. Identify the actual deployed workflow host and artifact provider.
2. Identify the authenticated task/role/Gate context source and protected-action enforcement point.
3. Select provider-native immutable object semantics and complete-content policy.
4. Define canonical manifest and digest domains.
5. Identify attestation issuer, key custody, rotation and revocation process.
6. Identify Stage 1 packet generator, Reviewer workspace and verification runner.
7. Identify Stage 2 decision writer and read/cache/export surfaces.
8. Decide expiry and historical revocation/visibility semantics.
9. Reconcile this map against current canonical SEI default-branch workflow, not an unmerged PR snapshot.
10. Establish valid task-specific authorization and successful Memory Gate before gated engineering.

## 9. Status and activity boundary

- Design-only integration map; not adopted policy or authorization.
- No code, tests, builds, database migrations, live provider calls or integrations performed.
- No outbound messages or review requests.
- No independent Wilbur review claimed.
- Memory Gate remains BLOCKED for gated engineering.
- Only SEI-perposal is authorized for this work; canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
