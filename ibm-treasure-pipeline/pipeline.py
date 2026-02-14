#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

SUPPORTED_EXT = {".pdf", ".png", ".jpg", ".jpeg", ".tif", ".tiff"}
IBM_HINTS = ("ibm", "international business machines", "watson", "mainframe", "z/os")
DATE_RE = re.compile(r"(19|20)\d{2}")


@dataclass
class Record:
    path: Path
    file_hash: str
    size: int
    source: str
    ocr_status: str
    tags: List[str]
    year_hint: str
    rank: float


def iter_inputs(input_dir: Path) -> Iterable[Path]:
    for path in input_dir.rglob("*"):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXT:
            yield path


def hash_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def classify(path: Path) -> tuple[list[str], str, float]:
    name = path.name.lower()
    tags = []
    score = 0.0
    if any(term in name for term in IBM_HINTS):
        tags.append("ibm")
        score += 1.0

    if "invoice" in name or "contract" in name:
        tags.append("business_doc")
        score += 0.2

    match = DATE_RE.search(name)
    year_hint = match.group(0) if match else "unknown"
    return tags, year_hint, score


def build_records(input_dir: Path) -> list[Record]:
    seen: set[str] = set()
    records: list[Record] = []

    for path in iter_inputs(input_dir):
        file_hash = hash_file(path)
        if file_hash in seen:
            continue
        seen.add(file_hash)

        tags, year_hint, score = classify(path)
        records.append(
            Record(
                path=path,
                file_hash=file_hash,
                size=path.stat().st_size,
                source=str(path.parent),
                ocr_status="pending",
                tags=tags,
                year_hint=year_hint,
                rank=score,
            )
        )

    return sorted(records, key=lambda r: (r.rank, r.size), reverse=True)


def write_manifest(records: list[Record], out_dir: Path) -> Path:
    path = out_dir / "manifest.jsonl"
    with path.open("w", encoding="utf-8") as f:
        for r in records:
            payload = {
                "path": str(r.path),
                "hash": r.file_hash,
                "size": r.size,
                "source": r.source,
                "ocr_status": r.ocr_status,
                "tags": r.tags,
                "date_hint": r.year_hint,
                "rank": r.rank,
            }
            f.write(json.dumps(payload) + "\n")
    return path


def write_ibm_hits(records: list[Record], out_dir: Path) -> Path:
    path = out_dir / "ibm_hits.csv"
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["rank", "path", "hash", "year", "tags"])
        w.writeheader()
        for r in records:
            if "ibm" not in r.tags:
                continue
            w.writerow(
                {
                    "rank": f"{r.rank:.2f}",
                    "path": str(r.path),
                    "hash": r.file_hash,
                    "year": r.year_hint,
                    "tags": "|".join(r.tags),
                }
            )
    return path


def write_contact_sheet(records: list[Record], out_dir: Path) -> Path:
    path = out_dir / "contact_sheets" / "sheet.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        f.write("# Contact Sheet (Quick Review)\n\n")
        for idx, r in enumerate(records[:100], start=1):
            f.write(f"{idx:03d}. {r.path.name} | rank={r.rank:.2f} | hash={r.file_hash[:12]}\n")
    return path


def write_top_100(records: list[Record], out_dir: Path) -> Path:
    target = out_dir / "top_100"
    target.mkdir(parents=True, exist_ok=True)
    for idx, r in enumerate(records[:100], start=1):
        dst = target / f"{idx:03d}_{r.path.name}"
        if dst.exists():
            continue
        try:
            os.symlink(r.path.resolve(), dst)
        except OSError:
            shutil.copy2(r.path, dst)
    return target


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)

    records = build_records(args.input)
    manifest = write_manifest(records, args.output)
    hits = write_ibm_hits(records, args.output)
    sheets = write_contact_sheet(records, args.output)
    top = write_top_100(records, args.output)

    print(json.dumps({
        "records": len(records),
        "manifest": str(manifest),
        "ibm_hits": str(hits),
        "contact_sheet": str(sheets),
        "top_100": str(top),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
