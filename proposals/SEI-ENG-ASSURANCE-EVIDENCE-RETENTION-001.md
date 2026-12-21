# Assurance Evidence Retention, Archival and Expiry 001

**Record:** SEI-ENG-ASSURANCE-EVIDENCE-RETENTION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-EVIDENCE-ACQUISITION-001; SEI-ENG-ASSURANCE-EVIDENCE-CHAIN-OF-CUSTODY-001; SEI-ENG-ASSURANCE-REPORT-INTEGRITY-001; SEI-ENG-ASSURANCE-FAILURE-CONTAINMENT-001; SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001  
**Repository boundary:** Independent SEI-Proposals only. Canonical SEI remains untouched.

## 1. Problem and scope

Evidence can remain useful after its original operational purpose ends: it may support historical audit, incident reconstruction, reproducibility or a later dispute. Retaining it indefinitely, however, creates privacy, security, cost and legal risks. Deleting it without recording the deletion can break custody continuity and make historical assurance claims misleading.

This proposal defines a lifecycle model for evidence retention, archival, expiry, legal hold, deletion and post-retention verification. It connects custody history to assurance-claim lifecycle and report reproducibility.

It does not set retention periods, determine legal obligations, authorize collection or deletion, or implement production storage controls. Those require applicable Owner decisions, jurisdictional/legal review and system-specific authorization.

## 2. Core distinctions

Keep these concepts separate:

- **Retention policy:** normative rule defining what may/must be kept, for what purpose, and for how long.
- **Retention schedule:** computed dates and triggers for a particular evidence class/item.
- **Archive:** storage tier or system with defined integrity, access, availability and recovery properties.
- **Preservation:** protection against alteration or loss during an authorized retention period.
- **Legal/incident hold:** authorized suspension of otherwise scheduled disposition.
- **Expiry:** point at which ordinary retention authority ends.
- **Disposition:** approved action after expiry, such as deletion, irreversible anonymization or approved continued retention.
- **Deletion evidence:** record that an authorized deletion process was executed and what scope it covered.
- **Reproducibility:** ability to reconstruct an evaluation, which may be reduced by deletion, unavailable tools or key destruction.

An archive is not automatically immutable, a legal hold is not indefinite permission to retain everything, and expiry is not itself proof that deletion occurred.

## 3. Governing principles

1. **Purpose limitation:** retain evidence only for explicit, approved purposes.
2. **Data minimization:** retain the least sensitive and least voluminous material that meets the purpose.
3. **Explicit authority:** retention and disposition derive from versioned policy, not collector preference.
4. **No silent extension:** extensions require a recorded authority, rationale, scope and expiry/review date.
5. **No silent deletion:** disposition produces an auditable event and scoped result.
6. **Preserve provenance:** archive and migration operations extend the custody chain.
7. **Separate content from metadata:** keep only the metadata required and authorized after content deletion.
8. **Claim-aware lifecycle:** identify claims, reports and evaluations affected by expiry or loss.
9. **Fail visibly:** uncertain policy, legal hold or ownership results in QUARANTINED/REVIEW_REQUIRED, not guessed retention or deletion.
10. **Privacy by design:** audit metadata must not become a backdoor store of deleted sensitive content.
11. **Crypto-shredding is conditional:** key destruction may render ciphertext inaccessible but does not prove all plaintext copies, caches, exports or backups are gone.
12. **No retroactive truth:** retained evidence does not become more authentic or complete merely because it has been archived.

## 4. Retention policy model

A versioned retention policy should specify:
- policy ID, version, authority and effective interval;
- evidence classes and sensitivity categories in scope;
- permitted purposes and prohibited secondary uses;
- retention trigger (creation, collection, case closure, last access, contract end or other defined event);
- minimum and maximum retention duration, where applicable;
- review cadence and responsible authority;
- archive eligibility and required protection level;
- legal-hold eligibility and approval path;
- disposition options and required approvals;
- treatment of derivatives, replicas, caches, backups and exports;
- required audit/tombstone metadata after deletion;
- exceptions, jurisdictional constraints and unresolved interpretation;
- policy supersession and migration rules.

Policy changes apply prospectively unless an authorized decision explicitly defines transition treatment. Do not silently rewrite an item's historical retention basis.

## 5. Per-item retention manifest

Each evidence revision should reference a retention manifest containing:
- evidence ID and revision;
- content digest and storage-object identifiers;
- evidence class, sensitivity and data-subject category where permitted;
- collection purpose and authorized downstream purposes;
- retention policy ID/version;
- trigger event and trigger timestamp source;
- retention start, expiry and next review dates;
- legal-hold status and hold references;
- archive tier, region/tenant and replication scope;
- encryption/key reference without embedding secret key material;
- known copies, derivatives, exports and backup lineage;
- associated claim/report/evaluation references;
- disposition state and required approvals;
- limitations affecting retrieval or reproducibility.

Manifest metadata itself needs a classification and retention rule. It must not preserve prohibited personal content through descriptive fields, filenames, free-text rationales or hashes that enable sensitive-value guessing.

## 6. Lifecycle state model

Suggested derived states:
- RETENTION_UNASSESSED
- ACTIVE_RETENTION
- REVIEW_DUE
- ARCHIVE_ELIGIBLE
- ARCHIVED
- HOLD_PENDING
- LEGAL_HOLD
- INCIDENT_HOLD
- EXPIRY_PENDING
- DISPOSITION_AUTHORIZED
- DISPOSITION_IN_PROGRESS
- DELETION_RECORDED
- ANONYMIZED
- RETENTION_EXTENDED
- RETENTION_EXCEPTION
- DISPOSITION_BLOCKED
- RETRIEVAL_UNAVAILABLE
- INTEGRITY_CHECK_FAILED

These states are derived from append-only lifecycle events and current policy. They do not overwrite the custody chain. A hold may apply to an evidence item, a defined set of revisions, or a specific case scope. Its scope must be explicit.

## 7. Archive requirements

Archive assurance should specify, rather than assume:
- write/read integrity checks and their frequency;
- access control and separation of duties;
- encryption at rest/in transit and key lifecycle;
- replication, geographic boundaries and failure domains;
- immutability/WORM behavior and privileged override paths;
- restore and retrieval testing;
- format and codec sustainability;
- metadata and index preservation;
- audit-event retention;
- deletion propagation across replicas and backup cycles;
- availability objectives and retrieval latency;
- archive vendor/subprocessor and dependency changes.

An archive health check should report distinct results for byte integrity, object availability, metadata integrity, authorization, replica consistency and successful restoration. A successful digest check does not prove that the object can be retrieved or interpreted.

## 8. Migration and format sustainability

For storage migration:
1. Identify the source inventory independently of the migration manifest.
2. Record source object IDs, revisions, sizes and digests.
3. Authorize destination, region, purpose and retention treatment.
4. Copy into a controlled staging area.
5. Verify destination bytes and metadata.
6. Reconcile counts, sizes, object identities and exceptions.
7. Test retrieval and representative restoration.
8. Record source/destination relationship and migration tool/version.
9. Preserve the old copy until acceptance criteria are met, unless policy requires a different sequence.
10. Dispose of the old copy only under explicit authority and record the result.

For format migration, preserve original bytes where authorized. A converted object is a derivative with its own digest and transformation lineage. Record fidelity tests, unsupported features and semantic changes. Do not label a converted file byte-identical or fully equivalent unless the specific property has been demonstrated.

## 9. Legal and incident holds

A hold record should include:
- hold ID and authorized issuing authority;
- legal/incident matter reference, minimized to permitted metadata;
- scope: evidence IDs, revisions, derivatives, replicas and known exports;
- effective time and trusted time basis;
- reason/category and applicable jurisdiction or policy;
- issuing/approving identities and authentication status;
- review date and release authority;
- conflicts with deletion schedules;
- access restrictions and permitted processing;
- release event and disposition instructions.

Hold propagation should follow evidence lineage to known derivatives and copies. Completeness of copy discovery remains a separate assurance question. A hold on one item must not automatically freeze unrelated records. A hold must be periodically reviewed and released by an authorized actor; it must not become an accidental permanent retention mechanism.

If hold authority or scope is uncertain, block irreversible disposition for the affected scope and escalate. Do not indiscriminately preserve an entire repository or account as a substitute for scoping.

## 10. Expiry and disposition workflow

At expiry:
1. Re-evaluate the current policy version and trigger.
2. Check active legal/incident holds and unresolved disputes.
3. Enumerate known copies, derivatives, exports, replicas and backup locations.
4. Identify claims, reports and evaluations dependent on the evidence.
5. Determine whether continued retention is authorized and necessary.
6. Obtain required disposition approval.
7. Execute the approved action through a controlled process.
8. Verify outcome across declared storage boundaries.
9. Record successful, failed, deferred and unobservable locations separately.
10. Update dependent claim/evaluation reproducibility and availability status.

Possible dispositions:
- DELETE_CONTENT: remove content and authorized replicas/copies.
- CRYPTOGRAPHIC_ERASURE: destroy a uniquely scoped encryption key where the threat model and copy inventory justify it.
- IRREVERSIBLE_ANONYMIZATION: transform data only where re-identification is not reasonably possible under the approved standard.
- RETAIN_BY_EXCEPTION: continue retention with authority, rationale, narrow scope and new expiry/review date.
- TRANSFER_TO_ARCHIVE: move to a separately governed archive.
- DEFER: no disposition until a defined blocking issue is resolved.

The workflow must not infer that a requested deletion completed. Report each boundary as VERIFIED_DELETED, DELETION_RECORDED_ONLY, PENDING_BACKUP_EXPIRY, UNOBSERVABLE, FAILED or NOT_IN_SCOPE.

## 11. Deletion evidence and tombstones

A deletion record should include:
- evidence ID/revision and scoped object identifiers;
- policy/authority and approval reference;
- disposition method;
- execution principal and tool/build version;
- start/end time and uncertainty;
- storage boundaries attempted;
- per-boundary result and verification method;
- replicas, backups, caches and exports not covered;
- exceptions and residual risk;
- digest or identifier of the prior manifest, where lawful;
- tombstone ID and event-chain reference.

A tombstone should contain only the minimum metadata needed to prevent accidental resurrection and preserve accountability. It must not include deleted content, secrets, sensitive filenames or reversible identifiers unless explicitly authorized.

Deletion from primary storage does not prove deletion from backups, snapshots, recipient exports or downstream systems. If a location cannot be observed, say so. Do not convert an unobservable boundary into a PASS.

## 12. Cryptographic erasure and key lifecycle

Cryptographic erasure is only a possible disposition mechanism when:
- all relevant copies are encrypted under keys within the declared destruction scope;
- keys are uniquely scoped or safely separated from retained data;
- plaintext exports, caches, temporary files and recipient copies are accounted for;
- key backups, escrow, replicas and recovery paths are included;
- destruction authority and execution are recorded;
- independent verification supports the claimed key destruction.

Shared keys make selective erasure difficult. Destroying a shared key may destroy access to unrelated retained evidence. Destroying one key does not erase plaintext copies or independently encrypted derivatives.

Key rotation should normally preserve the ability to verify historical signatures and digests without retaining decryption capability for content that must be deleted. Store public verification material and historical trust metadata only as permitted. If a signing key is compromised, preserve the compromise assessment and reassess affected attestations; do not rewrite history to make them appear valid or invalid without evidence.

## 13. Impact on assurance claims and reproducibility

Evidence disposition can change what a past or current assurance claim can legitimately assert.

Track separately:
- historical evaluation result as issued;
- current ability to reproduce the evaluation;
- current ability to retrieve the source evidence;
- integrity of retained report and manifest;
- validity/freshness of evidence for a new claim;
- legal/privacy basis for continued retention.

Suggested reproducibility states:
- REPRODUCIBLE_FROM_RETAINED_EVIDENCE
- REPRODUCIBLE_FROM_APPROVED_DERIVATIVES
- PARTIALLY_REPRODUCIBLE
- REPORT_INTEGRITY_VERIFIABLE_ONLY
- SOURCE_EVIDENCE_EXPIRED
- REPRODUCTION_BLOCKED_BY_HOLD_OR_ACCESS
- REPRODUCIBILITY_UNKNOWN

Deleting source evidence does not automatically falsify a historical evaluation, but it may make the evaluation impossible to independently reproduce. Conversely, retaining a report and digest does not prove the deleted source was true. A claim relying on current evidence must not use a historical report as a substitute for fresh observation unless its scope explicitly permits that.

The report should disclose which evidence was expired, deleted, unavailable or represented only by approved derivatives.

## 14. Dependency graph and invalidation

Retention events are dependency events. When an evidence item expires, is deleted, becomes unavailable or fails archive integrity:
- identify dependent derivatives and reports;
- identify claims whose support depends on retrieval or reproduction;
- preserve historical claim disposition;
- reassess current reliance separately;
- invalidate only affected reproducibility or availability dimensions where appropriate;
- propagate holds and deletion obligations through known lineage;
- identify unknown/untracked copies as an explicit limitation.

Do not globally invalidate all claims when one evidence item is deleted. Do not leave a claim marked fully reproducible when a required source is no longer available.

## 15. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| RT-01 | Evidence has no retention policy | RETENTION_UNASSESSED; no guessed expiry |
| RT-02 | Policy version changes after collection | Preserve historical basis and apply explicit transition |
| RT-03 | Expiry reached while legal hold active | Block disposition for held scope |
| RT-04 | Hold applies only to one revision | Do not freeze unrelated revisions |
| RT-05 | Hold has no authenticated authority | HOLD_PENDING; no irreversible action |
| RT-06 | Hold never receives review | Flag overdue review; do not silently make permanent |
| RT-07 | Archive digest matches but object cannot be retrieved | Integrity and availability reported separately |
| RT-08 | Migration manifest omits an object | Independent inventory reconciliation fails |
| RT-09 | Destination bytes differ | Quarantine destination; preserve source |
| RT-10 | Format conversion loses metadata | Record derivative and fidelity limitation |
| RT-11 | Primary object deleted but backup remains | Do not claim complete deletion |
| RT-12 | Recipient export is unknown | Report unobservable boundary |
| RT-13 | Shared key destruction affects unrelated objects | Block or narrow crypto-erasure |
| RT-14 | Plaintext cache survives key destruction | Crypto-erasure claim fails |
| RT-15 | Deleted object is restored from backup | Detect tombstone conflict and prevent unauthorized resurrection |
| RT-16 | Tombstone contains sensitive source content | Privacy/control failure |
| RT-17 | Retention extension lacks authority | Reject extension |
| RT-18 | Retention period is computed from untrusted clock | Mark expiry uncertain |
| RT-19 | Archive replica silently diverges | Detect digest/replica mismatch |
| RT-20 | Archive index is lost while blobs remain | Metadata availability failure |
| RT-21 | Public verification key is deleted with content key | Historical signature verification limitation disclosed |
| RT-22 | Signing key compromised after evidence issuance | Determine affected interval and reassess |
| RT-23 | Evidence deleted but report still says fully reproducible | Report/claim status inconsistency detected |
| RT-24 | Derivative retained after source expiry | Verify derivative retention authority and lineage |
| RT-25 | Deletion tool reports success without boundary verification | DELETION_RECORDED_ONLY, not VERIFIED_DELETED |
| RT-26 | Backup expiry is pending | Report PENDING_BACKUP_EXPIRY |
| RT-27 | Legal hold release is self-attested | Release authority remains unverified |
| RT-28 | Data anonymization remains reversible | Do not classify as irreversible anonymization |
| RT-29 | Expired evidence is used for a new current claim | Freshness/relevance gate fails unless explicitly allowed |
| RT-30 | A deletion event is omitted from custody history | Detect custody gap/checkpoint mismatch |
| RT-31 | Archive restore test uses a different object revision | Reconciliation fails |
| RT-32 | Retention metadata itself contains prohibited personal data | Minimize/redact metadata and record limitation |

## 16. Bounded offline v0.1 recommendation

Do not implement production retention, archival, legal-hold or deletion controls within bounded offline DSA v0.1.

A future fixture-only prototype may:
- validate retention manifest schemas;
- evaluate deterministic expiry calculations against fixture policy versions;
- detect missing policy, authority, review or hold references;
- validate hold scope and disposition state transitions;
- compare declared inventory with fixture migration manifests;
- verify digest continuity across fixture archive migrations;
- distinguish primary deletion, backup pending and unobservable boundaries;
- validate tombstone minimization rules;
- update reproducibility status when fixture evidence is expired/deleted;
- execute RT-01 through RT-32 against synthetic data.

It must not access real user evidence, manage production keys, contact storage systems, execute deletion, decide legal obligations or authorize retention exceptions. Test outcomes establish only fixture behavior.

## 17. Acceptance criteria

A future implementation must demonstrate:
1. Every evidence class has an explicit, versioned retention authority before expiry can be computed.
2. Trigger, start date, expiry and clock basis are recorded and reproducible.
3. Legal/incident holds have authenticated authority, narrow scope, review and release.
4. Archive integrity, availability, confidentiality, metadata integrity and recoverability are separate.
5. Migration independently reconciles source and destination inventories.
6. Derivatives retain transformation lineage and declared semantic limitations.
7. Disposition requires authority and enumerates declared copies/replicas/exports.
8. Deletion outcomes distinguish verified, recorded-only, pending and unobservable boundaries.
9. Tombstones preserve accountability without retaining prohibited content.
10. Crypto-erasure claims account for keys, backups, plaintext and shared-key blast radius.
11. Claim and report reproducibility status changes when evidence becomes unavailable.
12. Historical evaluation records remain immutable while current reliance is reassessed.
13. Retention policy changes and exceptions preserve version history.
14. Tests RT-01 through RT-32 pass or have explicit scoped dispositions.
15. No fixture result is represented as production deletion, legal compliance or archive assurance.

## 18. Limitations and unresolved questions

- Retention periods and legal bases vary by jurisdiction, contract, evidence class and purpose.
- Complete copy discovery is difficult where recipients or external systems are outside the operator's control.
- Backup deletion may be delayed by immutable backup schedules.
- Cryptographic erasure depends on key separation and complete plaintext-copy accounting.
- Long-term signature validation depends on preserving trust metadata and algorithm transition evidence.
- Anonymization standards require domain-specific assessment.
- Archive durability cannot be inferred from a single successful integrity check.
- This proposal is a technical model, not legal advice or a retention policy.

## 19. Authorization and current status

This is independent background engineering work. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment, legal determination or pilot approval.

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

Owner adoption, applicable governance decisions and task qualification gates remain required before implementation.
