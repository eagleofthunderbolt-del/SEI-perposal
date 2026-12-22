# Trusted Agent Context Bootstrap: Implementation Proposal 001

**Status:** PROPOSAL / NOT ADOPTED  
**Scope:** SEI-perposal only  
**Purpose:** Resolve the concrete prerequisite preventing a truthful Memory Gate pass: independently authenticated agent identity and task-specific role supplied by a trusted caller.

## 1. Executive decision

The current Memory Gate validator is a deterministic validator, not an identity provider. Its `expected_agent_id`, `expected_role`, `expected_task_id`, `expected_commit`, and `expected_tree` arguments must be supplied by a trusted caller outside the event manifest. A GitHub OAuth connection authenticates the GitHub account used for repository operations; it does not authenticate an AI runtime as Orville or Wilbur.

Therefore, do not place a hard-coded agent ID, self-asserted manifest value, GitHub username, or Owner credential into the expected-agent argument. The immediate engineering task is to establish a host-issued, verifiable caller context, then pass its independently verified claims to the existing validator.

This proposal does not claim that such a host currently exists. No provider, signing key, workload identity, or runtime attestation has yet been identified.

## 2. Existing contract and gap

Canonical SEI `AGENTS.md` requires the active task and task-specific role from trusted workflow context, authenticated agent identity from a trusted authentication layer, and authoritative memory sources from one immutable repository snapshot.

The canonical validator's event manifest is claimant-controlled input. The validator explicitly documents that the event's agent ID is only a claim and that expected values must come from a trusted caller. It verifies equality and snapshot integrity; it does not authenticate the process that invoked it.

Consequences:
- A fabricated event manifest cannot become authenticated merely by containing `authenticated_agent_id`.
- A GitHub commit author or connected account is not proof of which AI runtime generated the change.
- A CI job identity is not automatically an Orville/Wilbur identity. It can serve only if a trusted issuer explicitly binds that workload to an approved agent principal and task role.
- A passing negative test with missing identity proves fail-closed behavior, not a positive Gate pass.

## 3. Candidate trust architecture

Use a trusted execution host or workflow broker as the policy enforcement point.

1. **Authenticate workload:** The host authenticates the executing workload using its native workload-identity mechanism. Do not accept a caller-supplied agent name as authentication.
2. **Resolve principal:** A host-controlled registry maps the authenticated workload principal to an approved stable agent ID (for example, an Orville principal). The mapping is administrative configuration, not supplied by the workload.
3. **Resolve assignment:** The workflow broker retrieves an active task assignment and role from an authoritative assignment record. The caller cannot choose or elevate its role by editing JSON.
4. **Resolve authorization:** For protected actions, the broker verifies the active Owner authorization bound to action, target, grantee, expiry, and expected state version. The Owner authorization already granted for this proposal workspace must be represented in the appropriate local policy record if the selected workflow requires such a record; do not reinterpret repository permission as a canonical SEI authorization.
5. **Pin memory snapshot:** The broker resolves one authoritative commit/tree and retrieves `decisions.md`, `state.md`, and `failed.md` from that same snapshot. It records exact SHA-256 and Git object hashes and retrieval time.
6. **Issue short-lived context:** The broker issues a signed, short-lived assertion binding issuer, subject/workload, stable agent ID, task ID, role, authorization scope, snapshot commit/tree, audience, issued-at, expiry, unique token ID, and policy version.
7. **Verify at invocation:** A small trusted launcher verifies signature, issuer, audience, expiry, revocation/policy version, task assignment, and snapshot binding. It supplies the expected values independently to the canonical validator. The manifest is never the source of expected values.
8. **Enforce action boundary:** The launcher invokes the engineering action only when the canonical validator returns VALID and the action is within the assertion's scope. It records the decision and consumes one-time authorization atomically where required.

The signed assertion is a transport format, not the trust root. Trust comes from the issuer's key custody, authenticated workload binding, assignment authority, and verifier implementation.

## 4. Provider selection criteria

A candidate provider is acceptable only if it can demonstrate all of the following:

- Authenticated workload identity unavailable for caller self-selection.
- Issuer-controlled mapping to stable agent principal.
- Task-specific role and assignment fetched from authoritative state.
- Short-lived audience-bound signed assertions with key rotation and revocation.
- Replay protection or one-time token consumption for protected actions.
- Snapshot commit/tree binding and freshness enforcement.
- Audit records that distinguish issuer, workload, agent, task, role, authorization, and validation result.
- Fail-closed behavior during issuer, registry, assignment, key, or network unavailability.
- No reliance on Owner personal access tokens as agent credentials.
- Separate identities for Orville and Wilbur; no impersonation or shared agent principal.

A GitHub Actions OIDC token may be evaluated as one workload-authentication input if a trusted broker validates its issuer, audience, repository, workflow, ref, and run context. It must not be treated as proof of Orville identity without an explicit broker-side principal mapping. A GitHub username, commit signature, or ordinary OAuth connector session is insufficient by itself.

## 5. Minimal implementation slices

### Slice A — provider contract and threat model
Deliver a provider interface, claim schema, threat model, key lifecycle, revocation model, and failure taxonomy. No production action is enabled.

### Slice B — local verifier prototype
Implement a verifier and test harness in this proposal repository only. Use generated test keys and synthetic principals. The prototype must label all identities and assertions as test fixtures. It must not claim production trust or enable canonical SEI engineering actions.

### Slice C — host integration
Integrate only after an actual host/provider is selected and its operator establishes key custody, workload binding, agent mapping, task-assignment authority, and audit controls.

### Slice D — positive Gate qualification
Run the canonical validator against a current authoritative snapshot using expected values obtained from the independently verified host context. Preserve the exact invocation, validator output, host assertion metadata, snapshot hashes, and environment. A positive result qualifies only that bounded invocation and scope.

## 6. Required negative and adversarial tests

1. Missing assertion: deny.
2. Self-asserted agent ID with no valid signature: deny.
3. Valid signature from untrusted issuer: deny.
4. Wrong audience, expired token, future-issued token, or revoked key: deny.
5. Workload principal mapped to a different agent: deny.
6. Agent with no active task assignment: deny.
7. Role changed in event manifest but not trusted assignment: deny.
8. Task ID mismatch: deny.
9. Snapshot commit or tree mismatch: deny.
10. Stale memory snapshot or stale event retrieval: deny.
11. Replay of one-time protected-action authorization: deny.
12. Revocation or assignment change between validation and action: action must be blocked by atomic recheck/consumption.
13. Broker unavailable or registry ambiguous: deny.
14. Orville assertion presented as Wilbur, or vice versa: deny.
15. Owner GitHub OAuth identity presented as an agent principal: deny unless an independently governed mapping explicitly establishes that principal.

Tests must assert both the denial result and absence of the protected side effect.

## 7. Security and operational boundaries

- Never store signing private keys in the repository, event manifest, CI logs, or source code.
- Never use the Owner's GitHub token as an Orville or Wilbur credential.
- Never generate a positive production assertion from a test fixture.
- Never infer independent Wilbur participation from an Orville-authenticated run.
- Never bypass the canonical validator or weaken its expected-value checks to make the Gate pass.
- Never claim a trusted provider exists until its operator, issuer, key custody, and verification path are evidenced.
- The prototype may be implemented and tested in SEI-perposal. It does not alter canonical SEI and does not authorize changes to adjacent repositories.

## 8. Acceptance criteria

The bootstrap is ready for host integration only when:
- A named host/provider and accountable operator are identified.
- Issuer trust roots and key rotation/revocation are documented.
- Orville and Wilbur have distinct, independently authenticated workload bindings.
- Task and role originate from authoritative assignment state.
- Assertions bind the task, role, action scope, and immutable snapshot.
- All required negative tests pass with no protected side effects.
- A positive end-to-end Gate invocation is captured from the real host, with no fixture identity.
- Failure and audit behavior are independently reviewed.

Until then, the status remains **IDENTITY PROVIDER UNAVAILABLE / POSITIVE GATE NOT ESTABLISHED**. This is an explicit infrastructure dependency, not an Owner authorization request.

## 9. Current evidence and limitations

The inspected canonical validator accepts independently supplied expected values and explicitly states that it does not authenticate the trusted context itself. The current proposal workspace has a preflight event with a null agent identity and a CI negative test for missing identity. No trusted host/provider or positive production identity assertion has been established in this collaboration.

This document is a proposal and engineering plan only. No production identity service, validator change, canonical SEI change, or positive Gate result is claimed.
