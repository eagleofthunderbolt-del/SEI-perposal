# SEI Project Identity and Repository-Transfer Reconciliation 001

- **Status:** PREPARATORY GOVERNANCE RECONCILIATION
- **Date checked:** 2026-12-22
- **Inspection account:** Little Big man for read-side repository inspection
- **Destination:** `eagleofthunderbolt-del/SEI-perposal`
- **No canonical or Shouter repository was modified.**

## 1. Conflicting authoritative-looking statements

Two current documents in `eagleofthunderbolt-del/SEI` make incompatible project-identity claims:

1. `docs/OWNER-FACING-RESPONSE-AND-SHOUTER-COMMAND-PROTOCOL.md`, effective 2026-12-20, says:
   - SEI means **Shouter Engineering Intelligence**.
   - HEI is the former name of SEI.
   - HEI is not a separate successor or parallel project.
   - Use SEI as the current project name.

2. `REPOSITORY-TRANSFER.md` on current `main` says:
   - The private repository described there is the dedicated home for the **Engineering Intelligence Framework (HEI)**.
   - Shouter is a separate project.
   - Initial transfer uses replacement pull requests because GitHub cannot move existing pull requests between repositories.

These are not merely historical naming variations. One says Shouter is the project whose current name is SEI and HEI is its former name; the other says HEI is the dedicated framework home and Shouter is separate.

## 2. Additional Notion source inspected

The Notion page **Internal Collaboration — HEI Operating Channel** (page ID `43856164-cab4-811c-bcf9-d0f50c1e8455`) states:
- Canonical ownership: **HEI System**.
- It is the authoritative home for **HEI's AI-to-AI collaboration channel**.
- Internal Collaboration is an HEI operating protocol and evidence channel, not part of Hooker or Shouter.
- Hooker/Shouter may transport or trigger messages, while HEI defines collaboration rules, records, authority and evidence requirements.
- The page links the authoritative **HEI Operational Workflow — Complete Method v1.0**.

The Notion page's fetched content is dated 2026-12-19 and reports last edit 2026-12-18. Its verification state is unverified. It is still direct evidence of what the current accessible Notion source says, but its freshness and authority relative to the 2026-12-20 Owner directive require reconciliation.

The linked Notion **SEI / Shouter Command Use Correction — Wilbur and Orville — 2026-12-19** also contains an appended 2026-12-20 Owner directive matching the repository command protocol: SEI means Shouter Engineering Intelligence; HEI is the former name; every Owner-facing response ends with exactly one valid command. This makes the discrepancy sharper: the same Notion workspace contains an HEI-owned collaboration channel that expressly separates HEI from Shouter, and a later directive that treats HEI as the former name of SEI/Shouter.

## 3. Current repository facts retrieved

- `eagleofthunderbolt-del/SEI` default branch is `main`.
- Current main head inspected: `e8d858dba2fa399dd68f009e06d682d034995aa0`.
- Its complete recursive tree has three entries: `REPOSITORY-TRANSFER.md`, `docs/`, and `docs/OWNER-FACING-RESPONSE-AND-SHOUTER-COMMAND-PROTOCOL.md`.
- The former code-bearing candidate remains in open draft PR #4 at `3fef0d93d0438209a50f014eb65cf5cddd349c1c`; it is not current main.
- Installed-repository search on the two connected GitHub accounts found `HEI-Reviewer-Memory` and `HEI-Implementer-Memory`. Searches for repositories named/described as Shouter, Hooker, and AI application returned no matching installed repositories. This is a limited connected-repository search, not proof that such repositories do not exist.
- The transfer document retrieved does not identify the target HEI repository URL or replacement PR numbers.

## 4. What is and is not established

Established:
- The current mainline documentation is internally inconsistent about whether SEI and Shouter are the same project or separate projects.
- The accessible Notion channel's ownership and separation statements are inconsistent with the later SEI/HEI identity directive.
- The repository transfer is incomplete or at least not fully discoverable from the two inspected mainline files alone.
- The earlier statement that HEI is simply a former name for the same project cannot safely be applied to the repository-transfer plan or Notion ownership model without Owner clarification.

Not established:
- Which repository is now the authoritative home for the Engineering Intelligence Framework.
- Whether the SEI name is intended to apply to the framework, Shouter, or a combined operating project.
- Whether the Notion channel's HEI System ownership was intentionally superseded, migrated, or retained as a distinct system.
- The target HEI repository and replacement PR mapping.
- The actual AI application repositories or deployed runtime integration.
- Any change in Owner authority, Memory Gate, or Phase 2 status.

## 5. Required Owner decisions / source reconciliation

Before further repository migration or cross-repository implementation:
1. Identify the authoritative repository for the Engineering Intelligence Framework and provide its exact owner/name.
2. State whether Shouter is a separate product/repository or part of the SEI project identity.
3. Clarify whether HEI System and its Internal Collaboration channel were renamed, superseded, or remain a distinct system.
4. Clarify the precedence and intended scope of the 2026-12-20 owner-facing protocol relative to the repository-transfer plan and Notion operational workflow.
5. Provide the target repository and replacement PR mapping, or update the transfer document with them.
6. Identify the actual two AI application repositories if host-integration investigation is expected to continue.

## 6. Guardrails

- This report does not select an interpretation or amend any canonical source.
- No canonical SEI, HEI, Shouter, Hooker, or memory repository was modified.
- No repository transfer, merge, implementation, test, or deployment was performed.
- No independent Orville identity or review is claimed.
- Existing Memory Gate and operational workflow gates remain in force; this note does not authorize Phase 2 resumption.
