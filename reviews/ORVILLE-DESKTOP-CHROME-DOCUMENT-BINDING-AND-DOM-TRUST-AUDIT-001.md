# Desktop Chrome Extension Document-Binding and DOM Trust-Boundary Audit

- Assessment ID: SEIP-DMSC-WEB-002
- Related proposal: SEIP-DMSC-001
- Related assessment: SEIP-DMSC-WEB-001
- Task: SEIP-RESTART-001
- Status: DESIGN / SOURCE-BASED AUDIT; NOT IMPLEMENTED
- Date: 2026-12-22
- Workspace boundary: SEI-perposal only

## 1. Executive result

Chrome exposes useful browser-managed identity fields for a desktop extension: tab ID, frame ID, document ID, sender origin, and navigation lifecycle events. These can support a stronger document-binding design than a page-provided URL or a Chrome package name.

They do **not** prove that DOM content is semantically one complete assistant message, nor that the DOM accurately represents an untampered server-side conversation record. Chrome's own security guidance warns that a hostile page can manipulate DOM relied on by a content script, and that content scripts execute in the same renderer process as the page.

Decision:
- Browser-managed origin/document binding: STRONG DESIGN CANDIDATE.
- Complete designated-message capture: NOT DEMONSTRATED.
- DOM semantic authenticity: NOT PROVIDED BY EXTENSION IDENTITY FIELDS.
- Desktop GPT Web provider: CANDIDATE, NOT QUALIFIED.
- Standard Chrome Android extension route: NOT AVAILABLE, per prior WEB-001 assessment.
- DMSC and all provider interfaces remain draft / unadopted.

## 2. Evidence reviewed

Official Chrome documentation:
1. Tabs API: tab metadata and tab-scoped messaging; tabs API is available to extension service workers and extension pages, not content scripts.
2. Runtime API: MessageSender can include tab, frameId, documentId, documentLifecycle, origin and URL-related context. documentId is available from Chrome 106.
3. WebNavigation API: onCommitted reports documentId, frameId, tabId, URL and document lifecycle. documentId identifies a document and changes when a frame navigates to a new document.
4. Chrome extension security guidance: content scripts run in an isolated world, but hostile pages can manipulate DOM elements the content script relies on; content scripts execute in the same renderer process as the page and are exposed to renderer-compromise/side-channel risks.
5. Content-script documentation: ISOLATED is the default world; MAIN shares the page's JavaScript environment and exposes the injected script to page interference.

These platform APIs are evidence of available metadata and execution boundaries. They are not evidence that a particular ChatGPT DOM selector is correct or that any specific message extraction is complete.

## 3. Identity claims must remain separate

| Claim | Candidate browser evidence | What it establishes | What it does not establish |
|---|---|---|---|
| Browser tab | Browser-generated tabId | Which tab context is addressed | Which semantic message is selected |
| Frame | Browser-generated frameId | Which frame context sent the message | Stable identity across navigation |
| Document | Browser-generated documentId | Which document instance sent the message | DOM content integrity or semantic completeness |
| Origin | Runtime sender origin plus browser tab URL/navigation evidence | Browser-reported origin for the sender/document context | That DOM text is a truthful server-side assistant message |
| Message scope | Versioned DOM selector and structural rules | A candidate DOM subtree | That it is exactly one complete conversation message |
| Snapshot completeness | Stable acquisition procedure plus explicit coverage evidence | At best, evidence under a tested provider contract | Completeness merely from non-empty text, innerText, or a digest |
| Effect target | Re-resolved tab/document/composer identity | Current target context before mutation | Atomicity between recheck and mutation |

No single field may be promoted into a broader claim.

## 4. Required document-binding protocol

The following is a proposed protocol, not implemented code.

### 4.1 Establish browser-managed context

1. The extension service worker receives a browser navigation or tab event.
2. It reads current browser-managed tab metadata through the extension API.
3. It validates the exact HTTPS origin against a narrow allowlist. Do not use suffix-only string checks that accept lookalike hosts.
4. It records a short-lived context tuple:
   - extension installation/version identity;
   - tabId;
   - windowId where relevant;
   - frameId;
   - documentId;
   - sender/browser-reported origin;
   - committed URL/origin;
   - document lifecycle;
   - context generation/expiry.
5. It invalidates the tuple on a new committed document, tab removal, origin change, unexpected lifecycle transition, or failed revalidation.

### 4.2 Bind content-script messages to sender metadata

1. Content script sends a capture request/result through Chrome runtime messaging.
2. The service worker uses browser-supplied MessageSender metadata, not IDs copied from the message payload, as the authoritative source for sender tab/frame/document/origin context.
3. The service worker rejects missing, unexpected, stale, or mismatched sender metadata.
4. The content script's own tabId, documentId, URL, or origin fields are descriptive payload only and must match browser-supplied sender metadata.
5. A content script response is correlated with one pending request nonce and one current context tuple. Nonce correlation prevents accidental response mix-up; it does not authenticate DOM semantics.
6. A late response after navigation or context invalidation is discarded.

### 4.3 Revalidate before any effect

Immediately before a permitted insertion:
- read current tab metadata again;
- verify exact tabId and current URL/origin;
- verify the active document identity using current browser navigation/frame context;
- require the content-script sender to match the original frameId/documentId;
- request a fresh composer resolution from that same document;
- verify target uniqueness, editability, focus and known-empty state;
- reject if any field is absent, changed, stale or ambiguous.

A browser document binding does not make the check-and-DOM-mutation atomic. The remaining race must be disclosed. No fallback to another tab, frame, document or same-origin page is permitted.

## 5. DOM trust boundary

Chrome's isolated world protects the content script's JavaScript namespace from ordinary page scripts; it does not create an immutable DOM. The page and content script share access to the DOM. Chrome's security guidance explicitly warns that a hostile page can manipulate DOM structures a content script depends on.

Consequences:
- A selector match is not a trusted semantic assertion.
- innerText, textContent, accessibility labels, data attributes and class names are page-controlled presentation data.
- A page can insert, remove, reorder, hide, collapse or replace DOM nodes.
- A mutation observer reports observed mutations in its configured scope; it does not certify that the chosen subtree was complete before observation began or that all semantic message content is represented there.
- A DOM digest only binds the extracted bytes. It does not prove who authored them, that they came from the server, or that the selected subtree is complete.
- The extension's isolated world does not protect against a compromised renderer process.

The provider therefore needs a tested, versioned message-scope contract and an explicit threat model for hostile or malformed DOM. If the intended trust model requires cryptographic proof of server-authored message content, ordinary DOM access does not supply that proof.

## 6. Completeness evidence: minimum provider dossier

Before qualification, the provider must demonstrate all of the following against a controlled corpus and live UI versions:

1. **Boundary definition:** exact DOM boundary rules for one designated message, including nested structures and message container relationships.
2. **Whole-message coverage:** long messages, code blocks, tables, citations, math, images/alt text, collapsed sections, and continuation controls are either completely represented or cause rejection.
3. **Virtualization:** off-screen/unmounted portions are detected; no inference that a rendered node is the entire message.
4. **Mutation stability:** capture is invalidated if relevant DOM changes during or immediately after extraction.
5. **Ambiguity:** zero or multiple candidate message containers reject.
6. **Selector drift:** unknown UI structure or selector version rejects rather than silently falling back to generic page text.
7. **Provenance boundary:** the provider states exactly what is browser-authenticated (tab/frame/document/origin) and what remains page-controlled (DOM content and semantic structure).
8. **Negative corpus:** adversarial page DOM with decoy message containers, hidden text, duplicated commands, reordered nodes, nested quoted/fenced content, and fake data attributes.
9. **Privacy:** no raw conversation body in persistent logs by default; diagnostics retain bounded references/status only.
10. **Effect isolation:** capture and parse do not mutate the composer; effect path revalidates the exact same document and never submits.

A successful run on a small set of ordinary messages is not sufficient evidence for all message forms or future ChatGPT UI versions.

## 7. Additional conformance cases

These extend WEB-EXT-01..22 in WEB-001; they are proposed only.

- WEB-BIND-01: MessageSender tabId differs from payload tabId; reject and record mismatch.
- WEB-BIND-02: MessageSender documentId differs from the context tuple; reject.
- WEB-BIND-03: frameId remains constant while documentId changes after navigation; invalidate old snapshot.
- WEB-BIND-04: sender origin is opaque or differs from the exact allowlisted origin; reject.
- WEB-BIND-05: content script sends a late response after a new onCommitted event; discard.
- WEB-BIND-06: document lifecycle is prerendered/cached or otherwise not active for the intended interaction; reject pending explicit lifecycle policy.
- WEB-BIND-07: tab is moved between windows; verify window binding policy and reject stale window assumptions.
- WEB-BIND-08: content script is compromised or page DOM is adversarial; service worker must not accept payload-supplied identity as browser truth.
- WEB-BIND-09: page inserts a decoy element with expected selectors and command text; provider must reject ambiguity or prove its scope rule.
- WEB-BIND-10: hidden/collapsed content contains a second active command; provider must capture it or reject completeness.
- WEB-BIND-11: mutation occurs after capture but before parse; invalidate or bind parser to immutable snapshot bytes and current snapshot generation.
- WEB-BIND-12: mutation occurs after parse but before effect; reject stale snapshot/effect context.
- WEB-BIND-13: same tab navigates to a lookalike hostname; reject exact-origin mismatch.
- WEB-BIND-14: service worker restarts while a request is pending; discard orphaned request and fail closed.
- WEB-BIND-15: content script returns valid text but no browser-supplied sender context; reject.
- WEB-BIND-16: document identity is correct but message boundary is ambiguous; reject independently of identity success.

## 8. Updated decision matrix

| Capability | Desktop Chrome extension | Status |
|---|---|---|
| Exact browser origin | Browser-managed tab/sender/navigation metadata | DOCUMENTED PRIMITIVE; IMPLEMENTATION NOT TESTED |
| Tab/frame/document binding | tabId + frameId + documentId + sender metadata | DOCUMENTED PRIMITIVE; PROTOCOL PROPOSED |
| Navigation invalidation | webNavigation lifecycle events | DOCUMENTED PRIMITIVE; IMPLEMENTATION NOT TESTED |
| DOM inspection | Isolated-world content script | DOCUMENTED PRIMITIVE |
| DOM semantic integrity | No browser-provided proof of assistant-message semantics | NOT PROVIDED |
| Complete designated message | Requires provider-specific boundary/corpus evidence | NOT DEMONSTRATED |
| Same-document effect revalidation | Feasible design using browser metadata and content-script checks | CANDIDATE; NON-ATOMIC RACE REMAINS |
| DMSC conformance | Requires all identity, scope, completeness and effect gates | NOT QUALIFIED |
| Chrome Android extension route | Standard Chrome does not support extension installation | NOT AVAILABLE |

## 9. Recommendation

Do not start extension implementation yet. First obtain:
- a target-platform decision confirming desktop Chrome is in scope for GPT Web;
- a controlled ChatGPT DOM corpus covering ordinary and adversarial message forms;
- a versioned message-boundary specification;
- a provider prototype that emits DMSC snapshots and explicit rejection reasons;
- conformance evidence for WEB-EXT and WEB-BIND cases;
- a documented residual TOCTOU and renderer-compromise model.

If the target is only Chrome on Android, this desktop extension design is not a substitute. If complete message capture cannot be demonstrated on desktop, classify the surface NOT QUALIFIED under DMSC rather than weakening the contract.

## 10. Limits and status

- This audit is based on official Chrome API/security documentation and the existing SEI-perposal WEB-001/DMSC proposals.
- No ChatGPT DOM selectors were inspected or validated.
- No extension source code was created or executed.
- No browser extension was installed.
- No tests, builds, live browser interactions, device actions, permission changes, notifications, sends, or external messages were performed.
- This is a design/source audit, not an implementation, security certification, or Owner adoption.
- Technical SEI Memory Gate remains BLOCKED for gated engineering.
- Only SEI-perposal may be modified under the current Owner authorization.
