#!/usr/bin/env python3
"""Build canonical IBM/Greco reference map from consolidated inventory + duplicate heuristics."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "archive_roundups" / "consolidated" / "ibm_archive_master.csv"
DUPES = ROOT / "archive_roundups" / "knowledge" / "manifest_name_size_duplicates.csv"
OUT_DIR = ROOT / "archive_roundups" / "consolidated"
CANONICAL_CSV = OUT_DIR / "canonical_reference_map.csv"
REFERENCE_MD = ROOT / "docs" / "reference-material-index.md"


@dataclass
class Item:
    topic: str
    file_name: str
    full_path: str
    root_path: str
    bytes: int
    modified_at: str


def _read_master() -> List[Item]:
    rows: List[Item] = []
    with MASTER.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            full_path = r.get("full_path", "")
            low = full_path.lower()
            if any(bad in low for bad in ("\\node_modules\\", "\\.git\\", "\\github\\", "\\__pycache__\\")):
                continue
            rows.append(
                Item(
                    topic=r.get("topic", "general"),
                    file_name=r.get("file_name", ""),
                    full_path=full_path,
                    root_path=r.get("root_path", ""),
                    bytes=int(float((r.get("bytes", "0") or "0").replace(",", ""))),
                    modified_at=r.get("modified_at", ""),
                )
            )
    return rows


def _read_dupes() -> Dict[str, int]:
    if not DUPES.exists():
        return {}
    counts: Dict[str, int] = {}
    with DUPES.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            key = r.get("duplicate_key", "")
            if not key:
                continue
            try:
                counts[key] = int(r.get("duplicate_count", "0") or "0")
            except ValueError:
                counts[key] = 0
    return counts


def _dup_key(item: Item) -> str:
    return f"{item.file_name}, {item.bytes}"


def _path_rank(path: str) -> int:
    p = path.lower()
    if "assuranceairmt@gmail.com - google drive\\my drive" in p:
        return 0
    if "assuranceairmt@gmail.com - google drive" in p:
        return 1
    if "crossdevice" in p:
        return 2
    if "onedrive" in p:
        return 3
    return 4


def _choose_canonical(items: List[Item]) -> Item:
    # deterministic priority: source trust -> latest modified string -> shortest path
    return sorted(items, key=lambda x: (_path_rank(x.full_path), x.modified_at, len(x.full_path)), reverse=False)[0]


def _build_reference_md(canonical_rows: List[Tuple[str, Item, int]]) -> str:
    by_topic: Dict[str, List[Tuple[str, Item, int]]] = {}
    for row in canonical_rows:
        by_topic.setdefault(row[1].topic, []).append(row)

    lines: List[str] = []
    lines.append("# Reference Material Index")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Source master: `{MASTER}`")
    lines.append(f"Canonical map: `{CANONICAL_CSV}`")
    lines.append("")
    lines.append("## Canonical Counts")
    lines.append(f"- Total canonical references: {len(canonical_rows)}")
    for topic, rows in sorted(by_topic.items(), key=lambda kv: len(kv[1]), reverse=True):
        lines.append(f"- {topic}: {len(rows)}")
    lines.append("")

    for topic in ["spec", "equations", "patent", "archive", "scans", "general", "gpt_assets"]:
        rows = by_topic.get(topic, [])
        if not rows:
            continue
        lines.append(f"## {topic.title()} Top References")
        for key, item, dup_count in sorted(rows, key=lambda r: (r[2], r[1].bytes), reverse=True)[:25]:
            lines.append(f"- dup={dup_count} size={item.bytes:,} :: `{item.file_name}` :: `{item.full_path}`")
        lines.append("")

    lines.append("## Usage")
    lines.append("- Use canonical paths above as primary references in design docs and model prompts.")
    lines.append("- Keep duplicate clusters for provenance only.")
    lines.append("")
    return "\n".join(lines) + "\n"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = _read_master()
    dup_counts = _read_dupes()

    groups: Dict[str, List[Item]] = {}
    for item in rows:
        groups.setdefault(_dup_key(item), []).append(item)

    canonical_rows: List[Tuple[str, Item, int]] = []
    for key, items in groups.items():
        canonical = _choose_canonical(items)
        canonical_rows.append((key, canonical, dup_counts.get(key, len(items))))

    with CANONICAL_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["duplicate_key", "duplicate_count", "topic", "file_name", "bytes", "full_path", "root_path", "modified_at"])
        for key, item, dup_count in sorted(canonical_rows, key=lambda r: (r[1].topic, -r[2], -r[1].bytes, r[1].file_name.lower())):
            w.writerow([key, dup_count, item.topic, item.file_name, item.bytes, item.full_path, item.root_path, item.modified_at])

    REFERENCE_MD.parent.mkdir(parents=True, exist_ok=True)
    REFERENCE_MD.write_text(_build_reference_md(canonical_rows), encoding="utf-8")

    print(f"CANONICAL={CANONICAL_CSV}")
    print(f"REFERENCE={REFERENCE_MD}")
    print(f"GROUPS={len(canonical_rows)}")


if __name__ == "__main__":
    main()
