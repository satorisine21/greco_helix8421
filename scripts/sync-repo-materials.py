#!/usr/bin/env python3
"""Multi-pass material intake and summary sync across consumer repos."""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Set, Tuple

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

EXCLUDED_EXACT: Set[str] = {
    "reports/recent_repo_summary.md",
    "reports/recent_repo_summary.json",
    "app/docs/recent_repo_summary.md",
    "grecoarmour21/public/briefs/recent_repo_summary.md",
    "grecoarmour21/public/briefs/recent_repo_summary.json",
}
EXCLUDED_SUFFIXES: Tuple[str, ...] = (".pyc",)


def _to_iso(ts: float) -> str:
    return datetime.fromtimestamp(ts).isoformat(timespec="seconds")


def _load_previous_summary(path: Path) -> Dict[str, object]:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def _collect_recent_files(limit: int = 20) -> Tuple[List[Dict[str, str]], int]:
    rows: List[Dict[str, object]] = []
    scanned = 0
    for base in WATCH_DIRS:
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            scanned += 1
            rel = str(path.relative_to(ROOT)).replace("\\", "/")
            if rel in EXCLUDED_EXACT:
                continue
            if path.suffix.lower() in EXCLUDED_SUFFIXES:
                continue
            stat = path.stat()
            rows.append(
                {
                    "path": rel,
                    "modified_at": _to_iso(stat.st_mtime),
                    "bytes": str(stat.st_size),
                    "mtime": stat.st_mtime,
                }
            )
    rows.sort(key=lambda x: (float(x["mtime"]), str(x["path"])), reverse=True)
    trimmed = rows[:limit]
    return [
        {
            "path": str(row["path"]),
            "modified_at": str(row["modified_at"]),
            "bytes": str(row["bytes"]),
        }
        for row in trimmed
    ], scanned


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


def _parse_iso(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


def _build_recent_lookup(rows: Iterable[Dict[str, str]]) -> Dict[str, Dict[str, str]]:
    return {row["path"]: row for row in rows if row.get("path")}


def _detect_delta(
    recent: List[Dict[str, str]],
    previous: Dict[str, object],
) -> List[Dict[str, str]]:
    prev_generated = _parse_iso(previous.get("generated_at"))
    prev_recent_raw = previous.get("latest_material_changes")
    prev_recent: List[Dict[str, str]] = (
        prev_recent_raw if isinstance(prev_recent_raw, list) else []
    )
    prev_lookup = _build_recent_lookup(
        [r for r in prev_recent if isinstance(r, dict)]  # type: ignore[list-item]
    )

    changed: List[Dict[str, str]] = []
    for row in recent:
        previous_row = prev_lookup.get(row["path"])
        is_new_path = previous_row is None
        modified = _parse_iso(row["modified_at"])
        changed_after_previous = bool(
            prev_generated is not None and modified is not None and modified > prev_generated
        )
        if is_new_path or changed_after_previous:
            item = dict(row)
            item["change"] = "new_path" if is_new_path else "updated_since_last_run"
            changed.append(item)
    return changed


def _targets_for_material(rel_path: str) -> Tuple[str, ...]:
    if rel_path.startswith("docs/"):
        return (
            "app/docs/recent_repo_summary.md",
            "grecoarmour21/public/briefs/recent_repo_summary.md",
            "grecoarmour21/public/briefs/recent_repo_summary.json",
        )
    if rel_path.startswith("archive_roundups/consolidated/"):
        return (
            "app/docs/recent_repo_summary.md",
            "grecoarmour21/public/briefs/recent_repo_summary.md",
            "grecoarmour21/public/briefs/recent_repo_summary.json",
        )
    if rel_path.startswith("app/docs/"):
        return ("app/docs/recent_repo_summary.md",)
    return ("reports/recent_repo_summary.md", "reports/recent_repo_summary.json")


def _build_application_decisions(changed: List[Dict[str, str]]) -> List[Dict[str, object]]:
    counts: Dict[str, int] = {}
    for row in changed:
        for target in _targets_for_material(row["path"]):
            counts[target] = counts.get(target, 0) + 1
    if not counts:
        return [
            {
                "target": "reports/recent_repo_summary.md",
                "impacted_materials": 0,
                "decision": "sync_report_only",
            }
        ]
    return [
        {
            "target": target,
            "impacted_materials": count,
            "decision": "sync",
        }
        for target, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    ]


def _build_markdown(
    generated_at: str,
    recent: List[Dict[str, str]],
    changed: List[Dict[str, str]],
    metrics: Dict[str, int],
    scanned_count: int,
    previous_generated: str,
    decisions: List[Dict[str, object]],
) -> str:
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
    lines.append("## Multi-Pass Intake")
    lines.append(f"- Pass 1 (scan): files scanned={scanned_count}, candidates={len(recent)}")
    lines.append(f"- Pass 2 (delta): changed/new since previous run={len(changed)}")
    lines.append(f"- Previous summary timestamp: {previous_generated}")
    lines.append(f"- Pass 3 (application): targets selected={len(decisions)}")
    lines.append("")
    lines.append("## Latest Material Changes")
    for idx, row in enumerate(recent, start=1):
        marker = ""
        for c in changed:
            if c["path"] == row["path"]:
                marker = " [NEW]"
                break
        lines.append(
            f"{idx}. `{row['path']}` | modified={row['modified_at']} | bytes={int(row['bytes']):,}{marker}"
        )
    lines.append("")
    lines.append("## Delta Since Last Run")
    if not changed:
        lines.append("- No newly changed material detected against the previous summary timestamp.")
    else:
        for idx, row in enumerate(changed, start=1):
            lines.append(
                f"{idx}. `{row['path']}` | modified={row['modified_at']} | change={row['change']}"
            )
    lines.append("")
    lines.append("## Application Decisions")
    for decision in decisions:
        lines.append(
            f"- `{decision['target']}` <- impacted_materials={decision['impacted_materials']} | decision={decision['decision']}"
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
    parser = argparse.ArgumentParser(description="Multi-pass material intake and repo summary sync.")
    parser.add_argument("--limit", type=int, default=24, help="Number of latest changes to keep in report.")
    args = parser.parse_args()

    generated_at = datetime.now().isoformat(timespec="seconds")
    previous = _load_previous_summary(SUMMARY_JSON)
    previous_generated = previous.get("generated_at", "n/a")

    recent, scanned_count = _collect_recent_files(limit=args.limit)
    changed = _detect_delta(recent, previous)
    metrics = _compute_metrics()
    decisions = _build_application_decisions(changed)

    md = _build_markdown(
        generated_at=generated_at,
        recent=recent,
        changed=changed,
        metrics=metrics,
        scanned_count=scanned_count,
        previous_generated=str(previous_generated),
        decisions=decisions,
    )
    SUMMARY_MD.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_MD.write_text(md, encoding="utf-8")

    payload: Dict[str, object] = {
        "generated_at": generated_at,
        "previous_generated_at": previous_generated,
        "intake": {
            "pass_1": {"scanned_files": scanned_count, "recent_candidates": len(recent)},
            "pass_2": {"changed_or_new": len(changed)},
            "pass_3": {"targets_selected": len(decisions)},
        },
        "metrics": metrics,
        "latest_material_changes": recent,
        "changed_since_last_run": changed,
        "application_decisions": decisions,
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
