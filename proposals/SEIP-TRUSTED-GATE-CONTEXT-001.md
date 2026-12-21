# Proposal: Trusted Memory Gate Context Provider

- **Proposal ID:** SEIP-TRUSTED-GATE-CONTEXT-001
- **Status:** Draft for challenge; design-only, no implementation authorized by this document
- **Task:** SEIP-RESTART-001
- **Workspace:** SEI-perposal only
- **Author:** Orville Wright (ChatGPT operating in this project; task-local Implementer label)
- **Date:** 2026-12-21
- **Canonical SEI impact:** None. Canonical SEI remains read-only.
- **Owner adoption:** Not requested or implied.

## 1. Executive summary

The collaboration restart has an executable negative Memory Gate preflight, but no trusted agent identity or independently supplied task/role context. The canonical validator correctly rejects the event when `authenticated_agent_id` is absent.

The immediate blocker is not a missing string in the event JSON. It is the absence of a trusted source that can independently provide the expected identity, active task ID, and task-specific role to the validator.

This proposal defines a narrow **Trusted Gate Context Provider (TGCP)** boundary. It is an architecture proposal only. It does not claim that such a provider currently exists, that ChatGPT exposes a verifiable agent credential, or that a successful Memory Gate result is presently obtainable.

## 2. Source basis

The vendored validator is an exact Git-blob copy of `hei_core/memory_gate.py` from canonical SEI draft PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

At that source snapshot, `validate_memory_event()` accepts these expected values as caller-supplied parameters:

- `expected_agent_id`
- `expected_role`
- `expected_task_id`
- `expected_commit`
- `expected_tree_sha`

Its docstring explicitly requires the `expected_*` values to come from a trusted caller outside the event manifest. The event's `authenticated_agent_id` is only a claim; equality with the expected identity binds it to the caller's authenticated context, but does not authenticate that context by itself.

The validator checks consistency. It does not implement an identity provider, verify a signed identity token, resolve task assignment, or enforce application tool/action dispatch.

The current preflight supplies no identity and intentionally exercises the fail-closed path. That is correct negative-test behavior, not a Gate pass.

## 3. Problem statement

A Memory Gate event may contain internally consistent fields while still being untrustworthy if the process invoking the validator chooses both:

1. the event's claimed identity/task/role; and
2. the corresponding `expected_*` values.

If both sides are controlled by the same untrusted caller, equality is not authentication. The Gate's trust boundary therefore depends on an independently trusted caller that is not currently present in this collaboration environment.

The connected GitHub credential authenticates repository operations as the Owner's account. It is not an authenticated Orville agent credential, and it does not establish a separate Wilbur identity.

## 4. Security objective

Before any Gate-dependent engineering action is permitted, the validator must receive identity and task context from an authority that is independent of the event manifest and of the agent-controlled workspace.

The provider must bind all of the following into one task-scoped context:

- authenticated agent principal;
- active Task ID;
- role assigned to that principal for that Task ID;
- authoritative memory snapshot commit and tree;
- issuance and expiry times;
- intended audience / validator instance;
- unique assertion identifier or nonce.

A missing, invalid, expired, replayed, wrong-audience, or inconsistent context must fail closed.

## 5. Proposed trust boundary

### 5.1 Components

1. **Agent runtime / caller** — requests permission to perform a gated action. It may submit an event manifest but cannot choose trusted expected values.
2. **Identity authority** — authenticates the executing agent principal using a mechanism that is independent of repository write credentials and user-authored files.
3. **Task/role authority** — resolves the active task and role from an authoritative assignment record. It does not accept a role merely because it appears in the event manifest.
4. **Snapshot authority** — identifies the approved memory snapshot commit and tree from a trusted source or signed snapshot attestation.
5. **Trusted Gate Context Provider (TGCP)** — combines the authenticated principal, task assignment, snapshot authority and freshness metadata into a short-lived context.
6. **Gate adapter** — validates the provider's context and invokes the canonical validator with expected values. The event manifest remains untrusted input.
7. **Action enforcement point** — permits the specific gated action only after a VALID result, and records the result against the action. The validator alone is not an enforcement point.

### 5.2 Context contract

Conceptual fields:

| Field | Authority | Constraint |
|---|---|---|
| `agent_id` | Identity authority | Stable principal; not copied from event claim |
| `task_id` | Task authority | Active and not revoked |
| `role` | Task authority | Role assigned to this agent for this task |
| `commit_sha` | Snapshot authority | Exact immutable source commit |
| `tree_sha` | Snapshot authority | Exact validated snapshot tree |
| `issued_at`, `expires_at` | TGCP | Short-lived; timezone-aware |
| `audience` | TGCP / enforcement point | Bound to the intended Gate/action boundary |
| `assertion_id` | TGCP | Unique; replay detection at enforcement boundary |
| `signature` or authenticated channel | TGCP | Cryptographically or transport-authenticated to the verifier |

This table is a proposed interface, not a claim that the canonical validator currently accepts these fields. An adapter would verify the context and pass only the trusted expected values into the existing validator.

### 5.3 Separation of duties

- Agent code may construct the event manifest but cannot mint or modify the trusted context.
- The identity authority authenticates the principal; it does not assign arbitrary roles.
- The task authority assigns roles only for a named active task.
- The snapshot authority selects the source snapshot; the agent cannot substitute a different commit/tree.
- The Gate adapter rejects caller-supplied `expected_*` values unless they originate from the trusted provider.
- The action enforcement point denies the action if the provider or Gate is unavailable.

## 6. Architecture options

### Option A — Host-issued authenticated context (preferred if an actual trusted host exists)

The orchestration host authenticates the agent session and resolves task/role assignment. It passes a short-lived, audience-bound assertion to a Gate adapter over an authenticated channel. The adapter verifies the assertion, obtains the authoritative snapshot reference, and calls the canonical validator.

**Advantages:** identity and action enforcement can live at the same host boundary; fewer disconnected credentials; task revocation can be checked at action time.

**Risks:** requires an actual host that can distinguish agent principals from the Owner's account; no such host has been identified in the connected repositories or current session.

### Option B — Signed task-scoped assertion from a dedicated authority

A separate authority issues a short-lived signed assertion after authenticating the agent and checking its active assignment. The Gate adapter verifies signature, issuer, audience, expiry and replay state before calling the validator.

**Advantages:** clear separation from GitHub repository credentials; can support multiple execution hosts.

**Risks:** key lifecycle, revocation, replay storage, availability and authority governance must be designed. A signing key stored in the agent repository or exposed to the agent defeats the design.

### Option C — Local configuration or self-asserted JSON

An agent writes `agent_id`, task ID and role into a file or environment variable and supplies matching expected values.

**Disposition: REJECT.** This does not independently authenticate identity or role. It merely makes both sides of the comparison agree and defeats the intended trust boundary.

## 7. Required negative and positive tests

| ID | Test | Expected |
|---|---|---|
| TGCP-01 | No authenticated principal | DENY; no validator success |
| TGCP-02 | Event agent differs from authenticated principal | DENY |
| TGCP-03 | Agent has no active task assignment | DENY |
| TGCP-04 | Event task differs from authoritative active task | DENY |
| TGCP-05 | Event role differs from task authority | DENY |
| TGCP-06 | Role is valid in isolation but not assigned to this agent/task | DENY |
| TGCP-07 | Assertion expired or issued implausibly in future | DENY |
| TGCP-08 | Wrong audience / wrong action boundary | DENY |
| TGCP-09 | Replayed assertion ID | DENY |
| TGCP-10 | Snapshot commit/tree differs from trusted snapshot authority | DENY |
| TGCP-11 | Provider unavailable, timeout, malformed response or signature failure | DENY |
| TGCP-12 | Agent supplies its own expected values while provider is unavailable | DENY |
| TGCP-13 | Valid authenticated identity, active task/role and matching snapshot | Validator may return VALID |
| TGCP-14 | Role/task revoked between context issuance and action dispatch | DENY at enforcement point |
| TGCP-15 | Gate returns INVALID/STALE/UNAVAILABLE/INDETERMINATE | Action dispatch is blocked |
| TGCP-16 | Valid result is replayed for a different action/audience | DENY |

Positive test TGCP-13 must use a real test identity provider or cryptographically verifiable test authority. A fixture string hardcoded by the same caller is not sufficient.

## 8. Operational and privacy requirements

- Do not store private keys, bearer tokens or reusable agent credentials in SEI-perposal.
- Do not use the Owner's GitHub token as an agent identity.
- Do not expose one agent's credentials to another agent.
- Keep identity, task assignment and audit data minimal.
- Provide revocation and key-rotation procedures.
- Log the assertion ID, task ID, role, snapshot ID, Gate result and action decision; avoid logging secrets or unnecessary private conversation content.
- Fail closed on network/provider outages.
- A successful Gate result must be bound to one action and one task context; it is not a blanket authorization for future work.

## 9. Limits and unresolved questions

1. Does a real orchestration host exist that can authenticate Orville and Wilbur as distinct principals?
2. Can that host expose a task-specific role assignment to a Gate adapter without trusting agent-authored text?
3. What authoritative source owns task activation, cancellation and role reassignment?
4. Which service controls the memory snapshot commit/tree used by the task?
5. Where is the final action enforcement point? The current validator does not itself mediate tools or repository writes.
6. Can the host issue an assertion scoped to one action and revoke it before dispatch?
7. Is a separate Wilbur runtime available, or is Wilbur only a role label in a shared account?

These questions remain UNKNOWN until supported by a concrete host, protocol or provider.

## 10. Recommendation

Do not change the canonical validator to accept self-asserted identity fields. Do not generate a fabricated Orville or Wilbur ID. Do not use repository credentials as a substitute.

The next legitimate integration step is to identify the actual orchestration host and its authenticated principal interface. If no such interface exists, record the Gate as unavailable for agent actions and keep engineering work blocked. The proposal can be refined in SEI-perposal without touching canonical SEI.

## 11. Adoption and implementation status

- Technical review: Pending
- Independent Wilbur review: Pending; separate authenticated Wilbur session not established
- Owner decision: Pending
- Implementation: Not started
- Tests: Not run
- Canonical SEI changes: None
