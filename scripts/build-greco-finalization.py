#!/usr/bin/env python3
"""Build a presentable GRECO finalization brief from local inventory artifacts."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Optional


ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
OUTPUT_PATH = DOCS_DIR / "greco-finalization-brief.md"

CSV_SOURCES = {
    "priority_media_matches.csv": ROOT / "priority_media_matches.csv",
    "scanner_pdf_matches.csv": ROOT / "scanner_pdf_matches.csv",
    "strict_photo_scan_matches.csv": ROOT / "strict_photo_scan_matches.csv",
    "android_photo_matches.csv": ROOT / "android_photo_matches.csv",
    "onedrive_media_index.csv": ROOT / "onedrive_media_index.csv",
}


@dataclass
class Row:
    name: str
    full_path: str
    bytes: int
    modified_at: Optional[datetime]


def parse_dt(raw: str) -> Optional[datetime]:
    raw = (raw or "").strip()
    if not raw:
        return None
    fmts = [
        "%m/%d/%Y %I:%M:%S %p",
        "%m/%d/%Y %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
    ]
    for fmt in fmts:
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            continue
    return None


def read_csv(path: Path) -> List[Row]:
    rows: List[Row] = []
    if not path.exists():
        return rows
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            name = (r.get("Name") or "").strip()
            full_path = (r.get("FullName") or "").strip()
            if not name and full_path:
                name = Path(full_path).name
            length_raw = (r.get("Length") or "0").replace(",", "").strip()
            try:
                size = int(float(length_raw or "0"))
            except ValueError:
                size = 0
            rows.append(
                Row(
                    name=name,
                    full_path=full_path,
                    bytes=size,
                    modified_at=parse_dt(r.get("LastWriteTime", "")),
                )
            )
    return rows


def top_recent(rows: Iterable[Row], limit: int = 12) -> List[Row]:
    dedup: Dict[str, Row] = {}
    for r in rows:
        if not r.full_path:
            continue
        prev = dedup.get(r.full_path)
        if prev is None:
            dedup[r.full_path] = r
            continue
        if r.modified_at and (prev.modified_at is None or r.modified_at > prev.modified_at):
            dedup[r.full_path] = r
    dated = [r for r in dedup.values() if r.modified_at is not None]
    return sorted(dated, key=lambda r: r.modified_at, reverse=True)[:limit]


def top_by_size(rows: Iterable[Row], limit: int = 12) -> List[Row]:
    dedup: Dict[str, Row] = {}
    for r in rows:
        if not r.full_path:
            continue
        prev = dedup.get(r.full_path)
        if prev is None or r.bytes > prev.bytes:
            dedup[r.full_path] = r
    return sorted(dedup.values(), key=lambda r: r.bytes, reverse=True)[:limit]


def classify_focus(name: str, full_path: str) -> str:
    s = f"{name} {full_path}".lower()
    if any(k in s for k in ("patent", "uspto", "invention")):
        return "patent"
    if any(k in s for k in ("equation", "latex", "formula")):
        return "equations"
    if any(k in s for k in ("manual", "framework", "spec", "whitepaper")):
        return "specs"
    if any(k in s for k in ("scan", "office lens", "hpscans")):
        return "scans"
    if any(k in s for k in ("gpt", "chatgpt", "clip rip", "cliprip", "conversation", "convo")):
        return "gpt_assets"
    return "general"


def build_brief() -> str:
    loaded: Dict[str, List[Row]] = {name: read_csv(path) for name, path in CSV_SOURCES.items()}
    merged: List[Row] = []
    for rows in loaded.values():
        merged.extend(rows)

    unique_paths = {r.full_path for r in merged if r.full_path}
    total_size = sum(r.bytes for r in merged)

    focus_counts: Dict[str, int] = {}
    for r in merged:
        focus = classify_focus(r.name, r.full_path)
        focus_counts[focus] = focus_counts.get(focus, 0) + 1

    recent_rows = top_recent(merged)
    largest_rows = top_by_size(merged)
    priority_samples = loaded["priority_media_matches.csv"][:15]

    lines: List[str] = []
    lines.append("# GRECO Finalization Brief")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append("")
    lines.append("## Executive Summary")
    lines.append("- This brief is derived from local inventory and harvested index artifacts already in this repository.")
    lines.append("- Scope includes OneDrive, Google Drive imports mirrored into OneDrive, scanner exports, and Android photo matches.")
    lines.append(f"- Total indexed rows: {len(merged)}")
    lines.append(f"- Unique file paths observed: {len(unique_paths)}")
    lines.append(f"- Aggregate indexed bytes: {total_size:,}")
    lines.append("")
    lines.append("## Decision Set")
    lines.append("- Decision 1: Treat `priority_media_matches.csv` as the canonical intake queue for curation.")
    lines.append("- Decision 2: Separate outputs into four publish tracks: `specs`, `equations`, `patent`, `archive/scans`.")
    lines.append("- Decision 3: Keep provenance intact by preserving original full paths and size metadata in every derived artifact.")
    lines.append("- Decision 4: Use `docs/greco-verify.md` + `greco_verify.py` as the verification gate before packaging claims.")
    lines.append("- Decision 5: Keep cloud-source processing local-first; this repo operates on synced/indexed files, not direct cloud APIs.")
    lines.append("")
    lines.append("## Focus Distribution")
    for key in sorted(focus_counts):
        lines.append(f"- {key}: {focus_counts[key]}")
    lines.append("")
    lines.append("## Priority Intake Samples")
    for r in priority_samples:
        lines.append(f"- `{r.name}` :: `{r.full_path}`")
    lines.append("")
    lines.append("## Most Recent Indexed Files")
    for r in recent_rows:
        ts = r.modified_at.isoformat(sep=' ', timespec='seconds') if r.modified_at else "unknown"
        lines.append(f"- {ts} :: `{r.name}`")
    lines.append("")
    lines.append("## Largest Indexed Files")
    for r in largest_rows:
        lines.append(f"- {r.bytes:,} bytes :: `{r.name}`")
    lines.append("")
    lines.append("## Finalization Runbook")
    lines.append("1. Refresh inventory: `npm run archive:roundup` (from `grecoarmour21/`) and optionally run scanner/hash mode.")
    lines.append("2. Refresh knowledge harvest: `powershell -ExecutionPolicy Bypass -File .\\scripts\\harvest-greco-assets.ps1 -Hash`.")
    lines.append("3. Rebuild this brief: `python .\\scripts\\build-greco-finalization.py`.")
    lines.append("4. Verify geometry/event claims: `python .\\greco_verify.py --in points.json --out report.json --md report.md`.")
    lines.append("5. Stage curated docs into versioned folders under `docs/` with provenance line items.")
    lines.append("")
    lines.append("## Notes")
    lines.append("- The repository has visibility into local/synced files and generated indexes.")
    lines.append("- If additional external locations are needed, export/sync them locally and rerun the harvest scripts.")
    lines.append("")
    return "\n".join(lines) + "\n"


def main() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_brief(), encoding="utf-8")
    print(f"WROTE={OUTPUT_PATH}")


if __name__ == "__main__":
    main()
