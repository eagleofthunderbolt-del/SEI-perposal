# ORVILLE — Trust-Root Ownership and Authority Graph

**Date:** 2026-12-22  
**Task:** SEIP-RESTART-001  
**Status:** Proposal-side authority inventory; not adopted policy  
**Workspace:** SEI-perposal only  
**Canonical SEI:** strictly read-only

## 1. Procedural context check

**Result: PASS_WITH_LIMITATIONS** for this read-only research and proposal-side documentation action.

Sources retrieved for this action:
- Canonical SEI `AGENTS.md`, branch `reconciliation/sei-workflow-identity`, blob `9cfa08705b36299f8d38784dd670ed78fd6e0b48`.
- Canonical SEI `PROJECT-IDENTITY.md`, same branch, blob `3f60451486a68ade35c6efcf489af83b0bb56bf0`.
- SEI-perposal `governance/tasks/SEIP-RESTART-001.md`, blob `9182cb0154b4f189bae20c48ff527b5e902247e5`.
- SEI-perposal `proposals/SEIP-TRUSTED-GATE-CONTEXT-001.md`, blob `bb7ea1ab77e2751eff8ab9346e51f67764dd176c`.
- SEI-perposal `governance/state.md`, blob `d06d4eb354ec4a9269ff09dd02c4968cc994087e`.

The canonical instruction source requires procedural context checking for material actions and requires trusted identity, role, task, commit and tree values to come independently from the calling application/workflow. This audit is read-only and proposal-side. The technical Memory Gate remains BLOCKED for gated engineering because authenticated agent identity and independently trusted task/role context are unavailable. No Gate pass is claimed.

## 2. Executive conclusion

The available evidence identifies **policy ownership and repository-operation credentials**, but does not identify a complete operational trust-root graph for SEI execution.

The Owner is the decision authority for adoption and the source of the current explicit workspace boundary. The connected GitHub credential permits repository operations as the Owner's account. Neither fact establishes an authenticated Orville/Wilbur runtime principal, a trusted task/role issuer, a production workflow host, or an enforcement point.

SEI is explicitly defined by Owner-confirmed project identity as a workflow, not an app/runtime/repository. The repository contains supporting documentation and experimental/reference code. Consequently, the graph must not invent a central SEI server or imply that GitHub is the SEI runtime.

## 3. Authority graph

Legend:
- **EVIDENCED:** directly supported by retrieved source/observed connector context.
- **PARTIAL:** a bounded capability exists, but not the claimed authority.
- **UNRESOLVED:** no authoritative provider identified.
- **NOT ESTABLISHED:** a claimed independent principal or trust relationship lacks evidence.

| Authority / control plane | Required responsibility | Evidence-backed current holder | Status | Boundary |
|---|---|---|---|---|
| Policy and adoption | Adopt workflow policy, resolve Owner-owned choices, approve canonical changes | Owner | EVIDENCED | Owner decision does not itself authenticate agent runtime identity or waive technical Gate inputs |
| Workspace scope | Authorize proposal work in SEI-perposal; prohibit canonical SEI and adjacent-repo writes | Owner's explicit instruction recorded in task file | EVIDENCED | Applies only within stated workspace boundary |
| Repository credential | Authenticate GitHub API operations | Connected GitHub credential for Owner's account | PARTIAL | Authenticates Owner-account operations, not Orville/Wilbur as agent principals |
| Agent principal issuer | Authenticate the actual executing AI runtime independently of event manifest and GitHub Owner credential | No issuer identified in accessible evidence | UNRESOLVED | Do not substitute account nickname, model label, task-local role, or self-authored ID |
| Task authority | Issue, activate, suspend and revoke authoritative task assignments | Local Owner-authorized task record exists; no independent workflow authority/service identified | PARTIAL / UNRESOLVED | Task ID is recorded; external trusted assignment assertion is absent |
| Role authority | Bind Implementer/Reviewer role to authenticated principal and task | Local task file assigns Orville Implementer and Wilbur provisional Reviewer | PARTIAL / NOT ESTABLISHED | Role labels are not authenticated credentials; Wilbur is not independently authenticated |
| Memory snapshot authority | Select authoritative decisions/state/failed snapshot and revision | Frozen PR #4 source snapshot in SEI-perposal, copied from an unmerged canonical draft branch | PARTIAL | Exact snapshot is pinned, but its source is not canonical-main adoption; no independent snapshot authority identified |
| Build authority | Bind source and build inputs to produced artifact | GitHub Actions workflows/runner provide historical CI execution evidence | PARTIAL | No trusted build attestation or production artifact lineage established |
| Test execution authority | Execute declared tests and preserve exact run/input/result evidence | Historical GitHub Actions runs for specific branch commits | PARTIAL | Only the exact workflow/commit/fixture scope; not proof of live runtime behavior |
| Evidence collection authority | Preserve raw results and independently authenticate collection | No separate collector/registry identified | UNRESOLVED | Proposed metadata envelope is not a trusted collector |
| Reviewer authority | Independently inspect exact artifact and issue formal verdict | Wilbur label is provisional; no separate authenticated session or principal established | NOT ESTABLISHED | Current self-review cannot be represented as independent review |
| Stage 2 / final technical decision | Authorize workflow decision against verified artifact and task | Reference EventStore defines callback seams on an unmerged branch; no production host binding identified | UNRESOLVED | Do not infer deployed decision authority from reference interfaces |
| Runtime enforcement | Block inbound dispatch/outbound release when Gate or policy fails | No concrete GPT Web or ChatGPT Android enforcement host identified in inspected evidence | NOT DEMONSTRATED | A protocol instruction or validator is not an enforcement point |
| Deployment authority | Control deployed host, version, configuration, rollback and secrets | No SEI runtime deployment owner/environment identified | UNKNOWN | Do not infer absence of private infrastructure |
| Audit / revocation authority | Revoke principals, assignments, attestations and stale evidence; enforce at action boundary | No integrated authority identified | UNRESOLVED | Revocation and freshness remain design requirements, not demonstrated controls |

## 4. Directed trust relationships

The intended secure relationship is:

`Owner policy decision`
→ `authoritative task/role assignment`
→ `authenticated runtime principal`
→ `trusted Memory Gate context`
→ `pinned memory snapshot`
→ `protected action enforcement`

For artifact and review assurance:

`immutable source/artifact`
→ `trusted build provenance`
→ `authenticated test execution + raw results`
→ `independent reviewer/verifier`
→ `task/artifact-bound decision`
→ `enforcement and audit record`

**Observed state:** the first and second chains are not connected end-to-end in available evidence. Several documents specify required interfaces, but the issuers, host bindings and enforcement consumer remain unidentified.

## 5. Critical distinction: authority is not the same as capability

1. **Owner authority:** The Owner can make policy/adoption decisions and has explicitly authorized SEI-perposal work. That is a governance fact.
2. **GitHub capability:** The connected credential can write repository content under the Owner account. That is a platform capability, not an Orville agent credential.
3. **Local task assignment:** The task record labels this assistant Implementer. That is a local delegation record, not an independently authenticated assignment assertion.
4. **CI capability:** A runner can execute repository workflows and report results. A successful fixture run is not proof of production identity, live app enforcement or independent review.
5. **Reviewer label:** A person/agent named Reviewer in a document is not necessarily a distinct authenticated principal.
6. **Workflow policy:** SEI instructions specify what participants must do. They do not, without a trusted application gateway, prove that the actions are technically blocked when requirements are unmet.

## 6. Minimum evidence needed to close each unresolved authority

| Authority | Evidence needed | Evidence that is insufficient by itself |
|---|---|---|
| Agent principal issuer | Runtime/platform-issued identity assertion, issuer trust, audience, freshness, replay controls and independently verifiable principal binding | ChatGPT model name, display label, Owner GitHub token, self-authored JSON |
| Task authority | Authoritative assignment record/service, issuer, task state/version, principal-role binding, expiry/revocation and verifier path | Task ID in prompt, markdown role table, issue assignment alone |
| Snapshot authority | Named authority selecting exact source revisions, signed or authenticated snapshot manifest, complete source set and freshness policy | A locally copied snapshot without authority provenance; branch name alone |
| Build authority | Trusted builder identity, recipe/materials, source and output digests, authenticated provenance statement | Green CI badge, source commit alone, build log pasted by producer |
| Evidence collector | Authenticated runner/collector, immutable run ID, raw output retention, input and subject digests, independent read-back | Self-reported PASS, mutable log URL, hand-authored evidence envelope |
| Independent Reviewer | Separate authenticated principal and credentials, access audit, exact artifact binding, trust-domain/conflict analysis | Different display name, comment account alias, same-session Wilbur attribution |
| Enforcement host | Concrete GPT Web/Android call path, policy/Gate check at action boundary, fail-closed negative tests and independent observation | Documentation, parser, CI fixture, UI automation without protected-action coverage |
| Deployment authority | Named owner, environment inventory, deployed build digest, config provenance, secrets/rotation and rollback records | Repository branch or workflow run alone |
| Revocation/audit | Authoritative revocation source and atomic action-time check; append-only auditable decisions and cache invalidation | Expiry field without enforcement; stale PASS cached by consumer |

## 7. Recommended ownership resolution order

Do not start by selecting a signing library or implementing another provider abstraction. Resolve the real authorities in this order:

1. **Runtime host identification:** establish whether GPT Web and ChatGPT Android are controlled by one orchestrator, separate adapters, or no integrated host at all. Name the deployment owner and concrete protected-action boundaries.
2. **Principal issuance:** determine what authenticated runtime identity, if any, the selected host can expose. If the platform provides no agent-level identity, state that limitation rather than minting a local substitute.
3. **Task/role issuance:** identify who is authoritative for task lifecycle and role binding, and how the host verifies the assignment at action time.
4. **Snapshot selection:** identify who selects the authoritative memory revision and how stale snapshots are rejected.
5. **Build/test evidence:** identify the builder, runner, result collector and exact artifact provenance chain.
6. **Independent review:** establish a separate authenticated Reviewer principal and trust domain. Until then retain self-review labels.
7. **Enforcement:** bind the verified context and evidence to the exact action that dispatches, releases, merges or otherwise changes protected state.

If any authority is not available, mark that control UNAVAILABLE/UNKNOWN and preserve the fail-closed boundary for actions that require it.

## 8. Open questions that cannot be answered from current evidence

- Which actual runtime/orchestration host, if any, controls GPT Web and ChatGPT Android workflow actions?
- Does that host expose an authenticated identity for each participating AI application, or only a shared Owner/session credential?
- Who issues and revokes task-specific role assignments outside the repository?
- Who selects the authoritative Memory Gate snapshot for live workflow actions?
- Which service owns build provenance, raw test evidence and independent result verification?
- Is there a separate Wilbur runtime with distinct credentials and administrative control?
- Which concrete gateway blocks inbound dispatch and outbound release when the Gate fails?

These are evidence gaps, not invitations to invent answers.

## 9. Current disposition

- Owner policy/adoption authority: **EVIDENCED**.
- SEI-perposal workspace authorization: **EVIDENCED**.
- GitHub repository credential: **EVIDENCED as Owner-account credential only**.
- Orville runtime principal: **UNAVAILABLE / NOT AUTHENTICATED**.
- Wilbur independent principal: **NOT ESTABLISHED**.
- Trusted task/role authority: **NOT ESTABLISHED**.
- Snapshot authority: **PARTIAL; frozen candidate snapshot only**.
- Build/test provenance: **PARTIAL; historical repository CI only**.
- Independent evidence collector/verifier: **UNRESOLVED**.
- GPT Web / Android enforcement: **NOT DEMONSTRATED**.
- Production deployment authority: **UNKNOWN**.
- Memory Gate for gated engineering: **BLOCKED**.

## 10. Activity and change boundary

This document is a proposal-side authority inventory. It is not an adopted SEI policy, Gate result, runtime audit, identity attestation or implementation authorization.

No tests, builds, deployments, device actions, live app interactions, permission changes or outbound messages were performed. Only SEI-perposal may be modified. Canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
