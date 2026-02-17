#!/usr/bin/env python3
"""Detect recent material updates and sync summary artifacts to consumer repos."""

from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
CONSOLIDATED_DIR = ROOT / "archive_roundups" / "consolidated"
APP_DOCS_DIR = ROOT / "app" / "docs"

SUMMARY_MD = ROOT / "reports" / "recent_repo_summary.md"
SUMMARY_JSON = ROOT / "reports" / "recent_repo_summary.json"

SYNC_TARGETS: Tuple[Path, ...] = (
    ROOT / "app" / "docs" / "recent_repo_summary.md",
    ROOT / "grecoarmour21" / "public" / "briefs" / "recent_repo_summary.md",
)
SYNC_JSON_TARGETS: Tuple[Path, ...] = (
    ROOT / "grecoarmour21" / "public" / "briefs" / "recent_repo_summary.json",
)

WATCH_DIRS: Tuple[Path, ...] = (
    DOCS_DIR,
    CONSOLIDATED_DIR,
    APP_DOCS_DIR,
)


def _collect_recent_files(limit: int = 20) -> List[Dict[str, str]]:
    rows: List[Dict[str, str]] = []
    for base in WATCH_DIRS:
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            stat = path.stat()
            rows.append(
                {
                    "path": str(path.relative_to(ROOT)).replace("\\", "/"),
                    "modified_at": datetime.fromtimestamp(stat.st_mtime).isoformat(timespec="seconds"),
                    "bytes": str(stat.st_size),
                }
            )
    rows.sort(key=lambda x: x["modified_at"], reverse=True)
    return rows[:limit]


def _read_csv_rows(path: Path) -> List[Dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _compute_metrics() -> Dict[str, int]:
    finishup_rows = _read_csv_rows(CONSOLIDATED_DIR / "greco_finishup_intake.csv")
    ibm_rows = _read_csv_rows(CONSOLIDATED_DIR / "ibm_archive_master.csv")
    canon_rows = _read_csv_rows(CONSOLIDATED_DIR / "canonical_reference_map.csv")

    commit = 0
    reloop = 0
    reject = 0
    for r in finishup_rows:
        gate = (r.get("gate", "") or "").strip().lower()
        if gate == "commit":
            commit += 1
        elif gate == "reloop":
            reloop += 1
        elif gate == "reject":
            reject += 1

    return {
        "finishup_rows": len(finishup_rows),
        "commit": commit,
        "reloop": reloop,
        "reject": reject,
        "ibm_archive_rows": len(ibm_rows),
        "canonical_rows": len(canon_rows),
    }


def _build_markdown(generated_at: str, recent: List[Dict[str, str]], metrics: Dict[str, int]) -> str:
    lines: List[str] = []
    lines.append("# Recent Repo Summary")
    lines.append("")
    lines.append(f"Generated: {generated_at}")
    lines.append("")
    lines.append("## Material Snapshot")
    lines.append(f"- `greco_finishup_intake.csv` rows: {metrics['finishup_rows']}")
    lines.append(f"- Intake gates: commit={metrics['commit']}, reloop={metrics['reloop']}, reject={metrics['reject']}")
    lines.append(f"- `ibm_archive_master.csv` rows: {metrics['ibm_archive_rows']}")
    lines.append(f"- `canonical_reference_map.csv` rows: {metrics['canonical_rows']}")
    lines.append("")
    lines.append("## Latest Material Changes")
    for idx, row in enumerate(recent, start=1):
        lines.append(
            f"{idx}. `{row['path']}` | modified={row['modified_at']} | bytes={int(row['bytes']):,}"
        )
    lines.append("")
    lines.append("## Repo Application Map")
    lines.append("- Root reporting artifact: `reports/recent_repo_summary.md` + `reports/recent_repo_summary.json`")
    lines.append("- App context sync: `app/docs/recent_repo_summary.md`")
    lines.append("- Frontend sync: `grecoarmour21/public/briefs/recent_repo_summary.md` + `grecoarmour21/public/briefs/recent_repo_summary.json`")
    lines.append("")
    lines.append("## Loop Command")
    lines.append("`python .\\scripts\\sync-repo-materials.py`")
    lines.append("")
    return "\n".join(lines) + "\n"


def _sync_text(content: str, targets: Tuple[Path, ...]) -> List[str]:
    written: List[str] = []
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        written.append(str(target.relative_to(ROOT)).replace("\\", "/"))
    return written


def _sync_json(payload: Dict[str, object], targets: Tuple[Path, ...]) -> List[str]:
    text = json.dumps(payload, indent=2) + "\n"
    return _sync_text(text, targets)


def main() -> None:
    generated_at = datetime.now().isoformat(timespec="seconds")
    recent = _collect_recent_files(limit=24)
    metrics = _compute_metrics()

    md = _build_markdown(generated_at, recent, metrics)
    SUMMARY_MD.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_MD.write_text(md, encoding="utf-8")

    payload: Dict[str, object] = {
        "generated_at": generated_at,
        "metrics": metrics,
        "latest_material_changes": recent,
    }
    SUMMARY_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    synced_text = _sync_text(md, SYNC_TARGETS)
    synced_json = _sync_json(payload, SYNC_JSON_TARGETS)

    print(f"WROTE={SUMMARY_MD}")
    print(f"WROTE={SUMMARY_JSON}")
    for rel in synced_text:
        print(f"SYNCED={rel}")
    for rel in synced_json:
        print(f"SYNCED={rel}")


if __name__ == "__main__":
    main()
