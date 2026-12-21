# Identity Binding and Provenance Continuity Contract

**Record:** SEI-ENG-ASSURANCE-IDENTITY-BINDING-PROVENANCE-CONTINUITY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal; not adopted policy or an active Task  
**Boundary:** Bounded research in SEI-Proposals only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Purpose

The denominator-authority and reconciliation design depends on stable identity and trustworthy provenance. Existing proposals already address identity assurance, evidence lineage, source authenticity, independent oracle custody, acquisition records, common-mode dependencies and authorization principals. The remaining integration risk is treating different identity layers as interchangeable or allowing provenance to become detached as records are copied, transformed, aggregated or re-attested.

This contract defines a claim-scoped Identity Binding and Provenance Continuity Record (IBPCR). It connects identity assertions and evidence lineage across domain inventories without asserting that a display name, account, session, credential, signature or digest alone proves the real-world identity or truth of an assertion.

## 2. Scope and source reconciliation

This proposal supplements:
- Denominator Authority and Cross-Inventory Reconciliation: stable identity, aliases and cross-domain mappings.
- Evidence Acquisition: source/collector separation, observation records, acquisition provenance and transformations.
- Diagnostic Oracle Independence: separation of fixture authorship, oracle review, implementation and evaluation roles.
- Diagnostic Report Integrity: provenance, authenticity, reproducibility and integrity are distinct.
- Common-Mode Failure: source lineage, principal, oracle and failure-domain correlation.
- Dependency Graph and DGCR: typed provenance/authority/identity dependencies.
- Operational Reliance Authorization: principal, delegation, epoch and enforcement identity.

It does not replace these artifacts. It does not claim that any participant identity, external source, connector, agent session or production credential has been authenticated.

## 3. Identity layers that must remain distinct

An identity assertion must state which layer it addresses:

1. **Human or organizational subject:** the person, legal entity, team or organization claimed to be responsible.
2. **Application principal:** the account or service principal recognized by a platform.
3. **Credential:** key, token, certificate, passkey or other authenticator used by a principal.
4. **Session:** a time-bounded authenticated interaction established by a platform.
5. **Device/workload:** the machine, container, process or runtime presenting the credential.
6. **Role and delegation:** the authority under which the principal acts, including scope, epoch and validity.
7. **Artifact author:** the actor or process that created a particular artifact revision.
8. **Reviewer/approver:** the actor who performed a specific review or decision.
9. **Provenance custodian:** the system or actor preserving the record and its lineage.

These layers may be linked only by explicit, evidence-backed bindings. A platform account does not by itself prove a human operator; a credential does not prove that the claimed person controlled it at the relevant time; a session does not prove that a specific human authored every action; and an artifact author field is not an authenticated signature.

## 4. Identity Binding Record

For each identity-dependent claim or action, record:
- subject identifier and namespace;
- asserted identity layer and claim;
- issuer and issuer authority basis;
- credential or authenticator reference, without exposing secrets;
- validation method and trust-anchor revision;
- session/workload/device binding where relevant;
- authentication time, validity interval and revocation/rotation epoch;
- audience, purpose, scope and requested action;
- delegation chain and each delegation's authority, scope, validity and revocation status;
- source evidence, collection method, provenance and integrity reference;
- reviewer and conflict-of-interest declaration;
- assurance level and explicit limitations.

An absent field is UNKNOWN or NOT_OBSERVED, not a value to infer from a display name or account nickname.

## 5. Binding strength and permitted claims

Use claim-specific dispositions:

- **SELF_ASSERTED:** identity is stated by the actor or artifact, without independent binding evidence.
- **PLATFORM_ACCOUNT_OBSERVED:** a platform record identifies an account, but human or workload control is not independently established.
- **CREDENTIAL_VALIDATED:** credential verification succeeded under a pinned trust configuration; this proves only what that credential's assurance model supports.
- **SESSION_BOUND:** platform evidence binds an authenticated session to a principal for a stated interval and audience.
- **WORKLOAD_BOUND:** attestation or platform evidence binds an execution to a measured workload/device, within the attestation's limitations.
- **DELEGATION_VALIDATED:** a valid, scoped delegation chain is established for the action and time.
- **INDEPENDENTLY_CORROBORATED:** a separate, sufficiently independent evidence path supports the relevant identity proposition.
- **DISPUTED / REVOKED / EXPIRED / UNKNOWN:** explicit non-positive dispositions.

These are not a universal ladder where one status automatically implies another. For example, a valid workload identity does not establish a human author, and a valid human account session does not establish that the account's action was authorized.

## 6. Artifact provenance continuity

Every artifact revision should carry a provenance envelope:
- immutable artifact/revision identifier and content digest;
- creator process/principal and identity-binding record, if established;
- creation time and clock source/uncertainty;
- source artifact identifiers and digests;
- transformation operation, tool/version/configuration and parameters;
- execution/run identifier and environment binding;
- custody transfers, storage locations and access events where material;
- signature/attestation references and trust-anchor versions;
- reviewer/approval records, separately bound;
- correction, supersession, withdrawal and revocation events.

Copies, exports, excerpts, summaries, normalized records and generated reports are new derived artifacts. They must retain links to their inputs and transformation lineage. A digest proves byte equality relative to the digest input, not source truth, authorship, completeness, semantic fidelity or lawful authority.

## 7. Provenance graph and chain breaks

Represent provenance as typed, versioned edges such as:
- AUTHORED_BY;
- ASSERTED_BY;
- AUTHENTICATED_AS;
- SESSION_OF;
- EXECUTED_BY;
- DELEGATED_BY;
- ACQUIRED_FROM;
- DERIVED_FROM;
- TRANSFORMED_BY;
- CUSTODIED_BY;
- REVIEWED_BY;
- APPROVED_BY;
- SIGNED_WITH;
- ATTESTED_BY;
- SUPERSEDES;
- REVOKES.

Each edge has scope, valid-time, observed-time, evidence, issuer, method and confidence/disposition. Never infer an edge solely from matching names, email addresses, file ownership, timestamps or shared repository access.

A missing provenance edge does not always invalidate every use of an artifact. It does constrain the claims that depend on the missing binding. If a critical chain segment is absent, mark the dependent proposition UNKNOWN/BLOCKED rather than silently bridging it.

## 8. Alias and entity resolution

Maintain raw identifiers and versioned crosswalks. Entity resolution must distinguish:
- same identifier in same namespace;
- documented identifier rotation;
- verified alias;
- shared/group account;
- service account;
- delegated or impersonated session;
- duplicate representation of one artifact;
- distinct subjects with similar labels;
- unresolved collision.

A crosswalk record must include evidence, method, reviewer, scope, time interval, confidence and correction history. Similar names or matching email strings are candidate-match signals only. Do not merge records automatically where the merge changes authority, independence, authorship, responsibility or population counts.

Where an identity collision cannot be resolved, preserve both records and mark the join AMBIGUOUS. Do not deduplicate evidence by author label alone; deduplicate by source/artifact lineage and the proposition of independence being assessed.

## 9. Independence and common-mode analysis

Identity independence is multidimensional. Assess whether purportedly separate actors or evidence paths share:
- underlying human operator or organization;
- platform account, tenant, credential issuer or administrator;
- session broker, runtime, orchestration layer or device;
- source repository, upstream dataset, API or export;
- identity provider, trust anchor, revocation feed or time source;
- authoring prompt, fixture, oracle or expected-outcome source;
- reviewer, delegation chain or approval authority.

Different display names, accounts, tools or model labels do not establish independent actors. Conversely, shared infrastructure does not automatically make all evidence identical; record the exact shared dependency and which independence proposition it weakens.

For AI-to-AI collaboration, distinguish a message attributed to another agent from a message whose sender identity and independent session are authenticated. Preserve self-attributed comments and platform account observations as such. Do not claim independent Orville review without evidence of a distinct, appropriately authenticated principal/session and the relevant review action.

## 10. Revocation, rotation and temporal continuity

Credential rotation, account disablement, session expiry, delegation revocation, key compromise, trust-anchor change and workload drift are separate events. Each creates an append-only event with:
- affected identity layer and identifiers;
- effective and observed times;
- authority and source evidence;
- scope of revocation or compromise;
- dependent artifacts, approvals, evaluations and grants;
- uncertainty and propagation status.

A revocation event does not rewrite the historical fact that a credential validated at an earlier time, but it may change the current interpretation of evidence if compromise is determined to predate that validation. Preserve then-view and now-view. If compromise onset is unknown, mark the affected interval UNKNOWN rather than inventing a boundary.

Stale identity/delegation epochs must not authorize new actions. Cached credentials or prior session success do not override current revocation state. Restoration requires fresh validation and any required authorized decision.

## 11. Adversarial validation cases

| ID | Scenario | Required behavior |
|---|---|---|
| IBP-01 | Display name treated as authenticated human identity | Reject inference |
| IBP-02 | Platform account treated as proof of human control | Limit claim to account observation |
| IBP-03 | Valid credential treated as proof of action authorization | Require separate delegation/policy check |
| IBP-04 | Session identity reused outside its validity interval | Reject stale session binding |
| IBP-05 | Artifact author field treated as signed authorship | Preserve SELF_ASSERTED |
| IBP-06 | Valid signature treated as proof of source truth | Separate integrity/authenticity from truth |
| IBP-07 | Digest survives transformation but lineage is lost | Provenance continuity UNKNOWN |
| IBP-08 | Derived summary counted as independent source | Trace to common input |
| IBP-09 | Two agents share one authenticated principal | No independent actor claim |
| IBP-10 | Different accounts share same human operator | Disclose common-mode identity |
| IBP-11 | Two accounts share one service credential | Do not infer independence |
| IBP-12 | Shared account hides individual author | Human attribution UNKNOWN |
| IBP-13 | Delegation expired before action | Reject authority |
| IBP-14 | Delegation scope excludes requested resource | Reject authority |
| IBP-15 | Delegation revoked but cached grant remains | Apply current epoch fencing |
| IBP-16 | Credential rotation is mistaken for subject change | Preserve identity continuity only with binding evidence |
| IBP-17 | Same email in different namespaces is merged | Reject unsupported alias |
| IBP-18 | Similar names are merged into one subject | Preserve ambiguity |
| IBP-19 | One artifact copied to several stores counted as independent | Deduplicate lineage |
| IBP-20 | Two independent artifacts share one upstream source | Record common ancestry |
| IBP-21 | Trust anchor is compromised | Scope impact and revalidate dependent assertions |
| IBP-22 | Revocation feed unavailable | Current identity status UNKNOWN where material |
| IBP-23 | Clock uncertainty crosses credential validity boundary | Temporal binding UNKNOWN |
| IBP-24 | Artifact timestamp is treated as trusted creation time | Require trusted timestamp provenance |
| IBP-25 | Reviewer is also author despite required separation | Record conflict; fail independence requirement |
| IBP-26 | Approval is attributed to account without action audit | Approval action NOT_OBSERVED |
| IBP-27 | API token is attributed to a named person | Limit claim to token/principal |
| IBP-28 | Workload attestation is treated as human identity | Reject layer substitution |
| IBP-29 | Human login is treated as proof of measured workload | Require workload binding |
| IBP-30 | Provenance chain omits one transformation | Dependent semantic/reproducibility claim UNKNOWN |
| IBP-31 | Signature validates under an obsolete trust-anchor set | Reassess according to effective-time policy |
| IBP-32 | Signature is valid but signer lacked authority | Authenticity may pass; authority fails |
| IBP-33 | Revocation discovered later overwrites then-view | Preserve historical record and append now-view impact |
| IBP-34 | Compromise onset is unknown but all earlier artifacts are cleared | Mark affected interval UNKNOWN |
| IBP-35 | Agent message is self-attributed as another agent | Do not claim authenticated independent review |
| IBP-36 | Repository ownership is treated as policy authority | Reject authority inference |
| IBP-37 | A custodian signs an export and is treated as source author | Separate custody from authorship |
| IBP-38 | A transformation tool signs output but input provenance is absent | Preserve output integrity; lineage incomplete |
| IBP-39 | Identity crosswalk changes after evaluation | Append correction and impact event |
| IBP-40 | Duplicate aliases cause denominator undercount | Preserve raw IDs and reconciliation |
| IBP-41 | Different model labels are treated as separate principals | Require platform/session evidence |
| IBP-42 | Same principal appears under different display names | Resolve only with evidence |
| IBP-43 | Service principal acts under human delegation | Preserve both principal and delegator bindings |
| IBP-44 | Delegator's authority is invalid | Reject entire dependent delegation chain |
| IBP-45 | Session is valid but audience/purpose differs | Reject use outside binding |
| IBP-46 | Provenance is intact but artifact content is semantically false | Do not infer correctness |
| IBP-47 | Independent reviewer cannot access source evidence | Review status limited/UNKNOWN |
| IBP-48 | Identity provider and revocation service share one failure domain | Record common-mode limitation |
| IBP-49 | A provenance edge is inferred from matching timestamps | Require explicit evidence |
| IBP-50 | An identity binding record is used to prove its own issuer authority | Require independent trust-anchor/authority basis |

## 12. Bounded validation recommendation

If later authorized as a qualified Task, validate synthetic identity and provenance fixtures with independently authored expected bindings. Include namespace collisions, credential/session expiry, delegation revocation, trust-anchor rotation, shared principals, copied artifacts, transformations, common-mode issuers, timestamp uncertainty and late compromise discovery. Ensure each output claim names the identity layer it actually establishes.

Synthetic tests can demonstrate only deterministic behavior in the tested harness. They cannot authenticate real participants, establish legal identity, prove actual independent cognition, validate live trust anchors or demonstrate production access-control enforcement.

## 13. Governance prerequisites

Explicit authority is still required to define:
- accepted identity providers and trust anchors by risk class;
- required assurance levels for human, service and AI-agent actions;
- who may issue/revoke credentials and delegations;
- which identity conflicts block which claims or operations;
- required independent review and conflict-of-interest rules;
- retention, privacy and minimization requirements for identity evidence;
- treatment of compromised credentials and retroactive uncertainty.

This proposal does not choose providers, collect credentials, identify a person, or authorize identity verification against live accounts.

## 14. Status and limitations

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; Phase 2 PAUSED.
- No canonical SEI, Shouter, Odin, Hooker, application or runtime changes.
- No actual identity, authority, claim, grant, hold or revocation status changed.

**Disposition:** cross-domain identity-binding and provenance-continuity clarification for bounded background research only.
