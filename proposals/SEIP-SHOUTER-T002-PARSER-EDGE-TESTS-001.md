# T-002 parser edge-case test-only follow-up proposal — 2026-12-21

## Status

PROPOSAL ONLY — NOT IMPLEMENTED — NOT EXECUTED.

This proposal closes two small explicit regression-test coverage gaps identified in the T-002 core acceptance-readiness audit. It does not expand the parser contract, change production behavior, or revive superseded requirements.

## Scope

Target: Shouter PR #20 parser test suite, exact reviewed head:
`fea2a0a79f4931d3b22389fb3929095111e86fe4`

Candidate test file:
`app/src/test/java/org/hei/shouter/core/ShouterCommandParserTest.kt`

Only two test assertions are proposed:

1. Empty and whitespace-only snapshots return `CommandParseResult.NoCommand`.
2. Trailing whitespace after an otherwise valid standalone command line does not invalidate the command or alter its payload.

No production source change is proposed unless an executable test demonstrates that current behavior differs from the already stated Owner contract.

## Proposed test cases

### Case A — empty and whitespace-only input

Add a test equivalent to:

```kotlin
@Test fun emptyAndWhitespaceOnlySnapshotsProduceNoCommand() {
    assertEquals(CommandParseResult.NoCommand, parser.parse(""))
    assertEquals(CommandParseResult.NoCommand, parser.parse(" "))
    assertEquals(CommandParseResult.NoCommand, parser.parse("\t"))
    assertEquals(CommandParseResult.NoCommand, parser.parse("\n \t\r\n"))
}
```

Expected rationale:
- No reserved command line is present.
- The parser must not invent a command or classify ordinary whitespace as malformed reserved syntax.
- This is a deterministic parser edge case, not a platform capture assertion.

### Case B — trailing whitespace on a valid command line

Add a test equivalent to:

```kotlin
@Test fun acceptsTrailingWhitespaceAfterValidCommandLine() {
    assertEquals(
        CommandParseResult.Recognized(
            ShouterAction.NOTIFY_OWNER,
            notifyOwner,
            "",
            "payload"
        ),
        parser.parse("> //$notifyOwner (payload)  \t")
    )
}
```

Expected rationale:
- The command remains a standalone column-zero reserved line.
- Trailing horizontal whitespace does not change the command token or parenthesized payload.
- This does not permit non-whitespace trailing text after the closing payload parenthesis; that remains rejected.

## Explicit non-scope

Do not add or restore:
- response-completion or generation-finality gates;
- author identity or message provenance classification;
- five-field source/surface/message-ID/capture envelopes;
- response/event/identity ledgers, deduplication, tombstones, migrations, retention or capacity ceilings;
- notification delivery, persistent Master state, Android/Chrome observers, composer insertion, or automatic submission;
- new platform effects or external calls.

Those requirements are superseded or assigned to separately scoped downstream work.

## Acceptance criteria for a future authorized implementation

1. Both tests are added to the parser JVM test suite.
2. Existing parser/ingress tests remain unchanged and continue to pass.
3. No production source changes are necessary unless a test exposes a genuine contract mismatch; any such mismatch must be separately explained and reviewed.
4. Exact-head CI runs the relevant JVM test task and debug assembly.
5. The resulting commit SHA and workflow run ID are recorded.
6. Review remains labeled self-review unless a genuinely separate, authenticated reviewer evaluates the exact final head.
7. PR #20 remains draft/unmerged unless the applicable Owner and governance gates explicitly authorize a different state.

## Gate and activity constraints

- This is a non-executing proposal artifact in SEI-perposal only.
- It does not claim Memory Gate success or authorize execution of the test patch.
- No tests/builds were run and no Shouter, canonical SEI, Odin or Notion files were modified.
- Implementation remains blocked until the formal task-specific Memory Gate and identity/role prerequisites are satisfied.
