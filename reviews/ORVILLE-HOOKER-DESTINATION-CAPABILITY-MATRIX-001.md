# Hooker Destination Capability Matrix 001

**Status:** Proposal-only external capability research and source-bounded integration inventory  
**Date:** 2026-12-22  
**Hooker source baseline:** PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Scope:** The two destination surfaces named by that exact Hooker source snapshot. No implementation, tests, builds, device experiments, account access, or live sends.

## 1. Executive conclusion

The inspected Hooker PR #18 snapshot identifies exactly two integration roles:

1. ChatGPT Android app, package `com.openai.chatgpt`.
2. Agogo Browser, package `agogo.browser`, used as a browser surface. The composer policy models web identity as origin + browser package + tab context. The policy itself is generic and does not hard-code an origin. A test fixture uses `https://chatgpt.com`.

The public official OpenAI developer interface found in this research is the OpenAI API, including the Responses API and Conversations API. These are application/developer APIs for building an application-owned assistant experience. They do not establish a supported way to inject a message into an already-open ChatGPT consumer-app conversation or an existing ChatGPT web tab, nor do they provide a receipt for a UI action performed by Hooker in those consumer surfaces.

The ChatGPT Apps SDK/MCP integration direction is the reverse boundary: it allows ChatGPT to connect to external tools/data. It is not a documented API for a third-party Android app to append a user message to an arbitrary ChatGPT consumer conversation.

**Current capability conclusion:** no qualifying official receipt source has been identified for either Hooker destination surface. UI automation remains local dispatch evidence only. Preserve UNKNOWN after uncertain submission.

## 2. Source inventory

At the exact Hooker PR #18 source head:

- `AndroidManifest.xml` declares package visibility for `agogo.browser` and `com.openai.chatgpt`.
- `TargetAppClassifier.kt` maps those package names to `AGOGO_BROWSER` and `CHATGPT_ANDROID` roles. It requires package and launcher-label agreement.
- `ChatGptComposerPolicy.kt` defines `AndroidApp(packageName)` and `WebApp(origin, browserPackage, tabContext)`. It explicitly says browser package alone is never a web identity.
- The policy requires matching integration identity, visible/editable/focusable composer, expected structural context, and plausible geometry. Placeholder text is supporting evidence only.
- The web composer test fixture uses `https://chatgpt.com`, but this is a test fixture, not proof that every Agogo Browser session is bound to that origin.

Source blob SHAs:
- `AndroidManifest.xml`: `7e752b929b4b181ab271746408540e4cf63f73e8`
- `TargetAppClassifier.kt`: `432747856117fb46fa4fac3cf89fd0debb2e70e4`
- `ChatGptComposerPolicy.kt`: `1148d078d1e7ce6d143a9f402d13586250916066`

## 3. Destination capability matrix

| Surface | Official documented submission path | What an official API response can establish | Can it append to the active consumer ChatGPT UI conversation? | Hooker UI signals | Qualifying destination receipt found? |
|---|---|---|---|---|---|
| ChatGPT Android app (`com.openai.chatgpt`) | No public consumer-app message-injection API identified in the official documentation reviewed. OpenAI Platform Responses/Conversations APIs are separate developer interfaces. | For an API-owned integration, API response objects and lifecycle/status can establish processing of that API request under the API contract. | No documented linkage to the signed-in ChatGPT Android app's current conversation was found. | Accessibility focus/composer read-back/click return/visible message are local UI observations. | No |
| ChatGPT web in Agogo Browser (test fixture origin `https://chatgpt.com`) | No public web-session API identified for appending messages to an existing signed-in ChatGPT tab. Official Platform APIs are separate from the consumer web session. | Same as above, but only for the separate API-owned conversation/request. | No documented linkage to the active consumer web tab or its conversation was found. | Origin + browser package + tab context improve local surface binding; they do not authenticate semantic message acceptance by OpenAI. | No |

**Interpretation:** the official OpenAI API may be a viable alternative architecture if Hooker is redesigned as an application that owns its own API conversation. That is not a drop-in receipt provider for the current UI handoff workflow, and it changes product semantics, account/billing, model configuration, conversation ownership, and data handling.

## 4. Four outcome levels that must not be conflated

| Outcome | Minimum evidence | Permitted wording |
|---|---|---|
| Request accepted by API gateway | Authenticated API response identifying the request, with documented acceptance semantics | API request accepted/created |
| Model response completed | API response object/status for that request, including terminal completion semantics | API response completed |
| Message persisted in ChatGPT consumer conversation | Destination-owned consumer conversation/message identity and documented persistence acknowledgement | Consumer conversation message persisted |
| Delivered/read by another person | Destination-defined recipient delivery/read receipt, if supported | Delivered / read |

An API response completion is not evidence that a message was added to the user's separate ChatGPT consumer UI. A persisted message in a conversation is not evidence that another person received or read it.

## 5. Official references reviewed

- OpenAI API overview: https://platform.openai.com/docs/overview
- Responses API reference: https://platform.openai.com/docs/api-reference/responses
- Conversations API reference: https://platform.openai.com/docs/api-reference/conversations
- OpenAI Apps in ChatGPT / custom app overview: https://help.openai.com/en/articles/11487775-connectors-in-chatgpt

The official API documentation describes developer-controlled requests and conversations. The Apps/MCP documentation describes ChatGPT connecting to external tools and data. Neither reviewed source documents an API for third-party injection into an arbitrary existing ChatGPT consumer-app/web conversation or a destination receipt for Hooker's accessibility click.

## 6. Required design consequences

1. Keep `DELIVERY_CONFIRMED` disabled for both consumer UI surfaces unless a destination-owned, operation-bound receipt contract is later identified.
2. Keep `DELIVERY_REJECTED` disabled unless authoritative evidence proves non-acceptance of the exact operation. Missing UI text, timeout, or absent receipt is not rejection.
3. Record `ACTION_CLICK` return, composer transition, visible text, package/origin/tab context, and accessibility events only as local dispatch/observation evidence.
4. Treat the OpenAI Platform API as a separate possible product architecture, not as evidence that the consumer UI action succeeded.
5. If an API-owned architecture is considered, bind operation ID to API request/response IDs and preserve the API's exact terminal status semantics. Do not project that status onto the consumer ChatGPT app/web conversation.
6. For Agogo Browser, verify exact origin and tab context at each observation; browser package and launcher label alone are insufficient.

## 7. Gaps and limits

- No user account was accessed.
- No undocumented/private endpoint probing was performed.
- No destination app was instrumented or experimentally tested.
- No API request was sent.
- Official documentation review is not proof that no private or future interface exists; it establishes only that no supported public interface was identified in the reviewed documentation.
- No independent Wilbur review is represented.
- No Hooker, canonical SEI, Odin, or Shouter files were changed.

**Readiness:** NO-GO for delivery receipt verification or delivery-state implementation on either current consumer UI surface. An API-owned alternative architecture may be explored separately, but it is not a receipt substitute for the existing UI workflow.
