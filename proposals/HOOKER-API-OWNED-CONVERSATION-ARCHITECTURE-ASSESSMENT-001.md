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


## 12. Official background-response recovery contract (research follow-up, 2026-12-22)

The current official Background mode guide establishes several concrete recovery mechanisms for Responses API requests:

1. **Persist the returned Response ID.** The guide explicitly instructs applications to save the response ID when creating a background request. This ID is the handle for subsequent retrieval.
2. **Retrieve and poll the same response.** Use the retrieve operation with the saved Response ID. Continue polling while status is queued or in_progress; only treat completed as completed output. Other terminal states must be handled distinctly.
3. **Use signed webhooks as notification, then retrieve.** Subscribe to response.completed and relevant failed, incomplete, and canceled events. Verify webhook signatures. Deduplicate deliveries using the webhook-id header. For completion, check that the event's response ID matches the locally stored ID, then retrieve the response before processing it.
4. **Cancellation is separately idempotent.** The guide says canceling the same in-flight response more than once is idempotent and later calls return the final Response object. This guarantee concerns cancellation of a known Response ID; it is not a create-request idempotency guarantee.
5. **Streaming recovery is conditional.** If a response was created with streaming, a dropped stream can be resumed using the last event's sequence_number as starting_after. A response created without streaming cannot be streamed later.
6. **Response expiry requires local continuity data.** The guide says that if an application may need to continue after the response expires, it should save the original input and full response output while the response is retrievable. If the prior response expires, the guide's continuation example reconstructs history from saved input and output instead of using previous_response_id.
7. **Background storage has a privacy exception.** Background mode temporarily stores response data even when store=false or Zero Data Retention is used. The guide says this temporary data is encrypted at rest for all completion windows.

Official source: https://developers.openai.com/api/docs/guides/background

### 12.1 Revised recovery decision table

| Situation | Safe documented action | Hooker projection |
|---|---|---|
| Create returns a Response ID | Persist ID and response metadata before acknowledging locally | API_RESPONSE_KNOWN |
| Known ID is queued/in progress | Retrieve/poll same ID or await verified webhook | API_RESPONSE_PENDING |
| Verified webhook arrives | Deduplicate by webhook-id; match stored response ID; retrieve before processing | No terminal projection until retrieved |
| Retrieved response is completed | Persist full required output/metadata and verify ID binding | API_RESPONSE_COMPLETED |
| Retrieved response is failed/incomplete/canceled | Persist exact terminal status and metadata; do not relabel as completed | Matching terminal state |
| Client times out before receiving any Response ID | No documented create-idempotency guarantee established by this review; do not blindly create again | API_REQUEST_UNKNOWN |
| Known Response ID is temporarily unavailable or expired | Use locally saved input/output for history reconstruction where supported; otherwise retain unresolved state | API_RESPONSE_EXPIRED_OR_UNAVAILABLE |
| Streaming connection drops | Resume only if original request used streaming, using last sequence number | API_STREAM_RESUMING |

### 12.2 Critical boundary: known-ID recovery versus unknown-create recovery

The official guide makes recovery materially better after a Response ID has been obtained. It does not establish how an application can discover the Response ID when the create request may have been accepted but the response containing that ID was lost.

Therefore:
- A timeout before the client receives the Response ID remains ambiguous.
- Do not assume a retry of POST /v1/responses is idempotent.
- Do not treat a Conversation ID, local command ID, continuation ID, or webhook event ID as a substitute for a documented create-request idempotency key.
- A webhook can help only if the application has a reliable way to correlate the event with its unresolved local operation; the guide's examples correlate using the saved Response ID.
- Until a documented provider-side correlation or idempotency mechanism is independently established, keep this case UNKNOWN and require a manual/Owner-controlled resolution path.

This is a documentation-bounded conclusion. No live API request, timeout injection, duplicate submission experiment, or private endpoint investigation was performed.

### 12.3 Required coordinator amendments before implementation

If an API-owned mode is later approved, its provider adapter must specify:
- durable storage of the Response ID immediately after create returns;
- webhook signature verification, event deduplication, response-ID matching, and retrieve-before-process;
- polling/backoff limits and handling for every documented response terminal status;
- cancellation semantics scoped to a known Response ID;
- whether streaming is enabled at create time and sequence-number checkpoint persistence;
- local archival of the original input and full response output before provider expiry, with privacy and retention controls;
- explicit CREATE_OUTCOME_UNKNOWN state when create may have been accepted but no Response ID was durably received;
- no automatic duplicate create while in CREATE_OUTCOME_UNKNOWN.

**Readiness remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.** The official documentation supports same-ID retrieval and background lifecycle recovery, not safe re-submission of an ambiguous create request.


## 13. Request-correlation and SDK retry findings (research follow-up, 2026-12-22)

A further review of the official API reference and official client-library documentation refines the unknown-create analysis.

### 13.1 X-Client-Request-Id: support correlation, not an idempotency key

The API reference documents a caller-supplied X-Client-Request-Id header:
- the caller chooses a unique ASCII value up to 512 characters;
- OpenAI logs it internally for supported endpoints, explicitly including Responses;
- when a timeout/network issue prevents receipt of the server-generated x-request-id, the caller can give X-Client-Request-Id to OpenAI Support so Support can look up whether OpenAI received the request and when.

This is useful. It creates a documented support-assisted correlation path for a request whose response header was lost.

It does NOT document:
- a public API to search/retrieve a Response by X-Client-Request-Id;
- automatic association of that header with a Response ID available to the caller;
- server-side deduplication or idempotency semantics;
- a guarantee that Support can disclose the resulting Response ID or response content.

Therefore X-Client-Request-Id must be treated as a diagnostic correlation token, not as an idempotency key, response locator, or delivery receipt. In a rare ambiguous-create case it can support an operational support inquiry, but does not enable automatic recovery in Hooker.

Official source: https://developers.openai.com/api/reference/overview

### 13.2 Official SDKs retry create requests by default

The current official OpenAI Python and Node SDK documentation says that HTTP requests are retried up to two times by default for connection errors and selected statuses (including 408, 409, 429, and 5xx). Both SDKs expose a setting to disable retries (Python max_retries=0; Node maxRetries=0).

The SDK docs describe when the HTTP request/body can be resent. That is transport replay behavior. It is not, by itself, a provider guarantee that repeating a Responses create operation is semantically idempotent or that only one response will be created.

For an API-owned conversation coordinator, this creates an important hidden-retry risk: application code may believe it issued one create call while the SDK performed multiple HTTP attempts. Until endpoint-specific idempotency is established, the provider adapter should disable automatic SDK retries for the create operation, record every attempt at the transport boundary, and surface uncertainty instead of silently issuing another create. This is a design recommendation, not a statement that the SDK retries every error or that every retry creates a duplicate.

The official Node SDK also documents per-request maxRetries configuration. The official Python SDK documents client-wide and per-request configuration.

Official sources:
- https://github.com/openai/openai-python
- https://github.com/openai/openai-node/blob/main/docs/configuration.md

### 13.3 Revised create-timeout handling

For every create attempt:
1. Generate one unique X-Client-Request-Id and persist it with the local operation before dispatch.
2. Disable SDK automatic retries for the create call unless a separately documented endpoint-specific idempotency contract is verified.
3. Capture and persist the server x-request-id and Response ID immediately when available.
4. If the connection fails after dispatch and neither ID is received, mark CREATE_OUTCOME_UNKNOWN. Do not automatically repeat the create.
5. Preserve the X-Client-Request-Id for a support-assisted receipt inquiry. Do not treat an affirmative "received" result as proof of a retrievable Response ID, successful completion, or output availability.
6. Resume automated polling/webhook processing only after a Response ID has been authoritatively bound to the local operation.
7. Require explicit resolution for the remaining unknown state. A new create, if chosen, must be a separately recorded user-authorized operation that acknowledges possible duplicate processing/cost.

### 13.4 Updated conclusion

The original conclusion remains: no public programmatic lookup by X-Client-Request-Id or documented Responses-create idempotency contract was established in the reviewed sources.

However, the earlier description "no provider-side correlation" was too broad. There is a documented provider-side diagnostic correlation mechanism through X-Client-Request-Id and Support. It is operational/support-assisted, not an automatic recovery API.

**Readiness remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.**


## 14. Error-response taxonomy and retry observability (research follow-up, 2026-12-22)

Official Python and TypeScript SDK documentation provides more precise retry behavior than the broad "up to two retries" summary.

### 14.1 Documented SDK retry classes

The official Python SDK says it retries up to twice by default for connection errors and HTTP 408, 409, 429, and 5xx responses, and only if it can safely resend the request body. It supports client-wide and per-request `max_retries=0`. It also documents `on_retry` and `on_call_finished` hooks, including attempt counts and total wait time.

The official TypeScript/Node SDK documents default retries for connection errors, 408, 409, 429, and >=500, and supports client-wide or per-request `maxRetries=0`. Its observability hooks expose SDK send counts and retry metadata. It specifically notes that each custom-transport call counts as one SDK send and retries internal to a custom transport are invisible to the SDK; token-acquisition failures before dispatch count as zero sends.

These details matter to an operation journal: an application-level call is not necessarily one wire attempt. Instrumentation must cover the transport boundary, not only the wrapper method.

Official sources:
- https://developers.openai.com/api/reference/python/
- https://developers.openai.com/api/reference/typescript

### 14.2 HTTP response versus transport ambiguity

The SDK references distinguish typed HTTP status errors from connection errors. A received HTTP response provides a status, headers and response body (including a request ID where available); a connection error may occur without a usable response.

The docs give examples of specific validation failures, such as an invalid negative token limit returning HTTP 400. They do not establish a universal rule that every HTTP error status proves a Responses object was never created, nor that every connection failure means the request was accepted.

Therefore the coordinator must not map status families mechanically to "not accepted" or "accepted":
- A fully received, documented request-validation rejection can be recorded as a definitive request rejection when the actual error code/body establishes that interpretation.
- 408, 409, 429, and 5xx remain non-retryable automatically at the coordinator layer unless the endpoint-specific contract or returned error semantics establish safe non-acceptance. Their inclusion in SDK retry defaults is not an idempotency guarantee.
- A connection timeout/reset after dispatch with no complete response remains UNKNOWN.
- A failure proven to occur before any transport send (for example, documented token-acquisition failure before dispatch) can be classified as NOT_DISPATCHED.
- A partial/truncated HTTP response must not be treated as a complete rejection.

This is a conservative application policy derived from the documented distinctions; it is not a claim that OpenAI documents every status as ambiguous.

### 14.3 Required instrumentation and state fields

Persist, per logical create operation:
- stable local operation ID;
- X-Client-Request-Id;
- SDK version and configured retry count;
- each transport send attempt number and dispatch timestamp;
- whether the transport confirms no bytes sent, request transmission began, or a complete response was received (only where the transport can reliably establish this);
- HTTP status and sanitized error code/body classification, if received;
- server x-request-id and Response ID, when present;
- retry decision, reason, delay and authority.

Do not log API keys, authorization headers, unredacted request/response bodies, or sensitive raw SDK diagnostics. The official Go SDK documentation separately warns that raw diagnostic fields may expose authorization headers, URLs and sensitive request/response bodies.

### 14.4 Updated recommendation

For the first implementation of API-owned create:
1. Set SDK retries to zero for the create call.
2. Instrument the HTTP transport so every actual send is journaled.
3. Treat pre-dispatch failure, complete provider rejection, and post-dispatch unknown outcome as distinct states.
4. Do not infer idempotency from SDK retry defaults, HTTP status class, retry-after headers, or request IDs.
5. Permit automated retry only for a state proven NOT_DISPATCHED or a provider response explicitly documented as a definitive non-acceptance for that operation.
6. Keep ambiguous post-dispatch outcomes in CREATE_OUTCOME_UNKNOWN and require reconciliation.

**Readiness remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.**


## 15. SDK-generated idempotency-key implementation correction (source audit, 2026-12-22)

A source-level follow-up narrows the section 14 and prior retry discussion. Generic retry-loop code must not be mistaken for an active OpenAI Responses idempotency header.

### 15.1 Python SDK

In the current official Python SDK source, the generic BaseClient retry loop creates an internal key for non-GET requests when the request options do not already contain one, and reuses that key for retry attempts.

However, the same BaseClient initializes `_idempotency_header = None`. Header construction adds the key only when `_idempotency_header` is configured. The standard OpenAI client source inspected does not configure that field. Thus the presence of an internal generated key in the generic retry loop does not establish that the standard OpenAI Responses client transmits an `Idempotency-Key` header.

### 15.2 Node SDK

The Node SDK has generic support for `idempotencyKey` and generates a retry key in its request-building path only when `this.idempotencyHeader` is configured. The standard OpenAI client source inspected declares the optional property but does not assign an idempotency header value. Therefore generic support alone does not establish that the standard Responses client sends an `Idempotency-Key` header.

### 15.3 Corrected conclusion

The earlier statement that the Python SDK automatically generates an idempotency key must be read narrowly: it generates an internal retry key in shared base-client code, but the inspected standard OpenAI client does not configure the header needed to transmit it. The same distinction applies to Node's generic idempotency support.

No reviewed evidence establishes that ordinary standard Python or Node Responses.create calls currently send a server-recognized idempotency key by default. This source audit does not prove what every SDK version, Azure client, custom subclass, custom transport, or manually configured client does.

Consequences:
- Do not rely on a hidden SDK-generated key as a Responses-create deduplication guarantee.
- Inspect the actual outgoing request headers for the pinned SDK version and configuration before relying on any idempotency behavior.
- Do not invent or add an Idempotency-Key header to Responses requests unless official endpoint documentation explicitly supports it.
- Continue to disable SDK retries for create until endpoint-specific retry/idempotency behavior is documented and verified.
- Preserve CREATE_OUTCOME_UNKNOWN for post-dispatch ambiguity.

**Readiness remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.**


## 16. SDK transport boundary and crash-consistent dispatch journal (source audit, 2026-12-22)

Current official SDK source was inspected to determine whether SDK callbacks can close the crash window between network dispatch and durable operation journaling.

### 16.1 Python SDK boundary

The Python BaseClient's `_send_request()` calls `observation.begin_attempt()` and then invokes the configured HTTPX client's `send()`. The retry observation is in-memory SDK state. The SDK does not provide a transaction that atomically commits an application-owned durable journal record with the transport send.

A custom HTTPX transport/client wrapper can observe requests at the transport boundary, but a callback or log after `send()` cannot prove the remote server did not receive the request if the process crashes before that callback or journal update.

### 16.2 Node SDK boundary

The Node SDK exposes `onRetry` just before retry wait and `onCallFinished` for terminal failure, parsed success, or raw response/stream handoff. Neither is a pre-send durable-commit hook.

A custom `fetch` implementation is an interception point for transport calls, but the SDK's callback hooks alone do not make a journal write atomic with the network operation. Any retry internal to a custom fetch implementation is also outside SDK retry observability.

### 16.3 Crash-consistent application protocol

The coordinator should use write-ahead dispatch intent, not pretend it can atomically commit a database transaction and a remote HTTP side effect:

1. Persist operation record in `PREPARED`, including operation ID, request fingerprint, SDK/version/configuration and client request ID.
2. Before invoking the network transport, durably append `DISPATCH_MAY_BEGIN` with unique attempt ID and fsync/transaction commit.
3. Only after that durable commit, invoke the transport.
4. Persist `RESPONSE_RECEIVED` only after a complete response is available and validated; persist Response ID and server request ID before scheduling follow-up work.
5. If process recovery finds `DISPATCH_MAY_BEGIN` without a durable terminal transport/response record, classify the attempt `OUTCOME_UNKNOWN`. Do not infer NOT_DISPATCHED merely because no post-send callback was committed.
6. A transport wrapper may add observations such as request object built, transport invoked, bytes handed to socket, response headers received, and body completed. Treat these as diagnostic evidence with transport-specific semantics, not as proof of provider-side acceptance.
7. If a crash occurs after the write-ahead record but before transport invocation, the record is conservatively ambiguous. This false-positive UNKNOWN is intentional; it avoids unsafe duplicate creation.

### 16.4 Exactly-once limitation

No ordinary local database transaction can atomically commit with an external HTTP server's acceptance of a request. Without an endpoint-supported idempotency/correlation contract or provider-side reconciliation primitive, exactly-once create semantics cannot be guaranteed by SDK callbacks, custom fetch/HTTPX transports, fsync, or a local hash chain.

The safe guarantee is narrower: **at-most-one automatic dispatch attempt after an ambiguous outcome**, with explicit reconciliation and separately authorized new operations. This does not prevent a user-authorized second operation from being processed by the provider.

### 16.5 Decision

The transport boundary can be instrumented, and crash-consistent write-ahead intent can prevent the coordinator from forgetting that a send may have begun. Neither technique proves remote acceptance or supplies an automatic way to recover a missing Response ID.

**Readiness remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.**


## 17. Dispatch crash-window failure-injection matrix (design contract, 2026-12-22)

This matrix converts section 16's write-ahead protocol into proposed deterministic coordinator tests. It is a test specification only; no implementation or tests have been run.

### 17.1 Test harness contract

Use a fake transport with explicit barriers at:
- request fully prepared, before durable dispatch-intent commit;
- after `DISPATCH_MAY_BEGIN` is durably committed, before transport invocation;
- transport invoked, before any request bytes are handed off;
- request bytes handed to the transport, before response headers;
- response headers received, before complete body;
- complete response parsed, before durable response record;
- durable response record committed, before poll/webhook scheduling.

The fake process must support abrupt termination at each barrier, followed by reconstruction from the durable journal only. In-memory callbacks, SDK observer objects, local variables and unflushed logs are discarded on restart.

The fake provider records accepted create requests independently of the coordinator. It may return a Response ID, delay a response, or accept the request while the client observes a timeout. The provider ledger is a test oracle, not information available to the recovering coordinator unless the contract explicitly supplies a lookup.

### 17.2 Failure-injection cases

| ID | Crash/failure point | Durable record at restart | Required recovery classification | Automatic create retry |
|---|---|---|---|---|
| FI-01 | Before `PREPARED` commit | No operation | No operation exists | Not applicable |
| FI-02 | After `PREPARED`, before dispatch-intent commit | `PREPARED` only | `NOT_DISPATCHED`, if architecture guarantees transport is unreachable before intent commit | Permitted only through normal first dispatch |
| FI-03 | During dispatch-intent transaction, before commit confirmation | Commit outcome itself uncertain | Read journal transactionally; if no committed intent exists and transport is structurally unreachable, `NOT_DISPATCHED`; otherwise fail closed | No retry until resolved |
| FI-04 | After durable `DISPATCH_MAY_BEGIN`, before transport invocation | `DISPATCH_MAY_BEGIN` | `OUTCOME_UNKNOWN` conservatively | Prohibited |
| FI-05 | Transport invoked, transport proves no bytes handed off | Intent plus reliable transport-specific no-send evidence | `NOT_DISPATCHED` only if transport guarantee is explicit and durable | Permitted under policy |
| FI-06 | Transport invoked; no reliable evidence whether bytes left process | Intent only or incomplete attempt telemetry | `OUTCOME_UNKNOWN` | Prohibited |
| FI-07 | Request bytes handed to transport; no response headers | Intent plus dispatch telemetry | `OUTCOME_UNKNOWN` | Prohibited |
| FI-08 | Provider accepts request; response is lost or times out | Intent, no Response ID | `OUTCOME_UNKNOWN`; provider may have created an object | Prohibited |
| FI-09 | Partial response headers/body then process crash | Intent plus incomplete response telemetry | `OUTCOME_UNKNOWN`; partial response is not a complete rejection or usable receipt | Prohibited |
| FI-10 | Complete valid response parsed, crash before durable Response ID commit | Intent only from recovery's perspective | `OUTCOME_UNKNOWN`; in-memory Response ID is lost | Prohibited |
| FI-11 | Response ID and server request ID durably committed, crash before scheduling poll | Durable response receipt | Resume retrieval/polling for the same Response ID | No new create |
| FI-12 | Webhook arrives before local scheduling completes | Durable Response ID exists; webhook may be duplicated | Verify signature, match Response ID, deduplicate webhook ID, retrieve same response | No new create |
| FI-13 | SDK retry callback fires after a failed attempt | Callback/observer may be lost; retry config may permit another send | For create, configured retries must be zero; any second transport attempt fails invariant | Prohibited |
| FI-14 | Custom transport internally retries without SDK visibility | Multiple provider-visible attempts may exist | Test must fail configuration/invariant; SDK attempt count is insufficient | Prohibited |
| FI-15 | Crash after durable terminal rejection record | Complete provider rejection evidence and terminal record | Preserve typed rejection; retry only if endpoint-specific semantics prove safe non-acceptance | Conditional, separately authorized |
| FI-16 | Crash after explicit user authorization for a new operation | New operation ID and authorization record | Treat as a distinct operation linked to the unresolved predecessor; disclose possible duplicate processing/cost | Only the new explicit operation may dispatch |

### 17.3 Mandatory invariants

- **I-01 Write-ahead:** no transport invocation is reachable until `DISPATCH_MAY_BEGIN` is durably committed.
- **I-02 Conservative recovery:** every unclosed dispatch-intent record recovers as `OUTCOME_UNKNOWN`, unless durable transport evidence proves no send occurred under a documented transport guarantee.
- **I-03 No blind retry:** `OUTCOME_UNKNOWN` never transitions automatically to a new create attempt.
- **I-04 Response binding:** polling, webhook processing, cancellation and continuation require a durably bound Response ID.
- **I-05 One create attempt:** SDK retries are disabled for create; custom transport retries are also disabled or independently journaled and proven safe.
- **I-06 Complete response:** partial headers/body never qualify as a durable response receipt or definitive rejection.
- **I-07 Durable-before-follow-up:** response receipt is committed before polling, webhook side effects, continuation, or UI success indication.
- **I-08 New operation separation:** a user-authorized second create receives a new operation ID and retains an explicit link to the unresolved predecessor; it does not overwrite or resolve the predecessor.
- **I-09 No false exactly-once claim:** tests assert the coordinator's local guarantees, not impossible knowledge of provider acceptance in an ambiguous network window.
- **I-10 Recovery determinism:** identical durable journal state and policy version produce the same recovered classification, regardless of lost in-memory SDK callbacks.

### 17.4 Test acceptance criteria

A future implementation is not ready for release until:
1. Every FI case is automated with process termination and fresh-process recovery, not merely thrown exceptions in one process.
2. The fake provider ledger demonstrates no second automatic create for FI-04 and FI-06 through FI-10.
3. FI-05 is accepted as `NOT_DISPATCHED` only for a transport whose no-send guarantee is documented and tested; absent that guarantee it must behave like FI-06.
4. FI-11 and FI-12 resume only the stored Response ID and do not call create.
5. FI-13 and FI-14 detect any hidden SDK/custom-transport retry on create.
6. Journal durability tests cover transaction rollback, fsync/commit failure, storage-full, corruption, and recovery from a torn final record.
7. Property-based/state-machine tests explore event reorderings, duplicate callbacks, duplicate webhooks, process death, and restart between every durable transition.
8. The test report records SDK versions, transport implementation, platform/filesystem assumptions, provider simulator behavior, and the exact invariant-to-test mapping.

### 17.5 Limits and decision

The matrix can demonstrate that the coordinator does not knowingly issue a duplicate create after an ambiguous outcome. It cannot prove that a remote provider did or did not accept a request when the client lost the response and no provider reconciliation mechanism exists.

**Status: DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.** Owner decisions, endpoint-specific evidence and formal engineering authorization remain prerequisites.


## 18. Android persistence and lifecycle feasibility (platform research, 2026-12-22)

This section evaluates whether the write-ahead dispatch protocol in sections 16–17 can be implemented on Android. It is a documentation-based design assessment, not a source audit of a new Android implementation and not a device test.

### 18.1 Two distinct durability claims

The implementation and its test report must distinguish:

- **Process-crash durability:** a committed journal transaction remains available after the app process is killed and restarted.
- **Power-loss durability:** a committed journal transaction survives an OS crash, hard reboot, or sudden loss of power.

These are not equivalent. Android's SQLite documentation states that transactions are durable across application crashes regardless of synchronous mode, while WAL with `synchronous=NORMAL` may lose the most recent committed transactions after a power loss or system crash. SQLite documents WAL with `synchronous=FULL` as the configuration that syncs the WAL on each commit and provides ACID durability, subject to the VFS/filesystem/device honoring the sync contract.

### 18.2 SQLite WAL and synchronous policy

Android's SQLite performance guidance recommends WAL and commonly recommends `synchronous=NORMAL` for ordinary app workloads. It explicitly warns that a commit under NORMAL may return before the data reaches persistent storage; a power loss can roll back that committed transaction even though the database remains consistent.

That default performance recommendation is not automatically suitable for the dispatch-intent boundary. If the product requirement truly means that a confirmed dispatch-intent commit must survive sudden power loss, the proposed journal database should evaluate WAL with `synchronous=FULL` for the critical transaction path. This is a design recommendation, not a claim that the current Hooker database uses these settings.

Required implementation controls:
1. Configure and verify the actual journal mode and synchronous setting on the journal connection(s); do not rely on an assumed default.
2. Query the effective `PRAGMA journal_mode` and `PRAGMA synchronous` values during diagnostics/tests. A typo or unsupported PRAGMA can be silently ignored by SQLite, so successful execution without read-back is insufficient.
3. Keep the dispatch-intent record and its operation/attempt identity in one SQLite transaction in one database.
4. Do not split the write-ahead intent across separate databases or a database plus SharedPreferences/file without an explicit cross-store recovery protocol.
5. If the transaction fails, commit outcome is uncertain, storage is full, or the database reports corruption/I/O failure, do not invoke the network transport. Reopen/recover and inspect durable state first; if state cannot be established, fail closed.
6. If the provider response is received but persisting the Response ID fails, recover as UNKNOWN. Do not repeat create.

A `FULL` setting improves the documented SQLite durability contract; it cannot protect against defective storage hardware, a device/filesystem that violates sync semantics, arbitrary data loss, or all flash-controller failure modes. The release claim must name the tested device/OS/filesystem matrix and the failure model rather than promise universal physical durability.

### 18.3 WorkManager is a scheduler, not the operation journal

Android recommends WorkManager for work that should persist across app exits, process restarts and device reboots. Its scheduled work is stored in WorkManager's own internally managed SQLite database and is rescheduled across reboots. Android also documents that WorkManager is not a general guarantee of immediate execution.

Therefore:
- The coordinator's operation journal remains the source of truth; WorkManager is only a durable wake-up/scheduling mechanism.
- Commit the operation and dispatch-intent state before scheduling any worker that could dispatch.
- A worker must reload the coordinator journal and atomically claim the operation/attempt before doing anything.
- Duplicate worker starts, retries, replacement, cancellation, delayed execution and process death must be safe and idempotent at the coordinator layer.
- Never infer that a WorkManager enqueue success means a provider request was dispatched, nor that a worker was executed exactly once.
- Do not use WorkManager's separate database as an atomic extension of the coordinator transaction. A crash between the coordinator commit and WorkManager enqueue is recovered by scanning eligible journal rows and re-enqueuing; a crash after enqueue but before local scheduling metadata is committed is handled by idempotent worker claims.

### 18.4 Revised Android-specific crash matrix additions

Add the following platform cases to the 16 generic FI cases:

| ID | Android-specific failure | Required outcome |
|---|---|---|
| AND-01 | Process killed immediately after SQLite commit | Fresh process reads committed intent; no duplicate dispatch |
| AND-02 | Device power loss after commit under WAL + NORMAL | Test may observe rollback of latest commit; protocol must not claim power-loss durability under this setting |
| AND-03 | Device power loss after commit under WAL + FULL | Verify committed intent survives on each supported device/OS; document that this is bounded empirical evidence, not universal proof |
| AND-04 | Disk full or SQLite I/O error during intent transaction | No transport invocation; fail closed |
| AND-05 | Commit call returns error or process dies during commit | Reopen database and inspect; if uncertain, no dispatch until state is resolved |
| AND-06 | App dies after journal commit but before WorkManager enqueue | Startup/recovery scanner re-enqueues from journal without creating a new operation |
| AND-07 | WorkManager invokes the same worker more than once | Atomic coordinator claim prevents a second create attempt |
| AND-08 | Worker is delayed, stopped, or rescheduled | Operation remains pending/unknown in journal; scheduler state does not rewrite provider outcome |
| AND-09 | WAL checkpoint or database reopen occurs during recovery | SQLite recovers the database; operation classification is derived from committed rows, not assumptions about WAL file layout |
| AND-10 | Journal database and WorkManager database are restored or backed up inconsistently | Detect/reconcile mismatch; coordinator journal remains authoritative; never dispatch solely from scheduler metadata |

### 18.5 Required Android test and acceptance plan

A future implementation must add:
- Instrumented tests on the minimum supported API and representative current Android versions/devices.
- Process-kill tests after every durable transition, followed by fresh process/database reopen.
- Power interruption testing where a controlled test environment supports it; otherwise explicitly mark power-loss durability as unverified.
- WAL + NORMAL and WAL + FULL comparison tests, including effective PRAGMA read-back.
- Storage-full, read-only filesystem, SQLite busy/locked, I/O error, transaction rollback and database-corruption recovery tests.
- WorkManager duplicate invocation, delayed scheduling, cancellation, process death and reboot tests.
- Tests proving that the coordinator journal, not WorkManager's internal database, determines whether a create is eligible.
- Device/OS/API level, SQLite version, journal mode, synchronous mode, filesystem and test method recorded in every report.

### 18.6 Updated conclusion

Android provides suitable primitives for a durable local journal, but the required guarantee depends on the exact SQLite configuration and failure model. Process-crash durability is materially easier to establish than power-loss durability. WorkManager provides persistent scheduling, not atomicity with the coordinator database and not exactly-once execution.

**Recommendation:** Treat the journal as a single-database SQLite state machine; evaluate WAL + FULL for the critical write-ahead intent; verify effective settings; use WorkManager only to wake idempotent journal-driven workers; and keep any unclosed dispatch attempt UNKNOWN. Do not claim power-loss durability until device-level tests substantiate the bounded claim.

**Status remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.**


## 19. Existing Hooker persistence boundary audit (PR #18 exact source, 2026-12-22)

This section inspects the existing Hooker persistence implementation at PR #18 source head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`. It does not change Hooker or establish runtime failure.

### 19.1 Observed storage architecture

The inspected source uses two independent stores:

- `WorkflowStore` persists a single `WorkflowSnapshot` in `SharedPreferences("workflow_journal")`. Its `save()` writes all fields with `Editor.commit()` and checks the returned Boolean. `clear()` clears that preference file and also checks the commit result.
- `ResponseMemoryStore` persists one `.hkr` binary file per response under `filesDir/response-memory`. It writes a temporary file, flushes the buffered stream, calls `FileDescriptor.sync()`, then renames the temporary file to the target path. Updating transfer status rewrites the same record through the same temporary-file path.
- `MainActivity` constructs these stores independently. There is no shared transaction manager, common journal transaction, or atomic commit spanning the workflow snapshot and response file.
- The manifest sets `android:allowBackup="false"` at this source snapshot. This is relevant to backup behavior but does not itself supply a migration/restore protocol.

### 19.2 Concrete split-store crash windows

The source capture flow writes the response record first, reads it back and verifies integrity, and only afterward saves the workflow snapshot with the new response ID.

Consequently, a process death or workflow-save failure between those operations can leave a valid response file that is not referenced by the current workflow snapshot. The record remains discoverable through `ResponseMemoryStore.list()`, but no source-level reconciliation routine was found in the inspected MainActivity flow that classifies and attaches/quarantines such orphan records.

Other observed lifecycle cases:
- Reset clears the workflow preferences while explicitly retaining response files.
- Starting a new workflow writes a fresh snapshot with new workflow/execution IDs; it does not first reconcile or archive the previous workflow pointer.
- `ResponseMemoryStore.list()` returns all response records, not only pending records, so callers must filter and correlate explicitly.
- A response status update and a workflow phase update are separate writes. A crash between them can produce cross-store disagreement.

These are deterministic consequences of the inspected write ordering and API shape. They do not establish that a particular crash has occurred in production.

### 19.3 File publication and durability qualification

The response writer calls `fd.sync()` on the temporary file before rename. This is useful evidence that file contents are flushed before publication, but the inspected code does not explicitly fsync the containing directory after the rename.

Therefore the implementation should not describe the rename alone as proof that the directory entry is power-loss durable. Atomic namespace visibility and persistence of the directory update across sudden power loss are separate properties. The exact guarantee depends on the Android filesystem/VFS and storage stack; no device-level power-cut test was performed.

The code also has no visible cross-process or in-process serialization around concurrent read-modify-write status updates. Two concurrent callers could each read the same prior record and publish competing replacements. Whether this is reachable in the complete application requires call-site/runtime analysis; the store API itself does not enforce a single writer.

### 19.4 Migration implications

A direct conversion of the current two-store model into a single SQLite coordinator is not a simple file-format migration. It must preserve:
- every response's exact text bytes/UTF-8 representation and verified digest;
- response ID, workflow ID, execution ID, source package, capture timestamp and transfer status;
- workflow snapshot phase, package identities, viewport/scroll metadata, clipboard hash, failure reason and response references;
- records orphaned from the currently active workflow;
- multiple historical workflows that may no longer be represented by the single current SharedPreferences snapshot;
- malformed, truncated, duplicate, conflicting and partially written legacy files;
- unknown or contradictory delivery states without upgrading them to SENT or COMPLETED.

Recommended migration is staged and idempotent:
1. Quiesce all writers and disable new transfer/capture actions.
2. Take a verified, app-private migration snapshot of the preferences and response directory; record source file names, lengths and SHA-256 digests. Do not export plaintext response bodies to logs.
3. Parse each source independently and classify valid, invalid, orphaned, duplicate and conflicting records.
4. Import into a new versioned SQLite schema in one transaction per bounded batch, with a stable source-record identity and a migration ledger preventing duplicate import.
5. Preserve the raw legacy source until imported rows are read back and independently verified against original IDs, metadata, byte lengths and content digests.
6. Reconcile workflow references against all imported response records. Never infer that an orphan is safe to attach to the active workflow solely because it is the newest record.
7. Keep delivery status conservative: legacy `SENT` is not proof-bearing delivery, and legacy `COMPLETED` is not evidence that both sides were delivered. Preserve the literal legacy value as provenance while mapping operational state to an unresolved/review-required state where proof is absent.
8. Switch reads/writes only after verification, with an explicit rollback plan. Do not delete legacy files as part of the first cutover.
9. Test crashes at every migration boundary, including after SQLite commit but before source cleanup, and prove reruns are idempotent.

### 19.5 Migration readiness decision

The current source confirms a split-store design and concrete orphan/disagreement windows. It does not provide enough evidence to specify a lossless migration implementation without first inventorying the complete current/default branch and all historical data states.

**Recommendation:** retain the single authoritative SQLite journal direction, but require a read-only inventory of all legacy records, a versioned schema/mapping specification, orphan/conflict quarantine rules, and an idempotent staged migration plan before implementation.

**Status: DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.** No Hooker files were modified; no migration, tests, build, emulator, or device experiment was performed.


## 20. Persistence provenance correction: PR #18 introduces the stores (2026-12-22)

A follow-up comparison against PR #18's exact base commit corrects the migration framing in section 19.

### 20.1 Verified provenance

PR #18 base commit is `421294d54539a3feba56a329dd4491c486844b15`.

The exact PR #18 patches for:
- `app/src/main/java/com/hooker/WorkflowStore.kt`
- `app/src/main/java/com/hooker/ResponseMemoryStore.kt`

both begin with `@@ -0,0`, establishing that these files are additions in PR #18, not pre-existing files modified by that PR.

The base commit's `MainActivity.kt` is a read-only diagnostics interface. It describes raw chat text as not accessed or stored, captures an accessibility diagnostic dump in memory, and allows that diagnostic dump to be copied or saved to `dump.txt`. It does not contain the workflow snapshot or response-memory persistence flows introduced by PR #18.

The base commit's manifest has `allowBackup=false`; PR #18 retains that setting. This is not a migration mechanism.

### 20.2 Corrected interpretation

The split-store findings in section 19 remain valid as a static assessment of the proposed PR #18 implementation. However, they must not be described as a migration of an established production response database or an existing population of `.hkr` files.

No evidence was found in the inspected base snapshot that a prior version of Hooker persisted workflow snapshots or captured raw AI responses in the new `.hkr` format. The older diagnostic `dump.txt` is a different data product and must not be silently treated as equivalent to captured AI response records.

Accordingly:
- There is no demonstrated legacy `WorkflowStore` dataset to migrate from the PR #18 base.
- There is no demonstrated legacy `ResponseMemoryStore` dataset or `.hkr` population in that base.
- If PR #18 has never been deployed, the correct approach is to revise the initial design before adoption, not build a migration for data that has not been shown to exist.
- If PR #18 or derived builds have been deployed outside the inspected repository history, deployment-specific data may exist. That possibility requires Owner/deployment evidence and must not be assumed either way.
- The prior diagnostic dump file, if present on user devices, has different semantics, retention and privacy implications. Any future migration/import of it requires an explicit separate decision and must never label it as a verified AI response or delivery record.

### 20.3 Revised next step and readiness

The immediate task is a pre-adoption design review of the new PR #18 persistence layer:
1. Establish whether any PR #18-derived build was distributed or used to capture real user data.
2. If not deployed, fix the initial persistence architecture and state model before adoption; no legacy-data migration is needed.
3. If deployed, inventory actual installed versions and data locations with explicit user/Owner authorization, then define a separate version-aware migration plan.
4. Treat the old diagnostic dump as out-of-scope unless separately authorized and specified.

**Correction:** section 19's staged migration protocol is a conditional future plan, not a required migration for the PR #18 base.

**Status remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.** This provenance correction is based on exact PR patch and base-commit source inspection; no device deployment inventory or user-data inspection was performed.


## 21. Response-record format compatibility and parser hardening (PR #18 exact source, 2026-12-22)

Further review of `ResponseMemoryStore.kt` at PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce` identifies format-evolution risks in addition to the split-store issues above.

### 21.1 Persisted enum ordinal is not a stable wire value

The writer serializes `TransferStatus.ordinal`; the reader interprets that integer using the current `TransferStatus.values()` array. Reordering enum declarations or inserting a new value before an existing one can silently reinterpret old records as a different status while the file's `VERSION` remains 1.

Recommendation:
- Serialize explicit stable string codes or permanently assigned integer codes, never source enum ordinals.
- Reject unknown codes into a quarantined/unknown state; do not coerce them to SENT or another success-like state.
- Increment the record format version whenever the serialized schema or semantics change.
- Maintain explicit version-specific decoders and tested migrations for every supported prior version.

### 21.2 Reader does not reject trailing bytes

The reader consumes expected fields and returns without checking end-of-file. A record with valid required fields and extra trailing bytes is accepted. This weakens canonical-format validation and can conceal concatenated, malformed, or tampered content.

Recommendation: after reading the final field, require EOF; reject any trailing bytes and quarantine the record with a structured reason. Add tests for truncation at every field boundary, oversized/negative lengths, invalid magic/version/status, trailing bytes, and mismatched filename/embedded ID.

### 21.3 UTF-8 decoding should be strict

The reader constructs text using `String(bytes, Charsets.UTF_8)`, which can replace malformed byte sequences rather than reporting a decoding error. The subsequent byte-length and digest checks catch many altered encodings, but strict decoding is still the correct format contract: malformed UTF-8 must be rejected, not normalized through replacement characters.

Recommendation: use a UTF-8 `CharsetDecoder` configured with `CodingErrorAction.REPORT`, then verify exact re-encoded byte length and digest. Preserve raw bytes or quarantine if decoding fails; do not silently rewrite the original content.

### 21.4 Concurrent update lost-write risk

`updateTransferStatus()` performs read-copy-write without a per-record lock, transaction, compare-and-set version, or single-writer enforcement. Concurrent updates can both read the same old record and publish in last-writer-wins order, allowing a stale state to overwrite a newer one.

The inspected class does not establish whether callers can reach this concurrently. This is an API-level concurrency weakness, not a proven runtime race.

Recommendation: move state transitions into a serialized coordinator transaction with a monotonic record version and explicit allowed-transition validation. If file storage remains, enforce a single writer and atomic compare-and-set semantics, and test simultaneous conflicting updates.

### 21.5 Format conformance tests required before adoption

Add fixtures for:
- every supported format version and each stable status code;
- unknown status code and unsupported future version;
- enum declaration reorder/insert compatibility;
- truncation and trailing bytes;
- malformed UTF-8, digest mismatch and byte-length mismatch;
- oversized field and integer-boundary lengths;
- filename/embedded-ID mismatch;
- concurrent status transitions and stale-write rejection;
- interrupted temporary write, failed rename and orphan temporary-file cleanup.

### 21.6 Readiness decision

The response file format is a newly introduced PR #18 format, not an established legacy format in the PR base. These are pre-adoption compatibility and robustness requirements. No current production corruption is established.

**Recommendation:** do not adopt VERSION 1 as a durable long-lived format without replacing ordinal serialization, enforcing strict EOF/UTF-8 validation, and defining concurrency/transition semantics.

**Status remains DESIGN-ONLY / NO-GO FOR IMPLEMENTATION.** Static source review only; no code changes to Hooker and no tests/build/device experiments.


## 22. Workflow state-machine execution audit against PR #18 source and Teach Hooker design (2026-12-22)

Source snapshot: Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`. Inspected `MainActivity.kt`, `HookerAccessibilityService.kt`, `WorkflowStore.kt`, `WorkflowPhaseTest.kt`, `ChatGptComposerPolicy.kt`, `ResponseSegmentAssembler.kt`, manifest, accessibility service configuration, and `docs/superpowers/specs/2026-12-14-teach-hooker-design.md`.

### 22.1 Source acquisition path is fail-closed but not operational

`MainActivity.startWorkflowSafely()` persists `FINDING_SOURCE_LATEST` and launches the source app. On a qualifying accessibility event, `HookerAccessibilityService` calls `navigateAndCopy()`. The inspected implementation of `navigateAndCopy()` unconditionally calls `markUnknown()`, explaining that app-specific response identity, start/end boundaries, and generation-completion evidence are required.

The clipboard capture handler exists in MainActivity, but in the inspected source the service does not dispatch `ACTION_CAPTURE_SOURCE` or `ACTION_CAPTURE_DESTINATION`; the only service activity launch is `SHOW_STATUS`. No reachable positive acquisition path was identified in the inspected PR #18 source. This is a bounded static call-path finding, not proof that no external/uninspected integration can send those actions.

**Effect:** the normal start-workflow path cannot reach a persisted source response through the reviewed service implementation. The safety stop is correct; the product path is incomplete.

### 22.2 Submission reconciliation is intentionally non-confirming

The service routes both `SUBMITTING_DESTINATION` and `VERIFYING_SUBMISSION` to `reconcileSubmission()`. The separate `verifySubmission()` method is not called by the inspected event dispatch.

`reconcileSubmission()` never marks the response SENT. Even when exactly one matching text node is visible, it returns UNKNOWN because the destination user-message identity anchor is not taught/verified. This avoids falsely claiming delivery, but means no positive SENT transition is implemented in this path.

`MainActivity.captureClipboardSafely(ACTION_CAPTURE_DESTINATION)` requires the source response record already to be SENT before it will accept/persist the destination response. Since the reviewed service reconciliation never sets SENT and no alternate positive producer was found in the inspected paths, the normal end-to-end workflow cannot reach destination capture/completion.

### 22.3 The state machine has no enforced transition contract

`WorkflowStore.save()` accepts any `WorkflowSnapshot` and persists its phase and fields. It does not enforce legal transitions, monotonic state version, workflow/execution identity continuity, or terminal-state immutability.

The test `WorkflowPhaseTest` checks that submission phases are distinct and that uncertain phases are not in a small list with composer-insertion phases. It does not exercise the transition graph, legal/illegal transitions, identity continuity, restart recovery, concurrent writers, or the service-to-activity event path.

Recommendation: define a versioned transition table and enforce it in a single coordinator/repository API, not in UI/service callers. Each transition should bind workflow ID, execution ID, response IDs, record version, evidence reference, and a typed reason. Reject stale versions, illegal edges, identity changes, and mutation of terminal states. UNKNOWN must be an explicit terminal or operator-reconciliation state, not a generic bucket from which ordinary automation resumes.

### 22.4 Phase enum exceeds executable behavior

The phase enum declares acquisition, composer, submission, verification, destination-reply, and terminal states. The inspected service has no demonstrated positive latest-response acquisition path, no SEND-success verification path, and no SENT status producer. The presence of enum values and a response-segment assembler does not establish integration of the full Teach Hooker acquisition protocol.

The Teach Hooker design explicitly requires taught roles for RESPONSE_CONTAINER, SCROLLABLE_CONVERSATION, LATEST_MESSAGE_BOUNDARY, and GENERATION_STATUS; current evidence for those roles is not present in the inspected PR #18 changed-file set. The assembler validates supplied segment metadata but does not itself acquire or authenticate those boundaries from a target application.

### 22.5 Intent and lifecycle boundary

`MainActivity` is exported and accepts arbitrary launch intents at the activity entry point. Its capture action strings are not protected by a signature permission or an app-level caller authorization check in the inspected code. The manifest exposes the launcher activity and declares no intent filters for the custom capture actions, but explicit intents can still target an exported activity.

The capture handler also relies on foreground/window-focus gating and a one-shot in-memory `captureHandled` flag. These are lifecycle guards, not caller authentication or workflow authorization. A caller able to explicitly launch the activity with a capture action could reach the capture handler when its UI has focus, subject to Android platform restrictions and the app's runtime state. No exploit was attempted; this is a static attack-surface observation.

Recommendation: do not expose capture actions on an exported component. Prefer a non-exported internal component or a signature-protected, narrowly scoped entry point. Independently validate that a capture request is bound to the active workflow, expected source/destination package, expected phase, fresh operation nonce, and current foreground target identity. Do not treat window focus as caller authentication.

### 22.6 Required implementation/test gates

Before any adoption:
1. Document the complete phase transition graph, including process-death recovery and all terminal/unknown semantics.
2. Implement a single-writer coordinator with optimistic version checks or equivalent atomic serialization.
3. Demonstrate a positive acquisition route only after all Teach Hooker boundary/generation requirements are evidenced; otherwise remain UNKNOWN.
4. Demonstrate a positive SENT route only with destination user-message identity and evidence sufficient for the approved delivery scope; composer clearing or text visibility alone is insufficient.
5. Bind capture requests to the active workflow and authenticated internal caller; remove untrusted exported capture entry points.
6. Add call-path tests proving which component can trigger each capture action and tests for unauthorized/stale/wrong-phase capture requests.
7. Add transition-table tests for every legal edge and representative illegal edges, including terminal-state mutation, stale version, workflow ID swap, execution ID swap, duplicate events, process death, and concurrent event callbacks.
8. Add integration tests proving that no response is marked SENT or workflow COMPLETED on text-only or ambiguous UI evidence.

**Readiness:** PR #18's current state machine is a fail-closed prototype, not a complete operational transfer workflow. The reviewed path is not end-to-end capable of acquiring, confirming, and completing a transfer. This is a static source assessment; no tests, builds, runtime instrumentation, exploit attempts, or device experiments were performed. No Hooker files were modified.
