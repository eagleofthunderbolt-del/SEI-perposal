# DSA-Minimal-01 v0.1 — Manifest Semantics and Contract Decision Record 001

**Record ID:** SEI-DSA-MINIMAL-01-MANIFEST-SEMANTICS-001  
**Date:** 2026-12-22  
**Disposition:** PROPOSED PROFILE RESOLUTION; NOT FROZEN; NOT INDEPENDENTLY REVIEWED; NOT OWNER-APPROVED.

## 1. Companion schema

JSON Schema path: pilot-candidates/specifications/dsa-minimal-01-manifest-0.1.schema.json  
Schema URI: urn:sei:dsa-minimal-01:manifest:0.1  
Schema version: dsa-minimal-01-manifest-0.1  
Profile version: dsa-minimal-01-profile-0.1

The schema constrains field shape and fixed profile constants. It does not, by itself, enforce duplicate JSON key rejection, unique entry IDs, unique raw paths, path semantics, cross-field equality, source object validity, or canonical serialization. Those are semantic validator requirements.

## 2. Proposed resolution of core contract issues

These are explicit design proposals to make review possible. They are not adopted decisions.

### D-01 — Tree parser ownership

**Proposal:** DSA does not implement its own raw Git object parser in v0.1. It delegates object decoding and tree ordering to a pinned Git executable, with a narrow adapter that captures raw path bytes and stable typed outcomes.

- Candidate reference runtime: Git 2.47.3, because prior local reproduction used that exact version.
- A future qualified run must record the executable version and binary identity and re-run the fixture suite against that exact executable.
- Invoke Git without a shell, with a sanitized environment, fixed locale, no network remotes, and an explicitly selected immutable object database.
- Use NUL-delimited plumbing output and preserve path bytes. Do not parse human-formatted output.
- The adapter owns DSA scope selection, source-binding checks, error normalization and report generation.
- Git executable failure or unsupported version is not silently retried with another implementation.

This deliberately narrows the claim: parser behavior is delegated to the pinned Git runtime, not independently reimplemented by DSA. The Git runtime itself becomes part of the trusted computing base.

### D-02 — Object source and closure

**Proposal:** stage a complete bare object database or immutable local object export containing the pinned commit/tree closure. Before evaluation:
1. Verify the commit object exists and resolves to the pinned root tree.
2. Verify object format is SHA-1.
3. Enumerate every tree needed for the declared scope.
4. Verify each selected regular blob object exists and has the expected object type.
5. Distinguish unavailable object / incomplete closure from malformed object data.
6. Do not fetch missing objects over the network during evaluation.

Missing required object or interrupted enumeration => BLOCKED. An object present but malformed or of the wrong required type => ERROR. No recursive submodule fetch or symlink following.

### D-03 — Exact v0.1 scope

**Proposal:** direct children only. The scope predicate is:
- parent tree path is exactly hei_core/;
- entry mode is regular blob 100644 or 100755;
- raw basename ends in the exact ASCII byte suffix .py.

No recursion is performed in v0.1. Any nested directory beneath hei_core/ causes BLOCKED with UNSUPPORTED_NESTED_SCOPE, rather than silently expanding the denominator. This matches the observed six-entry inventory and avoids pretending a direct-child inventory proves recursive coverage.

### D-04 — Non-Python and non-regular entries

**Proposal:**
- Regular non-Python blobs under hei_core/: classify as out-of-selection and exclude from the Python path set, with an explicit count and byte-preserving inventory record.
- Symlink or gitlink anywhere directly under hei_core/: BLOCKED with UNSUPPORTED_SCOPE_ENTRY, regardless of suffix. Never follow or dereference.
- Nested tree: BLOCKED as in D-03.
- Unknown/malformed mode: ERROR.
- Regular Python candidates are selected by raw ASCII suffix bytes .py; Unicode display decoding is not used to decide suffix membership.

This is a conservative scope-safety rule. It does not claim that Git itself considers symlinks or gitlinks malformed.

### D-05 — Validation order and status precedence

**Proposal:** a single deterministic phase order:

1. Manifest byte decoding and JSON parse. Invalid UTF-8, BOM, malformed JSON, duplicate keys, NaN/Infinity, float/exponent, or schema violation => ERROR; stop before source enumeration.
2. Manifest semantic validation. Invalid IDs, duplicate IDs, malformed hex, duplicate raw path bytes, invalid path grammar, or display/path mismatch => ERROR; stop before source enumeration.
3. Source binding. Missing source object, unavailable commit/tree, object-format mismatch, or commit/tree binding mismatch => BLOCKED.
4. Source enumeration. Malformed tree/object data, wrong required object type, or invalid Git output framing => ERROR. Missing object or interrupted enumeration => BLOCKED.
5. Scope policy. Nested directory, symlink/gitlink, invalid UTF-8 in a selected .py raw path, backslash path byte, or portability-key collision => BLOCKED.
6. Reconciliation. Complete valid enumeration with missing or unexpected manifest path(s) => FAIL.
7. Exact match. Only complete, valid, fully reconciled evaluation => PASS with COMPLETE_WITHIN_DECLARED_SCOPE.

If a phase terminates, later phases are not run. The report records the terminal phase and one top-level status. Within a phase, collect all safely observable errors and sort them by stable code then raw path bytes then entry ID. This phase ordering avoids mixing a malformed manifest with a misleading source mismatch.

### D-06 — Manifest digests and deterministic output

**Proposal:** report both:
- manifest_raw_sha256: SHA-256 of the exact submitted manifest bytes, including whitespace and array order.
- manifest_canonical_sha256: SHA-256 of the validated semantic manifest serialized under this profile.

For DSA-08b, semantically equivalent inputs with reordered object keys/entries are expected to share canonical manifest digest and semantic report fields, but necessarily have different raw digest. Therefore the entire report cannot be byte-identical if it embeds raw digest. The test oracle must assert:
- same canonical digest;
- same semantic result and ordered diagnostic records;
- different raw digest when raw bytes differ.

The canonical report bytes are deterministic for a given exact input and evaluation binding. Do not overclaim byte identity across different submitted raw inputs.

### D-07 — Unicode portability profile

**Proposal:** pin Unicode 15.1.0 for v0.1 portability key generation. Apply NFC then Unicode default case-fold to valid UTF-8 path display values only. Raw path bytes remain authoritative identity. The version is part of profile and report binding.

Before freeze, independently confirm the chosen runtime actually exposes Unicode 15.1.0 and that the key algorithm is reproducible. A runtime with another Unicode database version is unsupported, not silently accepted.

### D-08 — No-write claim boundary

**Proposal:** separate inventory correctness from host-level no-write assurance. The evaluator itself should be read-only by design, but no-write acceptance is a harness property and requires a platform-specific monitor.

Do not freeze DSA-10 until the execution platform, monitor, positive attempted-write control, clean negative control, privilege model and monitor blind spots are specified. A read-only mount plus before/after hashes is not sufficient evidence that attempted writes were observed. The DSA report must say write_monitor_status: NOT_ESTABLISHED until that protocol is separately qualified.

## 3. Proposed manifest example

This example binds the existing candidate source snapshot. It is illustrative only and does not assert that this schema or inventory has been approved.

{
  "schema_version": "dsa-minimal-01-manifest-0.1",
  "profile_version": "dsa-minimal-01-profile-0.1",
  "source": {
    "repository": "eagleofthunderbolt-del/SEI",
    "commit": "3fef0d93d0438209a50f014eb65cf5cddd349c1c",
    "tree": "4389b30729f371406b25a43efa4f714a6ca567db",
    "object_format": "sha1"
  },
  "scope": {
    "root": "hei_core/",
    "traversal": "DIRECT_CHILDREN",
    "selection": "regular_blob_basename_suffix_ascii_.py",
    "allowed_modes": ["100644", "100755"],
    "unicode_version": "15.1.0"
  },
  "entries": [
    {"entry_id":"p-init","path_bytes_hex":"6865695f636f72652f5f5f696e69745f5f2e7079","path":"hei_core/__init__.py"},
    {"entry_id":"p-cli","path_bytes_hex":"6865695f636f72652f636c692e7079","path":"hei_core/cli.py"},
    {"entry_id":"p-diagnostics","path_bytes_hex":"6865695f636f72652f646961676e6f73746963732e7079","path":"hei_core/diagnostics.py"},
    {"entry_id":"p-event-store","path_bytes_hex":"6865695f636f72652f6576656e745f73746f72652e7079","path":"hei_core/event_store.py"},
    {"entry_id":"p-memory-gate","path_bytes_hex":"6865695f636f72652f6d656d6f72795f676174652e7079","path":"hei_core/memory_gate.py"},
    {"entry_id":"p-review-packet","path_bytes_hex":"6865695f636f72652f7265766965775f7061636b65742e7079","path":"hei_core/review_packet.py"}
  ]
}

### Semantic constraints not expressible in this JSON Schema alone

- Reject duplicate JSON object keys before constructing a mapping.
- entry_id values unique across the manifest.
- path_bytes_hex values unique across the manifest.
- path, when present, must equal strict UTF-8 decoding of path_bytes_hex; invalid UTF-8 must omit path and then be blocked if selected in source.
- Decoded path bytes must be a repository-relative path with no absolute prefix, empty component, dot component, dot-dot component, NUL or backslash.
- Every entry must be under exact prefix hei_core/, and its basename must end in raw ASCII .py.
- Entries are a semantic set and canonical serialization sorts them by decoded raw path bytes, then entry ID. The submitted array order remains represented by raw manifest digest.
- The six example IDs are labels, not source-authentication evidence.

## 4. Proposed report envelope requirements

The future report schema should require at minimum:
- report schema/profile version;
- top-level status and terminal phase;
- assurance claim, present only for PASS;
- exact source repository, commit, root tree and object format;
- exact scope root, traversal, selection predicate, allowed modes and exclusions;
- Git executable version and binary digest;
- Unicode database version;
- evaluator build/source identity and runtime;
- raw and canonical manifest digests;
- selected source paths represented as raw-byte hex, mode, object type and object ID;
- manifest/source set differences;
- stable error records;
- offline status and write-monitor status, separately;
- report canonical-byte digest in an external receipt, avoiding self-referential digest fields.

## 5. Remaining freeze blockers

1. Independent reviewer must challenge D-01 through D-08.
2. Git executable invocation and NUL-delimited output adapter need a separately reviewed interface contract.
3. Complete object-closure fixtures and wrong-object-type cases must be authored.
4. Direct-child-only scope and nested-directory BLOCKED behavior require explicit Owner acceptance.
5. Non-Python blob and link policy requires explicit Owner acceptance.
6. Error/status precedence requires independent review.
7. JSON Schema must be validated with an independent Draft 2020-12 validator; no schema-validation tool run is claimed here.
8. Unicode 15.1.0 must be verified in the eventual pinned runtime.
9. No-write monitor remains unqualified and DSA-10 must remain NOT ESTABLISHED.

## 6. Current status

- Manifest schema: PROPOSED, published, NOT VALIDATED, NOT FROZEN.
- Manifest semantics: PROPOSED, NOT FROZEN.
- Contract: DRAFT, NOT FROZEN.
- Independent review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- Acceptance tests: NOT RUN.
- DSA-Minimal-01: CANDIDATE ONLY.
- Owner selection/task promotion/assignment: NOT ESTABLISHED.
- Phase 2: PAUSED.
- Canonical SEI and connected runtime repositories remain read-only and untouched.
