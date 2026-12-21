# SHOUTER-T-002 requirement-to-artifact traceability — 2026-12-21

## 1. Purpose and evidence discipline

This is a proposal-side traceability register for the amended SHOUTER-T-002 core. It maps retained requirements to exact implementation artifacts, available tests/CI, review disposition and known limitations.

The controlling sources are the T-002 Task Record's append-only scope reconciliation and Amendment 2, the later Owner corrections recorded in the Shouter qualification register/task record, and exact-head PR metadata/CI evidence for PRs #11, #20 and #24.

Important precedence:
- The T-002 amendment's transfer/exclusion map controls scope: durable production pause belongs to TC-004; notification delivery to TC-003; Chrome and Android producers to TC-005/TC-006; composer insertion to TC-008; instrumentation infrastructure to TC-009.
- Amendment 2 removed response-completion and generation-finality proof as prerequisites.
- Later Owner corrections supersede earlier author/source/surface/message-ID/capture-classification gates: Shouter inspects the supplied conversation-content snapshot and applies the reserved parser grammar directly. Do not reintroduce author classification or a five-field provenance envelope as a product requirement.
- Current reserved syntax is exact standalone, column-zero `> //Shouter-`; nested blockquotes and fenced-code occurrences are ignored; multiple active commands are rejected as ambiguous; plain `//Shouter-`, inline and indented forms are inactive.
- A complete active command may occur anywhere in the supplied conversation text; prose may precede or follow it. No response-completion/finality gate.
- Current product effects: NotifyOwner attempts the exact notification payload then Master OFF until manual Owner ON; NotifyButContinue notifies and leaves Master ON; ImDeactivating requests exact insertion text `Wake up and read`; automatic submission is not approved.
- No general event/response/identity ledger, deduplication, tombstones, migrations, reservation transaction, reconciliation API, retention or capacity ceiling.

This register distinguishes:
- **Implemented/tested**: artifact and exact-head test evidence exists.
- **Review accepted**: only the review scope explicitly stated.
- **Self-review**: not independent review.
- **Not implemented / not verified**: no evidence in cited artifacts.
- **Transferred**: belongs to a separately gated downstream task, not T-002 acceptance.

## 2. Retained T-002 requirements

| ID | Retained requirement | Exact implementation reference | Test / CI evidence | Review disposition | Remaining limitation |
|---|---|---|---|---|---|
| R-01 | Parse only the exact reserved standalone column-zero `> //Shouter-` introducer; plain, inline and indented lookalikes inactive. | Shouter PR #20, head `fea2a0a79f4931d3b22389fb3929095111e86fe4`; parser files listed in PR body. | PR #20 exact-head run #454 / `50112409106`: `gradle testDebugUnitTest assembleDebug` SUCCESS. | AI A self-review passed for parser/typed-request increment only; not independent. | PR #20 remains draft/unmerged; no full-task acceptance. |
| R-02 | Recognize the three exact commands and map them to the exact local outcomes. | PR #20 exact head `fea2a0a79f4931d3b22389fb3929095111e86fe4`. | Exact-head JVM unit tests and debug APK build passed in run #454. PR body records exact mapping for all three commands. | Self-review only. | Notification is only a typed local request; no external delivery. ImDeactivating is only a local insertion request; no live composer insertion. |
| R-03 | Command may appear anywhere in supplied conversation text; preceding/following prose does not invalidate it. | PR #20 exact head. | PR #20 body records support for commands anywhere and regression coverage for reserved command precedence. Run #454 passed. | Self-review only. | No live app message-capture producer is included. |
| R-04 | Ignore nested blockquotes and fenced-code occurrences; active reserved single-prefix command after ordinary quoted text remains active. | PR #20 exact head; TC-010 harness delegates parser to same core parser in PR #24. | PR #20 parser/ingress regression coverage; PR #24 exact-head run #458 / `50114782001` passed JVM tests/build and its body records active-after-quote plus nested/fenced cases. | PR #20 self-review; PR #24 qualification-only self-review. Neither is independent. | PR #24 tests are qualification harness only, not production Android integration. |
| R-05 | Reject multiple active command lines as ambiguous. | PR #20 exact head. | PR #20 body records multiple-command rejection and regression coverage; run #454 passed. | Self-review only. | No separate independent review of final PR #20 head recorded. |
| R-06 | Reject unknown, malformed, empty/unbalanced notification payloads; preserve explicit rejection reason; ordinary text produces no command. | PR #20 exact head. | PR #20 body records unknown/malformed/unbalanced/empty rejection and `Rejected(reason)` versus `NoCommand`; run #454 passed. | Self-review only. | No fuzz/property test or independent adversarial review claimed here. |
| R-07 | Extract only the exact parenthesized notification body; do not normalize or invent payload text. | PR #20 exact head. | PR #20 body records parenthesized-body extraction; run #454 passed. | Self-review only. | Real notification transport and receipt belong to TC-003. |
| R-08 | Typed request for NotifyOwner expresses notification attempt followed by Master OFF, regardless of local post outcome; manual Owner ON is the only reactivation path. | PR #20 exact head records master-OFF-after-attempt intent. | Parser/typed-request JVM tests in run #454; no durable-state tests in PR #20. | Self-review only. | Production state/effect sequencing and persistence belong to TC-004 / separately gated control-shell work. Historical PR #13/#14 Resume/D2 behavior is superseded. |
| R-09 | Typed request for NotifyButContinue notifies while leaving Master ON; it does not clear an existing OFF state. | PR #20 exact head records keeps-master-enabled intent. | Parser/typed-request JVM tests in run #454; no durable-state integration in PR #20. | Self-review only. | Production effect ordering/state integration not demonstrated. |
| R-10 | ImDeactivating maps exactly to `Wake up and read`; insertion is not submission. | PR #20 exact head records exact payload. | Parser/typed-request JVM tests in run #454. | Self-review only. | Composer insertion belongs to TC-008. No live composer or automatic submission. |
| R-11 | No response-completion or generation-finality gate; command recognition is based on supplied conversation text and exact syntax. | PR #20 exact head explicitly states no completion/finality gate. | Exact-head tests/build run #454 passed. | Self-review only. | Does not prove a platform producer supplies the intended conversation snapshot; that is downstream integration. |
| R-12 | Platform-neutral ingress exposes separate GPT Web and ChatGPT Android adapter contracts; fake adapters exercise both paths through the same core ingress. | PR #11 exact head `1e2895c354856dfa6abe69d6bf71834cc6ba5b0c`; four changed files. | Exact-head workflow #344 / run `50079554691` SUCCESS for unit tests, debug APK assembly and artifact upload. | AI B independently ACCEPTED WITH LIMITATIONS for this narrow adapter-contract increment. | AI B specifically noted the parser at that PR #11 head used superseded bare-token syntax and did not enforce current prefix/payload grammar. Use PR #20 parser, not PR #11 parser, as current syntax authority. No live observers. |
| R-13 | No external side effects in T-002: local requests remain distinct from notification delivery, composer insertion, submission or verified receipt. | PR #20 typed-request boundary; PR #11 contracts/fakes only. | JVM tests/build as above; no external-effect integration test is claimed. | Narrow increment reviews only. | TC-003 owns notification delivery; TC-008 owns insertion; no delivery or submission proof. |

## 3. Downstream requirements deliberately not counted as T-002 gaps

| Downstream task | Transferred responsibility | Evidence/status boundary |
|---|---|---|
| TC-003 | Production Owner notification transport, permission/channel handling and transport outcomes. | PR #20 only emits a typed local request; no delivery. |
| TC-004 | Durable production Master/pause state, crash consistency and Owner-controlled manual reactivation. | PR #13/#14's old explicit Resume/D2 premise is superseded. PR #20's typed intent is not durable state implementation. |
| TC-005 | GPT Web / Chrome observation producer and Auto Follow integration. | PR #11 defines interface/fakes only. No live Chrome observer or app acceptance. |
| TC-006 | ChatGPT Android observation producer. | PR #11 defines interface/fakes only. No live AccessibilityService producer or device acceptance. |
| TC-007 | Android background/split-screen runtime behavior. | No production runtime evidence in PR #11/#20/#24. |
| TC-008 | Composer insertion and insertion outcomes. | PR #20 only creates local insertion request. No live composer mutation. |
| TC-009 | Instrumentation runner/dependencies and bounded emulator/device execution. | PR #11/#20/#24 CI is JVM unit tests plus debug APK assembly; no instrumentation acceptance. |
| TC-010 | Separate Android control-shell qualification candidate, including its own fake-port state/effect and migration qualification. | PR #24 exact-head run #458 passed qualification-harness JVM/build; TC-010 remains qualification-only, not promoted/assigned/started. |

## 4. Superseded requirements: explicit non-goals

The following original T01–T31 obligations must not be reported as missing T-002 work:
- ResponseFinished producer signals and generation-finality proof as command gates.
- Response/event/command ID persistence, deduplication, cross-participant identity isolation or replay prevention.
- SQLite ledger, reservation transaction, schema migration, tombstones, retention or reconciliation.
- 10,000-entry retention, 256-active-request ceiling or equivalent capacity subsystem.
- General response/event history or durable request ledger.
- Biometric Resume Shouter authentication flow.

The T-002 source amendment explicitly dispositions these vectors as SUPERSEDED or TRANSFERRED. The later Owner command-observation correction further supersedes earlier completion/finality requirements.

## 5. Exact PR evidence and status snapshot

| PR | Exact head | State | Exact-head verification | Review |
|---|---|---|---|---|
| Shouter #11 | `1e2895c354856dfa6abe69d6bf71834cc6ba5b0c` | OPEN / DRAFT / UNMERGED; mergeable true at latest metadata fetch | Run #344 / `50079554691` SUCCESS; unit tests + debug APK + artifact upload | AI B ACCEPTED WITH LIMITATIONS for narrow adapter-contract increment; parser syntax limitation explicitly recorded. |
| Shouter #20 | `fea2a0a79f4931d3b22389fb3929095111e86fe4` | OPEN / DRAFT / UNMERGED; mergeable true at latest metadata fetch | Run #454 / `50112409106` SUCCESS; JVM unit tests + debug APK | AI A SELF-REVIEW PASSED for parser/typed-request increment only; NOT independent. |
| Shouter #24 | `9c924cb3c4e847fcf08df4c61c9c5d89707eb9cf` | OPEN / DRAFT / UNMERGED; mergeable true at latest metadata fetch | Run #458 / `50114782001` SUCCESS; qualification harness JVM tests + debug APK | AI A SELF-REVIEW PASSED for qualification-only correction; NOT independent. TC-010 not promoted/assigned/started. |

PR status and exact-head CI values above were retrieved from repository records during this reconciliation. They are snapshots, not a live CI run. A successful JVM/build workflow is not proof of Android instrumentation, physical-device behavior or end-to-end app acceptance.

## 6. Review and authority caveats

- Owner-directed role consolidation assigns ChatGPT/AI A both Implementer and Reviewer roles for Shouter. Any current assessment by this assistant is SELF-REVIEW — NOT INDEPENDENT REVIEW.
- AI B's exact PR #11 review is independently recorded and accepted only the narrow adapter-contract increment with the syntax limitation stated above.
- Historical AI B acceptance of older task artifacts does not create a new independent review of PR #20 or #24.
- Do not infer a separate authenticated Wilbur runtime or review from same-account material.
- No merge, release, deployment, task promotion, downstream task-start or new authorization is implied by this traceability document.

## 7. Activity statement

- This document is proposal-only and confined to SEI-perposal.
- No tests/builds/device/emulator/live app actions were executed during this reconciliation.
- No writes were made to canonical SEI, Shouter, Odin or Notion.
- No Memory Gate pass is claimed for gated engineering.
