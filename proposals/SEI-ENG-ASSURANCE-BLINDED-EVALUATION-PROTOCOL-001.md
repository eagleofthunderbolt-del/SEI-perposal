# Independent Evaluation Pre-Registration, Blinding and Controlled Reveal

**Record:** SEI-ENG-ASSURANCE-BLINDED-EVALUATION-PROTOCOL-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal in the Owner-authorized SEI-Proposals workspace; not adopted policy  
**Related:** SEI-ENG-ASSURANCE-EVALUATOR-INDEPENDENCE-001; SEI-ENG-ASSURANCE-EVALUATION-ORCHESTRATION-001; SEI Operational Workflow v1.0  
**Authority:** Owner-authorized changes to SEI-perposal only  
**Protected boundary:** No changes to canonical SEI, Shouter, Odin, Hooker, connected applications or production systems.

## 1. Executive summary

Two evaluators can be nominally separate yet contaminate one another before either has formed an independent judgment. Common contamination paths include seeing a producer's conclusion, sharing a fixture's expected answer, copying a previous report, discussing interpretation before recording initial assessments, or receiving the same leading prompt and evidence ordering.

The existing evaluator-independence proposal defines dimensions and common-mode dependencies. This proposal adds a narrow procedural control: **pre-register the question, scope, evidence snapshot, evaluator method and decision criteria; preserve each evaluator's initial result before controlled reveal; then reconcile differences without erasing either initial result.**

Blinding is not a universal solution. It may be infeasible, ethically inappropriate, or counterproductive when context is essential. The protocol therefore records exactly what was hidden, from whom, for how long, and why. It does not infer that two AI applications are technically isolated merely because the workflow asks them to work independently.

## 2. Problem and threat model

This protocol addresses:
- anchoring on the first evaluator's conclusion;
- confirmation bias induced by a producer-authored summary;
- selective evidence presentation or ordering;
- post-hoc changes to acceptance criteria;
- outcome leakage through filenames, metadata, comments or test names;
- copied or paraphrased results presented as independent assessments;
- undisclosed communication between evaluators before initial submission;
- fixture/oracle leakage that makes a test appear independently solved;
- role changes that obscure prior access or authorship;
- a reviewer seeing a changed artifact while believing it is the version originally assessed;
- one participant's output silently replacing the other's dissent.

It does not attempt to conceal information required for safety, legal compliance, authorization or meaningful task understanding. A required disclosure overrides blinding.

## 3. Terms and separate records

- **Assessment subject:** exact artifact, claim, requirement or decision under review.
- **Assessment packet:** immutable list of the question, scope, constraints, source versions and evidence allowed for the initial assessment.
- **Pre-registration:** recorded assessment plan and criteria fixed before evaluators submit conclusions.
- **Initial assessment:** evaluator's first independently prepared disposition before controlled reveal.
- **Reveal event:** explicit event granting access to another evaluator's initial assessment or additional evidence.
- **Post-reveal review:** a new record that may challenge or revise the initial assessment while preserving it.
- **Contamination:** exposure or influence that undermines a claimed independence dimension.
- **Independence profile:** claim-scoped description of which independence dimensions are established, self-attested, unknown or not applicable.

Never overwrite an initial assessment with a post-reveal revision. They answer different questions.

## 4. Protocol lifecycle

### 4.1 Admission and eligibility

Before an independent assessment begins:
1. identify the exact Task/Candidate or assessment subject and its authority;
2. confirm that the activity is within the participant's permitted access and risk class;
3. pin the exact artifact/version, source commit, evidence bundle and applicable policy/criteria;
4. declare evaluator roles, prior authorship, prior access, conflicts and known dependencies;
5. define which information must remain visible for safety or correct interpretation;
6. determine whether meaningful blinding is feasible;
7. record the limitations if either evaluator's identity, session, storage or communication boundary cannot be authenticated.

An assessment packet must not be used to bypass Owner authorization, Stage 1 restrictions, Central Diagnostics independence, or a paused workflow gate.

### 4.2 Pre-registration

Before evaluators receive each other's conclusions, register:
- unique assessment round ID;
- subject identity and immutable version/digest;
- exact scope and exclusions;
- question(s) to answer;
- required evidence and permitted sources;
- evaluation method and tool/version, if applicable;
- acceptance criteria and severity thresholds;
- known uncertainty and evidence gaps;
- prohibited assistance or communication, if technically enforceable;
- required safety disclosures;
- evaluator identities and authentication status;
- intended reveal condition and authorized reveal actor;
- timeout, withdrawal and incomplete-submission behavior.

Criteria changes after pre-registration require a new version and reason. Do not silently rewrite criteria to fit observed results.

### 4.3 Independent work phase

Each evaluator:
1. retrieves the same pinned assessment packet, or records exact differences;
2. records its own source retrieval results and missing evidence;
3. conducts its own analysis without access to the other's conclusions;
4. records the outcome, reasoning summary, evidence references, uncertainty, limitations and dissent;
5. signs or otherwise binds the submission to its principal/session only if a real authentication mechanism exists; otherwise labels authorship SELF-ATTESTED;
6. submits an immutable initial assessment record.

A system that cannot technically prevent cross-access must not claim enforced blinding. It may describe the process as requested-separate or procedurally independent, with the control gap explicit.

### 4.4 Submission barrier

The reveal condition is satisfied only when:
- all required initial assessments are submitted; or
- a deadline/withdrawal rule is invoked and missing submissions are explicitly recorded.

A submission receipt must bind the assessment ID, content digest, subject digest, evaluator identity status, timestamp source and round ID. A digest proves byte identity after capture, not truth, authorship or independent cognition.

No evaluator may edit another evaluator's initial assessment. Corrections are append-only linked records.

### 4.5 Controlled reveal

After the submission barrier:
1. disclose the other initial assessment(s) and the pre-registered criteria;
2. record exactly what was revealed, to whom, by whom and when;
3. preserve original access logs where available;
4. classify any earlier leakage discovered at this point;
5. permit post-reveal challenge and revision as a separate assessment version;
6. retain the original independent result for comparison.

If an assessment was exposed prematurely, do not discard it. Mark the relevant independence dimensions CONTAMINATED or NOT_ESTABLISHED and explain the impact.

### 4.6 Reconciliation

Reconciliation compares:
- scope and evidence equivalence;
- conclusions and severity;
- evidence cited and evidence omitted;
- assumptions and interpretation;
- method, tools and dependency overlap;
- uncertainty and limitations;
- known contamination and access asymmetry.

Disagreement is not automatically a failure. Agreement is not automatically proof. Do not use majority vote to resolve a common-mode concern. Material unresolved disagreement leaves the claim DISPUTED or otherwise non-reliant under the governing lifecycle policy.

## 5. Blinding levels and claims

Use explicit levels; do not use the unqualified word "blind".

| Level | Description | Permitted claim |
|---|---|---|
| B0 — No blinding | Both evaluators may see all relevant context and outputs | Independent analysis only if other dimensions support it |
| B1 — Conclusion-masked | Evaluators receive subject/evidence but not other conclusions | Conclusion-blinded by procedure, not necessarily technically enforced |
| B2 — Producer-masked | Evaluator does not receive producer identity or conclusion where feasible | Producer-masked only for the specified fields |
| B3 — Output-sealed | Initial assessments are stored separately and revealed only after submission barrier | Sealed workflow only if access control is evidenced |
| B4 — Enforced isolation | Distinct authenticated principals, access controls and logs prevent premature access | Enforced isolation only within the tested boundary |

A level is not a maturity score and levels do not imply one another. B4 does not prove independence of evidence sources, oracles, assumptions or reasoning. B1/B2 may be impossible when artifact provenance or safety context is essential.

## 6. Assessment packet integrity and evidence symmetry

Record a packet manifest with:
- subject and source version;
- evidence item IDs, digests, provenance and capture time;
- policy and requirement versions;
- test/fixture/oracle versions;
- inclusion/exclusion rationale;
- known source omissions;
- packet creator and reviewer identity status.

If evaluators receive different evidence:
- do not describe the assessments as same-input comparisons;
- preserve both packet manifests;
- classify the difference as an evidence asymmetry;
- determine whether it is material to the conclusion;
- issue a new common packet and new assessment round if comparability is required.

Equal byte digests do not prove equal interpretation or source authenticity. Equal filenames do not prove equal content. A common packet can itself be corrupted; packet trust and provenance remain separate controls.

## 7. Leakage and contamination register

Record leakage events with:
- event ID and time/source;
- information exposed;
- intended recipient and actual recipient;
- whether exposure occurred before initial submission;
- technical or procedural detection method;
- affected assessment(s) and dimensions;
- materiality determination and authority;
- containment action;
- whether a fresh round is needed.

Examples include a shared chat containing conclusions, visible filenames such as `expected-pass.json`, prior report summaries, copied test outputs, common prompt context, shared workspace history, or one participant reviewing the other's draft.

If contamination cannot be ruled out, say NOT_ESTABLISHED. Do not infer absence from absence of telemetry.

## 8. Roles, conflicts and reassignment

For each assessment round record:
- Producer;
- Requirement/criteria authority;
- Fixture/oracle author;
- Initial evaluator A and B;
- Reconciliation facilitator;
- Disposition authority.

Roles may rotate by Task, consistent with the Owner-approved workflow. Rotation does not erase prior authorship or access. A participant who authored the assessed artifact may explain it after initial assessments, but cannot be represented as an independent reviewer of that same artifact. A person who authored the oracle may not be the sole independent oracle verifier.

Where two participants are not authenticated as distinct principals, identity independence remains NOT_ESTABLISHED regardless of labels or role names.

## 9. Exceptions and safe overrides

Blinding must be suspended or narrowed when:
- withholding information creates a safety or security risk;
- an evaluator needs provenance to identify the correct artifact;
- legal, privacy or access rules require disclosure;
- an urgent containment decision cannot wait for the reveal barrier;
- an evaluator must disclose a conflict or access limitation.

Record the override, authority, minimum information disclosed, recipients, time, reason and affected independence dimensions. An emergency action may proceed only under its existing authority; this protocol creates none.

## 10. State model and invariants

Assessment round states:
`DRAFT`, `REGISTERED`, `PACKET_READY`, `INDEPENDENT_REVIEW_OPEN`, `SUBMISSIONS_PARTIAL`, `SUBMISSIONS_COMPLETE`, `REVEAL_AUTHORIZED`, `REVEALED`, `RECONCILIATION_OPEN`, `RECONCILED`, `DISPUTED`, `CANCELLED`, `SUPERSEDED`.

Core invariants:
1. No initial assessment is silently modified after submission.
2. Reveal is not authorized before the configured barrier, except a recorded override.
3. A missing evaluator submission is not interpreted as agreement.
4. An early reveal is a contamination event, not a harmless procedural detail.
5. The exact subject and evidence versions remain pinned.
6. Criteria changes create a new version/round or explicit amendment with impact analysis.
7. Identity/authorship claims never exceed available authentication evidence.
8. Post-reveal revisions do not replace the original independent record.
9. Reconciliation does not confer Owner adoption or operational reliance authority.
10. No procedural blinding control overrides access or safety requirements.

## 11. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| BE-01 | Evaluator A sees B's conclusion before submission | Mark conclusion-blinding contaminated |
| BE-02 | Filename leaks expected result | Record metadata leakage; reassess impact |
| BE-03 | Criteria edited after first submission | Preserve prior criteria and open a new version |
| BE-04 | One evaluator receives extra evidence | Record packet asymmetry; no same-input claim |
| BE-05 | Submission is edited after reveal | Preserve initial bytes and append revision |
| BE-06 | One evaluator never submits | Barrier remains incomplete or timeout is explicit |
| BE-07 | One participant claims a different identity without authentication | Identity independence NOT_ESTABLISHED |
| BE-08 | Producer summary is included in supposedly blinded packet | Disclose producer-context exposure |
| BE-09 | Shared conversation history contains prior conclusion | Record context contamination |
| BE-10 | Reveal occurs before both submissions | Reject normal reveal; record override/violation |
| BE-11 | Hash is presented as proof of authorship | Reject unsupported authenticity claim |
| BE-12 | Two packets share filename but differ in digest | Treat as different packets |
| BE-13 | Same digest but provenance differs | Do not infer source independence |
| BE-14 | Safety-critical information is withheld | Require safe disclosure override |
| BE-15 | Reviewer authors the subject | Disclose conflict; no independent reviewer claim |
| BE-16 | Oracle author is sole oracle verifier | Oracle independence NOT_ESTABLISHED |
| BE-17 | A post-reveal comment is backdated as initial assessment | Preserve actual event chronology and flag integrity failure |
| BE-18 | Missing assessment is treated as implicit approval | Reject; missing is NOT_SUBMITTED |
| BE-19 | One evaluator can read the other's sealed storage | B3/B4 claim fails within that boundary |
| BE-20 | Logs are unavailable to establish access timing | Mark exposure status UNKNOWN |
| BE-21 | One evaluator withdraws after seeing the other's result | Preserve sequence and contamination |
| BE-22 | Prompt context differs between evaluators | Record context asymmetry |
| BE-23 | Reconciliation deletes dissent | Reject record-integrity claim |
| BE-24 | Majority vote overrides a common-mode defect | Require dependency/root-cause analysis |
| BE-25 | Urgent containment precedes reveal | Permit only under existing authority; record override |
| BE-26 | Subject changes during assessment | Mark round stale or superseded |
| BE-27 | Policy version changes before reveal | Reassess applicability; do not silently mix versions |
| BE-28 | Two evaluators share one service principal | Identity separation NOT_ESTABLISHED |
| BE-29 | Assessment is copied to another account | Provenance identifies derivation, not independent work |
| BE-30 | A participant sees the answer through a test oracle | Mark oracle leakage and reassess validity |
| BE-31 | A reveal event lacks recipient list | Reveal scope UNKNOWN |
| BE-32 | Initial submission timestamp has no trusted source | Timestamp SELF-ATTESTED or NOT_VERIFIED |
| BE-33 | A correction changes conclusion without reason | Reject correction completeness |
| BE-34 | A blinding level is reported without access evidence | Reject level claim |
| BE-35 | An exception is used to expose unrelated protected context | Flag scope violation |
| BE-36 | New evidence appears after initial assessment | Preserve initial packet; create addendum/new round |
| BE-37 | Evaluators receive same corrupted packet | Packet common-mode risk remains |
| BE-38 | Independent review claim omits prior access history | Mark independence profile incomplete |
| BE-39 | One evaluator is assigned both initial assessment roles | Reject two-evaluator completion |
| BE-40 | A new round reuses an old assessment ID | Reject ID reuse and preserve history |

## 12. Bounded offline implementation recommendation

A future offline prototype may:
- validate a JSON schema for rounds, packet manifests, evaluator submissions, reveal events and contamination records;
- enforce append-only initial submission records in a local fixture store;
- compare packet digests and evidence manifests;
- validate state transitions and reveal barriers;
- detect missing, late, duplicated or mutated submissions;
- validate declared blinding level against synthetic access-control evidence;
- classify identity, provenance and timestamp as authenticated, self-attested, unknown or not applicable;
- execute BE-01 through BE-40 using synthetic fixtures.

The prototype must not claim it authenticates real AI applications, technically isolates current conversations, controls Notion permissions, prevents external leakage, or enforces the Owner-approved workflow. Those claims require actual integration and independent validation.

## 13. Acceptance criteria

A conforming prototype must:
1. preserve immutable initial assessments and separate post-reveal revisions;
2. pin subject, evidence, criteria and policy versions;
3. enforce the configured reveal barrier within its declared local scope;
4. detect packet asymmetry and premature disclosure;
5. preserve contamination history and dissent;
6. distinguish procedural requests from technically enforced access controls;
7. report authentication and timestamp limitations explicitly;
8. implement safe override records;
9. reject implicit approval from missing submissions;
10. pass BE-01 through BE-40 or record bounded, evidence-backed dispositions.

## 14. Limitations and non-claims

- Blinding cannot guarantee independent reasoning or remove shared conceptual assumptions.
- Two AI applications may share model families, training data, system instructions, provider infrastructure or hidden context. These dependencies may be undiscoverable.
- A separate chat or account label is not proof of distinct authenticated principal.
- A digest establishes captured-byte integrity only relative to the digest; it does not prove source truth or who created the bytes.
- A procedurally requested blind review is weaker than technically enforced isolation.
- This proposal does not claim the existing Notion workflow currently provides sealed submissions or enforceable access separation.
- This proposal does not authorize implementation, Task promotion, pilot execution or a change to Phase 2 status.

## 15. Current execution status

- Proposal authored in Owner-authorized SEI-Proposals workspace.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Notion SNR append: NOT COMPLETED; workspace block limit previously prevented adding the pending notification file to AI Shared Resources.
- Internal Collaboration receipt: pending publication for this artifact.
- Canonical SEI changes: NONE.
- Shouter/Odin/Hooker changes: NONE.
- Production changes: NONE.
- Authenticated independent Orville review: NOT ESTABLISHED.
- Owner adoption: NOT REQUESTED.
- Phase 2: remains paused.
