#!/usr/bin/env python3
"""Normalize and dedupe Google Drive links into consolidated intake artifacts."""

from __future__ import annotations

import argparse
import csv
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "archive_roundups" / "intake" / "google_drive_links_2026-02-18.txt"
OUT_CSV = ROOT / "archive_roundups" / "consolidated" / "google_drive_link_intake.csv"
OUT_MD = ROOT / "docs" / "google-drive-link-intake.md"

ID_PATTERN = re.compile(r"/d/([a-zA-Z0-9_-]+)")


def _extract_id(url: str) -> str:
    parsed = urlparse(url)
    query_id = parse_qs(parsed.query).get("id", [""])[0].strip()
    if query_id:
        return query_id
    match = ID_PATTERN.search(parsed.path)
    if match:
        return match.group(1)
    return ""


def _canonical(url: str) -> str:
    doc_id = _extract_id(url)
    if not doc_id:
        return url
    return f"https://drive.google.com/open?id={doc_id}"


def _read_links(path: Path) -> list[str]:
    links: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if "drive.google.com" not in s:
            continue
        links.append(s)
    return links


def _write_csv(rows: list[dict[str, str]], out_csv: Path) -> None:
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "index",
                "drive_id",
                "canonical_url",
                "original_url",
                "status",
                "notes",
            ],
        )
        w.writeheader()
        w.writerows(rows)


def _write_md(total: int, unique: int, rows: list[dict[str, str]], src: Path, out_md: Path) -> None:
    lines: list[str] = []
    lines.append("# Google Drive Link Intake")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Source list: `{src}`")
    lines.append("")
    lines.append("## Totals")
    lines.append(f"- Submitted links: {total}")
    lines.append(f"- Unique Drive IDs: {unique}")
    lines.append(f"- Duplicates removed: {total - unique}")
    lines.append("")
    lines.append("## Intake Queue")
    for r in rows:
        lines.append(f"{r['index']}. id=`{r['drive_id']}`")
        lines.append(f"   canonical=`{r['canonical_url']}`")
        lines.append(f"   original=`{r['original_url']}`")
    lines.append("")
    lines.append("## Notes")
    lines.append("- `status=queued` means waiting for synced local file mapping/import.")
    lines.append("- Use this queue with your OneDrive/Google Drive import mirror before harvest runs.")
    lines.append("")
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    p = argparse.ArgumentParser(description="Build deduped Google Drive link intake artifacts.")
    p.add_argument("--input", default=str(DEFAULT_INPUT), help="Path to raw link list text file.")
    p.add_argument("--out-csv", default=str(OUT_CSV), help="Output CSV path.")
    p.add_argument("--out-md", default=str(OUT_MD), help="Output markdown summary path.")
    args = p.parse_args()

    src = Path(args.input)
    if not src.is_absolute():
        src = (ROOT / src).resolve()
    if not src.exists():
        raise SystemExit(f"Input file not found: {src}")
    out_csv = Path(args.out_csv)
    if not out_csv.is_absolute():
        out_csv = (ROOT / out_csv).resolve()
    out_md = Path(args.out_md)
    if not out_md.is_absolute():
        out_md = (ROOT / out_md).resolve()

    raw_links = _read_links(src)

    seen: set[str] = set()
    rows: list[dict[str, str]] = []
    for url in raw_links:
        doc_id = _extract_id(url)
        if not doc_id:
            continue
        if doc_id in seen:
            continue
        seen.add(doc_id)
        rows.append(
            {
                "index": str(len(rows) + 1),
                "drive_id": doc_id,
                "canonical_url": _canonical(url),
                "original_url": url,
                "status": "queued",
                "notes": "",
            }
        )

    _write_csv(rows, out_csv=out_csv)
    _write_md(total=len(raw_links), unique=len(rows), rows=rows, src=src, out_md=out_md)

    print(f"WROTE={out_csv}")
    print(f"WROTE={out_md}")
    print(f"SUBMITTED={len(raw_links)}")
    print(f"UNIQUE_IDS={len(rows)}")


if __name__ == "__main__":
    main()
