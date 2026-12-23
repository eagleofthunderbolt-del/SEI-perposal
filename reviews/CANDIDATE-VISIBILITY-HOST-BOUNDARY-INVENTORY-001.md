# Candidate Visibility: Host-Boundary Inventory 001

- **Record ID:** CANDIDATE-VISIBILITY-HOST-BOUNDARY-INVENTORY-001
- **Status:** PREPARATORY STATIC INVENTORY
- **Reference repository:** `eagleofthunderbolt-del/SEI`
- **Exact reference commit:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- **Reference root tree:** `4389b30729f371406b25a43efa4f714a6ca567db`
- **Canonical repository policy:** read-only; no changes made
- **Proposal destination:** `eagleofthunderbolt-del/SEI-perposal`
- **Related record:** `reviews/CANDIDATE-ASSESSMENT-VISIBILITY-DECISION-RECORD-001.md`
- **Authorization:** No implementation, tests, Candidate promotion, or policy adoption authorized by this report.

## 1. Question

Does the inspected canonical repository contain an application, service, API, CLI, adapter, or runtime entry point that exposes Candidate aggregate reads or assessment mutation responses to an AI agent?

## 2. Method and scope

Read-only inspection of the complete recursive Git tree at the exact reference commit, followed by targeted reads of:
- `README.md`
- `pyproject.toml`
- `hei_core/__init__.py`
- `hei_core/cli.py`
- `hei_core/event_store.py`
- `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`
- `.github/workflows/hei-ci.yml`
- Relevant Candidate tests in `tests/test_event_store.py`

The recursive tree response reported `truncated: false`. The tree contains the package `hei_core`, documentation, scripts, tests, and one CI workflow. It contains no directory or file identifiable as an application server, HTTP API, agent gateway, deployment/runtime adapter, or service host.

This is an inventory of one repository snapshot, not an exhaustive search of external application repositories, deployed systems, or infrastructure.

## 3. Inventory findings

### 3.1 Repository-level product boundary

The canonical README states that HEI is a methodology/governance framework rather than an app or runtime, and that this repository supplies supporting infrastructure for two existing AI applications. It explicitly states that neither AI application's actual response-generation or tool/action entry point is integrated.

The README also describes `hei_core.event_store` as a single-host SQLite reference store, not a distributed coordination authority or live AI runtime. It describes the identity verifier as an injected host boundary.

### 3.2 Package and executable entry points

- `hei_core/__init__.py` contains only the package docstring and version.
- `pyproject.toml` registers one console script: `hei = hei_core.cli:main`.
- `hei_core/cli.py` defines one subcommand, `validate-memory`, which invokes the Memory Gate validator. It does not construct an EventStore or expose Candidate retrieval/assessment operations.
- The inspected CI workflow installs the package, runs pytest, and validates the committed Memory Gate fixture. It does not start or deploy an agent-facing service.

No EventStore application adapter or agent-facing CLI route was identified in the complete tree.

### 3.3 EventStore trust boundary

In `hei_core/event_store.py`:
- The module docstring calls the module a single-host SQLite reference, not an application authentication system.
- `ActorContext` is documented as opaque credential/session context supplied by the host application.
- `EventStore.__init__` requires an injected identity verifier and agent-pair resolver.
- The inspected mutation methods `assess_candidate()`, `add_candidate_evidence()`, and `record_priority_assessment()` authenticate the actor, require an AGENT principal, check recorded Candidate-pair membership, enforce state guards, write records, and then return `self.get_candidate(candidate_id)`.
- `get_candidate(candidate_id)` accepts no actor context and returns the aggregate, including assessment and priority-assessment rows.

This confirms a raw unscoped aggregate retrieval method and aggregate-returning mutation responses in the reference store. It does not show that an external caller can reach the raw method.

### 3.4 Tests and coverage boundary

The inspected Candidate test harness includes an `intruder` principal and verifies that the intruder cannot submit a Candidate assessment. The inspected test does not attempt to retrieve the aggregate as the intruder. The test harness also calls `get_candidate()` without actor context for ordinary test setup and assertions.

Therefore:
- Unauthorized assessment mutation is covered by the inspected test.
- Unauthorized aggregate retrieval is not covered by the inspected test.
- No end-to-end host/API route test can be identified in this repository snapshot because no such host/API route is present in the tree.

## 4. Evidence classification

| Question | Finding |
|---|---|
| Does the inspected tree contain an application service/API/agent gateway? | NOT IDENTIFIED |
| Does the inspected tree contain an EventStore-facing CLI command? | NO |
| Does the registered CLI expose only Memory Gate validation? | YES |
| Is the EventStore documented as the application authentication system? | NO |
| Is the host expected to supply trusted identity context? | YES |
| Is `get_candidate()` actor-scoped? | NO |
| Do the inspected assessment mutation methods return the full aggregate? | YES |
| Does the inspected Candidate test reject unauthorized aggregate reads? | NO SUCH TEST IDENTIFIED |
| Is an external host's call graph available in this repository? | NO |
| Is production reachability or exploitability established? | NO |

## 5. Conclusions

The in-repository host-boundary investigation is complete for the exact inspected tree: the repository contains a reference store and a Memory Gate CLI, but no identifiable live AI application gateway or service that exposes EventStore operations.

The security concern remains a **reference-store/API design concern**, not a demonstrated production vulnerability. The raw aggregate getter is unscoped, and mutation methods return its aggregate. Whether this is safe depends on the actual external host's routing, object ownership, serialization, and access controls, which are outside this repository snapshot.

The canonical README's explicit non-integration statement is stronger evidence than merely failing to find a route by name. Even so, it only describes the repository's declared integration status at this commit; it does not prove the state of external applications or deployed infrastructure.

## 6. Required next evidence

Before any implementation decision:
1. Identify the two actual AI application repositories and their deployed/runtime entry points.
2. Inspect the host call graph from authenticated request/session to EventStore construction and all Candidate read/mutation calls.
3. Enumerate every serializer, response projection, log, error, and cache path that could expose assessment fields.
4. Verify that raw EventStore access is not available to ordinary agent-facing callers, or document the exact paths where it is.
5. After an Owner visibility policy is adopted, test every reachable route against the approved field-visibility matrix, including wrong-pair, revoked identity, stale version, concurrent submission/read/release, and retry cases.

These are evidence requirements, not authorization to access or modify external systems.

## 7. Governance and non-claims

- No canonical SEI files were modified.
- No tests were executed in this investigation.
- No production service, application repository, or deployed environment was inspected.
- No exploit, data disclosure, or production reachability is claimed.
- No confidentiality policy was selected or adopted.
- The related visibility decision record remains UNRESOLVED.
- No implementation or Candidate promotion is authorized.
- Phase 2 remains PAUSED.
- Any prior claim that the in-repository host-boundary investigation was pending can now be narrowed: the inspected canonical tree has been inventoried; external host identification remains pending.
