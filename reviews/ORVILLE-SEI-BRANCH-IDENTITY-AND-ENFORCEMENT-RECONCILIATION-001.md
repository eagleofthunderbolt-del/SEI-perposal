# ORVILLE — SEI branch-level workflow identity and enforcement reconciliation

**Date:** 2026-12-22  
**Workspace:** SEI-perposal only  
**Classification:** Read-only source reconciliation; no engineering execution  
**Canonical SEI boundary:** Strictly read-only

## 1. Scope and exact refs

Compared the canonical SEI default branch `main` (observed commit `e8d858dba2fa399dd68f009e06d682d034995aa0`) with these connected branches:

- `implementation/hei-technical-foundation`
- `mvp/initial-memory-gate`
- `test/hei-operational-smoke`
- `reconciliation/workflow-v0.3`
- `reconciliation/sei-workflow-identity`

All five comparisons reported `diverged` with `main` one commit ahead. The respective branches were 15, 13, 73, 82 and 94 commits ahead. The comparisons show these implementation artifacts are branch-local additions, not content present on current default `main`. This is a repository snapshot, not proof that no external deployment exists.

The detailed source inspection below used `reconciliation/sei-workflow-identity` and the following fetched blob identities:

- `AGENTS.md`: `9cfa08705b36299f8d38784dd670ed78fd6e0b48`
- `PROJECT-IDENTITY.md`: `3f60451486a68ade35c6efcf489af83b0bb56bf0`
- `README.md`: `3d2f36ddf54a4c7734a62422c89a3b697cabb340`
- `STATUS.md`: `0cce250b52cc2fb40afa0863eb0cea0da7994f7a`
- `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`: fetched from the same branch
- `.github/workflows/hei-ci.yml`: `804a7dbbc26cd062d146f0487f82df9e55707ab2`
- `memory-header.json`: `821e5cd037049511ec77da2351f5e2fb50d5cb78`
- `hei_core/memory_gate.py`: `e9fdaa8d462ee222c869f475c23b39f5d7085aa9`
- `hei_core/event_store.py`: `1852868f123344449c6d95c0e8646181f022d183`
- `scripts/validate_memory_fixture.py`: `a339b51cae49dee5c79fccb38f2563de2e697bc5`
- `tests/test_memory_gate_event_contract.py`: `bdfaec114800cd7a64c6ebb4159b90b6ec5a3333`

## 2. Source-grounded findings

### F-BRANCH-01 — Supporting workflow code is not the workflow runtime

The branch's `PROJECT-IDENTITY.md` and `README.md` explicitly define SEI as a workflow and the repository as a supporting workspace for documentation and experimental/reference code. They explicitly warn that CI success does not establish that the AI applications follow SEI or that a real two-agent workflow cycle succeeded.

**Disposition:** Confirmed by branch documentation. Do not describe the repository's Python package as the SEI runtime.

### F-BRANCH-02 — Memory Gate is a validator interface, not an authenticated identity provider

`AGENTS.md` states that trusted identity, role, task, commit and tree values must be supplied independently by the calling application/workflow. The CLI exposes these as required command-line arguments. The validator compares the event's identity/role/task fields to the caller-supplied expected values; it does not itself authenticate the caller or resolve an authoritative task assignment.

The event-contract tests demonstrate mismatch rejection when the expected identity/role/task differs. They do not demonstrate that those expected values came from a trusted authentication or assignment service.

**Disposition:** Validator consistency checks exist. Identity authentication and task-role resolution remain external integration obligations.

### F-BRANCH-03 — CI fixture supplies its own identity expectation

`scripts/validate_memory_fixture.py` constructs an event with `authenticated_agent_id = "ci-fixture-agent"` and invokes the CLI with `--expected-agent-id "ci-fixture-agent"`. The same fixture provides the role and task ID that are passed as expected values. The workflow runs this fixture validator in CI.

This proves that the fixture can be constructed and that the validator accepts matching values. It does **not** prove independent authentication: the event identity and expected identity are both supplied by the same test script. Similarly, the expected commit is read from the checked-out `HEAD`, and the expected tree is reconstructed from the same local snapshot files. This is useful structural/consistency validation, not trusted host provenance.

This is not a defect in the validator's stated contract; the script is explicitly a fixture validator. The risk is overstating its CI result as proof of authenticated identity or production Memory Gate enforcement.

**Disposition:** CI fixture is not an authentication test and not a production Gate integration test.

### F-BRANCH-04 — EventStore depends on host-provided callbacks

The inspected `event_store.py` constructor requires an injected identity verifier and pair resolver. Eligibility, priority, Stage 1 access and Stage 2 context checks are also injected callbacks. Its module documentation describes it as a single-host SQLite reference, not a distributed authority or application authentication system.

The source makes the host integration seam explicit. The inspected branch does not identify a production callback provider, credential issuer, shared transactional service or actual GPT Web / ChatGPT Android interception adapter.

**Disposition:** Reference-store contracts exist; production host bindings remain unverified.

### F-BRANCH-05 — Contract names interception points but does not implement them

The workflow implementation contract specifies inbound dispatch and outbound release boundaries around each target AI application, and requires a host-side adapter or wrapper/gateway to invoke the Gate before context/tool dispatch and response/action release. It also says the exact framework callback cannot be named until runtime surfaces are selected.

The same document describes these as implementation targets and says the CLI/CI alone is not operational integration. The inspected repository does not provide evidence that either selected application is currently intercepted at those points.

**Disposition:** The target boundary is specified at a conceptual level; actual application-level enforcement remains UNKNOWN.

## 3. Architecture status matrix

| Layer | Evidence found | What remains unproven |
|---|---|---|
| SEI workflow | Owner-confirmed workflow identity and protocol documentation | Operational conformance by participants |
| Repository reference code | Gate validator, EventStore, tests and CLI on non-default branches | Production deployment or adoption |
| CI | Fixture validation and branch-local test workflow | Independent principal authentication or live application enforcement |
| Identity | Callback/expected-value interfaces | Trusted identity issuer and authenticated runtime principal |
| Task/role | Validator compares expected values; contract requires trusted assignment | Authoritative assignment resolver |
| Application adapters | Contract describes inbound/outbound interception points | GPT Web and ChatGPT Android runtime hooks/wrappers |
| Enforcement | Fail-closed behavior specified at interface level | A gateway that actually blocks release/dispatch |
| Shared workflow state | Single-host SQLite reference | Trusted distributed/transactional service |
| External deployment | Not present in inspected connected repository evidence | Whether private/deployed infrastructure exists elsewhere |

## 4. Corrected conclusions

1. The earlier conclusion that no runtime was identified remains accurate only in the bounded sense: no production AI application runtime/enforcement host was identified in the connected repository evidence.
2. The repository does contain substantial experimental/reference workflow implementation on divergent branches. It would be inaccurate to say there is no implementation code.
3. The Gate validator is designed to consume trusted expected values, but the CI fixture does not independently supply them. Its passing result must not be presented as proof of authentication.
4. The architecture contract identifies the desired inbound/outbound enforcement boundary. The missing evidence is the concrete runtime binding and demonstrated denial at those boundaries.
5. External/private deployment remains UNKNOWN, not disproven.

## 5. Next evidence needed

Stop designing new generic provider interfaces. The next investigation should be evidence-led and require identification of:

- the actual host/runtime for GPT Web and ChatGPT Android integration;
- the trusted principal source and how it binds the running application instance;
- the authoritative task/role assignment source;
- the exact inbound and outbound interception hooks;
- the code path that blocks an action on missing/invalid/stale Gate context;
- a runtime denial test proving that the protected action does not execute;
- an independent evidence path that records the actual principal, task, role, artifact and decision.

Until those items are evidenced, classify application enforcement as **NOT DEMONSTRATED** and the Memory Gate as **BLOCKED for gated engineering**.

## 6. Activity and authority statement

- This is static repository/source reconciliation only.
- No tests, builds, deployments, device actions, live app interactions or external messages were performed.
- No canonical SEI files or branches were modified.
- No Shouter, Odin, Hooker or Notion writes were performed.
- No Memory Gate pass, trusted identity, independent Wilbur review, implementation authorization, merge or release is claimed.
- The report is proposal-side evidence in SEI-perposal and does not amend canonical SEI policy.
