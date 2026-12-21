from __future__ import annotations

import json
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_SOURCE = ROOT / "governance" / "source-snapshots" / "SEI-PR4-3fef0d93d043"
VENDOR = ROOT / "governance" / "memory_gate" / "vendor"
CANONICAL_COMMIT = "3fef0d93d0438209a50f014eb65cf5cddd349c1c"
TASK_ID = "SEIP-RESTART-001"
ROLE = "IMPLEMENTER"
REQUIRED = ("decisions.md", "state.md", "failed.md")

sys.path.insert(0, str(VENDOR))
from hei_core.memory_gate import create_manifest, validate_memory_event  # noqa: E402


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="sei-perposal-memory-gate-") as temp:
        temp_root = Path(temp)
        snapshot = temp_root / "snapshot"
        snapshot.mkdir()
        for name in REQUIRED:
            shutil.copyfile(SNAPSHOT_SOURCE / name, snapshot / name)

        manifest = create_manifest(
            snapshot,
            commit_sha=CANONICAL_COMMIT,
            paths=list(REQUIRED),
            snapshot_id="sei-pr4-3fef0d93d043-required-memory-v1",
        )

        # Verify the checked-in manifest and event envelope against this exact
        # source snapshot. The checked-in event deliberately has no identity.
        persisted_manifest = json.loads(
            (SNAPSHOT_SOURCE / "manifest.json").read_text(encoding="utf-8")
        )
        for field in ("manifest_version", "snapshot_id", "commit_sha", "tree_sha", "files"):
            if persisted_manifest.get(field) != manifest.get(field):
                raise RuntimeError(f"checked-in snapshot manifest mismatch: {field}")
        persisted_event_path = (
            ROOT / "governance" / "memory_gate" / "events" /
            "SEIP-RESTART-001-PREFLIGHT.json"
        )
        persisted_event = json.loads(persisted_event_path.read_text(encoding="utf-8"))
        if persisted_event.get("authenticated_agent_id") is not None:
            raise RuntimeError("preflight event must not invent an authenticated agent identity")
        if persisted_event.get("task_id") != TASK_ID or persisted_event.get("role") != ROLE:
            raise RuntimeError("checked-in event task/role differs from the local task record")
        if persisted_event.get("snapshot_id") != manifest["snapshot_id"]:
            raise RuntimeError("checked-in event is bound to a different source snapshot")
        if persisted_event.get("sources") != {
            key: {
                "path": f"{key}.md",
                "sha256": next(item["sha256"] for item in manifest["files"] if item["path"] == f"{key}.md"),
                "quote": quote,
            }
            for key, quote in {
                "decisions": (
                    "Relevant persistent memory and prior decisions must be checked "
                    "before responding or acting on HEI engineering work."
                ),
                "state": (
                    "No formal HEI Task ID has been created for this branch-reconciliation activity."
                ),
                "failed": (
                    "MEMORY_GATE: BLOCKED: state: source snapshot hash mismatch; memory is stale"
                ),
            }.items()
        }:
            raise RuntimeError("checked-in event source hashes or exact quotations do not match")

        source_quotes = {
            "decisions": (
                "Relevant persistent memory and prior decisions must be checked "
                "before responding or acting on HEI engineering work."
            ),
            "state": (
                "No formal HEI Task ID has been created for this branch-reconciliation activity."
            ),
            "failed": (
                "MEMORY_GATE: BLOCKED: state: source snapshot hash mismatch; memory is stale"
            ),
        }
        records = {item["path"]: item for item in manifest["files"]}
        event = {
            "event_id": "SEIP-RESTART-001-PREFLIGHT",
            "authenticated_agent_id": None,
            "task_id": TASK_ID,
            "role": ROLE,
            "snapshot_id": manifest["snapshot_id"],
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
            "sources": {
                key: {
                    "path": f"{key}.md",
                    "sha256": records[f"{key}.md"]["sha256"],
                    "quote": quote,
                }
                for key, quote in source_quotes.items()
            },
        }
        event_path = temp_root / "event.json"
        event_path.write_text(json.dumps(event, indent=2), encoding="utf-8")

        # Deliberately do not substitute a self-asserted identity. The sentinel
        # makes the canonical validator exercise its fail-closed identity path.
        result = validate_memory_event(
            event_path,
            snapshot,
            expected_commit=CANONICAL_COMMIT,
            expected_tree_sha=manifest["tree_sha"],
            expected_agent_id="__TRUSTED_AGENT_ID_UNAVAILABLE__",
            expected_role=ROLE,
            expected_task_id=TASK_ID,
            max_age_seconds=3600,
        )
        output = {
            "preflight": "BLOCKED_AS_EXPECTED" if result.status != "VALID" else "UNEXPECTED_VALID",
            "validator": result.as_dict(),
            "trusted_identity_source": "UNAVAILABLE",
            "checked_in_manifest_and_event_verified": True,
            "task_id_source": "Owner-authorized SEI-perposal task record",
            "role_source": "Local task-role assignment; not independently authenticated by a trusted workflow service",
            "canonical_source_commit": CANONICAL_COMMIT,
            "snapshot_file_count": len(manifest["files"]),
            "snapshot_tree_sha": manifest["tree_sha"],
            "snapshot_files": manifest["files"],
        }
        print(json.dumps(output, indent=2))
        if result.status == "VALID":
            return 1
        if not any("identity" in reason.lower() or "authenticated_agent_id" in reason for reason in result.reasons):
            return 2
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
