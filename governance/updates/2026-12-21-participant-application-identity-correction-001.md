# Participant Application Selection vs Runtime Identity — Evidence Correction 001

**Date:** 2026-12-21  
**Status:** Source reconciliation; no runtime identity authenticated  
**Workspace:** SEI-perposal only  
**Canonical SEI:** Read-only

## 1. Purpose

Correct the prior restart notes where “both application identities not verified” could be read as though the Owner had not selected the two participant applications. The Owner did formally select the application pair in C7. What remains unverified is the authenticated runtime/principal and integration evidence for each application.

## 2. Authoritative application selection

Fetched Notion page **HEI Owner Decision Record — D-01 through D-08 — 2026-12-16**, page ID `43756164-cab4-81b8-bb0a-f43d51e4bd21`, last edited 2026-12-18T06:55:09.793Z (Notion verification state: unverified).

Its C7 section, marked **OWNER-DECIDED (2026-12-16)**, selects:
1. **GPT Web** — web-based ChatGPT interface; browser is a replaceable implementation choice, not a separate participant application.
2. **ChatGPT Android** — native ChatGPT Android application.

C7 states this pair is in scope for both the Shouter activation-repeater candidate associated with HEI-PILOT-002 and the HEI end-to-end pilot. The applications are distinct integration surfaces; each needs separate compatibility, identity, access and acceptance evidence.

C7 supersedes the earlier statement that the participant applications had not been formally selected. It does not prove runtime integration, platform authentication, cross-app context retrieval, access controls or pilot execution.

## 3. Corrected distinction

| Layer | Current evidence status |
|---|---|
| Owner selection of participant applications | **DECIDED:** GPT Web and ChatGPT Android |
| Browser choice for GPT Web | Replaceable implementation choice; no fixed browser selected |
| Application/runtime instance for each surface | Not independently evidenced in the accessible records |
| Authenticated platform principal/session binding | Not verified |
| Trusted agent identity distinct from Owner account | Not established |
| Per-application host/pre-response/pre-action interception | Not identified or verified |
| Shared context/resource retrieval by each application | Owner attestation exists; per-participant retrieval receipts remain incomplete |
| Stage 1 isolation and diagnostic read-only access | Not verified |
| Two-agent pilot | Not started |

Application naming is not cryptographic or platform authentication. A conversation running in the Android app context is not, by itself, a trusted principal assertion or evidence of an enforceable action boundary.

## 4. Pilot and Gate implications

HEI-PILOT-002 remains **CANDIDATE — DESIGN REVISED; NOT READY FOR PROMOTION**. Its preflight table must be read with C7: the application pair is selected, while authenticated identities and technical access remain verification requirements.

The separate Memory Gate C6 Owner Decision Package fetched from Notion (page ID `43856164-cab4-816e-9f30-f9571a2da1cc`, source timestamp 2026-12-16T11:04:23.249Z, verification state unverified) records:
- candidate risk R2 for security-boundary hardening;
- C1–C4 not satisfied and C5 partially satisfied;
- C6 governance/authorization sequencing blocked;
- no Task ID, task-specific roles, action-specific R2 authorization, or implementation permission;
- no option selected in the package as fetched.

The Owner Decision Record also states that the separate C6 Owner decision remains unresolved. Therefore neither the C7 application selection nor broad Owner authorization to work in SEI-perposal changes the C6 blocker or permits R2 implementation.

## 5. Updated next evidence needed

For each selected application, establish independently:
- the actual runtime/session instance and trusted platform principal evidence available to the integration;
- whether that principal can be bound to a task-specific agent identity without using the Owner's repository credential as a substitute;
- actual response-generation and tool/action interception points;
- resource-level retrieval receipts for workflow, task brief, collaboration records and exact artifact;
- whether Stage 1 packet access can be technically constrained and audited;
- whether Central Diagnostics has separate read-only, provenance-bearing access.

These are evidence requirements, not assumptions or a claim that the current products expose such hooks.

## 6. Non-actions

- No Notion pages edited.
- No application or agent identities invented or authenticated.
- No connector/account credential repurposed as an agent identity.
- No task promoted or roles assigned.
- No Memory Gate VALID result.
- No implementation, tests, builds, runtime probes or deployments.
- No outbound channel messages.
- Canonical SEI and adjacent repositories unchanged.
