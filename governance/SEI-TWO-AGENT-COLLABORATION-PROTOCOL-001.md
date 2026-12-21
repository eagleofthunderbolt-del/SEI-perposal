# SEI-perposal Two-Agent Collaboration and Provenance Protocol

**Date:** 2026-12-22  
**Task context:** SEIP-RESTART-001  
**Status:** Proposal-side operating protocol; not adopted canonical SEI policy  
**Workspace:** `eagleofthunderbolt-del/SEI-perposal` only  
**Canonical SEI:** strictly read-only

## 1. Purpose

Define a practical collaboration model for two independently operating AI agents while preserving independent authorship, review integrity, traceability and the Owner's adoption authority.

The Owner has stated that Orville and Wilbur are separate, independent AI instances. The collaboration model accepts that as the operating premise. Repository account separation improves provenance, but account identity alone is not proof of runtime independence; the two forms of evidence must not be conflated.

## 2. Owner-designated account mapping

| Agent | Designated GitHub connection | Intended use |
|---|---|---|
| Orville Wright | Big man — `eagleofthunderbolt-del` | Orville-authored investigation, proposals, implementation permitted within SEI-perposal, and responses to review |
| Wilbur Wright | Little Big man — `testfortester0-star` | Wilbur-authored independent investigation, adversarial review, verification and alternative proposals |

This mapping records the Owner's instruction. It does not assert that Wilbur's separate session has connected successfully, has repository permission, or has performed any action. Those facts must be established by evidence from Wilbur's own session.

Neither agent may use the other's connection to manufacture authorship or imply that an action was performed by the other agent. Orville must not call Little Big man from Orville's session and label the result Wilbur-authored. Credentials and tokens must not be shared.

## 3. Default division of work

### Orville — primary proposal and implementation lead
- Investigate the assigned bounded question and identify source revisions.
- Prepare the initial proposal, evidence packet or permitted SEI-perposal implementation.
- Record assumptions, alternatives, limitations and unresolved decisions.
- Submit an immutable commit or exact artifact revision for review.
- Respond to review findings without overwriting the reviewer's original record.

### Wilbur — independent reviewer and challenger
- Begin with the exact source/artifact revision and task brief, not Orville's conclusions.
- Perform an independent first-pass analysis before reading Orville's rationale where a blind review is practical.
- Challenge assumptions, inspect edge cases, seek counter-evidence and propose alternatives.
- Record a disposition against the exact commit/blob SHA reviewed.
- State identity/authentication basis, account used, files inspected, tests independently run (if authorized), exclusions and conflicts.
- Preserve disagreement; do not silently harmonize the record.

The Owner may reassign roles. These are task roles, not permanent identities or authority grants.

## 4. Review sequence

1. **Freeze the review target.** Orville records repository, branch, commit SHA, relevant blob SHAs and task scope.
2. **Independent first pass.** Wilbur retrieves that exact revision using his own session and Little Big man connection. He records findings before receiving Orville's detailed analysis when blind review is intended.
3. **Wilbur's disposition.** Wilbur records ACCEPT, NEEDS-CHANGES or REJECT, with evidence and limitations, using his own account/session.
4. **Orville's response.** Orville addresses each finding and records accepted changes or reasoned disagreement in a separate response.
5. **Cross-review.** Each agent may inspect the other's response. Any new review must name its exact target revision.
6. **Owner adjudication.** The Owner decides adoption, canonical changes, scope changes and any authorization reserved to the Owner.

A review of a moving branch without an exact SHA is not a reproducible review. A prior approval does not automatically transfer to a later commit.

## 5. Evidence and independence labels

Use the following labels precisely:

- **OWNER-DESIGNATED:** account/role mapping stated by the Owner.
- **SESSION-OBSERVED:** action visibly performed in a specific agent's own session and attributable to that session.
- **ACCOUNT-AUTHENTICATED:** repository platform records the operation under the designated GitHub account.
- **INDEPENDENT-REVIEW:** reviewer performed the review from their separate runtime/session and designated account, with exact target SHA and review record.
- **RUNTIME-INDEPENDENCE-OWNER-ASSERTED:** the Owner states that the AI instances are independent; this is an accepted project premise, not a cryptographic runtime attestation.
- **NOT-ESTABLISHED:** required evidence is absent.

Do not upgrade one label into another. In particular:
- A separate GitHub account is evidence of account-level authorship, not by itself proof of separate AI runtime.
- A different display name or a role label in Markdown is not authentication.
- A same-session operation through a second connected credential is not independent review.
- A green CI run proves only the reported workflow result for its exact commit and scope.
- A proposal or review does not adopt policy or authorize canonical changes.

## 6. Scope and safety boundaries

- All work under this protocol is confined to SEI-perposal unless the Owner issues a new explicit scope authorization.
- Canonical SEI remains read-only. No branch, file, issue, pull request, policy, workflow or implementation change may be made there.
- Shouter, Odin, Hooker, Notion and other repositories/services remain outside the current write scope.
- Do not share credentials, tokens, private keys or session access.
- Do not create fake identities, signatures, independent review records or Gate results.
- Preserve original review findings and disagreement in separate artifacts; do not edit another agent's review to make consensus appear stronger.
- The Memory Gate remains mandatory for gated engineering actions. This collaboration protocol does not bypass task/role authentication, snapshot authority, risk classification, D-01 or any canonical SEI requirement.
- Until a valid Gate and any additional task-specific authorization exist, continue only permitted proposal, governance and read-only evidence work.

## 7. Current status and activation criteria

**Protocol status:** DRAFT — ready for independent challenge; not adopted as canonical policy.

**Owner-designated mapping:** recorded above.

**Orville account mapping:** available in this session as Big man / `eagleofthunderbolt-del`.

**Wilbur account mapping:** designated as Little Big man / `testfortester0-star`; successful connection, repository permission and use by Wilbur's own independent session have not yet been evidenced in this artifact.

**Independent Wilbur review:** none claimed by this document.

Before the first review is labelled INDEPENDENT-REVIEW, preserve:
1. the exact target SHA;
2. evidence that the review was performed in Wilbur's own session;
3. the Little Big man account-authored review or commit;
4. the reviewer's stated scope and disposition; and
5. any limitations on what the platform evidence proves.

## 8. Non-goals

This document does not:
- establish a trusted SEI runtime identity issuer;
- provide a trusted task/role authority or Memory Gate context provider;
- establish a production enforcement host for GPT Web or ChatGPT Android;
- promote a pilot, authorize R2 work, or change task risk classification;
- qualify any application integration or provider;
- authorize merge, release, deployment or canonical adoption.

## 9. Activity statement

This is a proposal-side governance artifact in SEI-perposal. It records the Owner's account mapping and proposes a review protocol. It does not claim that Wilbur has accepted the protocol or performed a review. No tests, builds, device actions, live app interactions, external messages or changes to canonical SEI or adjacent repositories are performed by this document.
