# Task Record — SEIP-RESTART-001

- **Task ID:** SEIP-RESTART-001
- **Status:** ACTIVE — GOVERNANCE PREFLIGHT; engineering execution remains gated
- **Created in:** `eagleofthunderbolt-del/SEI-perposal`
- **Workspace branch:** `restart/SEIP-RESTART-001-clean-baseline-v2`
- **Owner authorization:** The Owner directly authorized implementation and governance-artifact creation only in SEI-perposal, explicitly stating that no additional authorization is required for work in this repository. This does not authorize changes to canonical SEI or other repositories.
- **Scope:** Establish a verifiable collaboration baseline, task/role record, memory snapshot, and Gate preflight; then develop isolated proposals/prototypes in this repository only.
- **Out of scope:** Any write to canonical SEI, Shouter, Odin, Hooker, or other repositories; merge/deployment/adoption into canonical SEI; claims of production integration.

## Task-specific responsibilities

| Agent label | Proposed task role | Boundary |
|---|---|---|
| Orville Wright (ChatGPT operating in this project) | IMPLEMENTER (local task assignment) | Owns artifacts and changes in this SEI-perposal branch. The Owner delegated role-setting; this local assignment is not independently authenticated by an external workflow service. |
| Wilbur Wright | REVIEWER (provisional) | Intended independent review only; no separate authenticated Wilbur session or reviewer identity is established. No independent review verdict may be claimed until such a session supplies verifiable evidence. |

The Owner may change these roles at any time. Roles are task-specific, not permanent identities.

## Memory Gate prerequisites

- **Authoritative source candidate:** canonical SEI draft PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`, branch `reconciliation/workflow-v0.3`.
- **Source files:** `decisions.md`, `state.md`, `failed.md`, frozen under `governance/source-snapshots/SEI-PR4-3fef0d93d043/`.
- **Source status:** one immutable GitHub commit snapshot; PR #4 remains open, draft, unmerged. It is the latest retrieved workflow candidate, not a merged canonical-main release.
- **Task ID:** Owner-authorized local task ID `SEIP-RESTART-001`.
- **Implementer role:** Locally assigned under the Owner's delegation to reorganize roles; no trusted application workflow credential was available to independently assert it to the canonical Gate.
- **Authenticated agent identity:** UNAVAILABLE. The connected GitHub account authenticates repository operations as the Owner's account; it does not authenticate ChatGPT/Orville as an independent HEI agent.
- **Gate result:** BLOCKED pending trusted agent identity and independently supplied task/role context. No VALID header is asserted.

## Completed preflight evidence

- Frozen source snapshot and manifest: `governance/source-snapshots/SEI-PR4-3fef0d93d043/`.
- Snapshot tree SHA: `861d08b86753c7c5d3d4bb4d9b4e88e4da8bf3da`.
- Exact source blob SHAs and SHA-256 values are in the manifest.
- Canonical Gate source copies match source blob SHAs exactly.
- Fail-closed CI run: [50850133656](https://github.com/eagleofthunderbolt-del/SEI-perposal/actions/runs/50850133656), tested commit `4280c07ad5c1020d5432b91677b24dac78ad9211`, conclusion SUCCESS.
- The canonical validator returned `INVALID`, `action_allowed: false`, because `authenticated_agent_id` is absent and cannot be independently matched. The CI success means the negative test behaved as expected, not that the Gate passed.
- Exact result: `governance/memory_gate/validation-results/50850133656.json` (see also run 50850133656 in GitHub Actions).

## Remaining blocker and next action

A trusted authentication layer must supply an agent identity independently of the event manifest, and trusted workflow context must supply the active task ID and role. The current connected GitHub account authenticates Owner repository actions, not ChatGPT/Orville as an agent. Until those inputs exist, do not claim a VALID header or perform gated engineering work. Proposal-only documentation and source inventory may continue within SEI-perposal.
