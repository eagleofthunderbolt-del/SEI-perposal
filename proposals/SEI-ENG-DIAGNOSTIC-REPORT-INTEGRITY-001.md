# Diagnostic Assurance Report Integrity and Reproducibility 001

**Record:** SEI-ENG-DIAGNOSTIC-REPORT-INTEGRITY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Parent:** SEI-ENG-DIAGNOSTIC-SELF-ASSURANCE-QUALIFICATION-001  
**Related:** SEI-ENG-DIAGNOSTIC-INVENTORY-TRUST-BOUNDARY-001; SEI-ENG-DIAGNOSTIC-ORACLE-INDEPENDENCE-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

A diagnostic evaluator may execute correctly and still yield an untrustworthy assurance artifact.

Failure modes include:
- report fields altered after evaluation;
- report detached from the exact source commit/tree, manifest, evaluator, ruleset, fixtures or execution environment;
- a digest presented without a trusted expected digest or provenance;
- a report regenerated with changed inputs while retaining an earlier PASS label;
- a partial or failed run serialized as complete;
- stale evidence reused after source, configuration, policy or test changes;
- a signature treated as proof that claims are true;
- a verifier that trusts the report's own embedded verification key or expected digest;
- display layers omitting limitations, exclusions, failed checks or UNKNOWN states.

Integrity, provenance, reproducibility, authenticity and correctness are separate properties.

## 2. Required assurance properties

1. **Integrity:** report bytes match the digest or authenticated envelope expected by the verifier.
2. **Provenance:** report identifies the actual source, evaluator, inputs and execution that produced it.
3. **Authenticity:** producer identity or signing authority is verified under a separately trusted key/identity binding.
4. **Reproducibility:** independent execution against the same immutable inputs reproduces relevant outputs within defined bounds.
5. **Correctness:** evaluation logic and evidence support the report's claims.
6. **Completeness:** required fields, limitations, exclusions, failures and UNKNOWN states are present.
7. **Freshness:** report has not been superseded by a relevant source, configuration, policy or evidence change.

A hash supports integrity relative to a trusted expected value. It does not establish who created an artifact, whether its source was authorized, or whether its claims are correct. A signature authenticates a key's use, not the truth of signed content.

## 3. Immutable Evaluation Bundle

Produce one immutable Evaluation Bundle per run. Its manifest should bind:
- bundle schema version, evaluation ID and run ID;
- trusted expected source commit/tree and actual observed commit/tree;
- source inventory and coverage manifest digests;
- evaluator source/build digest, version and dependency lock digest;
- ruleset and policy revision;
- fixture/oracle set revision and digests;
- exact check registry and test collection;
- execution command and relevant configuration;
- execution environment identity and declared platform constraints;
- start/end times and execution completion status;
- raw machine-readable results and rendered report digest;
- limitations, exclusions, unresolved contradictions and UNKNOWN states;
- supersedes/superseded-by references where applicable.

The bundle should be content-addressed. Any change to a bound input creates a new bundle identity. Never edit an existing result in place to make it appear current.

The expected source commit/tree must come from a trusted invocation or handoff context external to the evaluated bundle. The bundle records this trust anchor; it does not nominate its own.

## 4. Canonical serialization and verification

Choose a deterministic, versioned serialization format. Define stable field ordering or canonical serialization, UTF-8/newline rules, normalized timestamps and numbers, duplicate-key rejection, absent-versus-null semantics, schema compatibility and ordering for semantically unordered arrays.

The verifier must:
1. parse using a strict schema and reject duplicate or ambiguous fields;
2. recompute bundle and report digests;
3. compare expected source commit/tree to trusted invocation context;
4. verify referenced artifact digests;
5. verify evaluator, ruleset, fixtures and test collection bindings;
6. validate run completion and required result fields;
7. preserve limitations, exclusions, failures and UNKNOWN states;
8. reject stale or superseded bundles for current-assurance claims;
9. distinguish a cryptographically valid bundle from a semantically valid evaluation.

Do not let the report supply the trusted digest, public key, policy revision or expected commit used to verify itself.

## 5. Signing and identity boundaries

Signing is optional for a local offline v0.1 prototype unless trusted key management already exists. Do not invent identity assurance by adding an unsigned author string.

If signing is introduced:
- bind public keys to principals through a separately trusted registry;
- record key ID, signature algorithm, signing time and verification result;
- support key rotation and revocation;
- define which manifest, raw result and report bytes are signed;
- reject unknown or revoked keys for claims requiring authenticated provenance;
- record the exact trust-store revision used.

A valid signature means the corresponding key signed those bytes. It does not mean the signer was authorized to approve a Task, the evaluator is correct, or the source is safe.

Identity status remains explicit: AUTHENTICATED, SELF_ATTESTED, UNKNOWN, REVOKED or NOT_APPLICABLE. Serialization cannot upgrade self-attestation to authentication.

## 6. Reproduction protocol

An independent reviewer reproduces from the exact immutable source commit/tree, manifest, evaluator, ruleset and fixture digests; declared command; clean checkout or content-addressed source objects; documented environment constraints; and independently verified test collection.

Compare inventory outputs, per-check outcomes, coverage classifications, evidence digests, assurance and coverage statuses, limitations/exclusions and canonical report digest.

Reproducibility levels:
- **R0 — Metadata only:** bundle/provenance inspected; no execution.
- **R1 — Integrity verified:** digests and schema verified; no rerun.
- **R2 — Same-input rerun:** independent rerun on same immutable inputs and equivalent environment.
- **R3 — Independent evaluator:** separate implementation or materially independent verification path checks the bundle and selected claims.

A higher level does not automatically imply correctness. Record the achieved level and residual differences. For nondeterministic fields, define an explicit comparison policy. Never normalize away differences that could affect assurance status.

## 7. Lifecycle and invalidation

Bundle lifecycle:
- CREATED
- SEALED
- INTEGRITY_VERIFIED
- PROVENANCE_VERIFIED
- REPRODUCED
- DISPUTED
- SUPERSEDED
- REVOKED

These states are not a single monotonic PASS ladder. A bundle can be integrity-verified but disputed, or reproduced but superseded.

Invalidate current-assurance eligibility when relevant dependencies change: source commit/tree, evaluator/dependencies, ruleset/policy, manifest/inventory method, fixture/oracle set, test registry, execution configuration, trust store or signing-key status.

Preserve historical bundles. Mark them SUPERSEDED or REVOKED with reason and replacement reference. Do not erase history or mutate an old PASS into a new result.

## 8. Human-readable report contract

The report must show:
- exact source commit/tree;
- bundle ID and digest;
- evaluator/ruleset/fixture versions;
- assurance_status and coverage_status separately;
- achieved reproducibility level;
- identity/provenance status;
- critical failed checks and surviving mutations;
- excluded scope and UNKNOWN layers;
- stale, missing and contradictory evidence;
- execution completion status;
- supersession/revocation state;
- explicit statement of what the result does not establish.

The summary must not display PASS more prominently than blocking limitations. If the run is incomplete, report INCOMPLETE/BLOCKED, not the last successful intermediate status.

## 9. Threat model and adversarial tests

| ID | Adversarial case | Required result |
|---|---|---|
| RI-01 | Modify report after sealing | Digest verification fails |
| RI-02 | Replace embedded expected digest with digest of altered report | Trusted-context comparison rejects |
| RI-03 | Report names a different source commit/tree | Provenance verification fails |
| RI-04 | Referenced fixture changes after evaluation | Integrity/staleness failure |
| RI-05 | Evaluator version changes but bundle ID is reused | Reject collision or stale bundle |
| RI-06 | Duplicate JSON keys create parser disagreement | Strict parser rejects |
| RI-07 | Unknown critical schema field is ignored | Reject |
| RI-08 | Partial run carries previous PASS status | Completion validation rejects |
| RI-09 | Rendered report omits UNKNOWN or exclusions | Completeness verification fails |
| RI-10 | Valid signature from untrusted key | Authenticity remains unverified/rejected |
| RI-11 | Trusted signer signs a false claim | Signature passes; correctness remains unestablished |
| RI-12 | Revoked key verifies an old bundle for current assurance | Current assurance rejected; historical result retained |
| RI-13 | Rerun uses different test collection | Reproduction mismatch |
| RI-14 | Nondeterministic output is silently normalized | Comparison policy violation |
| RI-15 | Superseded bundle is presented as current | Freshness check rejects |
| RI-16 | Trust store supplied only by the bundle | Verification rejects self-rooted trust |
| RI-17 | Artifact reference resolves to mutable content | Content-address verification fails |
| RI-18 | Report says R2 while only digest checks ran | Reproducibility-level validation fails |

## 10. v0.1 scope recommendation

Keep v0.1 deliberately small:
- deterministic JSON bundle manifest;
- strict schema validation;
- content digests for source tree, manifest, evaluator, ruleset, fixtures, raw results and report;
- trusted expected commit/tree supplied externally to invocation;
- read-only local verification command;
- explicit completion, freshness and limitation fields;
- no mandatory signing infrastructure;
- no remote service, network lookup, automatic remediation or production monitoring.

Do not claim authenticated authorship or independent evaluator assurance without the corresponding mechanism and evidence. A content hash is not an approval signature.

## 11. Acceptance criteria

A future implementation must not claim report-integrity PASS unless:
1. canonical serialization is deterministic and versioned;
2. duplicate/ambiguous fields are rejected;
3. expected source identity comes from trusted external invocation context;
4. every bound artifact digest is recomputed and verified;
5. report and raw result digests are linked in the bundle;
6. incomplete runs cannot inherit PASS;
7. limitations, exclusions, contradictions and UNKNOWN states survive serialization and rendering;
8. stale/superseded bundles cannot support current-assurance claims;
9. reproduction level matches actual work performed;
10. adversarial tests RI-01 through RI-18 pass or have explicitly approved, scoped dispositions;
11. verifier does not trust keys, digests or policies supplied solely by the bundle;
12. a reviewer reproduces the exact immutable handoff and records differences.

## 12. Authorization and current status

This is a supplementary design proposal for the existing DSA v0.1 candidate. It is not a new Task, formal Phase 2 review, implementation authorization, governance amendment or pilot approval.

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
