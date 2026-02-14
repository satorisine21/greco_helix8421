#!/usr/bin/env python3
"""Build a single presentation-ready master brief from existing GRECO docs."""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
FINALIZATION = DOCS / "greco-finalization-brief.md"
IBM = DOCS / "ibm-archive-consolidation-brief.md"
OUT = DOCS / "greco-master-brief.md"


def _read(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def _extract(pattern: str, text: str) -> Optional[str]:
    m = re.search(pattern, text, flags=re.MULTILINE)
    return m.group(1).strip() if m else None


def build() -> str:
    fin = _read(FINALIZATION)
    ibm = _read(IBM)

    total_indexed = _extract(r"- Total indexed rows:\s*([0-9,]+)", fin) or "n/a"
    unique_paths = _extract(r"- Unique file paths observed:\s*([0-9,]+)", fin) or "n/a"
    indexed_bytes = _extract(r"- Aggregate indexed bytes:\s*([0-9,]+)", fin) or "n/a"

    consolidated = _extract(r"- Consolidated files:\s*([0-9,]+)", ibm) or "n/a"
    consolidated_bytes = _extract(r"- Aggregate bytes:\s*([0-9,]+)", ibm) or "n/a"
    scanner_groups = _extract(r"- Scanner hash duplicate groups:\s*([0-9,]+)", ibm) or "n/a"

    lines = []
    lines.append("# GRECO Master Brief")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append("")
    lines.append("## Executive Position")
    lines.append("- GRECO now runs as a deterministic, provenance-first program with a presentable consolidation pipeline.")
    lines.append("- The IBM archive track is actively consolidated and can include ASSUR local sources as supplemental manifests.")
    lines.append("")
    lines.append("## Program Snapshot")
    lines.append(f"- Finalization indexed rows: {total_indexed}")
    lines.append(f"- Finalization unique paths: {unique_paths}")
    lines.append(f"- Finalization indexed bytes: {indexed_bytes}")
    lines.append(f"- IBM consolidated files: {consolidated}")
    lines.append(f"- IBM consolidated bytes: {consolidated_bytes}")
    lines.append(f"- Scanner duplicate hash groups: {scanner_groups}")
    lines.append("")
    lines.append("## Decision Backbone")
    lines.append("- Deterministic gate outputs are first-class artifacts (`commit`, `reloop`, `reject`).")
    lines.append("- Snap-zone is treated as a measurable intersection surface.")
    lines.append("- Provenance is mandatory for every promoted artifact (source path, size, timestamp).")
    lines.append("")
    lines.append("## One-Command Execution")
    lines.append("`powershell -ExecutionPolicy Bypass -File .\\scripts\\run-full-consolidation.ps1`")
    lines.append("")
    lines.append("## Source Artifacts")
    lines.append(f"- `{FINALIZATION.relative_to(ROOT)}`")
    lines.append(f"- `{IBM.relative_to(ROOT)}`")
    lines.append("- `docs/greco-design-reference.md`")
    lines.append("- `docs/greco-command-center.md`")
    lines.append("- `docs/greco-presentation-outline-v1.md`")
    lines.append("")
    return "\n".join(lines) + "\n"


def main() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"WROTE={OUT}")


if __name__ == "__main__":
    main()
