# Desktop Chrome Extension Feasibility Assessment for DMSC

- Assessment ID: SEIP-DMSC-WEB-001
- Related proposal: SEIP-DMSC-001
- Task: SEIP-RESTART-001
- Status: Evidence-based design assessment; no implementation
- Date: 2026-12-22
- Write boundary: SEI-perposal only

## 1. Executive decision

A Chrome extension is a plausible candidate provider for desktop GPT Web, because Chrome exposes tab metadata including URL when the extension has relevant permissions, host-scoped access and script injection, content scripts that can inspect page DOM, and extension service-worker/content-script messaging.

But this route is not available in standard Google Chrome on Android. Google Chrome Web Store help says extensions can only be used on computers and cannot be installed on mobile devices, even in desktop mode.

Therefore:
- Desktop GPT Web: CANDIDATE PATH — NOT QUALIFIED. A narrowly scoped extension could provide stronger origin and tab identity evidence than Android Accessibility package metadata.
- ChatGPT Web in Chrome on Android: STANDARD CHROME EXTENSION PATH NOT AVAILABLE.
- Native ChatGPT Android: unchanged; requires a separate native acquisition provider and still lacks demonstrated complete-message capture.

No browser extension exists in the inspected Shouter source evidence. Bounded GitHub code searches for manifest.json, chrome.runtime.onMessage, chrome.tabs.query and content_scripts returned no indexed matches in Shouter; code-index coverage is not proof of repository-wide absence.

## 2. Official sources inspected

1. Google Chrome Web Store Help — Fix problems with apps, extensions, or themes:
   https://support.google.com/chrome_webstore/answer/1698338
   States that extensions and themes can only be used on computers and cannot be installed on mobile devices, even in desktop mode.

2. Google Chrome Help — Install and manage extensions:
   https://support.google.com/chrome/answer/2664769
   Describes desktop extension installation and phone "Add to Desktop" behavior. This is not installation into Chrome for Android.

3. Chrome for Developers — chrome.tabs API:
   https://developer.chrome.com/docs/extensions/reference/api/tabs
   Documents tab metadata and permission behavior. The Tabs API is available to extension service workers and extension pages, not content scripts. The tabs permission and host permissions control access to sensitive tab properties such as URL, pending URL, title and favicon URL.

4. Chrome for Developers — Extensions development overview:
   https://developer.chrome.com/docs/extensions/develop
   Describes content scripts as scripts that run in web pages, use the DOM, and communicate with their parent extension. Describes activeTab and its temporary permission model.

5. Chrome for Developers — chrome.scripting API:
   https://developer.chrome.com/docs/extensions/reference/api/scripting
   Describes programmatic script injection and the required scripting plus host/activeTab permissions.

6. Chrome for Developers — userScripts isolated worlds:
   https://developer.chrome.com/docs/extensions/reference/api/userScripts
   Describes isolated execution worlds. Isolation separates JavaScript environments; it does not make the host page DOM itself an authenticated source of semantic truth.

## 3. Capability assessment

| DMSC requirement | Desktop Chrome extension primitive | Assessment |
|---|---|---|
| GPT Web origin | Extension service worker can inspect tab URL under appropriate host/tabs permissions | STRONG CANDIDATE; requires exact origin validation |
| Tab identity | Browser tabs API exposes tab identity to extension contexts | CANDIDATE; bind every message and effect to exact tab |
| Page DOM access | Content script reads page DOM | CANDIDATE; DOM semantics and selectors are app-specific |
| Message boundary | DOM structure/selectors can identify candidate message containers | NOT DEMONSTRATED; requires versioned selector and ambiguity strategy |
| Complete message text | Read complete candidate container text/DOM | NOT GUARANTEED; virtualization, hidden/collapsed content, edits, streaming, nested structures and selector drift must be tested |
| Snapshot freshness | Mutation observation and re-read can detect some changes | PARTIAL; no atomic DOM snapshot/effect transaction |
| Origin-to-content binding | Service worker validates tab URL then communicates with content script | CANDIDATE; bind tab/frame/document and reject navigation races |
| Same-tab composer effect | Content script can locate DOM composer in its tab | CANDIDATE; revalidate exact tab/document and empty/focused state immediately before insertion |
| Android Chrome extension availability | Standard Chrome Android does not support extension installation | UNAVAILABLE |
| SEI Memory Gate | No extension automatically supplies trusted SEI agent identity/task-role authority | NOT PROVIDED |

## 4. Proposed desktop architecture (not implemented)

### 4.1 Components

1. Extension service worker
   - Receives browser tab/navigation lifecycle events.
   - Validates the exact allowed origin, initially a strict HTTPS origin allowlist for ChatGPT Web.
   - Maintains a short-lived tab/document binding.
   - Owns privileged extension APIs and permission checks.
   - Does not parse raw conversation content itself unless required.

2. Content script
   - Runs only on the allowed ChatGPT Web origin.
   - Locates candidate message containers using versioned selectors.
   - Extracts one designated message candidate and bounded structural evidence.
   - Returns capture status, not a self-asserted complete boolean unsupported by evidence.
   - Does not send, submit, or mutate composer as part of observation.

3. DMSC adapter
   - Converts provider output to the platform-neutral DMSC envelope.
   - Binds the snapshot to origin, tab, frame/document context and selector version.
   - Rejects stale navigation, multiple candidate messages, selector ambiguity and partial capture.

4. Platform-neutral parser
   - Receives only one accepted complete snapshot.
   - Applies the Owner-approved exact command grammar to the entire designated message.
   - Rejects multiple active commands.

5. Effect adapter
   - Separate from observation.
   - Revalidates the same tab/document/origin and target composer immediately before any permitted insertion.
   - No automatic Send/Submit.
   - If navigation, document replacement, focus change, or target ambiguity occurs, no effect.

### 4.2 Origin validation

A content script running on a page is not by itself an independent origin attestation. The extension service worker should validate browser tab metadata against an exact allowlist and bind the resulting origin decision to the specific tab and current document context.

Do not accept:
- a URL string supplied by page DOM;
- a page title or favicon as origin proof;
- an origin inferred from package name;
- a stale tab URL after navigation;
- broad wildcard host permissions when a narrow host permission suffices.

A host permission for the target site is a meaningful privilege. It should be limited to the exact required origin, disclosed to the user, and not expanded to all websites for convenience.

### 4.3 Message completeness

DOM access improves the available evidence but does not magically make completeness true.

Potential failure cases:
- message text virtualized or only partially mounted;
- long message collapsed behind "continue reading";
- code blocks, tables, citations, or nested elements omitted by naive innerText extraction;
- hidden DOM nodes that do not correspond to visible message content;
- stale selector after a ChatGPT UI update;
- multiple candidate containers selected;
- message changes during extraction;
- assistant message split into multiple DOM subtrees;
- DOM contains quoted or fenced text that parser must treat as inactive;
- content inserted by extensions or page scripts changes the DOM between capture and effect.

The provider must define which DOM subtree constitutes the designated message and demonstrate its extraction against a controlled corpus. A querySelector success or non-empty innerText is not a completeness attestation.

## 5. Permission and privacy posture

Prefer a narrow Manifest V3 permission design:
- host access only to the exact ChatGPT Web origin required;
- use the least powerful available tab permission model;
- avoid all_urls;
- do not collect browsing history or unrelated tabs;
- do not persist message text by default;
- keep capture evidence minimal and short-lived;
- avoid logging message bodies, notification payloads, or user drafts;
- separate read-only capture from composer insertion;
- require explicit user installation and permission approval.

The Chrome tabs API distinguishes host permissions from the tabs permission and notes that host permissions can expose sensitive tab properties and enable interaction with matching tabs. Treat those permissions as a security boundary, not boilerplate.

## 6. Navigation and race handling

Required checks:
1. service worker receives candidate event and obtains current tab metadata;
2. exact origin allowlist passes;
3. content script is bound to that tab and current document;
4. one candidate message scope is selected;
5. complete snapshot is acquired and versioned;
6. parser evaluates the entire snapshot;
7. before any effect, extension rechecks tab URL and document binding;
8. content script re-resolves the target composer in the same document;
9. target must be editable, focused, empty, and unambiguous;
10. insertion-only effect is requested; no submit action.

A navigation between steps invalidates the snapshot and effect context. Rechecking narrows but may not eliminate all TOCTOU races. If the browser API cannot atomically bind revalidation to DOM mutation, the residual race must be documented and tested.

## 7. Desktop versus Android decision

| Target | Candidate provider | Current decision |
|---|---|---|
| GPT Web on desktop Chrome | Chrome extension + service worker + content script | CANDIDATE; NOT QUALIFIED |
| GPT Web on Chrome Android | Standard Chrome extension | NOT AVAILABLE |
| GPT Web on Android via a different extension-capable browser | Browser-specific extension provider | OUT OF SCOPE; not equivalent to Chrome and requires separate Owner/product decision |
| Native ChatGPT Android | Accessibility-based native provider | NOT QUALIFIED; DMSC completeness unresolved |

Do not recommend switching browsers on the Owner's device as an assumed solution. That changes the target platform and trust surface and requires explicit product/Owner selection.

## 8. Proposed conformance tests

- WEB-EXT-01: exact allowed ChatGPT Web origin; accept origin identity.
- WEB-EXT-02: lookalike hostname or subdomain outside allowlist; reject.
- WEB-EXT-03: non-HTTPS or unexpected scheme; reject.
- WEB-EXT-04: Chrome tab navigates after origin check; invalidate binding.
- WEB-EXT-05: tab ID reused/replaced or document changes; reject stale snapshot.
- WEB-EXT-06: content script message arrives from unexpected tab/frame; reject.
- WEB-EXT-07: no matching message container; reject.
- WEB-EXT-08: multiple candidate message containers; reject ambiguity.
- WEB-EXT-09: virtualized/partially mounted message; reject incomplete capture.
- WEB-EXT-10: collapsed/hidden continuation; reject incomplete capture.
- WEB-EXT-11: long multiline message with code blocks/tables/citations; compare exact extraction to controlled source corpus.
- WEB-EXT-12: message mutates during capture; reject or reacquire stable version.
- WEB-EXT-13: command in first DOM fragment and second active command in another fragment; full-message parser rejects multiple.
- WEB-EXT-14: quoted/fenced command-looking text; no command.
- WEB-EXT-15: prose before and after one valid standalone command; recognize one.
- WEB-EXT-16: wrong origin after parse but before effect; no effect.
- WEB-EXT-17: composer replaced or focus changes before insertion; no effect.
- WEB-EXT-18: existing non-empty draft; no insertion.
- WEB-EXT-19: assert no Enter, click-send, submit, or network-send path.
- WEB-EXT-20: missing host permission, service worker restart, messaging timeout; fail closed.
- WEB-EXT-21: permission request only targets exact origin; no broad site access.
- WEB-EXT-22: no message body retained in logs or persistent storage by default.

No tests have been executed.

## 9. Findings and recommendations

1. The desktop extension route is materially more promising than Android Accessibility for GPT Web origin and tab identity.
2. It still does not establish complete designated-message capture until a specific ChatGPT DOM boundary is empirically validated.
3. Standard Chrome on Android does not support extensions, so this path cannot solve the mobile Chrome surface.
4. Keep Native ChatGPT Android and desktop GPT Web as separate provider implementations with one shared DMSC envelope and parser.
5. Do not create a Shouter implementation or change canonical SEI from this assessment. First produce a provider capability dossier and test corpus for desktop GPT Web.
6. If the Owner's actual GPT Web target is only Chrome on Android, mark the conventional Chrome-extension option unavailable rather than quietly substituting a different browser.

## 10. Status

- Desktop Chrome tab/origin APIs: DOCUMENTED.
- Desktop content-script DOM access: DOCUMENTED.
- Desktop extension as DMSC provider: CANDIDATE, NOT QUALIFIED.
- ChatGPT DOM message-boundary completeness: NOT DEMONSTRATED.
- Standard Chrome Android extension support: NOT AVAILABLE.
- Native ChatGPT Android provider: NOT QUALIFIED.
- DMSC: DRAFT, NOT ADOPTED.
- SEI technical Memory Gate: BLOCKED for gated engineering.

No code, tests, builds, browser extension installation, browser interactions, device actions, permission changes, notifications, sends, or external messages were performed. Only SEI-perposal is modified.