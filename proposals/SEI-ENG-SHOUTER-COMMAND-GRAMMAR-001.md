# SEI Engineering Proposal: Shouter Command Grammar Alignment

- **Proposal ID:** SEI-ENG-SHOUTER-COMMAND-GRAMMAR-001
- **Status:** Evidence-backed compatibility finding; resolution proposed, not adopted
- **Date:** 2026-12-21
- **Workspace:** SEI-Proposals only
- **Canonical SEI impact:** None
- **Shouter repository impact:** None; inspection only

## 1. Executive summary

A command-format mismatch exists between the current Shouter `main` README and the archived Android parser/contract snapshot.

The current `main` README requires a fresh UUID v4 for every separate command and shows the activation form:

```text
//Shouter-ImDeactivating id=<UUIDv4>
```

The archived Android parser at commit `743a315d602c94daef999ca862ae8ba18b9804e9` does not accept that suffix. It matches the bare token and rejects any nonblank suffix for the activation action. The archived contract also defines the three literal command strings without an ID field.

However, commit `0aa85d4306a6d90f83cf7aa82153c1320432b2b8` removed the Android application source from Shouter `main`, leaving the Android parser evidence on the archive branch. Therefore this is a confirmed cross-version/documentation compatibility mismatch, not proof that the current `main` implementation rejects UUID-bearing commands.

## 2. Evidence

### E1 — Current main README

File: `working-app/README.md` on Shouter `main`  
Blob SHA: `c9bec71994a9bfdc6a6721786dfd16cf797ba695`

It states:
- Every separate command must have a fresh UUID v4.
- The same command keeps the same ID when it is observed again.
- The three examples use `id=<UUIDv4>`.
- UUIDs are checked and each UUID is attempted once per service session.

### E2 — Archived parser

File: `app/src/main/java/org/hei/shouter/core/ShouterCommandParser.kt`  
Commit: `743a315d602c94daef999ca862ae8ba18b9804e9`  
Blob SHA: `ff70d46397034aa75c9702293de1e0343fa44344`

The parser:
1. Matches a configured token if the line equals the token or the token is followed by whitespace.
2. Computes the remaining suffix after the token.
3. For `INSERT_ACTIVATION_TEXT`, rejects any nonblank suffix with `Activation command does not accept a payload`.
4. For notification actions, expects the suffix to be one balanced, non-empty parenthesized payload. An `id=<UUIDv4>` prefix is not accepted by that grammar.

### E3 — Archived parser tests

File: `app/src/test/java/org/hei/shouter/core/ShouterCommandParserTest.kt`  
Commit: `743a315d602c94daef999ca862ae8ba18b9804e9`  
Blob SHA: `3c5e4a99ce5d916f9da75edac9bd170ad0066fa6`

The tests cover bare activation commands and explicitly reject an activation payload. They do not test UUID-bearing commands or UUID deduplication.

### E4 — Archived shared contract

File: `docs/SHOUTER-CONTRACT-v1.0.md`  
Commit: `743a315d602c94daef999ca862ae8ba18b9804e9`  
Blob SHA: `a463274202558121c56406e78a444f7aa41e2290`

It specifies the three literal command strings at the end of a completed AI response and says no wrapper, extra wire marker, or alternate syntax is permitted. It does not describe the UUID field now shown by the main README.

### E5 — Main branch transition

Shouter commit `0aa85d4306a6d90f83cf7aa82153c1320432b2b8`, titled “Keep only the Shouter plugin project on main”, removes the previous Android `app/` source and tests from `main`. The branch `archive/pre-plugin-only-main-2026-12-20` retains that source snapshot.

This matters because E2–E4 are archived implementation/contract evidence, not the current main-branch parser implementation.

## 3. Finding and confidence

**Confirmed:** The current main README wire examples and the archived parser/contract grammar are incompatible.

**Not established:** Whether the current Shouter main branch has a replacement parser that correctly handles UUID-bearing commands. The Android parser is absent from current main at the inspected commit.

**Not established:** Whether the UUID requirement supersedes the archived v1.0 contract by an Owner-approved decision. The repository materials inspected do not provide that decision record.

## 4. Proposed resolution

Do not silently treat either document as authoritative over the other. The Owner should designate the active wire grammar and version.

If the current README's UUID requirement is authoritative, the next implementation candidate should:
- Parse the exact command token plus exactly one `id=<UUIDv4>` field.
- For notification commands, parse the parenthesized payload separately from the ID field.
- Reject missing, malformed, duplicate, or extra fields.
- Preserve the same ID when the same command is observed again.
- Enforce once-per-ID processing with explicit persistence/session semantics, and distinguish attempted, succeeded, failed, and uncertain outcomes.
- Update the shared contract and all platform adapters to the same grammar.

If the archived v1.0 bare-token grammar remains authoritative, the README's UUID syntax and UUID deduplication claims must be revised instead. Do not mix the two grammars.

## 5. Required regression tests if UUID syntax is adopted

1. Accept each of the three exact command tokens with a valid UUID v4.
2. Reject a missing ID.
3. Reject malformed UUIDs and non-v4 UUIDs.
4. Reject duplicate `id` fields and unknown extra fields.
5. Accept a notification payload only after the ID field and only when balanced and non-empty.
6. Reject activation payloads after the ID field.
7. Preserve the same command ID across repeated observations.
8. Reject or suppress duplicate execution of an already-attempted ID according to the Owner-approved retry policy.
9. Verify command extraction only from the required terminal assistant response, not an earlier user message or arbitrary visible transcript text.
10. Bind the execution outcome to the exact ID and source window; test uncertain outcomes without blind retry.

## 6. Scope and authority

- This proposal changes no Shouter files.
- This proposal changes no canonical SEI files, branches, issues, policies, or workflows.
- No parser implementation, test modification, merge, or deployment is authorized.
- The proposed grammar decision remains subject to Owner authority.
- A successful parser unit test would not establish Android UI integration or device acceptance.

## 7. Decision record

- **Evidence collection:** Completed read-only inspection
- **Current main parser verification:** Pending; parser source not present in inspected main snapshot
- **Grammar authority decision:** Pending Owner
- **Implementation authorization:** Not granted
- **Adoption:** Not granted


## 8. Addendum — Owner-directed grammar authority located (2026-12-21)

This addendum supersedes the earlier statements in Sections 3, 4, and 7 that the active grammar authority decision was pending.

### E6 — Canonical SEI Owner-facing protocol

File: `docs/OWNER-FACING-RESPONSE-AND-SHOUTER-COMMAND-PROTOCOL.md` on canonical SEI `main`  
Commit: `e8d858dba2fa399dd68f009e06d682d034995aa0`  
Blob SHA: `4e7e1ed8347b2b795a5d7420b936937d0f213dd9`  
Effective date stated in the document: 2026-12-20

The Owner-directed protocol explicitly requires exactly one terminal command per Owner-facing response. Its default is `//Shouter-ImDeactivating id=<UUIDv4>`; the UUID is part of command identity; a fresh UUIDv4 is required for each distinct newly issued command; `ImDeactivating` takes no message; notification commands require a parenthesized message and replace the default rather than supplementing it. It also says command emission does not prove that another AI received, read, or acted on the prompt, nor that an Owner notification was delivered or read.

### E7 — Notion command-use correction record

Record: `SEI-IC-SHOUTER-COMMAND-GUIDANCE-WRIGHT-20261219-001`  
Page: `SEI / Shouter Command Use Correction — Wilbur and Orville — 2026-12-19`  
Page ID: `43a56164-cab4-81dc-aed2-c9883537d311`

The record's original examples show bare command tokens, but its appended dated Owner directive explicitly supplies the UUIDv4-bearing forms and says the mandatory default supersedes earlier guidance treating `ImDeactivating` as optional or exceptional. The canonical SEI protocol and the dated Owner directive agree on the UUID-bearing grammar.

### Corrected finding

- **Grammar authority:** RESOLVED by the Owner-directed protocol. The UUIDv4-bearing forms are the required Owner-facing wire syntax.
- **Archived parser compatibility:** CONFIRMED INCOMPATIBLE with that requirement at the archived commit cited in E2. This is a stale archived implementation/contract compatibility issue.
- **Current Shouter main parser behavior:** STILL NOT ESTABLISHED. The Android parser source was removed from Shouter `main` by commit `0aa85d4306a6d90f83cf7aa82153c1320432b2b8`; the current main project snapshot does not provide evidence that an active Android parser rejects the required syntax.
- **Implementation status:** No parser, contract, test, Shouter, or canonical SEI changes were made or authorized.

### Updated recommendation

Do not ask the Owner to choose between the two grammars again; that decision is already explicit. If the archived Android parser is ever restored or reused, its parser, tests, and contract must be updated together to accept the Owner-directed UUIDv4 syntax and notification payload ordering. Until an active parser and its exact source revision are identified, report runtime compatibility as UNVERIFIED rather than as a current-main defect.

### Updated decision record

- **Evidence collection:** Completed read-only inspection, including E6 and E7.
- **Grammar authority decision:** ESTABLISHED by Owner-directed protocol effective 2026-12-20.
- **Archived parser compatibility:** INCOMPATIBLE with the established syntax.
- **Current main parser verification:** UNVERIFIED; no active Android parser source identified on current main.
- **Implementation authorization:** Not granted.
- **Adoption of this proposal:** Not granted.
