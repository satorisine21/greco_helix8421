from __future__ import annotations

import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path
from typing import Any, Dict, Optional


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def get_tool_versions() -> Dict[str, str]:
    packages = [
        "pydantic",
        "rich",
        "typer",
        "pillow",
        "imagehash",
        "python-magic",
        "tqdm",
        "reportlab",
        "pandas",
    ]
    versions = {"python": platform.python_version()}
    for name in packages:
        try:
            versions[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            versions[name] = "unknown"
    return versions


def get_git_commit(repo_root: Path) -> str:
    try:
        status = subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=repo_root, text=True
        ).strip()
        commit = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repo_root, text=True
        ).strip()
    except subprocess.SubprocessError:
        return "unknown"
    if status:
        return "dirty"
    return commit


def write_witness(
    reports_dir: Path,
    run_id: str,
    payload: Dict[str, Any],
) -> Path:
    reports_dir.mkdir(parents=True, exist_ok=True)
    path = reports_dir / f"witness_{run_id}.json"
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return path


def build_witness_payload(
    run_id: str,
    command: str,
    repo_root: Path,
    counts: Dict[str, int],
    context: Optional[Dict[str, Any]] = None,
    started_at: Optional[str] = None,
    ended_at: Optional[str] = None,
) -> Dict[str, Any]:
    return {
        "run_id": run_id,
        "command": command,
        "tool_versions": get_tool_versions(),
        "git_commit": get_git_commit(repo_root),
        "start_time_utc": started_at or utc_now(),
        "end_time_utc": ended_at or utc_now(),
        "counts": counts,
        "context": context or {},
        "argv": sys.argv,
    }
