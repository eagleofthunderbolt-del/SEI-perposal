# Trusted Workflow Context Provider — Discovery Result and Exit Criteria

**Task:** SEIP-RESTART-001  
**Date:** 2026-12-22  
**Status:** BLOCKER CONFIRMED — NO PROVIDER IDENTIFIED  
**Scope:** Governance and read-only discovery only.

## Executive result

The current connected GitHub repository inventory search returned no repositories for these discovery queries:

- `HEI agent identity provider`
- `SEI workflow host agent runtime`
- `Orville Wilbur agent orchestration`

This is a bounded search of repositories visible through the connected GitHub installation, not proof that no private, external, local or deployed provider exists.

The prior read-only inventory of adjacent repositories (Shouter, oden-bridge-diagnostic, odin-chat-bridge, Hooker and Shouter-the-second-) found no identified SEI EventStore adapter or application gateway. That earlier result is also bounded and does not prove nonexistence outside the inspected surfaces.

**Conclusion:** No trusted provider can currently be named or used from the evidence available in this workspace. The Memory Gate remains BLOCKED. Do not manufacture a provider, agent identity, signed assertion, task assignment or VALID header.

## Separate trust claims

A valid workflow context must not collapse these distinct claims:

| Claim | What would establish it | Current status |
|---|---|---|
| Executing agent identity | Host-authenticated principal or verifiable signed assertion from a trusted identity authority | NOT AVAILABLE |
| Active task identity | Authoritative task service or signed task-scoped context | Local SEIP-RESTART-001 record only; not trusted Gate input |
| Assigned role | Authoritative task/role assignment bound to the active task and principal | Local Orville/Wilbur labels only; not trusted Gate input |
| Source snapshot | Trusted resolver supplies exact source revision/tree and file digests | Frozen PR #4 snapshot exists, but source is an unmerged draft candidate |
| Context freshness | Expiry, nonce/assertion ID, audience and replay controls | NOT ESTABLISHED |
| Enforcement | Application gateway checks context before protected actions and fails closed | No SEI host/gateway identified |
| Reviewer independence | Distinct authenticated principal and separate control/runtime boundary | NOT ESTABLISHED |

A GitHub credential proves that GitHub accepted an operation under the connected account. It does not prove that ChatGPT/Orville or a separate Wilbur process is the authenticated principal intended by SEI.

A second connected GitHub account or a reviewer display name is not, on its own, proof of independent human/agent control, separate runtime, or a trusted identity assertion.

## Minimum evidence required to unblock

A proposed provider is not accepted merely because a repository, URL or JSON file exists. Before a Gate attempt, obtain and document:

1. **Provider identity:** operator/owner, canonical endpoint or repository, deployment/environment and accountable administrator.
2. **Authentication model:** how the provider authenticates the executing runtime; key custody and rotation; signature or authenticated-channel verification.
3. **Principal binding:** stable principal ID bound to the actual executing agent/runtime, not a caller-supplied label.
4. **Task/role binding:** active task ID and role issued by the authoritative workflow authority and bound to that principal.
5. **Snapshot binding:** exact canonical source commit/tree and required ledger digests supplied by a trusted resolver.
6. **Freshness and audience:** expiry, nonce/assertion ID, audience, replay rejection and revocation behavior.
7. **Enforcement point:** the component that validates context before protected tool/action dispatch; no reliance on a UI-only check.
8. **Negative tests:** forged principal, wrong task, wrong role, stale assertion, wrong audience, replay, altered snapshot, unavailable provider and signature failure must all fail closed.
9. **Independent reviewer:** if a two-agent review is required, evidence of a separate authenticated principal and separate control boundary.
10. **Read-back:** persist provider configuration/version, assertion metadata (never secrets), validation result and exact source snapshot.

Never commit private keys, bearer tokens, passwords or other secrets to SEI-perposal.

## Decision tree

- If no provider and no authenticated task/role context are available: remain BLOCKED; continue bounded governance work only.
- If a provider is identified but not verified: document it as a candidate; do not claim Gate readiness.
- If provider identity, principal binding, task/role, snapshot, freshness and enforcement are verified: perform the canonical Gate through the trusted integration and record its actual result.
- If the canonical Gate returns INVALID/BLOCKED: preserve that result and stop protected engineering work.
- A successful negative CI test is not a successful Memory Gate validation.

## What this record does not do

- It does not create or adopt a new identity provider.
- It does not authenticate Orville or Wilbur.
- It does not establish a separate Wilbur session.
- It does not alter canonical SEI policy or source.
- It does not authorize implementation, test execution, external messages, merge, release or task closure.

## Recommendation

Stop producing additional generic identity-provider design documents until a concrete provider candidate or host integration is supplied by an authoritative source. The next useful evidence is operational: provider owner, endpoint/runtime, authentication mechanism and enforcement integration. Until then, the blocker is environmental, not a documentation gap.
