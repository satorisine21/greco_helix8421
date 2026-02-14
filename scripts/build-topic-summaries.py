#!/usr/bin/env python3
"""Generate topic summary docs from canonical reference map."""

from __future__ import annotations

import csv
import re
import zipfile
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "archive_roundups" / "consolidated" / "canonical_reference_map.csv"
OUT_ROOT = ROOT / "docs" / "references"
TOPICS = ["spec", "equations", "patent", "archive", "scans", "gpt_assets"]


@dataclass
class Ref:
    topic: str
    duplicate_count: int
    file_name: str
    bytes: int
    full_path: str
    modified_at: str


def _read_refs() -> List[Ref]:
    refs: List[Ref] = []
    with CANONICAL.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            refs.append(
                Ref(
                    topic=r.get("topic", "general"),
                    duplicate_count=int(r.get("duplicate_count", "0") or "0"),
                    file_name=r.get("file_name", ""),
                    bytes=int(float(r.get("bytes", "0") or "0")),
                    full_path=r.get("full_path", ""),
                    modified_at=r.get("modified_at", ""),
                )
            )
    return refs


def _safe_read_text(path: Path, max_chars: int = 1800) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:max_chars]
    except Exception:
        return ""


def _read_docx_text(path: Path, max_chars: int = 1800) -> str:
    try:
        with zipfile.ZipFile(path, "r") as z:
            with z.open("word/document.xml") as f:
                xml = f.read().decode("utf-8", errors="ignore")
        xml = xml.replace("</w:p>", "\n")
        text = re.sub(r"<[^>]+>", " ", xml)
        text = re.sub(r"\s+", " ", text).strip()
        return text[:max_chars]
    except Exception:
        return ""


def _extract_snippet(ref: Ref) -> str:
    path = Path(ref.full_path)
    ext = path.suffix.lower()
    if not path.exists():
        return "source file not currently available on disk"
    if ext in {".txt", ".md"}:
        s = _safe_read_text(path)
        return s if s else "text read failed"
    if ext == ".docx":
        s = _read_docx_text(path)
        return s if s else "docx text extraction failed"
    if ext == ".pdf":
        return "pdf detected; OCR/text extraction deferred (metadata-only summary)"
    return f"{ext or 'unknown'} file; metadata-only summary"


def _build_topic_doc(topic: str, refs: List[Ref]) -> str:
    lines: List[str] = []
    lines.append(f"# {topic.title()} Reference Summary")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Source canonical map: `{CANONICAL}`")
    lines.append(f"Total references: {len(refs)}")
    lines.append("")

    top = sorted(refs, key=lambda r: (r.duplicate_count, r.bytes), reverse=True)[:40]
    lines.append("## Ranked References")
    for i, r in enumerate(top, start=1):
        lines.append(f"{i}. dup={r.duplicate_count} size={r.bytes:,} `{r.file_name}`")
        lines.append(f"   path: `{r.full_path}`")
        lines.append(f"   modified: `{r.modified_at}`")
    lines.append("")

    lines.append("## Snippets (first 12)")
    for r in top[:12]:
        lines.append(f"### {r.file_name}")
        lines.append(f"Source: `{r.full_path}`")
        lines.append("```text")
        lines.append(_extract_snippet(r))
        lines.append("```")
        lines.append("")

    return "\n".join(lines) + "\n"


def main() -> None:
    refs = _read_refs()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    for topic in TOPICS:
        subset = [r for r in refs if r.topic == topic]
        if not subset:
            continue
        out = OUT_ROOT / f"{topic}-summary.md"
        out.write_text(_build_topic_doc(topic, subset), encoding="utf-8")
        print(f"WROTE={out} rows={len(subset)}")


if __name__ == "__main__":
    main()
