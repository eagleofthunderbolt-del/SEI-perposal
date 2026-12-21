# DSA-Minimal-01 Reference Inventory Verification 001

**Date:** 2026-12-21  
**Status:** SOURCE-OBJECT RETRIEVAL AND SIZE CONSISTENCY CHECK PASS; INDEPENDENT ORACLE APPROVAL NOT ESTABLISHED.

## 1. Purpose

Cross-check the six blob identifiers and Git tree byte sizes recorded in `SEI-DSA-MINIMAL-01-REFERENCE-INVENTORY-001.json` against content fetched by those exact blob identifiers from the canonical repository. This is a source-object retrieval check, not an independent review of the inventory's semantic scope or an implementation test.

## 2. Pinned source

- Repository: `eagleofthunderbolt-del/SEI`
- Commit: `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- Root tree: `4389b30729f371406b25a43efa4f714a6ca567db`
- Recursive tree: 37 entries, `truncated=false`.
- GitHub commit signature status: UNSIGNED.

## 3. Exact blob retrieval and byte-size reconciliation

Each blob was fetched by the exact SHA recorded in the recursive tree. The UTF-8 byte length of returned text was compared with the tree entry's declared byte size.

| Path | Blob SHA | Tree size (bytes) | Retrieved text chars | UTF-8 bytes | Result |
|---|---|---:|---:|---:|---|
| `hei_core/__init__.py` | `7a12309a493a475be82211b5cab72bbc7c682904` | 80 | 80 | 80 | MATCH |
| `hei_core/cli.py` | `02488046a28cd9d1218f0b1da3a142e482a26fe6` | 1,586 | 1,586 | 1,586 | MATCH |
| `hei_core/diagnostics.py` | `a25333b8b886d7e47d3a881c232376f2dc99504c` | 4,022 | 4,022 | 4,022 | MATCH |
| `hei_core/event_store.py` | `1852868f123344449c6d95c0e8646181f022d183` | 62,195 | 62,183 | 62,195 | MATCH |
| `hei_core/memory_gate.py` | `e9fdaa8d462ee222c869f475c23b39f5d7085aa9` | 18,307 | 18,307 | 18,307 | MATCH |
| `hei_core/review_packet.py` | `25c5d4d9ac6f2b3b25b5102188454912d5cb41a0` | 8,340 | 8,340 | 8,340 | MATCH |

All six blob fetches succeeded. All six UTF-8 byte lengths match their Git tree metadata. The 12-character versus 12-byte display-length difference for `event_store.py` is explained by multi-byte UTF-8 characters; the byte count matches exactly.

## 4. What this establishes

- The six recorded blob IDs are retrievable from the canonical repository.
- The retrieved text's UTF-8 byte lengths match the corresponding tree metadata.
- The source inventory's recorded sizes are consistent with the retrieved blob content.
- The pinned tree is retrievable and the recursive enumeration was not truncated.

## 5. What this does not establish

- It does not authenticate the commit author or publisher; the commit is unsigned.
- It does not independently establish that `hei_core/` is the complete or correct system boundary.
- It does not prove that the six-file scope is sufficient for any broader assurance claim.
- It does not validate a DSA implementation or execute any of the ten proposed tests.
- It does not make this fixture an independently approved oracle.
- It does not establish bilateral review, Owner selection, task promotion or operational activation.

## 6. Disposition

**PASS — source-object retrieval and byte-size consistency for the six recorded blobs.**

**NOT ESTABLISHED — independent scope/oracle approval, implementation correctness, test execution, task qualification, or production assurance.**

Canonical SEI was read only. No repository files, branches, issues, pull requests, settings or runtime were changed.
