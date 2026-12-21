# External Host and Shouter Protocol Reconciliation

- **Task workspace:** SEI-perposal
- **Task:** SEIP-RESTART-001
- **Date:** 2026-12-21
- **Status:** read-only source inventory and protocol verification
- **Canonical SEI:** no writes
- **Other repositories:** no writes

## 1. Finding

The connected repository inventory still contains no identified SEI application gateway or EventStore adapter. The adjacent Android repositories inspected have distinct UI/device responsibilities. This is a bounded repository-inventory result, not proof that no separate private or deployed host exists.

## 2. Current repository tree evidence

The following default-branch trees were retrieved through GitHub at these exact commits. All trees reported `truncated=false`.

| Repository | Main tree commit | Files in tree | Source-level conclusion |
|---|---|---:|---|
| `Shouter` | `0aa85d4306a6d90f83cf7aa82153c1320432b2b8` | 47 | Android Accessibility command watcher; no EventStore/Candidate integration identified |
| `oden-bridge-diagnostic` | `83ce2a388eddf4a9510b0466943226b931347cee` | 28 | Android device-side bridge/diagnostics and allowlisted action markers; no EventStore/Candidate integration identified |
| `odin-chat-bridge` | `65d7814efa0c58ee87861cc69c5159a9db3ae3a2` | 37 | User-triggered, user-reviewed text transfer and draft insertion; no EventStore/Candidate integration identified |
| `Hooker` | `4f577ca21e2ff292d72f7fedf854854a005434b3` | 16 | Read-only accessibility diagnostics; no EventStore/Candidate integration identified |
| `Shouter-the-second-` | `763a2675af93b2038675f731a73f43ea612091fb` | 31 | Android Shouter command parser/service; no SEI EventStore adapter identified |

The connected account's complete owner-repository listing returned nine repositories, including the above, SEI, SEI-perposal, and HEI-Implementer-Memory. No separately named Orville/Wilbur application runtime repository appeared in that listing. This only describes repositories visible to this connected account.

Code-search queries for `EventStore`, `get_candidate`, `ActorContext` and SEI integration returned no hits in the four adjacent repositories. Code search availability/indexing may limit negative search results; the no-host conclusion is therefore bounded to the inspected trees and files.

## 3. Specific source checks

### Odin Bridge Diagnostic

- README blob: `ddbdc033e23b6a7641b57ca2dbdfb8e896b5874f`.
- Accessibility service blob: `90a9221df7db8bd49e29d7a8f4199e61af1895c5`.
- The README describes a device-side bridge, restricted action markers, diagnostics, recovery and update handling. It explicitly warns that accessibility access is powerful and is not an authorization layer for SEI.
- The service inspects the ChatGPT accessibility tree for Odin/Hermes markers and operational state. No SEI EventStore or Candidate API call was identified in the inspected service.

### Odin Chat Bridge

- README and service were inspected at the current main tree above.
- The accessibility service is explicitly user-triggered for capture or draft insertion; it does not press Send.
- It is a text-transfer/UI workflow, not an SEI host or identity authority.

### Hooker

- README blob: `ef03eb60c439172d464ca8513dd985114c6416fc`.
- Accessibility service blob: `252405ca0140abf9ac06ec8baa9ba3522639a6ee`.
- The README and service describe a diagnostic-only, read-only accessibility tree capture. Functional message extraction, insertion, sending, HTTP communication and automated loops are not implemented in that diagnostic build.

### Shouter command protocol

The current `Shouter-the-second-` main source resolves the earlier grammar question:

- `docs/COMMAND_FORMAT.md`, blob `4a87600096cf465bcd0ef864677d397c8b9ef144`, specifies:
  - `//Shouter-ImDeactivating id=<UUIDv4>`
  - `//Shouter-NotifyButContinue id=<UUIDv4> (message)`
  - `//Shouter-NotifyOwner id=<UUIDv4> (message)`
- `src/backbone/command-parser.js`, blob `580714769f8ed1840920820e4df8afdbf8a5a816`, requires UUIDv4; it rejects a message suffix for `ImDeactivating` and requires a message for the two notification commands.
- `test/command-parser.test.js`, blob `157871cd314b94ba7ca33ff708058ebf0f540d28`, includes positive tests for all three commands and negative tests for an invalid UUID, missing notification message, and extra `ImDeactivating` suffix.
- Android Kotlin parser blob: `cbf041f724bf258edd6779c86ed2cfa31671d1b6`; it applies the same command/message distinction and UUIDv4 validation.

**Disposition for Shouter grammar:** ACCEPT the documented suffix-free `ImDeactivating` command format. The Owner-facing command used by this collaboration conforms to the current docs and parser. No Shouter code or protocol was changed. Test source was inspected; tests were not executed in this session.

## 4. Collaboration cross-check

Issue #7 remains the canonical dual-AI engineering assignment. Its text says no roles are assigned by the Owner or issue; the two agents are expected to self-organize, challenge one another, and agree on a bounded task. It also says no merge/deployment without Owner authorization.

The task record in SEI-perposal is a separate, local restart/preflight record. Its provisional Orville/Wilbur role labels must not be represented as a bilateral role agreement or as an authenticated task-role assertion for canonical Memory Gate. The shared connected GitHub account does not independently authenticate Wilbur.

A Wilbur-attributed Issue #7 comment (ID `7914618787`) reports a similar adjacent-repository inventory and explicitly limits its conclusion to the connected repositories inspected. That comment is useful as a challenge/input record, but its authorship is not independently authenticated by the shared account.

## 5. Remaining unknowns

1. Whether a separate private/deployed application host exists outside the connected repository inventory.
2. The actual runtime entry points used by ChatGPT and the other AI application to invoke SEI workflows.
3. Whether a trusted host wraps the raw EventStore and applies identity/task/role-scoped read authorization.
4. The authoritative Candidate assessment visibility policy.
5. The trusted identity provider and independently supplied task/role context required by Memory Gate.

## 6. Disposition and next step

- Adjacent repository tree inventory: inspected.
- EventStore adapter in inspected adjacent repositories: not identified.
- Production host exposure: UNKNOWN.
- Shouter command grammar: source/docs/tests are consistent; tests not run here.
- Memory Gate: BLOCKED.
- Implementation and canonical writes: NOT STARTED / NONE.
- Next useful evidence: Owner identifies the actual deployed application host/repository and its adapter entry point, if it exists. Otherwise continue to treat production exposure as unknown and keep engineering gated.
