# Memory Gate preflight

This package vendors the exact Memory Gate implementation from the read-only SEI draft PR #4 snapshot:

- Source repository: `eagleofthunderbolt-del/SEI`
- Source branch: `reconciliation/workflow-v0.3`
- Source commit: `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- `hei_core/memory_gate.py` source blob: `e9fdaa8d462ee222c869f475c23b39f5d7085aa9`
- `validate_memory_gate.py` source blob: `ed878c54ac28c048fe9125ac723e9e39c4c0b77e`

The vendored files are kept under `vendor/` and are not modifications to canonical SEI.

## Current outcome

The preflight script builds an immutable three-file snapshot from the frozen source files, calculates SHA-256 and Git blob/tree hashes using the canonical implementation, verifies the checked-in manifest and event envelope, and invokes `validate_memory_event`.

It intentionally supplies **no authenticated agent identity**. The connected GitHub account authenticates repository operations as the Owner's account; it does not authenticate ChatGPT/Orville as an independent HEI agent. Therefore the expected result is a fail-closed identity rejection, recorded as `BLOCKED_AS_EXPECTED`. This is a negative preflight test, **not a valid Memory Gate header** and not permission to claim the Gate passed. The latest run is [50850133656](https://github.com/eagleofthunderbolt-del/SEI-perposal/actions/runs/50850133656), which verified the checked-in manifest/event pair and returned the expected identity rejection.

The workflow can prove the snapshot and negative identity path are executable. It cannot provide trusted agent authentication or prove application-level enforcement. Do not change the sentinel to an invented agent ID to make CI green.

Run locally:

```bash
python governance/memory_gate/run_preflight.py
```
