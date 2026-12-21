#!/usr/bin/env python3
"""Compatibility CLI for the single canonical HEI Memory Gate."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from hei_core.memory_gate import validate_memory_event


def validate_manifest(manifest_path: Path, repo_root: Path, *,
                      expected_commit: str, expected_tree_sha: str,
                      expected_agent_id: str, expected_role: str,
                      expected_task_id: str, max_age_seconds: int = 3600):
    """Compatibility function; all validation is delegated to hei_core.memory_gate."""
    return validate_memory_event(
        manifest_path, repo_root,
        expected_commit=expected_commit,
        expected_tree_sha=expected_tree_sha,
        expected_agent_id=expected_agent_id,
        expected_role=expected_role,
        expected_task_id=expected_task_id,
        max_age_seconds=max_age_seconds,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", help="response/action event manifest")
    parser.add_argument("--root", required=True, help="immutable snapshot directory")
    parser.add_argument("--expected-commit", required=True)
    parser.add_argument("--expected-tree", required=True)
    parser.add_argument("--expected-agent-id", required=True,
                        help="identity from the trusted authentication layer")
    parser.add_argument("--expected-role", required=True, choices=("IMPLEMENTER", "REVIEWER"))
    parser.add_argument("--expected-task-id", required=True,
                        help="active task from the trusted workflow context")
    parser.add_argument("--max-age-seconds", type=int, default=3600)
    args = parser.parse_args()
    result = validate_manifest(
        Path(args.manifest), Path(args.root),
        expected_commit=args.expected_commit,
        expected_tree_sha=args.expected_tree,
        expected_agent_id=args.expected_agent_id,
        expected_role=args.expected_role,
        expected_task_id=args.expected_task_id,
        max_age_seconds=args.max_age_seconds,
    )
    print(json.dumps(result.as_dict(), indent=2))
    return 0 if result.status == "VALID" else 2


if __name__ == "__main__":
    raise SystemExit(main())
