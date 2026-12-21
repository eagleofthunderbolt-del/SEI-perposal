# Independent exact-head review packet — SHOUTER-T-002 core

**Prepared:** 2026-12-22  
**Purpose:** Make a future independent review of the bounded T-002 parser/processor/ingress increment reproducible.  
**Status:** REVIEW PACKET ONLY — NOT A REVIEW, NOT ACCEPTANCE, NOT TASK CLOSURE.

## Immutable review target

- Repository: `eagleofthunderbolt-del/Shouter`
- Pull request: #20
- Exact commit to review: `fea2a0a79f4931d3b22389fb3929095111e86fe4`
- PR URL: https://github.com/eagleofthunderbolt-del/Shouter/pull/20
- Current PR state at packet preparation: OPEN / DRAFT / UNMERGED.
- Exact-head Core CI: workflow #454 / run `50112409106`, SUCCESS; reported command `gradle testDebugUnitTest assembleDebug`.
- CI scope: JVM unit tests and debug APK assembly only. Not Android instrumentation, live application integration, end-to-end acceptance or production release.

A reviewer must check out and review the exact SHA above. Reviewing the PR's moving head without recording the SHA is insufficient.

## Required review scope

Inspect the complete diff from the PR's base and, at minimum:

1. `ShouterCommandParser.kt`: grammar, block/quote/fence handling, malformed input, ambiguity handling and payload extraction.
2. `ShouterCommandProcessor.kt`: mapping from parse outcomes to typed local requests; no unintended external effects.
3. `ShouterCommandIngress.kt`: source adapter contract and fail-closed handling.
4. `ShouterCommandParserTest.kt` and all affected tests: positive, negative, boundary and regression coverage.
5. MainActivity/test harness changes: ensure harness behavior does not imply live platform integration.

## Controlling Owner semantics to verify

- Active reserved syntax is exact standalone, column-zero `> //Shouter-` command syntax.
- A valid command may occur anywhere in the supplied conversation-content snapshot; prose before or after is allowed.
- Do not require response-completion or generation-finality proof.
- Quoted/nested content and fenced code are inactive; multiple active command lines are ambiguous and rejected.
- `NotifyOwner` carries its exact parenthesized payload and requests Master OFF after the notification attempt.
- `NotifyButContinue` carries its exact payload and does not request Master OFF.
- `ImDeactivating` maps to the exact insertion text `Wake up and read`.
- This core increment must not send notifications, persist Master state, observe live Chrome/Android UI, mutate a composer, or submit/send content.

If the reviewer believes any of these semantics are contradicted by a later authoritative Owner record, identify that record and do not silently substitute an older contract.

## Required reviewer response

Return one disposition for this exact SHA:

- **ACCEPT** — no blocking defects within the stated T-002 increment; list limitations.
- **NEEDS-CHANGES** — identify each blocking defect, file/function, minimal reproduction and expected behavior.
- **REJECT** — explain why the increment cannot be accepted within the bounded task.

Also record:
- exact commit SHA actually reviewed;
- reviewer identity and the independent authentication basis available to the workflow;
- files and tests inspected;
- whether the reviewer ran tests independently, and exact commands/results;
- conflicts of interest or shared account/runtime/control boundary;
- explicit exclusions not reviewed.

A reviewer label or self-attributed comment is not, by itself, proof of an independent identity. If the same connected Owner account/runtime authors the review, classify it as same-principal review, not independent review.

## Historical review lineage — do not conflate heads

- AI B ACCEPTED WITH LIMITATIONS: `f87b6e53a344d26b4d10db499cf88cb9f0d8b071` only.
- AI B NEEDS-CHANGES: `eb9412d79116871ff3ac5bd122d787b4530d954c`.
- AI B NEEDS-CHANGES: `1a1efe4a69e6af92fe9756eb0eb04a57ad844066`.
- Final target `fea2a0a...`: AI A self-review only in the retrieved PR discussion; no AI B disposition for this exact SHA was found.

Earlier acceptance cannot be transferred to a later commit.

## T-002 boundary and closure

This packet concerns only the platform-neutral parser/processor/ingress core, adapter contracts/fakes and deterministic JVM tests. It does not absorb notification transport, durable Master state, live Chrome/Android producers, composer insertion, instrumentation or device acceptance; those belong to separately scoped workstreams.

A reviewer ACCEPT is necessary evidence but does not itself close SHOUTER-T-002. Task-level acceptance/closure must be recorded by the authoritative task workflow.

## Governance and activity status

- SEI-perposal is the only authorized write workspace for this collaboration.
- Canonical SEI remains read-only. Shouter, Odin, Hooker and Notion are not write targets.
- SEIP-RESTART-001 Memory Gate remains BLOCKED because independently trusted agent identity and task/role context are unavailable.
- This packet does not authorize implementation, test execution, PR comments, merge, release or task closure.
- No review request has been sent and no external message has been posted.
