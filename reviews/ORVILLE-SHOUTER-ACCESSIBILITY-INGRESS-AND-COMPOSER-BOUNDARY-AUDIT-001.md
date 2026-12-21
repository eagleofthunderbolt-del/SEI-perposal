# ORVILLE — Shouter Accessibility Ingress and Composer Boundary Audit

**Date:** 2026-12-22  
**Task:** SEIP-RESTART-001  
**Classification:** Exact-PR-patch source audit; proposal-side review only  
**Write boundary:** SEI-perposal only  
**Canonical SEI / Shouter / Odin / Hooker / Notion:** read-only

## 1. Procedural context

Procedural context check: **PASS_WITH_LIMITATIONS** for read-only source inspection and proposal-side reporting. The technical Memory Gate remains BLOCKED for gated engineering. No implementation, tests, builds, device actions, or external messages were performed.

This audit examines exact Shouter PR patches, rather than relying on PR titles or descriptions:
- PR #37: head `df42153c6d02105ad3dde0fca38f0445d5e9b674`.
- PR #40: head `bda4a9a77b8c005abf45892ef2a5dffc56311086`.
- PR #43: head `8af3e9a21970d535d75bb51034031dbf2652e176`.

All are draft/unmerged branches. Patches were retrieved from the exact PRs. This is a source-level review, not proof of deployed behavior.

## 2. Executive conclusion

The insertion adapter in PR #37 is meaningfully fail-closed against overwriting an existing draft and against inserting into a different application package. However, the ingress pipeline in PR #37/#40/#43 does **not** establish the current Owner-required designated-message snapshot and intended-surface identity.

Four material findings:

1. **F-INGRESS-01 — Chrome package identity is not GPT Web surface identity.** The allowlist accepts `com.android.chrome`, which can represent any Chrome page. It does not verify that the event belongs to the intended ChatGPT Web origin/site. The Shouter diagnostics documentation itself says Chrome observation can include any page in Chrome.
2. **F-INGRESS-02 — Event-source text is not a complete designated-message snapshot.** The code reads one changed accessibility source node or one event text item. It does not establish that the entire intended message was captured, that it was not clipped, or that no second command exists elsewhere in that message.
3. **F-INGRESS-03 — PR #43 retains a fallback for window-content events when the source is unavailable.** It parses individual event text items for `TYPE_WINDOW_CONTENT_CHANGED` even if `event.source` is null or source access failed. This bypasses the stated non-editable-source proof for those fallback items. It does not establish the intended message scope or provenance.
4. **F-COMPOSER-01 — Insertion is app-scoped, not originating-window/message-scoped.** PR #37's inserter obtains `rootInActiveWindow`, checks package equality, then finds the focused input. It does not bind the target to the exact originating window ID or originating message event. Same-package multiple-window/split-screen ambiguity remains.

These are source-contract gaps. This audit does not claim a demonstrated live exploit.

## 3. Exact source behavior

### 3.1 PR #37: ingress

The accessibility service:
- obtains the event's package, event type and content-change flags;
- checks the package against the two-package allowlist;
- rate-limits processing;
- reads the text of one changed source node;
- skips source nodes marked editable;
- for a null source text or unavailable source, can use an individual event text item fallback subject to the event path;
- passes the selected text to the command bridge/parser;
- processes recognized ImDeactivating commands through the effect coordinator.

The parser input is a source-node value or one event text item, not a reconstructed full message object. The implementation explicitly avoids joining event items and combining separate events. Avoiding joins is good, but it does not turn one fragment into a complete message snapshot.

### 3.2 PR #37: composer insertion

`FocusedComposerTextInserter`:
1. reads `service.rootInActiveWindow`;
2. rejects if root package differs from the command origin package;
3. calls `findFocus(FOCUS_INPUT)`;
4. checks target package, editable state, focused state and `target.text?.length == 0`;
5. calls `ACTION_SET_TEXT` with the activation text;
6. does not invoke Send/submit.

Positive controls:
- refuses to overwrite non-empty drafts;
- rejects missing root/focused input;
- checks application package against command origin;
- uses ACTION_SET_TEXT only;
- does not read/store the full existing draft.

Limit:
- the originating envelope carries a package-level `CommandOrigin`, not the exact Android event window ID.
- `rootInActiveWindow` is a later active-window lookup; checking package equality does not prove it is the same originating window in a multi-window environment.
- the code does not bind insertion to an immutable message/event snapshot or an event-scoped window identity.

### 3.3 PR #40

PR #40 integrates the focused empty-composer insertion path into the service. Its description and patch show ACTION_SET_TEXT-only insertion, no Send, with notification actions still disconnected in that increment.

The source still consumes the same event-oriented ingress model. PR #40 does not add a complete-message capture provider or an authoritative ChatGPT Web site-origin check.

### 3.4 PR #43: source policy and fallback

PR #43 adds `CommandSourcePolicy`:
- a source node marked editable is rejected;
- event-text fallback is rejected for `TYPE_VIEW_TEXT_CHANGED` when the source is unavailable;
- fallback remains allowed for other event types when the source is unavailable.

The service's fallback path reads individual event text items when permitted. The patch also broadens `TYPE_WINDOW_CONTENT_CHANGED` acceptance to all content-change subtypes.

This leaves a concrete distinction:
- source present and non-editable: source text can be parsed;
- source absent on a window-content event: event text items can still be parsed without a source-node editability check.

Thus PR #43 reduces one composer-typing hazard but does not establish that every accepted fallback item came from a complete posted message. The fallback branch is not proof of message completeness or intended surface identity.

## 4. Owner-contract comparison

| Owner requirement | PR #37/#40/#43 evidence | Result |
|---|---|---|
| Intended surface identity | Package allowlist includes ChatGPT Android and Chrome | PARTIAL; Chrome package is not ChatGPT Web origin |
| Designated message scope | One event source node or one event text item | NOT DEMONSTRATED |
| Complete current message snapshot | No message-snapshot assembler/attestor in inspected patches | NOT DEMONSTRATED |
| Reject clipped/truncated/ambiguous capture | Text-size cap and event-item boundaries exist; no complete-message capture proof | NOT DEMONSTRATED |
| Command may appear anywhere within message | Parser can process selected text value; selected value may be a fragment | PARTIAL / scope unproven |
| Multiple active commands rejected across entire message | Event/parser-level ambiguity checks do not establish whole-message scan | NOT DEMONSTRATED |
| Ignore commands in quoted/fenced content | Not established by the inspected Android ingress patches as a full-message context rule | NOT DEMONSTRATED |
| No composer-triggered execution | Editable source rejection added in PR #43; fallback caveat remains for source-unavailable window events | PARTIAL |
| ImDeactivating insertion-only | PR #37/#40 use ACTION_SET_TEXT and no Send | SOURCE-LEVEL MATCH |
| Insert only in originating surface | Package equality check; no exact window identity binding | PARTIAL |
| No automatic submission | PR #37/#40 match; PR #41 adds IME submission and is incompatible | PR #37/#40 MATCH, PR #41 CONFLICT |

The table is limited to the exact patches inspected; it is not a full repository audit of every later branch.

## 5. Additional safety observations

### 5.1 Event loss and ambiguity

PR #43 sets a 500 ms rate limit and a 500 ms Android notification timeout. Its documentation says events can be dropped or batched. This is an availability limitation, not by itself a safety failure. A command missed by the observer must not be reconstructed from stale fragments or silently treated as accepted.

### 5.2 Chrome origin

The service's package-level allowlist cannot distinguish ChatGPT Web from unrelated sites open in Chrome. If the Owner's target is specifically GPT Web, a trusted and robust surface identity signal is required. URL text appearing somewhere in a page's accessibility tree is not automatically authoritative origin proof.

### 5.3 Same-package window race

Package equality is weaker than event-window equality. If multiple Chrome windows or split-screen contexts exist, `rootInActiveWindow` can refer to a different active window from the one that emitted the command event, even though the package matches. The current inserter rejects different package, but does not reject same-package wrong-window selection.

### 5.4 Accessibility author role

A non-editable node is not proof that the text is an assistant-authored message. This audit does not propose adding a brittle role classifier. The current Owner clarification requires inspection of the designated conversation-content snapshot and exact parser syntax, not a guessed author-label heuristic. The missing piece is a trustworthy message boundary/snapshot contract.

## 6. Proposed acceptance contract for a future candidate

Before any platform effect is enabled, the adapter should produce a typed observation with at least:

- exact intended surface identity (native ChatGPT package or verified ChatGPT Web origin in Chrome);
- stable source-window identity and event/window binding;
- designated message identity or a clearly specified snapshot scope;
- complete message text snapshot and capture-completeness status;
- explicit clipping/truncation/ambiguity state;
- snapshot observation time/version and invalidation rule;
- exact parser result over the entire designated message;
- no-action result for unavailable or untrusted fields.

The capture provider must establish that the snapshot is complete for the designated message. A caller-supplied `complete=true` flag without a trusted acquisition mechanism is not proof.

The composer adapter should bind insertion to the same originating app/window context and revalidate that context immediately before ACTION_SET_TEXT. If the exact originating window cannot be resolved, it should reject rather than fall back to whichever same-package window is active.

The command parser should receive the complete designated message snapshot once, scan all active command lines across the whole message, and reject multiple active commands. It should apply the Owner's quoted/fenced-content and exact standalone-line grammar to that complete snapshot.

## 7. Required tests (proposal only)

- ING-01: ChatGPT Android package, designated complete message, one valid command.
- ING-02: Chrome package on non-ChatGPT website, command-looking text, no action.
- ING-03: Chrome ChatGPT Web origin verified by trusted surface provider, one valid command.
- ING-04: source unavailable, window-content event text contains a command, no action unless complete-message snapshot is independently established.
- ING-05: source node non-editable but represents an incomplete fragment, no action.
- ING-06: valid command in first fragment plus second command in later fragment of same message, reject whole message as ambiguous.
- ING-07: valid command split across fragments, no joining and no action unless full snapshot provider reconstructs the complete message under its contract.
- ING-08: clipped/truncated designated message, no action.
- ING-09: quoted or fenced command-looking text, no action.
- ING-10: prose before and after one valid standalone command line, recognize exactly one command.
- ING-11: same-package multi-window event; active window changes before insertion, reject wrong-window target.
- ING-12: originating window closes or changes package before insertion, reject.
- ING-13: editable composer source, no action even if text is a syntactically valid command.
- ING-14: no focused input, non-empty input, stale focus or unknown text length, reject insertion.
- ING-15: ACTION_SET_TEXT only; assert no IME action, Send click, submit or network side effect.
- ING-16: rate-limit event loss does not cause stale or partial snapshot reuse.

No tests were executed in this audit.

## 8. Recommendation

Do not promote PR #37/#40 as an end-to-end current-contract candidate yet. Their insertion-only behavior is a useful component, but the upstream observation contract is not strong enough.

PR #43's editable-source guard is worth preserving as a safety property, but its event-text fallback for source-unavailable window-content events must not be mistaken for complete-message provenance.

The next design step should be a platform-neutral **Designated Message Snapshot Contract** with a narrow Android acquisition interface. It should explicitly separate:
1. surface identity;
2. window identity;
3. designated-message boundary;
4. snapshot completeness and truncation;
5. whole-message parser semantics;
6. effect authorization and same-window revalidation.

This is proposal-only. Do not change Shouter or canonical SEI under this task.

## 9. Status

- PR #37/#40 insertion-only composer path: source-level behavior present.
- PR #43 editable-source guard: source-level behavior present, with source-unavailable window-event fallback remaining.
- Complete designated-message snapshot: NOT DEMONSTRATED.
- GPT Web origin identity in Chrome: NOT DEMONSTRATED.
- Exact originating-window binding: NOT DEMONSTRATED.
- Whole-message multiple-command and quote/fence enforcement at adapter boundary: NOT DEMONSTRATED.
- SEI Memory Gate / trusted identity / task-role enforcement: NOT DEMONSTRATED.
- Physical device behavior: UNKNOWN / NOT TESTED.
- Technical Memory Gate for gated engineering: BLOCKED.

No tests, builds, deployments, device actions, permission changes, live app interactions or external messages were performed. Only SEI-perposal is authorized for writes; canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
