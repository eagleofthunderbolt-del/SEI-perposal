# SEI Host Discovery and Evidence Reconciliation

**Record:** SEIP-HOST-DISCOVERY-001  
**Date:** 2026-12-21  
**Workspace:** `eagleofthunderbolt-del/SEI-perposal`  
**Status:** Bounded repository inspection complete; actual host remains unidentified  
**Authority boundary:** Canonical SEI remains read-only. This report records inspection only; it does not authorize implementation or tests.

## 1. Executive finding

The connected GitHub account inventory returned eight repositories. The inspected adjacent projects that could plausibly be mistaken for an orchestration host are Android/device-side applications or diagnostics. Their complete Git trees do not show a server-side SEI host, identity/task authority, or artifact resolver.

The strongest explicit evidence is in `oden-bridge-diagnostic/odin.md` and `collaboration.md`: the repository is an Android-side bridge, the generic ODIN/HERMES runtime must not be implemented there, and the main runtime repository had not yet been identified.

**Conclusion:** No actual SEI/ODIN orchestration host, trusted identity issuer, task/role authority, or artifact resolver has been identified in the connected repository inventory and bounded adjacent-repository inspection. This is not proof that no private repository, unlisted account, external service, or deployed host exists.

## 2. Connected repository inventory

The linked GitHub account returned these eight repositories:

| Repository | Visibility | Default branch | Inspection disposition |
|---|---|---|---|
| `oden-bridge-diagnostic` | Public | `main` | Full tree and selected project docs inspected |
| `odin-chat-bridge` | Public | `main` | Full tree and collaboration log inspected |
| `Hooker` | Public | `main` | Full tree and README/recommendation inspected |
| `Shouter` | Public | `main` | Previously bounded adjacent-repo inventory exists; current README path fetch returned 404 in this session |
| `Shouter-the-second-` | Public | `main` | Full tree, README and architecture doc inspected |
| `SEI` | Private | `main` | Repository metadata visible; guessed root-file fetches returned 404 in this session, so current-main tree was not established here |
| `SEI-perposal` | Public | `main` | Current authorized proposal workspace |
| `HEI-Implementer-Memory` | Private | `main` | Not inspected; its README says it is private Implementer memory and not shared SEI governance. Reviewer/private-memory boundaries are preserved. |

The connected account has repository-level admin/push permission metadata for these repositories. That authenticates the connected Owner account, not an Orville or Wilbur agent identity.

## 3. Complete adjacent repository tree evidence

The following Git trees were fetched from each repository's `main` branch. All four responses reported `truncated=false`.

| Repository | Tree SHA | Tracked entries | Main source shape |
|---|---|---:|---|
| `oden-bridge-diagnostic` | `83ce2a388eddf4a9510b0466943226b931347cee` | 47 | Kotlin Android app, Accessibility Service, action registry, device diagnostics, JVM tests, Android build workflow |
| `odin-chat-bridge` | `65d7814efa0c58ee87861cc69c5159a9db3ae3a2` | 67 | Kotlin Android app, Accessibility capture, local transfer/background state, JVM tests, Android workflow |
| `Hooker` | `4f577ca21e2ff292d72f7fedf854854a005434b3` | 32 | Kotlin Android accessibility-tree diagnostic app, JVM baseline test, Android build workflow |
| `Shouter-the-second-` | `763a2675af93b2038675f731a73f43ea612091fb` | 50 | Android Accessibility Service and app profiles, shared JavaScript command parser/controller/tests, Android and JS workflows |

The complete paths in these trees are Android source/resources, tests, documentation, build configuration and GitHub Actions workflows. No evident backend service, API server, deployment manifest, identity issuer, task assignment service, artifact resolver, or SEI EventStore adapter appears in these four trees.

This is a repository-tree observation. It does not exclude external services called through undocumented mechanisms, private submodules not represented in these trees, or infrastructure outside GitHub.

## 4. Direct documentation evidence

### 4.1 `oden-bridge-diagnostic/README.md`

The README describes the project as an Android companion app connecting ChatGPT Android UI to a small explicit set of device-side actions. It identifies an Accessibility Service, allowlisted action protocol, pending-action recovery, diagnostics, and updater. It cautions that checked-in configuration does not prove physical-device installation or behavior.

### 4.2 `oden-bridge-diagnostic/odin.md`

The project log explicitly states:
- the repository is the Android-side ChatGPT bridge and diagnostics app;
- it is separate from the generic ODIN/HERMES agent runtime;
- the correct implementation order begins by locating and inspecting the actual runtime repository;
- the main runtime repository was not among the two then-available ODIN repositories;
- generic runtime changes must not be implemented in this Android bridge.

This is the clearest direct statement that the runtime target remained unidentified in the inspected project documentation.

### 4.3 `oden-bridge-diagnostic/collaboration.md`

The collaboration log repeats that the Android bridge is not the standalone reasoning/orchestration runtime and directs generic model loop, context manager, and repository/browser orchestration work to the actual runtime repository when identified.

### 4.4 `odin-chat-bridge/README.md` and `COLLABORATION.md`

The README describes deliberate, user-reviewed Android text transfer. It says no conversation content is uploaded or stored in a conversation database and that sending remains user-controlled. The collaboration log describes local signal classification and inbox state, with explicit capture/share entry paths and no background ChatGPT reading or external actions.

### 4.5 `Hooker/README.md` and `recommended.md`

The README describes a read-only accessibility diagnostics app. It explicitly says functional message extraction, insertion, sending, HTTP communication and automated loops are not implemented or authorized in that diagnostic build. The recommendation file is marked recommendation-only and not authorized; it does not authorize runtime changes.

### 4.6 `Shouter-the-second-/README.md` and `docs/ARCHITECTURE.md`

These describe an Android Accessibility Service, two app profiles and shared command logic. Its command handling is local to the supported Android apps. The README calls it an initial implementation and notes device/UI integration remains unverified.

## 5. Canonical SEI and private-source limitation

Repository metadata confirms `eagleofthunderbolt-del/SEI` is private, with default branch `main`. In this session, direct `fetch_file` attempts for guessed root paths (including `README.md`, `AGENTS.md`, `pyproject.toml`, `Dockerfile` and `.github/workflows/memory-gate.yml`) returned 404. Those responses do not establish that the files or host components are absent; they only mean those path fetches did not provide the current-main evidence needed for this report.

Earlier bounded work in this proposal workspace inspected the frozen canonical draft PR #4 snapshot at commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`. That snapshot showed a single-host SQLite reference EventStore and a standalone review-packet utility with no in-tree production call site. It is a historical draft-PR snapshot, not current canonical-main evidence and not evidence about an external deployed host.

The private `HEI-Implementer-Memory` repository was not inspected. Its previously read README describes it as private Implementer memory, not shared SEI governance; its contents must not be used as Reviewer evidence or authority.

## 6. Host discovery matrix

| Required component | Evidence found | Current disposition |
|---|---|---|
| Actual SEI/ODIN orchestration runtime | No repository identified in the eight-repository inventory; ODIN bridge docs explicitly say runtime repo was not identified | **Unknown / blocker** |
| Trusted agent identity issuer | No issuer, signed principal protocol or trusted runtime identity provider found in inspected trees/docs | **Not identified** |
| Task/role assignment authority | No authoritative task/role service or signed task assignment found | **Not identified** |
| Authoritative task-state/snapshot service | No external snapshot authority identified; historical PR #4 snapshot is not current-main authority | **Not identified** |
| Agent-facing application gateway | No SEI host adapter or complete-mediation gateway found in inspected adjacent trees | **Not identified** |
| Raw EventStore/SQLite isolation boundary | Historical PR #4 source describes single-host SQLite reference store; deployment boundary unknown | **Unknown** |
| Artifact resolver / immutable object store | No resolver, immutable version API or delivery grant mechanism found | **Not identified** |
| Policy/rubric version authority | No external authority found | **Not identified** |
| Deployment topology / service workload identity | Android build workflows found; no relevant SEI host deployment topology or workload identity found | **Not identified** |
| Independent Wilbur runtime/session | No separate authenticated runtime established | **Not established** |

## 7. Security and governance consequences

1. The proposed Host Boundary Contract cannot be treated as an implementation-ready specification until an actual host and its owners are identified.
2. Do not invent a local JSON identity provider, self-asserted principal, or repository-local signing key to make the Memory Gate appear to pass.
3. Do not treat the Owner's GitHub credential as an Orville/Wilbur identity.
4. Do not treat the Android accessibility bridge or Shouter command parser as the SEI orchestration host.
5. Do not read or repurpose private Implementer memory as shared authority or Reviewer evidence.
6. No host-boundary implementation or tests are started by this discovery report.
7. Canonical SEI and all adjacent repositories remain unchanged.

## 8. Concrete discovery questions still requiring evidence

The next discovery request should identify, by repository/service name and owner:
- where the ODIN/HERMES reasoning and tool-execution loop actually runs;
- which runtime authenticates Orville and Wilbur as distinct principals;
- which service issues task-scoped roles and active task assignments;
- where authoritative task-state snapshots are created and signed;
- which application gateway mediates every agent read/write;
- where the EventStore database runs and which processes can access it;
- which object store/resolver supplies immutable handoff artifacts;
- which service owns policy/rubric versions;
- what deployment platform, service identities and operational logs exist.

A service name or URL alone is insufficient. Evidence must include an owner, trust boundary, identity semantics, relevant source/configuration, and a way to verify deployed behavior.

## 9. Disposition

**Host discovery result: INCOMPLETE — actual host/runtime not identified.**

This report is a bounded, source-backed inventory, not a claim that no host exists anywhere. The next valid step is to obtain a concrete host/repository/service pointer and inspect its identity, task authority, artifact resolution, application gateway and deployment boundaries.

Memory Gate remains blocked. No tests or implementation were performed. Canonical SEI and adjacent repositories were not modified.


## 10. Live PR and preflight refresh (2026-12-21)

A live refresh after the bounded host inventory found:

- Draft PR #1 remains **OPEN, DRAFT, UNMERGED**.
- Current PR head: `90786c112684e5135693e79e6698fb10a81ca776` on `restart/memory-gate-preflight-001`.
- PR metadata reports 75 commits and 35 changed files; GitHub currently reports `mergeable: false`. This is a transient repository assessment, not an approval or a diagnosis of the cause.
- Workflow run #110 / ID `50869084676` completed with conclusion SUCCESS on this exact head. Its job and substantive step, `Run canonical Gate snapshot and missing-identity negative test`, completed SUCCESS.
- Interpretation remains strictly negative-test success: the harness succeeded because the canonical Gate rejected the missing trusted identity and failed closed. **This is not a VALID Memory Gate result and does not unblock engineering work.**

The current PR description continues to state that Memory Gate has NOT passed. No implementation or tests beyond the fail-closed preflight were performed. Canonical SEI remains read-only; no adjacent repository was changed.


### 10.1 Subsequent documentation commits and exact-head CI

The two documentation updates in this record and `governance/state.md` created two later commits. The live PR refresh after those writes now reports:

- Current PR head: `a906621e494c6bed7088e5610b45547cc3afb74a`.
- PR remains OPEN, DRAFT and UNMERGED; 77 commits and 35 changed files; current GitHub mergeability assessment is `true`.
- Exact-head workflow run #113 / ID `50869338299` was **QUEUED** when checked. No result is claimed yet.

The preceding run #110 result remains valid for its exact predecessor head `90786c112684e5135693e79e6698fb10a81ca776`, not for the current head. The Memory Gate remains blocked unless a new trusted identity/task/role context is genuinely supplied and the canonical validator returns VALID.
