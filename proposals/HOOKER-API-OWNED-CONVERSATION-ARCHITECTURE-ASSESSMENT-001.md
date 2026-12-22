# Hooker API-Owned Conversation Architecture Assessment 001

**Status:** PROPOSAL — NOT ADOPTED  
**Date:** 2026-12-22  
**Research basis:** Official OpenAI API documentation reviewed 2026-12-22; Hooker PR #18 exact source head 80e653b55459448b8d4bd0c2507c455d6d8fc3ce.  
**Scope:** Feasibility and trust-boundary assessment only. No code, API calls, credentials, tests, builds, or live conversations.

## 1. Executive decision

An API-owned conversation is a plausible separate Hooker integration mode. It is not a receipt provider for the existing ChatGPT Android or ChatGPT web UI workflow.

Official OpenAI documentation now directs new integrations to the Responses API. The Assistants API was sunset on 2026-08-26. The current conceptual mapping is:

- assistant configuration → request configuration in the application;
- thread → Conversation;
- run → Response;
- run steps/messages → generalized items.

Conversations store items and can be continued across Responses API requests. The API's conversation ID and response object identify resources in the API-owned integration. They do not identify or mutate the user's signed-in ChatGPT consumer app conversation.

**Recommendation:** If the Owner wants this product direction, design an explicit second mode called API_OWNED_CONVERSATION, isolated from CONSUMER_UI_HANDOFF. Do not share delivery status vocabulary or infer cross-surface identity.

## 2. Official source facts

### 2.1 Current API path

OpenAI's API overview documents direct Responses API requests using an API key in the Authorization bearer header. The Responses API accepts model/input and returns a response object/output.  
Source: https://platform.openai.com/overview

The official migration guide states that the Assistants API was sunset on August 26, 2026 and recommends the Responses API for new integrations. It describes Conversations as server-side collections of items, including messages, tool calls, and tool outputs. A response request can be associated with a Conversation ID.  
Source: https://platform.openai.com/docs/assistants/migration

### 2.2 What these facts establish

For an API-owned integration, the application can retain:
- its own stable local workflow and execution identifiers;
- the OpenAI Conversation ID returned by conversation creation;
- the Response ID returned by a response request;
- the response object and its documented fields/status;
- the exact request content digest and the output content/digest, if retained by the application.

This can establish API resource identity and the API operation's documented lifecycle. It does not establish that a message was posted to the user's consumer ChatGPT app, consumer web session, or another person's inbox.

### 2.3 What the docs do not establish for Hooker

The reviewed official docs do not establish:
- an API for appending messages to an arbitrary existing ChatGPT Android conversation;
- an API for appending messages to an arbitrary existing signed-in ChatGPT web tab;
- a supported mapping between an API Conversation ID and a consumer ChatGPT conversation ID;
- a destination receipt for a Hooker accessibility click in either consumer UI;
- delivery/read receipts to a human recipient for a model response.

These are bounded findings from the reviewed public documentation, not claims about private or future interfaces.

## 3. Proposed product boundary

Two separate destination modes must be represented explicitly.

| Dimension | CONSUMER_UI_HANDOFF | API_OWNED_CONVERSATION |
|---|---|---|
| Destination | ChatGPT Android app or ChatGPT web tab | OpenAI API Conversation |
| Identity | Package/origin/tab and locally verified UI context | API project/account context + Conversation ID |
| Submission | Accessibility-mediated UI action | Authenticated Responses API request |
| Receipt | No qualifying receipt identified | API response object and documented lifecycle |
| Meaning of completion | Not proven by UI observation alone | API response completed, not consumer UI delivery |
| Retry ambiguity | UI side effect may have occurred | Remote API may have accepted request before client timeout |
| Conversation ownership | User's consumer ChatGPT account | Application/API project |
| Billing | Consumer account terms | API project billing/usage |

The two modes must never silently fall back into one another.

## 4. Proposed API-owned flow (design sketch only)

1. User explicitly selects API-owned mode and accepts the separate API usage/billing and data-handling model.
2. A trusted backend holds the API credential. The Android APK must not embed a long-lived API key.
3. Backend creates or resolves a Conversation for the app-owned session and persists the returned Conversation ID against the local workflow.
4. Backend reserves a unique local operation and records exact input digest, model/configuration version, and Conversation ID before dispatch.
5. Backend submits a Responses API request with the intended Conversation ID and exact input.
6. Backend persists the returned Response ID and response object before reporting success to the client.
7. UI labels the outcome API_RESPONSE_COMPLETED only when the API response's documented terminal status supports that conclusion.
8. The output is shown within Hooker's own API-owned conversation UI. It is not represented as appearing in ChatGPT consumer UI.

This flow is a proposed architecture, not a verified implementation plan or a claim that the API offers exactly-once processing.

## 5. Failure and retry semantics

The existing coordinator design correctly rejects exactly-once claims across a local transaction and a remote side effect. The API-owned mode has the same fundamental ambiguity:

- Backend records intent.
- Backend sends a request.
- The remote API may accept/process the request.
- The network may fail before the backend receives or durably stores the response object.

A timeout after dispatch is therefore UNKNOWN, not automatically FAILED and not permission to issue a duplicate request.

Before any retry policy is designed, verify the current official API's idempotency guarantees and supported retrieval/reconciliation behavior for the specific endpoint and SDK version. Do not invent an idempotency header, infer retry safety from an SDK, or assume a Conversation ID makes request creation idempotent. This assessment has not established a documented exactly-once or safe-retry contract.

Required local controls:
- unique operation ID and command ID;
- durable dispatch intent before network request;
- exact request digest and configuration version;
- persist returned Response ID before projection;
- retain raw terminal response metadata needed for audit, with privacy minimization;
- on uncertain dispatch, block automatic reissue until authoritative reconciliation or explicit user resolution;
- never map API response completion to consumer UI delivery.

## 6. Credential, privacy, and cost boundary

- Never ship a reusable OpenAI API key in the Android application package, source tree, logs, or local preferences.
- If an API mode is approved, use a backend credential boundary and authenticated app-to-backend requests.
- Define user consent, API project ownership, billing responsibility, rate limits, abuse controls, retention, deletion, backup, and data residency before implementation.
- Minimize stored prompts and outputs; content digests alone do not make content non-sensitive.
- Ensure the user can distinguish API usage from their ChatGPT consumer subscription.
- Do not assume ChatGPT consumer plan entitlements include API usage.

These are security and product recommendations, not claims that an existing Hooker backend or billing arrangement exists.

## 7. State vocabulary proposal

Keep the API-owned state family distinct:

- API_CONVERSATION_CREATED
- API_REQUEST_INTENT_RECORDED
- API_REQUEST_DISPATCHED
- API_RESPONSE_RECEIVED
- API_RESPONSE_IN_PROGRESS (only if returned by the selected endpoint)
- API_RESPONSE_COMPLETED
- API_RESPONSE_FAILED
- API_RESPONSE_INCOMPLETE
- API_REQUEST_UNKNOWN

The exact enum must be reconciled against the current official Response schema before implementation. Do not copy historical Assistants Run statuses into the new state machine.

Do not use:
- DELIVERED
- READ
- CHATGPT_UI_SENT
- CONSUMER_CONVERSATION_UPDATED

unless a distinct documented evidence source later supports those claims.

## 8. Integration with the existing coordinator proposal

The existing repository coordinator can host a provider-neutral operation abstraction, but the evidence verifier must be provider-specific.

Suggested separation:
- DestinationKind.CONSUMER_CHATGPT_ANDROID
- DestinationKind.CONSUMER_CHATGPT_WEB
- DestinationKind.OPENAI_API_CONVERSATION

For the API destination, an evidence record should bind:
- provider and API project/account context;
- Conversation ID;
- Response ID;
- local operation ID and command ID;
- request content digest and relevant configuration version;
- response status and timestamp metadata;
- authenticated source of the response object;
- schema/API version used to interpret status.

For consumer UI destinations, no equivalent qualifying receipt is currently identified. Do not allow a generic verified=true flag to erase that distinction.

## 9. Owner decisions required

This proposal adds no decisions to the Owner's register. Before implementation, the Owner must explicitly decide at least:

1. Whether Hooker should support a separately billed API-owned conversation mode.
2. Whether a backend service is acceptable and who operates it.
3. Which account/project owns API credentials, billing, and data.
4. Whether the product should display two separate conversation histories or only the API-owned one.
5. Retention/deletion and privacy rules for API prompts, outputs, and identifiers.
6. Which models/tools/configurations are permitted and who controls changes.
7. What user-facing behavior is acceptable when API dispatch becomes UNKNOWN.

## 10. Readiness and limitations

**Readiness: DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.**

- No API request was sent.
- No API key or account was accessed.
- No SDK version or endpoint retry contract was experimentally tested.
- No Hooker source code was changed.
- No tests/builds/device runs were performed.
- No independent Wilbur review is represented.
- This proposal is not adopted Hooker or SEI policy.

## 11. Official references

1. OpenAI API Platform overview: https://platform.openai.com/overview
2. Assistants migration guide (sunset notice; Responses and Conversations mapping): https://platform.openai.com/docs/assistants/migration
3. Responses API reference: https://platform.openai.com/docs/api-reference/responses
4. Conversations API reference: https://platform.openai.com/docs/api-reference/conversations
