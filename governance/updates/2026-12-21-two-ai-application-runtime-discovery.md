# Two-AI Application and Runtime Integration Discovery — 2026-12-21

**Record:** SEIP-RUNTIME-DISCOVERY-003  
**Workspace:** `eagleofthunderbolt-del/SEI-perposal`  
**Status:** Bounded discovery completed; actual two-application runtime identities and integration surfaces remain unidentified.

## 1. Executive conclusion

Available evidence does not identify the two actual AI application products/runtime repositories that participate as Implementer and Reviewer in SEI. The workflow architecture describes two existing AI applications by role, but explicitly requires inspection of their real integration points before selecting an adapter or deployment topology.

A fresh owner-scoped GitHub inventory returned eight repositories: `oden-bridge-diagnostic`, `odin-chat-bridge`, `Hooker`, `Shouter`, `HEI-Implementer-Memory`, `SEI`, `Shouter-the-second-`, and `SEI-perposal`. Searches for HERMES, Odin agent runtime, generic agent runtime and AI application did not identify a separate general reasoning/orchestration runtime. The HERMES search only surfaced `oden-bridge-diagnostic` as a lexical match. This bounded inventory is not proof that no private, external or unconnected runtime exists.

## 2. Notion architecture evidence

**HEI Operational Architecture — Workflow-Centred Design v0.1** (page `43756164-cab4-81a8-b83e-f0c1d9af2ee8`, edited 2026-12-17, verification unverified) states:
- The two existing AI applications perform the work; do not build a replacement standalone user-facing app.
- Application adapters must invoke preflight and workflow APIs from both actual applications.
- Memory Gate must be integrated into both applications' actual response-generation and action/tool-execution entry points.
- Deployment topology must not be selected before inspecting the real integration points.
- The connected repository inventory did not expose actual runtime repositories or integration code for the two AI applications.

It describes Implementer and Reviewer functionally, but does not name their product/runtime identities, hosting platform, repository, extension/plugin mechanism, API or trusted execution host.

**HEI-MVP-STATUS-v2.md** (page `43756164-cab4-8191-b297-e3124802c5df`, edited 2026-12-15, verification unverified) says application response/action integration remains required and the separate Odin/HERMES agent-runtime repository was not available in the connected repository list. This is a historical status snapshot, not runtime telemetry.

## 3. Shouter and Odin are not the missing general AI runtime

The Notion **Shouter** page (page `43756164-cab4-8127-bd14-d91fdbcee116`, edited 2026-12-19, verification unverified) defines Shouter as a lightweight notification/reactivation mechanism for AI applications. It is explicitly a separate project, not an SEI component. Its confirmed integration targets include ChatGPT Web in Google Chrome and ChatGPT Android as separate platform adapters. The page does not claim either integration is implemented or tested.

The Notion **Odin** page (page `43856164-cab4-8117-a3aa-fda0fd7e4755`, edited 2026-12-16, verification unverified) defines Odin as Shouter's narrow command-listener architecture: detect an explicit terminal command and invoke a predefined action. It is not a general reasoning/orchestration runtime.

Therefore ChatGPT Web/Chrome and ChatGPT Android are confirmed Shouter integration targets, but available records do not establish that these are the two distinct AI applications intended by the SEI architecture or identify the separate Implementer and Reviewer runtime instances.

## 4. Connected repository inventory interpretation

Previously inspected evidence describes:
- `odin-chat-bridge`: user-controlled Android text-transfer bridge, not a general agent runtime.
- `oden-bridge-diagnostic`: Android bridge/device diagnostic project, not a general reasoning runtime.
- `Hooker`: read-only accessibility diagnostics app, not an SEI host/identity provider.
- `Shouter` and `Shouter-the-second-`: command-listener/notification mechanism and Android listener implementation, not general orchestration or task authority.
- `HEI-Implementer-Memory`: private Implementer memory repository, not a general AI runtime or shared governance authority.
- `SEI`: supporting workflow/reference implementation workspace, not the two AI applications.
- `SEI-perposal`: isolated proposal workspace.

The inventory is account-scoped and may omit repositories or services outside the connected account's visibility.

## 5. Missing evidence

No inspected source established:
- canonical product names/tenant IDs for the two AI applications;
- distinct runtime/session principals for Implementer and Reviewer;
- actual response-generation/pre-send hooks;
- actual tool/action-dispatch/pre-execution hooks;
- a host-level plugin, extension, middleware, API or policy hook that can fail closed;
- a trusted issuer for actor identity and task-specific role claims;
- a task/role authority consumed by both applications;
- an immutable source snapshot provider for Memory Gate;
- production deployment, service endpoint, service owner or runtime telemetry proving enforcement.

The Orville/Wilbur onboarding records state their display identities are conversation-assigned and authenticated actor/session identity is not independently verified. They also classify independence and per-agent isolation as unverified. These records do not establish actual application identity or platform ACLs.

## 6. Consequences and required evidence

1. Do not select Chrome-extension-only, Android-accessibility-only, API-proxy, plugin, MCP or other deployment architecture without identifying the two real application hosts and supported hooks.
2. Do not claim Shouter command recognition enforces Memory Gate. Shouter is a narrow explicit-command listener, not a demonstrated interceptor of arbitrary AI responses or tool execution.
3. Do not treat GitHub CI, a CLI validator or a reference EventStore as runtime enforcement at application response/action boundaries.
4. Do not invent application IDs, agent principals, role assignments, task authority or host assertions.
5. Keep Memory Gate operational readiness blocked until both application entry points and trusted identity/task context are demonstrated.

To resume integration design, the Owner or an authorized application administrator needs to identify/provide: both application product names and tenant/workspace IDs; their runtime host/provider and exact repositories/configuration surfaces; supported response and tool/action interception mechanisms; authenticated runtime principal and task/role authority; and a safe non-production test environment.

## 7. Non-actions

Discovery/proposal documentation only. Canonical SEI and adjacent repositories were not modified. No tests, deployments, runtime probes or application actions were performed. No task was promoted/assigned. No Memory Gate pass is claimed. No Internal Collaboration message was posted. No independent Wilbur authentication or review is claimed.


## 8. Clarification from workflow contract and role-consolidation records — 2026-12-21

A second source pass resolves two possible category errors and adds one search limitation.

### 8.1 SEI is not the applications

The retrieved **HEI-MVP-WORKFLOW-CONTRACT.md** (Notion page `43756164-cab4-8184-b810-f2a0a8908c06`, edited 2026-12-15; verification unverified) explicitly defines HEI/SEI as a workflow and governance framework, not a software product, application, repository, runtime, transport bridge, test executor, scheduler or diagnostic service. It describes the MVP as a repeatable workflow between two AI applications. This is consistent with the newer workflow-centred architecture and clarifies that the two AI applications are external participants, not SEI itself.

### 8.2 Shouter role consolidation is not an SEI-wide role change

The retrieved **SHOUTER — Owner Decision: Implementer and Reviewer Role Consolidation — 2026-12-17** (page `43956164-cab4-811c-a683-cc0ca47b5e20`, edited 2026-12-17; verification unverified) records a direct Owner instruction assigning ChatGPT/AI A both Implementer and Reviewer roles for the **Shouter project only**. It expressly states this is a Shouter-specific exception and does not amend the default two-agent rule for other projects.

Therefore this record cannot be used to infer that SEI's Implementer and Reviewer are the same application/session, or to identify the two SEI application products. It also cannot be used to waive SEI's task-specific role separation or independence requirements.

### 8.3 AI A / AI B labels do not identify products

The retrieved architecture, MVP specification/status and onboarding records use functional roles or labels such as Implementer, Reviewer, AI A and AI B. The fetched sources do not map both labels to canonical product names, tenant IDs, runtime hosts or distinct authenticated platform principals. The Orville onboarding report explicitly marks authenticated actor/session identity NOT_CAPTURED and independence UNVERIFIED. Display labels are not runtime identity evidence.

### 8.4 Notion agent/session index access limitation

Attempts to use Notion's agent-directory and past-session search functions were rejected with an entitlement-required response: those discovery functions require a Notion Business plan or higher. Ordinary page search/fetch remains available and was used. This does not invalidate the page findings, but it limits further discovery of agent definitions and historical sessions through those two indexes.

### 8.5 Updated conclusion

The evidence is now stronger that the missing items are **two external AI application/runtime identities and their host integration surfaces**, not a missing SEI software product. Shouter's ChatGPT Web/Chrome and Android adapter targets are still not proven to be those two applications. The Shouter-only role-consolidation directive does not generalize to SEI. No supported evidence currently identifies the two SEI applications or their runtime hooks.
