#!/usr/bin/env python3
"""Build a reverse-radius failure geometry brief from canonical IBM/archive indexes."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "archive_roundups" / "consolidated" / "canonical_reference_map.csv"
PDF_CACHE = ROOT / "archive_roundups" / "consolidated" / "pdf_text_cache.csv"
OUT = ROOT / "docs" / "reverse-radius-ibm-brief.md"

KEYWORDS = (
    "ibm",
    "scan",
    "library document station",
    "early education",
    "isg",
    "3090",
    "mvs",
    "jes",
)


@dataclass
class Row:
    topic: str
    file_name: str
    full_path: str
    bytes: int
    duplicate_count: int
    modified_at: str


def _read_rows() -> List[Row]:
    out: List[Row] = []
    with CANONICAL.open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            out.append(
                Row(
                    topic=r.get("topic", ""),
                    file_name=r.get("file_name", ""),
                    full_path=r.get("full_path", ""),
                    bytes=int(float(r.get("bytes", "0") or "0")),
                    duplicate_count=int(r.get("duplicate_count", "0") or "0"),
                    modified_at=r.get("modified_at", ""),
                )
            )
    return out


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


def _is_ibm_candidate(r: Row) -> bool:
    text = f"{r.file_name} {r.full_path}".lower()
    if r.topic not in {"archive", "scans", "equations"}:
        return False
    return any(k in text for k in KEYWORDS)


def _pick(rows: List[Row], top: int = 24) -> List[Row]:
    selected = [r for r in rows if _is_ibm_candidate(r)]
    selected.sort(key=lambda x: (x.duplicate_count, x.bytes), reverse=True)
    return selected[:top]


def _geometry_map(name: str) -> str:
    n = name.lower()
    if "library document station" in n:
        return "Constraint plane set -> snap zone (operator/UI junction)"
    if "early education" in n:
        return "Legacy manifold -> bridge vector (curriculum to system abstraction)"
    if "scan" in n:
        return "Input vector field -> OCR-aligned projection lane"
    if "3090" in n or "mvs" in n or "jes" in n:
        return "Throughput shell -> reverse-radius stress boundary"
    return "Evidence lane -> deterministic failure geometry anchor"


def _snippet(cache: Dict[str, Dict[str, str]], path: str, limit: int = 420) -> str:
    row = cache.get(path)
    if not row:
        return "no cached OCR/text snippet"
    txt = (row.get("text", "") or "").strip()
    method = row.get("extract_method", "") or "unknown"
    if not txt:
        return f"cache method={method}; no text extracted"
    txt = " ".join(txt.split())
    return f"method={method} :: {txt[:limit]}"


def build() -> str:
    rows = _read_rows()
    cache = _read_cache()
    top = _pick(rows, top=24)

    lines: List[str] = []
    lines.append("# Reverse Radius IBM Brief")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Canonical source: `{CANONICAL}`")
    lines.append(f"PDF cache source: `{PDF_CACHE}`")
    lines.append(f"Selected references: {len(top)}")
    lines.append("")
    lines.append("## Side Model")
    lines.append("- Reverse-radius test equation: `R_rev = max(R - alpha*|v|, r_min)`")
    lines.append("- Canonical law remains unchanged; this is an analysis side-track.")
    lines.append("- Zero-start shell numbering is optional side test only and should remain off by default.")
    lines.append("")
    lines.append("## Failure Geometry Map")
    for i, r in enumerate(top, start=1):
        lines.append(f"{i}. `{r.file_name}` :: dup={r.duplicate_count} bytes={r.bytes:,}")
        lines.append(f"   topic={r.topic} modified={r.modified_at}")
        lines.append(f"   geometry={_geometry_map(r.file_name)}")
        lines.append(f"   source=`{r.full_path}`")
    lines.append("")
    lines.append("## Evidence Snippets (first 8)")
    for r in top[:8]:
        lines.append(f"### {r.file_name}")
        lines.append(f"`{_snippet(cache, r.full_path)}`")
        lines.append("")
    lines.append("## Deterministic Next Test")
    lines.append("1. Bind one IBM reference packet to one shell lane.")
    lines.append("2. Sweep `alpha` across a narrow range and monitor `deltaS` transitions.")
    lines.append("3. Mark first Green Zone -> Snap-Lock boundary as snap-zone candidate.")
    lines.append("4. Apply bridge vector by reducing `|v|` and confirm re-entry to Green Zone/PA.")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"WROTE={OUT}")


if __name__ == "__main__":
    main()
