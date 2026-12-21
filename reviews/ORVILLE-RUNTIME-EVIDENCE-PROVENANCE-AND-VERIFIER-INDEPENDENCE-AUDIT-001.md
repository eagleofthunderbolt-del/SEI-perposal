# ORVILLE — Runtime Evidence Provenance and Verifier-Independence Audit

**Date:** 2026-12-22  
**Workspace:** SEI-perposal only  
**Classification:** Design/evidence audit; no runtime execution  
**Canonical SEI:** strictly read-only

## 1. Executive conclusion

The runtime evidence packet defines what evidence should contain, but the available repository evidence does not establish a trusted producer/verifier chain for runtime claims. The current provenance envelope is a useful schema proposal, not an authenticated evidence system.

The key gap is not another metadata field. It is the absence of an evidenced trust path connecting:
1. an authenticated producer;
2. an immutable source/build/test subject;
3. a trustworthy execution environment;
4. an independently observable result;
5. an authenticated verifier;
6. an enforcement decision that consumes that verified result.

Until that chain is demonstrated, runtime enforcement, trusted identity and independent corroboration remain NOT DEMONSTRATED or UNKNOWN as classified in the existing packet.

## 2. Scope and evidence basis

Reviewed proposal-side artifacts on `SEI-perposal/restart/memory-gate-preflight-001`:

- `reviews/ORVILLE-RUNTIME-EVIDENCE-ACQUISITION-AND-ACCEPTANCE-PACKET-001.md`, blob `1640e8a6258a4299430138b8235dbc7d17bfe37a`.
- `reviews/ORVILLE-SEI-BRANCH-IDENTITY-AND-ENFORCEMENT-RECONCILIATION-001.md`, blob `24fde54bcfe3ca3a235ed6ad9ff6a10c106cceef`.
- `reviews/ORVILLE-ARTIFACT-ATTESTATION-TOCTOU-THREAT-MODEL-001.md`, blob `5ad8aabb6bd45037bd9d883c7509ef0725bb5994`.
- `proposals/SEIP-ARTIFACT-RESOLVER-ATTESTOR-INTERFACE-CONTRACT-001.md`, blob `707ff2758a2a0f4e44ec0ca9912d14271a1cf209`.

The branch reconciliation is based on historical non-default SEI branches and reference code; it explicitly does not establish production deployment. GitHub code-search queries for evidence provenance, attestation signatures, test evidence manifests, build provenance, workflow identity and reviewer identity returned no matches in the bounded connected repository searches. Search-index emptiness is not proof that code or external infrastructure does not exist.

No connected live runtime, deployment inventory, signing authority, evidence collector or independent verifier was available in this audit.

## 3. Provenance chain audit

| Link | Required trust statement | Evidence currently available | Disposition |
|---|---|---|---|
| Producer identity | The producer is an authenticated runtime principal | Validator expects caller-supplied identity values; CI fixture supplies matching identity and expected value itself | NOT DEMONSTRATED |
| Assignment binding | Principal is authorized for this task and role | Contract requires trusted caller context; authoritative resolver not identified | UNKNOWN |
| Source/build binding | Executed binary derives from the reviewed source and declared build process | Proposal requires commit/tree/build digest; no runtime build attestation evidence identified | NOT DEMONSTRATED |
| Execution environment | Tests ran in a known, controlled and sufficiently isolated environment | Historical CI and smoke evidence exist, but smoke uses simulated/in-process components; no live application runtime attestation | PARTIAL for repository CI only |
| Test input binding | Exact fixtures, test suite and configuration are tied to the run | Acceptance packet proposes these fields; no end-to-end authenticated provenance record identified | NOT DEMONSTRATED |
| Result integrity | Raw outputs are complete, tamper-evident and bound to the run | Proposed output digest; no trusted collector or independent result channel identified | NOT DEMONSTRATED |
| Verifier identity | Verifier is authenticated and distinct across relevant trust boundaries | Current connected GitHub account is Owner credential; no independently authenticated Wilbur runtime established | NOT DEMONSTRATED |
| Decision binding | Protected action consumes the exact verified result for the exact task/artifact | Host enforcement point and production binding not identified | NOT DEMONSTRATED |
| Retention/revocation | Evidence remains retrievable, scoped, current and revocable | Proposed append-only/attestation concepts; no production evidence registry identified | UNKNOWN |

## 4. Principal findings

### F-PROV-01 — A provenance envelope is not provenance

Fields such as `producer_principal`, `source_commit`, `artifact_digest`, `test_result` and `verifier_principal` can all be filled by the same untrusted process. Completeness of the record does not establish authenticity of any field.

**Required control:** authenticated issuer or independently verifiable execution attestation; evidence consumer validates issuer trust, signature/channel binding, subject, audience, freshness, revocation and exact task/artifact binding.

### F-PROV-02 — Source identity does not prove executed binary identity

A source commit and tree hash identify repository content, not the binary that actually ran. Build inputs, dependencies, toolchain, build configuration, generated files, environment and artifact output must be linked by a verifiable build statement.

**Required control:** a trusted build provenance statement binding source revision/tree, builder identity, build recipe and materials, output digest, parameters and build result. The consumer must independently verify the statement and downloaded artifact digest. A CI job name or green badge alone is insufficient.

### F-PROV-03 — Test-result integrity and test validity are different

A signed test report can faithfully attest to a test that ran against the wrong artifact, wrong fixture, incomplete suite or compromised runner. Authenticity alone does not establish adequacy.

**Required control:** bind test-suite revision, invocation, environment, fixture/input digests, subject artifact digest, raw output digest, exit/result semantics and coverage to one immutable run. Acceptance policy must specify required tests and reject missing/skipped/filtered tests where mandatory.

### F-PROV-04 — Self-review cannot establish reviewer independence

A distinct display name, branch, comment or account alias does not prove an independent reviewer. The current collaboration context does not establish a separate authenticated Wilbur principal; connected GitHub actions authenticate the Owner's account.

**Required control:** independent reviewer principal issued by a trusted authority, separate credentials and relevant administrative control, explicit conflict-of-interest/trust-domain policy, immutable review subject and auditable access path. Until then label the assessment SELF-REVIEW, NOT INDEPENDENT REVIEW.

### F-PROV-05 — Verifier/producer separation must be evaluated by trust domain

Different processes or services can share the same host administrator, signing key, deployment pipeline, cloud account or mutable database. Process separation alone is weak evidence of independence.

**Required control:** document shared failure domains and identify which compromise scenarios the independence claim is intended to resist. Require separate authority or independent observation for high-assurance claims.

### F-PROV-06 — A verified result must be bound to the enforcement operation

Even a valid attestation is decorative if the protected application can dispatch or release an action without consulting it, or if the result can be replayed for another task, artifact or operation.

**Required control:** enforcement point obtains a fresh decision bound to principal, task, role, action, artifact/result digest, audience and validity window. Failure or unknown status blocks the protected action. Revocation and concurrent task changes must be checked at the commit/action boundary.

### F-PROV-07 — Historical CI success is bounded evidence

Historical green CI runs support only the commands, code, fixture and environment actually executed at their exact commit. They do not prove current default-branch behavior, production deployment, live GPT Web/Android enforcement, independent agent identity or task closure.

**Required control:** evidence index records exact workflow run ID, source SHA/tree, workflow file SHA, job/step result, artifact digest and scope limitations. Re-run only after valid task/Gate authorization.

## 5. Required evidence record additions

The existing runtime packet's provenance envelope should be extended with explicit trust metadata:

- `issuer_id`, `issuer_key_id` or authenticated channel identity;
- `subject_type` and immutable `subject_id`;
- `audience` and allowed operation;
- `task_id`, `role`, `assignment_id` and assignment revision;
- `source_commit`, `source_tree_digest`, build recipe and materials;
- `builder_identity`, build invocation and output artifact digest;
- `test_suite_revision`, exact invocation, fixture/configuration digests;
- `runner_identity`, environment identity and isolation claims;
- `raw_result_digest`, test selection/skips and normalized outcome;
- `verifier_identity`, verifier trust domain and verification method;
- `issued_at`, `expires_at`, nonce/assertion ID and replay status;
- revocation/status reference and authoritative read-back reference.

These are proposed data fields only. Adding them does not create trust without authenticated issuers, independent verification and enforcement.

## 6. Conformance scenarios to require later

1. Producer invents a principal string: reject.
2. Producer reuses a valid assertion for another task: reject.
3. Assignment is revoked after assertion issuance: reject at protected-action boundary.
4. Source commit is correct but output binary digest differs: reject.
5. Build statement references a different workflow or toolchain: reject or classify unsupported.
6. Test report references a different subject artifact: reject.
7. Test suite omits a mandatory case or silently skips it: reject.
8. Runner signs a report but cannot provide raw output: insufficient evidence.
9. Verifier uses the same principal/credential as producer: independence claim rejected.
10. Producer and verifier share a compromised administrator/key: independence claim narrowed or rejected.
11. Attestation is expired, revoked, replayed or wrong-audience: reject.
12. Enforcement service is unavailable or returns UNKNOWN: protected action remains blocked.
13. Task or artifact changes between verification and action: conditional commit fails and requires fresh verification.
14. Cached PASS refers to an earlier source/build/test digest: reject.
15. A green CI run is offered as proof of live application enforcement: scope mismatch; reject claim.

## 7. Recommended sequence

1. Identify the actual runtime host and deployment owner.
2. Identify the authenticated principal and task/role authority.
3. Identify the build system and trusted build provenance source.
4. Identify the test runner and raw-result collection path.
5. Identify a genuinely independent verifier and its trust domain.
6. Identify the exact enforcement point that consumes the verified result.
7. Only then derive concrete wire formats, keys, adapters and executable conformance tests.

Do not choose a signing technology or add schema complexity before the issuer, trust root and enforcement consumer are identified.

## 8. Current status and activity boundary

- Runtime evidence provenance chain: **NOT DEMONSTRATED** end-to-end.
- CI fixture identity consistency: **DEMONSTRATED only as fixture consistency**.
- Historical repository CI: **PARTIAL**, scoped to exact historical runs and source.
- Independent Wilbur identity/review: **NOT ESTABLISHED**.
- GPT Web / Android enforcement: **NOT DEMONSTRATED**.
- External deployment and evidence infrastructure: **UNKNOWN**.
- Memory Gate for gated engineering: **BLOCKED**.

This audit is a proposal-side analysis, not an adopted SEI policy or an engineering task authorization. No tests, builds, deployments, device actions, live app interactions, permission changes or external messages were performed. Only SEI-perposal may be modified; canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
