# Assurance Evidence Provenance and Chain of Custody 001

**Record:** SEI-ENG-ASSURANCE-EVIDENCE-CHAIN-OF-CUSTODY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-EVIDENCE-ACQUISITION-001; SEI-ENG-ASSURANCE-REPORT-INTEGRITY-001; SEI-ENG-ASSURANCE-FAILURE-CONTAINMENT-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-LIFECYCLE-AUTHORITY-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

Evidence acquisition does not end when a collector receives data. Between source observation and final assurance decision, evidence may be copied, transferred, transformed, redacted, normalized, aggregated, stored, retrieved, exported and presented. Each transition creates an opportunity for substitution, omission, replay, reordering, unauthorized disclosure or loss of provenance.

A cryptographic digest can show that a presented byte sequence matches a recorded digest. It does not by itself establish:
- who created or observed the original;
- whether the original observation was complete;
- whether the digest was bound to the right subject and scope;
- whether the signing key was controlled by the claimed principal;
- whether the evidence was altered before hashing;
- whether a later transformation preserved relevant meaning;
- whether a record was selectively omitted from the final package;
- whether a timestamp is trustworthy;
- whether a chain of custody was independently verified.

This proposal defines a lifecycle model for evidence provenance and custody. It extends acquisition integrity into preservation and presentation without claiming that current SEI systems implement such a chain.

## 2. Principles

1. **Identity before attribution:** distinguish asserted authorship from authenticated principal identity.
2. **Integrity is not authenticity:** hashes, signatures and transport security answer different questions.
3. **Every custody transition is explicit:** record creation, receipt, transfer, access, transformation, export, retention and deletion.
4. **Append, do not overwrite:** corrections and new derivatives create linked records; prior evidence remains historically visible.
5. **Preserve raw evidence where permitted:** derivatives must link to their source and transformation recipe.
6. **Completeness is independently reconciled:** a complete-looking package cannot prove that omitted items never existed.
7. **Replay is detectable:** bind records to unique event IDs, scope, source revision, sequence and observation interval.
8. **Key trust is time-bounded:** signature verification considers key validity, compromise interval, revocation and signing context.
9. **Custody is not truth:** a flawless chain proves handling history to the extent of its trust model, not the truth of the underlying assertion.
10. **Least privilege and privacy:** access is scoped, logged and minimized; custody records do not justify collecting unrelated sensitive data.
11. **Uncertainty is preserved:** missing custody links, untrusted timestamps and unverified identities lower assurance rather than being silently filled.
12. **No automatic authority:** a valid chain of custody does not approve a claim, policy exception or production action.

## 3. Evidence object model

### 3.1 Evidence item

A stable logical identity for a source observation or artifact. It includes:
- evidence ID and revision;
- evidence class and media type;
- source descriptor and observation contract reference;
- subject, environment and scope;
- source revision/snapshot and temporal interval;
- raw object digest and digest algorithm;
- canonicalization/encoding metadata;
- sensitivity and retention classification;
- provenance and custody state;
- links to claims and requirements it may support.

An evidence ID identifies the logical item; a revision identifies a specific immutable content instance. Replacing content creates a new revision and explicit supersession link.

### 3.2 Custody event

An append-only event describing one handling transition:
- event ID and idempotency key;
- evidence ID/revision and prior custody-event reference;
- event type and outcome;
- sending and receiving principals, when applicable;
- authenticated identity evidence and key/credential identifiers;
- source and destination storage identifiers;
- object digest before and after transfer;
- transfer protocol and security context;
- event time, trusted timestamp evidence and clock uncertainty;
- authorization/purpose and access scope;
- tool/software/build/configuration identity;
- reason, operator intervention, warnings and exceptions;
- signature or attestation reference, if present.

A custody event must not claim a receiver accepted an object merely because a sender attempted delivery. Receipt requires receiver-side evidence or is explicitly marked unconfirmed.

### 3.3 Transformation record

Describes a derivative operation:
- input evidence IDs/revisions and digests;
- output evidence ID/revision and digest;
- transformation tool, version and build identity;
- parameters/configuration and declared purpose;
- schema and canonicalization versions;
- redaction/filter/aggregation rules;
- deterministic or nondeterministic behavior;
- execution identity, time and result;
- validation/reconciliation evidence;
- known semantic loss and limitations.

### 3.4 Custody assessment

A separate assessment of the chain:
- links expected and observed custody events;
- checks identity, authorization, integrity and temporal ordering;
- detects gaps, duplicates, forks and unexplained transitions;
- evaluates key status and trust roots;
- reports scope, limitations and confidence dimensions.

The assessment must not mutate evidence or custody history.

## 4. Custody lifecycle

Track custody status separately from evidence validity and claim disposition.

Suggested custody lifecycle:
- CREATED
- SOURCE_OBSERVED
- RECEIVED
- STORED
- TRANSFERRED
- TRANSFORMED
- EXPORTED
- RETAINED
- QUARANTINED
- CUSTODY_GAP
- DISPUTED
- SUPERSEDED
- RETENTION_EXPIRED
- DELETION_RECORDED

These are events and derived states, not permission to erase history. An item can be integrity-valid but provenance-unverified, or custody-complete but stale and irrelevant to a current claim.

## 5. Separate assurance dimensions

Never collapse these dimensions into a single “verified” boolean:

| Dimension | Question | Example outcomes |
|---|---|---|
| Byte integrity | Do bytes match the recorded digest? | MATCH, MISMATCH, UNKNOWN |
| Source authenticity | Is the source identity established? | AUTHENTICATED, ASSERTED, UNVERIFIED, DISPUTED |
| Actor identity | Is the custodian/producer principal authenticated? | VERIFIED, SELF_ATTESTED, UNKNOWN |
| Authorization | Was the action within permitted scope? | AUTHORIZED, UNAUTHORIZED, UNKNOWN |
| Custody continuity | Are all required transitions accounted for? | CONTINUOUS_WITHIN_SCOPE, GAP, PARTIAL, UNKNOWN |
| Temporal integrity | Are event times and order adequately supported? | TRUSTED, BOUNDED, UNTRUSTED, UNKNOWN |
| Transformation integrity | Can derivatives be reconciled to inputs? | REPRODUCIBLE, VERIFIED_DERIVATION, PARTIAL, UNKNOWN |
| Completeness | Are expected items and partitions reconciled? | COMPLETE_WITHIN_CONTRACT, PARTIAL, UNKNOWN |
| Semantic fidelity | Did transformations preserve claim-relevant meaning? | VALIDATED, LOSS_DECLARED, UNVALIDATED, DISPUTED |
| Claim relevance | Does evidence support this claim revision and scope? | RELEVANT, STALE, OUT_OF_SCOPE, DISPUTED |

A MATCH digest does not imply AUTHENTICATED source, VERIFIED actor, authorized transfer, complete custody or semantic fidelity.

## 6. Hashes, signatures and trusted timestamps

### 6.1 Hashes

A digest can detect changes relative to a trusted reference digest. The reference itself must have protected provenance. Record:
- algorithm and version;
- exact bytes or canonical representation hashed;
- encoding/canonicalization rules;
- digest creation event;
- source and object revision;
- verification event and tool version.

Avoid ambiguous canonicalization. If JSON, text or structured records are normalized before hashing, preserve both raw and canonical digests and the exact normalization procedure.

### 6.2 Digital signatures

A signature can bind a key to a message under cryptographic assumptions. It does not automatically prove:
- the key belongs to the named human or AI;
- the signer had authority;
- the statement is true;
- the source population is complete;
- the signing key was uncompromised at signing time.

Signature assessment must consider certificate/key chain, identity binding, key usage, validity interval, revocation status, compromise reports, algorithm strength and signing context. If a key is later compromised, identify the possible compromise interval and reassess affected signatures. Do not silently rewrite prior verification outcomes.

### 6.3 Trusted timestamps

A timestamp written by the collector is a claim by that collector. Stronger temporal evidence may come from source-native sequence/revision, independent timestamp service or external witness. Record the trust basis and uncertainty. A timestamp service proves at most that a digest was presented to it by a time under its protocol, not that the underlying event occurred then.

## 7. Transfer and receipt protocol

A transfer should use a manifest binding:
- transfer ID;
- evidence IDs/revisions;
- object count and total byte count;
- per-object digests;
- source/destination identities;
- intended purpose and scope;
- transfer protocol/version;
- creation time and expiry;
- nonce or anti-replay value;
- sender authorization and attestation.

Receiver processing:
1. Authenticate the sender and verify transfer authorization.
2. Validate manifest schema, expiry, nonce and scope.
3. Receive into quarantine or immutable staging.
4. Recompute per-object digests and total count/size.
5. Compare received objects to the manifest.
6. Reject duplicates, unexpected objects and missing objects unless explicitly allowed.
7. Record receiver-side acceptance or rejection.
8. Promote accepted objects to controlled storage.
9. Emit a signed or otherwise protected receipt bound to the manifest digest.

Sender-side “sent” and receiver-side “accepted” are distinct states. A timeout after send creates an ambiguous delivery, not proof of failure or success. Retry uses the same idempotency/transfer identity only when receiver semantics guarantee deduplication; otherwise create a new linked attempt.

## 8. Append-only history, forks and corrections

Custody history should be append-only and tamper-evident. Each event references the prior event or an explicit predecessor set. Periodic checkpoints may bind event ranges to a Merkle root or other authenticated structure.

Detect:
- missing sequence numbers;
- duplicate event IDs;
- forks with conflicting successors;
- events referencing unknown evidence revisions;
- backward time or impossible ordering;
- unauthorized event insertion;
- silent deletion or truncation;
- conflicting copies of the same logical item.

A fork is not resolved by selecting whichever branch looks cleaner. Preserve both, mark DISPUTED, identify the authority and evidence used to reconcile them, and append a resolution event. Corrections supersede; they do not erase.

Append-only is not synonymous with immutable against privileged administrators. Storage controls, independent checkpoints, external witnesses and restore testing determine the actual tamper-resistance claim.

## 9. Transformation and semantic lineage

A transformation can preserve byte-level traceability while changing meaning. Examples include:
- filtering rows;
- redacting identity fields;
- converting timestamps;
- collapsing repeated events;
- sorting or grouping records;
- summarizing logs;
- converting source formats;
- extracting selected passages;
- aggregating metrics.

For each transformation:
1. Preserve input references and digests.
2. Record the exact tool/version/configuration.
3. Declare the semantic operation and exclusions.
4. Produce a new immutable derivative.
5. Reconcile output counts/fields against input.
6. Validate claim-relevant invariants.
7. Record irreversible information loss.
8. Bind the derivative to the claim revision only if relevance and fidelity are established.

A summary is not a substitute for raw evidence unless the claim explicitly accepts the summary and its known limitations. Model-generated summaries require source-span linkage and must not be treated as verbatim source content.

## 10. Access, disclosure and privacy

Custody includes access and disclosure, not just file movement. Record access events at a level appropriate to sensitivity:
- principal and purpose;
- evidence scope and revision;
- authorization basis;
- access result;
- export/download or onward transfer;
- redaction applied;
- destination/recipient where known;
- retention or deletion obligation.

Use least privilege, short-lived grants and separation between evidence administrators and claim evaluators. Do not place secrets, access tokens or unnecessary personal data in manifests or audit logs. If a recipient identity cannot be authenticated, mark the receipt/acknowledgment self-attested or unverified.

Retention expiry and deletion must be recorded as custody events. If deletion is required, preserve a minimal tombstone and integrity metadata only where lawful and authorized. A tombstone does not mean the underlying evidence remains reproducible.

## 11. Chain verification and independent witnesses

A chain verifier should independently:
- enumerate expected evidence items from the approved observation contract;
- reconcile all custody event links from source observation to current presentation;
- verify object digests at each retained boundary;
- authenticate principals and assess authority at event time;
- validate transfer manifests and receiver receipts;
- check key validity, revocation and compromise intervals;
- verify temporal ordering and source revision semantics;
- reproduce or validate transformation lineage;
- identify forks, gaps, unconfirmed receipts and missing objects;
- compare final presentation bundle to the declared evidence inventory.

For high-impact evidence, consider independent checkpoints or witnesses. Witnesses should receive a digest or event-root commitment without necessarily receiving sensitive content. Their trust domain and independence must be documented. Multiple witnesses sharing the same administrator, key-management system or storage backend may share common-mode failure.

## 12. Failure handling and containment

| Failure | Required disposition |
|---|---|
| Digest mismatch | QUARANTINE affected object; preserve both versions and incident link |
| Missing custody event | CUSTODY_GAP; downstream reliance suspended where material |
| Unauthenticated custodian | Attribution UNVERIFIED; do not infer identity |
| Unauthorized transfer | Quarantine, access containment and incident escalation |
| Key compromise | Identify affected signing interval and reassess dependent evidence |
| Missing receiver receipt | Transfer outcome UNCONFIRMED |
| Transformation cannot be reproduced | Derivative fidelity PARTIAL/UNKNOWN |
| Unexplained deletion | Preserve tombstone/incident evidence; mark continuity gap |
| Conflicting chain forks | DISPUTED; preserve both branches |
| Timestamp uncertainty | Downgrade temporal claim; do not invent ordering |
| Incomplete final bundle | Coverage PARTIAL/UNKNOWN; block complete-scope assertion |
| Privacy-mandated deletion | Record authorized deletion and resulting reproducibility limitation |

Containment scope follows the dependency graph. A custody defect affecting one derivative should not automatically invalidate unrelated evidence, but any downstream claim depending on the affected item must be reassessed.

## 13. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| CC-01 | Object changed after sender hashes it | Receiver digest mismatch and quarantine |
| CC-02 | Sender claims delivery without receiver receipt | Mark unconfirmed |
| CC-03 | Valid digest attached to spoofed source identity | Source authenticity fails |
| CC-04 | Signature valid but signer lacks authority | Authorization fails |
| CC-05 | Key later reported compromised | Determine interval and reassess dependent evidence |
| CC-06 | Custody event silently deleted | Detect chain gap/checkpoint mismatch |
| CC-07 | Duplicate transfer replayed | Idempotent handling or explicit replay rejection |
| CC-08 | Manifest omits one expected object | Completeness reconciliation fails |
| CC-09 | Unexpected object added to transfer | Quarantine/reject unless contract permits |
| CC-10 | Receiver stores object but receipt is lost | Ambiguous state, safe reconciliation required |
| CC-11 | Transformation drops a claim-relevant field | Semantic fidelity fails or limitation narrows claim |
| CC-12 | Redaction has no recorded rule/version | Reject derivative provenance |
| CC-13 | Summary contains unsupported assertion | Source-span/derivation validation fails |
| CC-14 | Two custody successors fork from same predecessor | Preserve both and mark DISPUTED |
| CC-15 | Event timestamps conflict with source sequence | Do not infer unsupported ordering |
| CC-16 | Merkle checkpoint is generated by same compromised custodian | Disclose common-mode limitation |
| CC-17 | Administrator rewrites stored history but not external checkpoint | Detect integrity mismatch |
| CC-18 | Retention deletion occurs without tombstone where required | Custody/retention control fails |
| CC-19 | Recipient identity is self-reported | Mark SELF_ATTESTED, not authenticated |
| CC-20 | Evidence digest matches but content is stale | Freshness/relevance fails independently |
| CC-21 | Same evidence is relabeled for a broader claim | Scope binding rejects |
| CC-22 | Transfer succeeds but destination authorization is expired | Reject promotion to trusted storage |
| CC-23 | Clock skew creates apparent event reorder | Preserve uncertainty; use source sequence if trusted |
| CC-24 | One branch is discarded to hide contradiction | Integrity and governance review fail |
| CC-25 | Raw object is lawfully deleted | Record deletion and reduce reproducibility status |
| CC-26 | Final report includes unregistered evidence | Reject or classify as unbound |
| CC-27 | Final report omits a required evidence item | Coverage incomplete |
| CC-28 | Two witnesses share compromised key management | Independence downgraded |
| CC-29 | Evidence is copied through unlogged temporary storage | Custody gap |
| CC-30 | Digest algorithm becomes deprecated | Preserve historical digest; add new digest and reassessment event |

## 14. Bounded v0.1 recommendation

Do not implement production custody infrastructure as part of bounded offline DSA v0.1.

A future offline prototype may:
- validate evidence and custody event schemas;
- build a deterministic event-linked chain from fixture records;
- verify per-object and manifest digests;
- detect missing, duplicate, reordered and forked events;
- validate sender/receiver receipt semantics using fixture identities;
- validate transformation input/output lineage;
- distinguish signature syntax/fixture validation from real identity authentication;
- detect replay and stale evidence references;
- compare final report inventory against registered evidence;
- emit explicit provenance, integrity, continuity and completeness dimensions.

It must not manage live credentials or keys, contact production sources, move real evidence, enforce retention, authenticate actual people or agents, or authorize operational reliance. Fixture signatures prove only the tested cryptographic plumbing under fixture assumptions, not production identity trust.

## 15. Acceptance criteria

A future implementation must demonstrate:
1. Evidence IDs and immutable revisions are distinct.
2. Every custody transition is append-only and linked to its predecessor(s).
3. Sender dispatch and receiver acceptance are distinct states.
4. Digests bind exact bytes and declared canonicalization.
5. Source authenticity, actor identity, authorization and integrity remain separate.
6. Key compromise and revocation intervals trigger scoped reassessment.
7. Missing, duplicate, forked and replayed events are detected.
8. Transformations preserve input/output lineage and disclose semantic loss.
9. Final reports reconcile against the expected evidence inventory.
10. Access, export, retention and deletion events are appropriately recorded.
11. Privacy constraints are reflected as explicit limits on reproducibility.
12. Independent witnesses and common-mode risks are represented accurately.
13. Claims are bound to evidence, scope, requirement and dependency revisions.
14. Tests CC-01 through CC-30 pass or receive explicit scoped dispositions.
15. No digest/signature/fixture result is misrepresented as proof of truth or production identity.

## 16. Limitations and unresolved questions

- Some evidence sources cannot provide cryptographic signatures or stable revisions.
- Key compromise time may be uncertain, requiring conservative reassessment.
- Independent witnesses can share hidden administrative or infrastructure dependencies.
- Append-only storage can still be altered by sufficiently privileged actors without external checkpoints.
- Privacy and retention obligations may require deletion of raw material.
- Deterministic reproduction may be impossible for nondeterministic or unavailable tools.
- This proposal does not implement a production chain-of-custody system.

## 17. Authorization and current status

This is independent background engineering work. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment or pilot approval.

- Design investigation: completed for this note.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Canonical SEI changes: NONE.
- Shouter/Odin/Hooker changes: NONE.
- Task selection/promotion/assignment: NONE.
- Baseline freeze: NONE.
- Full HV-12: NOT RUN.
- Independent authenticated Orville review: NOT ESTABLISHED.
- Phase 2: remains paused.

Owner adoption and all applicable task qualification gates remain required before implementation.
