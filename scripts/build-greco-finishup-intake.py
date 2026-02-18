#!/usr/bin/env python3
"""Build a Greco finish-up intake shortlist from consolidated drive indexes."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "archive_roundups" / "consolidated" / "canonical_reference_map.csv"
PDF_CACHE = ROOT / "archive_roundups" / "consolidated" / "pdf_text_cache.csv"
OUT_CSV = ROOT / "archive_roundups" / "consolidated" / "greco_finishup_intake.csv"
OUT_MD = ROOT / "docs" / "greco-finishup-intake.md"

KEYWORDS = (
    "greco",
    "satori",
    "helix",
    "chalex",
    "ibm",
    "uspto",
    "equation",
    "scan",
    "office lens",
    "gpt",
    "chatgpt",
    "clip rip",
    "cliprip",
    "convo",
    "conversation",
)

DRIVE_HINTS = (
    "\\onedrive\\",
    "\\crossdevice\\joseph",
    "\\users\\assur\\",
    "\\users\\sator\\",
)

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


@dataclass
class Item:
    topic: str
    file_name: str
    bytes: int
    full_path: str
    root_path: str
    modified_at: str
    duplicate_count: int
    score: int
    gate: str
    reason: str
    feature: str
    cache_method: str
    has_cached_text: bool


def _read_cache() -> Dict[str, Dict[str, str]]:
    if not PDF_CACHE.exists():
        return {}
    out: Dict[str, Dict[str, str]] = {}
    with PDF_CACHE.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            fp = r.get("full_path", "")
            if fp:
                out[fp] = r
    return out


def _is_drive_relevant(path: str) -> bool:
    p = path.lower()
    return any(h in p for h in DRIVE_HINTS)


def _has_keyword(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in KEYWORDS)


def _compute(item: Dict[str, str], cache: Dict[str, Dict[str, str]]) -> Tuple[int, str, str, str, str, bool]:
    topic = item.get("topic", "")
    file_name = item.get("file_name", "")
    full_path = item.get("full_path", "")
    dup = int(item.get("duplicate_count", "0") or "0")
    size = int(float(item.get("bytes", "0") or "0"))
    ext = Path(file_name).suffix.lower()

    score = 0
    reasons: List[str] = []

    if topic in {"spec", "equations", "patent"}:
        score += 3
        reasons.append("core_topic")
    if topic in {"archive", "scans"}:
        score += 2
        reasons.append("archive_topic")
    if _has_keyword(file_name + " " + full_path):
        score += 2
        reasons.append("keyword")
    if dup > 1:
        score += 1
        reasons.append("dedupe_signal")
    if size >= 100_000:
        score += 1
        reasons.append("substantive_size")
    if "\\crossdevice\\" in full_path.lower():
        score -= 2
        reasons.append("crossdevice_risk")
    if ext in IMAGE_EXTS:
        score -= 1
        reasons.append("image_metadata_only")

    cache_row = cache.get(full_path, {})
    cache_method = cache_row.get("extract_method", "")
    has_cached_text = bool((cache_row.get("text", "") or "").strip())
    if ext == ".pdf" and has_cached_text:
        score += 1
        reasons.append("ocr_text_ready")

    if score >= 6 and "\\crossdevice\\" not in full_path.lower() and ext not in IMAGE_EXTS:
        gate = "commit"
    elif score >= 3:
        gate = "reloop"
    else:
        gate = "reject"

    f_lower = (file_name + " " + full_path).lower()
    if "scan" in f_lower or "ibm" in f_lower:
        feature = "snap_zone"
    elif "equation" in f_lower or topic == "equations":
        feature = "reverse_radius"
    else:
        feature = "bridge_lane"

    return score, gate, ",".join(reasons), feature, cache_method, has_cached_text


def _read_items() -> List[Item]:
    cache = _read_cache()
    out: List[Item] = []
    with CANONICAL.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            full_path = r.get("full_path", "")
            if not full_path or not _is_drive_relevant(full_path):
                continue
            if not _has_keyword((r.get("file_name", "") + " " + full_path)):
                continue
            score, gate, reason, feature, cache_method, has_cached_text = _compute(r, cache)
            out.append(
                Item(
                    topic=r.get("topic", ""),
                    file_name=r.get("file_name", ""),
                    bytes=int(float(r.get("bytes", "0") or "0")),
                    full_path=full_path,
                    root_path=r.get("root_path", ""),
                    modified_at=r.get("modified_at", ""),
                    duplicate_count=int(r.get("duplicate_count", "0") or "0"),
                    score=score,
                    gate=gate,
                    reason=reason,
                    feature=feature,
                    cache_method=cache_method,
                    has_cached_text=has_cached_text,
                )
            )
    out.sort(key=lambda x: (x.score, x.duplicate_count, x.bytes), reverse=True)
    return out[:240]


def _write_csv(items: List[Item]) -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "gate",
                "score",
                "feature",
                "topic",
                "duplicate_count",
                "bytes",
                "file_name",
                "modified_at",
                "cache_method",
                "has_cached_text",
                "reason",
                "full_path",
                "root_path",
            ],
        )
        w.writeheader()
        for i in items:
            w.writerow(
                {
                    "gate": i.gate,
                    "score": i.score,
                    "feature": i.feature,
                    "topic": i.topic,
                    "duplicate_count": i.duplicate_count,
                    "bytes": i.bytes,
                    "file_name": i.file_name,
                    "modified_at": i.modified_at,
                    "cache_method": i.cache_method,
                    "has_cached_text": str(i.has_cached_text).lower(),
                    "reason": i.reason,
                    "full_path": i.full_path,
                    "root_path": i.root_path,
                }
            )


def _write_md(items: List[Item]) -> None:
    commits = [x for x in items if x.gate == "commit"]
    reloops = [x for x in items if x.gate == "reloop"]
    rejects = [x for x in items if x.gate == "reject"]
    lines: List[str] = []
    lines.append("# Greco Finish-Up Intake")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Source: `{CANONICAL}`")
    lines.append(f"OCR cache: `{PDF_CACHE}`")
    lines.append("Applied Greco feature: `Green Zone Governor` as intake gate (`commit/reloop/reject`).")
    lines.append("")
    lines.append("## Totals")
    lines.append(f"- Selected candidates: {len(items)}")
    lines.append(f"- `commit`: {len(commits)}")
    lines.append(f"- `reloop`: {len(reloops)}")
    lines.append(f"- `reject`: {len(rejects)}")
    lines.append("")
    lines.append("## Commit Queue (top 30)")
    for i, x in enumerate(commits[:30], start=1):
        lines.append(f"{i}. score={x.score} feature={x.feature} topic={x.topic} dup={x.duplicate_count} size={x.bytes:,} `{x.file_name}`")
        lines.append(f"   modified={x.modified_at} cache={x.cache_method or 'n/a'} has_text={str(x.has_cached_text).lower()}")
        lines.append(f"   source=`{x.full_path}`")
    lines.append("")
    lines.append("## Reloop Queue (top 30)")
    for i, x in enumerate(reloops[:30], start=1):
        lines.append(f"{i}. score={x.score} feature={x.feature} topic={x.topic} dup={x.duplicate_count} size={x.bytes:,} `{x.file_name}`")
        lines.append(f"   reason={x.reason}")
        lines.append(f"   source=`{x.full_path}`")
    lines.append("")
    lines.append("## Notes")
    lines.append("- `commit` items are immediate material for final packet shaping.")
    lines.append("- `reloop` items usually need OCR/access stabilization or duplicate route selection.")
    lines.append("- `reject` items are retained in CSV for audit but not recommended for current finishing wave.")
    lines.append("")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    items = _read_items()
    _write_csv(items)
    _write_md(items)
    print(f"WROTE={OUT_CSV}")
    print(f"WROTE={OUT_MD}")
    print(f"ROWS={len(items)}")


if __name__ == "__main__":
    main()
