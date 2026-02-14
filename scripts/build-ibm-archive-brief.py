#!/usr/bin/env python3
"""Build IBM archive consolidation artifacts from harvested manifests and scanner runs."""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE_DIR = ROOT / "archive_roundups" / "knowledge"
ARCHIVE_DIR = ROOT / "archive_roundups"
DOCS_DIR = ROOT / "docs"
OUT_DIR = ROOT / "archive_roundups" / "consolidated"

MASTER_CSV = OUT_DIR / "ibm_archive_master.csv"
BRIEF_MD = DOCS_DIR / "ibm-archive-consolidation-brief.md"


@dataclass
class Entry:
    source_manifest: str
    root_path: str
    full_path: str
    directory_path: str
    file_name: str
    extension: str
    file_type: str
    topic: str
    bytes: int
    modified_at: str


def _latest(pattern: str, in_dir: Path) -> Optional[Path]:
    hits = sorted(in_dir.glob(pattern), key=lambda p: p.stat().st_mtime)
    return hits[-1] if hits else None


def _to_int(raw: str) -> int:
    try:
        return int(float((raw or "0").replace(",", "")))
    except ValueError:
        return 0


def _is_ibm_relevant(row: Dict[str, str]) -> bool:
    blob = " ".join(
        [
            row.get("topic", ""),
            row.get("file_name", ""),
            row.get("full_path", ""),
            row.get("directory_path", ""),
            row.get("root_path", ""),
        ]
    ).lower()

    markers = [
        "ibm",
        "archive",
        "hpscans",
        "office lens",
        "scan",
        "library document station",
        "satori",
        "assur",
        "assurance",
        "uspto",
        "equation",
        "spec",
        "whitepaper",
    ]
    return any(m in blob for m in markers)


def _read_manifest(path: Path) -> List[Entry]:
    entries: List[Entry] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if not _is_ibm_relevant(row):
                continue
            entries.append(
                Entry(
                    source_manifest=path.name,
                    root_path=row.get("root_path", ""),
                    full_path=row.get("full_path", ""),
                    directory_path=row.get("directory_path", ""),
                    file_name=row.get("file_name", ""),
                    extension=row.get("extension", ""),
                    file_type=row.get("file_type", ""),
                    topic=row.get("topic", "general"),
                    bytes=_to_int(row.get("bytes", "0")),
                    modified_at=row.get("modified_at", ""),
                )
            )
    return entries


def _read_supplemental_csv(path: Path) -> List[Entry]:
    entries: List[Entry] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            full_path = row.get("full_path", row.get("FullName", ""))
            file_name = row.get("file_name", row.get("Name", ""))
            directory_path = row.get("directory_path", row.get("DirectoryName", ""))
            if not file_name and full_path:
                file_name = Path(full_path).name
            extension = row.get("extension", "")
            if not extension and file_name:
                extension = Path(file_name).suffix.lower()

            normalized = {
                "topic": row.get("topic", "general"),
                "file_name": file_name,
                "full_path": full_path,
                "directory_path": directory_path,
                "root_path": row.get("root_path", ""),
            }
            if not _is_ibm_relevant(normalized):
                continue

            file_type = row.get("file_type", "")
            if not file_type:
                file_type = "pdf" if extension == ".pdf" else ("image" if extension in {".jpg", ".jpeg", ".png", ".heic"} else "other")

            entries.append(
                Entry(
                    source_manifest=path.name,
                    root_path=row.get("root_path", ""),
                    full_path=full_path,
                    directory_path=directory_path,
                    file_name=file_name,
                    extension=extension,
                    file_type=file_type,
                    topic=row.get("topic", "general"),
                    bytes=_to_int(row.get("bytes", row.get("Length", "0"))),
                    modified_at=row.get("modified_at", row.get("LastWriteTime", "")),
                )
            )
    return entries


def _dedupe(entries: Iterable[Entry]) -> List[Entry]:
    best: Dict[str, Entry] = {}
    for e in entries:
        if not e.full_path:
            continue
        prev = best.get(e.full_path)
        if prev is None or e.bytes > prev.bytes:
            best[e.full_path] = e
    return list(best.values())


def _read_duplicate_count(path: Optional[Path]) -> Tuple[int, int]:
    if path is None or not path.exists():
        return (0, 0)
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return (0, 0)
    keys = {r.get("duplicate_key", "") for r in rows if r.get("duplicate_key")}
    return (len(keys), len(rows))


def _read_scanner_summary(path: Optional[Path]) -> Dict[str, object]:
    if path is None or not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _write_master(entries: List[Entry]) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with MASTER_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "source_manifest",
                "root_path",
                "full_path",
                "directory_path",
                "file_name",
                "extension",
                "file_type",
                "topic",
                "bytes",
                "modified_at",
            ]
        )
        for e in sorted(entries, key=lambda x: (x.topic, -x.bytes, x.file_name.lower())):
            w.writerow(
                [
                    e.source_manifest,
                    e.root_path,
                    e.full_path,
                    e.directory_path,
                    e.file_name,
                    e.extension,
                    e.file_type,
                    e.topic,
                    e.bytes,
                    e.modified_at,
                ]
            )


def _build_brief(entries: List[Entry], manifests: List[Path], dup_stats: Tuple[int, int], scanner_summary: Dict[str, object]) -> str:
    total_bytes = sum(e.bytes for e in entries)
    topic_counts: Dict[str, int] = {}
    type_counts: Dict[str, int] = {}
    root_counts: Dict[str, int] = {}

    for e in entries:
        topic_counts[e.topic] = topic_counts.get(e.topic, 0) + 1
        type_counts[e.file_type] = type_counts.get(e.file_type, 0) + 1
        root_counts[e.root_path] = root_counts.get(e.root_path, 0) + 1

    top_roots = sorted(root_counts.items(), key=lambda kv: kv[1], reverse=True)[:12]
    top_entries = sorted(entries, key=lambda e: e.bytes, reverse=True)[:20]

    scanner_written = scanner_summary.get("writtenRows", "n/a")
    scanner_groups = scanner_summary.get("duplicateHashGroups", "n/a")
    scanner_dupe_files = scanner_summary.get("duplicateFiles", "n/a")

    lines: List[str] = []
    lines.append("# IBM Archive Consolidation Brief")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    if manifests:
        lines.append("Source manifests:")
        for m in manifests:
            lines.append(f"- `{m}`")
    else:
        lines.append("Source manifests: missing")
    lines.append(f"Master CSV: `{MASTER_CSV}`")
    lines.append("")
    lines.append("## Consolidation Snapshot")
    lines.append(f"- Consolidated files: {len(entries)}")
    lines.append(f"- Aggregate bytes: {total_bytes:,}")
    lines.append(f"- Name+size duplicate groups: {dup_stats[0]}")
    lines.append(f"- Name+size duplicate rows: {dup_stats[1]}")
    lines.append(f"- Scanner hash run rows: {scanner_written}")
    lines.append(f"- Scanner hash duplicate groups: {scanner_groups}")
    lines.append(f"- Scanner hash duplicate files: {scanner_dupe_files}")
    lines.append("")
    lines.append("## Topic Mix")
    for k, v in sorted(topic_counts.items(), key=lambda kv: kv[1], reverse=True):
        lines.append(f"- {k}: {v}")
    lines.append("")
    lines.append("## File Type Mix")
    for k, v in sorted(type_counts.items(), key=lambda kv: kv[1], reverse=True):
        lines.append(f"- {k}: {v}")
    lines.append("")
    lines.append("## Top Roots")
    for root, count in top_roots:
        lines.append(f"- {count} :: `{root}`")
    lines.append("")
    lines.append("## Largest Priority Files")
    for e in top_entries:
        lines.append(f"- {e.bytes:,} bytes :: `{e.file_name}` :: `{e.full_path}`")
    lines.append("")
    lines.append("## Next Power Moves")
    lines.append("1. Canonicalize one copy per duplicate cluster and record canonical path in a sidecar CSV.")
    lines.append("2. Promote `spec`, `equations`, and `patent` subsets into normalized Markdown under `docs/`.")
    lines.append("3. Add OCR stage for scan PDFs with math extraction to recover non-copyable equations.")
    lines.append("4. Feed canonical IBM/archive events into `greco-failure-atlas` as real-world case graphs.")
    lines.append("")
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build IBM archive consolidation artifacts")
    p.add_argument("--manifest", default="", help="Optional primary manifest path (defaults to latest knowledge manifest)")
    p.add_argument(
        "--include-csv",
        action="append",
        default=[],
        help="Optional supplemental inventory CSV path; repeatable",
    )
    p.add_argument("--scanner-summary", default="", help="Optional scanner summary json path")
    return p.parse_args()


def main() -> None:
    args = parse_args()

    if args.manifest:
        manifest = Path(args.manifest)
        if not manifest.is_absolute():
            manifest = ROOT / manifest
    else:
        manifest = _latest("greco_satori_manifest_*.csv", KNOWLEDGE_DIR)

    if manifest is None or not manifest.exists():
        raise SystemExit("No greco_satori_manifest_*.csv found in archive_roundups/knowledge")

    manifests: List[Path] = [manifest]
    entries = _read_manifest(manifest)

    for extra in args.include_csv:
        p = Path(extra)
        if not p.is_absolute():
            p = ROOT / p
        if not p.exists():
            continue
        manifests.append(p)
        entries.extend(_read_supplemental_csv(p))

    entries = _dedupe(entries)
    _write_master(entries)

    dup_file = KNOWLEDGE_DIR / "manifest_name_size_duplicates.csv"
    dup_stats = _read_duplicate_count(dup_file if dup_file.exists() else None)

    if args.scanner_summary:
        scanner_path = Path(args.scanner_summary)
        if not scanner_path.is_absolute():
            scanner_path = ROOT / scanner_path
    else:
        scanner_path = _latest("archive_ibm_scanner_usb_*.summary.json", ARCHIVE_DIR)

    scanner_summary = _read_scanner_summary(scanner_path)

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    BRIEF_MD.write_text(_build_brief(entries, manifests, dup_stats, scanner_summary), encoding="utf-8")

    print(f"MANIFEST={manifest}")
    print(f"MASTER={MASTER_CSV}")
    print(f"BRIEF={BRIEF_MD}")
    print(f"ENTRIES={len(entries)}")


if __name__ == "__main__":
    main()
