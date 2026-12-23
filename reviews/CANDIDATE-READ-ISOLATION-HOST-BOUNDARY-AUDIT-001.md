# Candidate Read Isolation: Host Boundary Audit 001

- **Status:** STATIC SOURCE AUDIT; preparatory evidence only
- **Reference repository:** `eagleofthunderbolt-del/SEI`
- **Reference commit:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- **Root tree:** `4389b30729f371406b25a43efa4f714a6ca567db`
- **Scope:** Determine whether the inspected repository contains the application host boundary needed to establish production Candidate assessment read isolation.
- **Authorization:** No canonical changes, implementation, Candidate promotion, or Phase 2 restart authorized.

## 1. Executive finding

The inspected canonical repository contains a single-host SQLite reference EventStore, library/CLI validation, and simulated-agent integration/smoke tests. Its README and implementation contract explicitly state that actual AI application response/action entry points are not integrated and that identity verification is supplied by an external host.

Therefore:
- The unscoped Candidate aggregate getter is confirmed in the reference EventStore.
- The inspected tests do not establish denial of unauthorized aggregate reads.
- The repository snapshot does not contain the production host gateway or actual AI application entry points needed to prove whether an untrusted agent can reach that getter.
- Production exposure and exploitability remain UNRESOLVED, not confirmed.

## 2. Repository inventory evidence

The canonical commit's root tree was fetched through GitHub Git Data API and recursively enumerated. It contains 30 tracked blobs:

```text
.github/workflows/hei-ci.yml
AGENTS.md
MVP.md
README.md
REPOSITORY-TRANSFER.md
STATUS.md
decisions.md
docs/BRANCH-RECONCILIATION-PLAN.md
docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md
failed.md
hei_contracts.py
hei_core/__init__.py
hei_core/cli.py
hei_core/diagnostics.py
hei_core/event_store.py
hei_core/memory_gate.py
hei_core/review_packet.py
memory-header.json
pyproject.toml
scripts/validate_memory_fixture.py
state.md
tests/test_contracts.py
tests/test_diagnostics.py
tests/test_event_store.py
tests/test_memory_gate.py
tests/test_memory_gate_event_contract.py
tests/test_operational_smoke.py
tests/test_review_packet.py
tests/test_schema_init.py
tests/test_workflow_integration.py
validate_memory_gate.py
```

No separately identifiable application host, agent gateway, runtime adapter, API server, or production authentication provider appears in this tracked-file inventory. This is a bounded statement about this commit's tracked tree, not about external repositories, deployment configuration, untracked systems, or infrastructure outside this repository.

## 3. Source evidence

### 3.1 EventStore trust boundary

File: `hei_core/event_store.py`

Blob: `1852868f123344449c6d95c0e8646181f022d183`

- Module docstring describes a single-host SQLite reference and disclaims being an application authentication system.
- `ActorContext` is described as opaque credential/session context supplied by the host application.
- Constructor requires injected `identity_verifier` and `agent_pair_resolver`.
- Actor-aware assessment mutations authenticate and check Candidate-pair membership.
- `get_candidate(candidate_id)` accepts no actor context and returns the Candidate aggregate, including `assessments` and `priority_assessments`.

### 3.2 Test boundary

File: `tests/test_event_store.py`

Blob: `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`

- Harness defines an intruder principal.
- Assessment mutation tests reject an intruder's write.
- The inspected test does not attempt an intruder aggregate read.
- Harness helper `qualify()` calls `get_candidate()` without actor context.

File: `tests/test_workflow_integration.py`

Blob: `0df8956bf9c922f5418b841833190cfd068769e0`

- Integration test constructs EventStore directly.
- It injects a test identity-verifier lambda and fixed pair resolver.
- It invokes EventStore methods in-process.
- It does not demonstrate a separately deployed host/API authorization gateway.

File: `tests/test_operational_smoke.py`

Blob: `ab8dab84bba851f93fd0e7fbf0a587cf2efd4540`

- Smoke test uses simulated credentials and an in-process EventStore.
- It exercises a two-agent reference workflow.
- It does not integrate either actual AI application's response-generation or tool/action entry point.

### 3.3 Explicit project documentation

File: `README.md`

Blob: `e692add43ebf6e8e1f4257e6f437303644fb7fd5`

The README states:
- A passing unit-test suite is not evidence of live application integration.
- Neither AI application's actual response-generation or tool/action entry point is integrated.
- The Gate is a library/CLI validator, not yet an enforced application gateway.
- The simulated-agent smoke suite does not demonstrate a real end-to-end two-agent application task.
- The EventStore identity verifier and Stage 1/Stage 2 callbacks are host-supplied integration seams.

File: `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`

Blob: `6f95d056ce3a9d578389015b40a1c38c803d858a`

The contract states:
- Identity must be authenticated from a trusted application credential/session.
- The identity verifier is an integration interface, not a production authentication provider.
- Actual AI application response/action integration and real two-agent operation remain unproven.
- Both actual application entry points must invoke the Memory Gate; CLI/CI validation alone is not operational integration.

## 4. Evidence classification

| Proposition | Classification |
|---|---|
| Candidate aggregate getter is unscoped in reference EventStore | CONFIRMED |
| Assessment mutation methods have injected identity and pair checks | CONFIRMED in inspected methods |
| Inspected test suite tests unauthorized mutation | CONFIRMED |
| Inspected test suite tests unauthorized aggregate retrieval | NOT IDENTIFIED |
| EventStore is production authentication provider | EXPLICITLY DISCLAIMED |
| Production host gateway exists in this repository snapshot | NOT FOUND in complete tracked-file inventory |
| Actual AI response/action entry points are integrated in this snapshot | DOCUMENTED AS NOT INTEGRATED |
| External deployment may expose raw getter | UNRESOLVED |
| Production exploitability | NOT ESTABLISHED |

## 5. Required external evidence to close the question

A production read-isolation conclusion requires evidence from the actual host/application integration, not inference from this reference repository.

Required items:
1. Identify the exact host repository, deployed service, and commit/version for each actual AI application's response/action entry point.
2. Identify every call path from authenticated request to Candidate aggregate retrieval.
3. Establish whether raw EventStore access is reachable by ordinary agent code or only by trusted host code.
4. Identify the production identity provider and prove how authenticated principal identity reaches the host; do not treat caller-supplied strings as authentication.
5. Identify the production Candidate-pair resolver and its authoritative source/version.
6. Enumerate response projections, logs, traces, error payloads, caches, and tool outputs that may carry assessment fields.
7. Obtain an Owner-approved visibility policy before deciding which fields should be hidden or released.
8. After workflow authorization, run negative tests against the actual host boundary using unauthorized, missing, stale, wrong-pair, and revoked identities.

No production credentials, private data, or external service access were used in this audit.

## 6. Disposition

This audit supports a precise next action: request the authoritative host/application integration locations and version identifiers, then perform a read-only call-graph review against those exact sources.

Until those sources are identified:
- do not claim production exposure;
- do not claim production isolation;
- do not implement a speculative facade in the reference repository;
- do not change canonical SEI;
- do not promote the Candidate or unpause Phase 2.

This artifact is a static repository-boundary audit only. It is not an independent review, test report, Owner decision, or implementation authorization.
