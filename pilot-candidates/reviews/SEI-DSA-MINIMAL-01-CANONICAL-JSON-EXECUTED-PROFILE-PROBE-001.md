# DSA Canonical JSON Determinism — Executed Profile Probe 001

Date: 2026-12-22
Status: LOCAL PYTHON PROBE EXECUTED; NOT DSA IMPLEMENTATION OR ACCEPTANCE TESTING.

## Purpose

Probe common JSON parser/serializer behaviors relevant to DSA's proposed deterministic manifest/report format. This is a bounded language-runtime experiment, not a frozen canonicalization specification.

## Runtime

- Python 3.13.5 in the available local container.
- Python standard-library `json`, `unicodedata`.
- Unicode database version reported by Python: 15.1.0.

## Executed observations

### Parser behavior

| Input | Default stdlib behavior | Strict-profile probe |
|---|---|---|
| Duplicate key `{"a":1,"a":2}` | Accepted; last value wins | Rejected by `object_pairs_hook` duplicate detector |
| `NaN` | Parsed as non-standard float by default | Rejected by `parse_constant` hook |
| `Infinity` | Parsed as non-standard float by default | Rejected by `parse_constant` hook |
| Decimal `1.0` | Accepted as float | Rejected by integer-only profile check |
| Integer `1` | Accepted | Accepted |

The first duplicate-key detector experiment had a harness ordering error (the hook function was defined after use); it raised NameError and produced no evidence. The corrected run defined the hook first and successfully rejected the duplicate key. The failed harness attempt is disclosed rather than counted as a test result.

### Serialization behavior

A restricted serializer probe:
- required ASCII object keys (schema field names);
- sorted object keys lexicographically;
- used UTF-8 output;
- used compact separators `(',', ':')`;
- disallowed NaN/Infinity;
- rejected floats;
- appended exactly one LF;
- produced byte-identical output for two semantically identical objects with reversed insertion order.

Observed output: `{"a":1,"b":2}\n`.

### Unicode behavior

Python Unicode database 15.1.0:
- NFC `é.py` is already normalized.
- NFD `e◌́.py` is not NFC.
- Both normalize to the same NFC string.

This reinforces that a normalization policy must be versioned and separately applied to path portability checks; it must not mutate the raw Git path identity.

## Proposed bounded DSA JSON profile

For independent review, consider a deliberately narrow schema-specific profile rather than claiming general JSON canonicalization:

1. UTF-8 only; reject BOM.
2. Reject duplicate object keys at every nesting level during parse.
3. Reject NaN and infinities.
4. Use integers only; reject floats and exponent-form numeric values.
5. Restrict schema object keys to fixed ASCII identifiers.
6. Sort object keys lexicographically by ASCII bytes.
7. Define each array as either ordered or semantically unordered in its schema. Sort unordered arrays by an explicit stable key; never globally sort arrays.
8. Distinguish required-null from omitted fields in the schema; no serializer inference.
9. Define text normalization field-by-field. Preserve raw Git paths as raw bytes encoded in lowercase hex; do not normalize them in place.
10. For normalized display/manifest text, pin Unicode normalization/case-fold algorithm and Unicode data version, or make the evaluator runtime version part of the evaluation binding.
11. Use compact separators, UTF-8, and exactly one LF at EOF.
12. Define stable error codes and deterministic error ordering. Avoid host exception messages, stack traces, absolute paths, timestamps, random IDs or environment-specific details in canonical report bytes.
13. Include schema/profile version and evaluator build identity in the report envelope.
14. Hash the exact emitted bytes; a digest establishes byte identity, not truth or approval.

This profile is intentionally not described as RFC 8785/JCS. It is a proposed constrained format. If future schemas need general floating-point numbers or arbitrary Unicode object keys, select and implement a recognized canonicalization standard rather than extending this ad hoc subset.

## Unresolved design decisions

- Whether the DSA input schema actually needs any floating-point values (recommendation: no).
- Whether object keys can be fixed ASCII schema identifiers (recommendation: yes).
- Which arrays are semantically ordered and which need stable sorting.
- Whether Unicode version is pinned in the profile or runtime/evaluation envelope.
- Exact null/omission semantics for every schema field.
- Whether canonical output is the sole hashed artifact or whether raw input bytes and parsed semantic object are both retained.

## Limits

No DSA evaluator, manifest validator, or DSA acceptance test suite was implemented or run. This probe tests Python standard-library behavior and a small local serialization function only. It is not independent oracle review, cross-runtime verification, or Owner approval.

No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline, or runtime was modified.
