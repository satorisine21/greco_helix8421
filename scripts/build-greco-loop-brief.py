#!/usr/bin/env python3
"""Build next-step loop brief from program plan + governor spec + intake gate."""

from __future__ import annotations

import csv
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[1]
PLAN_MD = ROOT / "app" / "docs" / "greco-program-evaluation-and-task-plan-v0.1.md"
GOV_MD = ROOT / "app" / "docs" / "green-zone-governor-v0.1.md"
INTAKE_CSV = ROOT / "archive_roundups" / "consolidated" / "greco_finishup_intake.csv"
OUT_MD = ROOT / "docs" / "greco-next-step-loop.md"


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""


def _extract_phase_tasks(plan: str) -> Dict[str, List[str]]:
    phases = {
        "Phase A": [],
        "Phase B": [],
        "Phase C": [],
        "Phase D": [],
    }
    current = ""
    for line in plan.splitlines():
        s = line.strip()
        if s.startswith("## Phase A"):
            current = "Phase A"
        elif s.startswith("## Phase B"):
            current = "Phase B"
        elif s.startswith("## Phase C"):
            current = "Phase C"
        elif s.startswith("## Phase D"):
            current = "Phase D"
        elif current and s.startswith("- "):
            phases[current].append(s[2:])
    return phases


def _extract_verdicts(gov: str) -> List[str]:
    verdicts: List[str] = []
    m = re.search(r"For each proposal, Green Zone emits one verdict:(.*?)## Core types", gov, re.S | re.I)
    if not m:
        return verdicts
    block = m.group(1)
    for line in block.splitlines():
        s = line.strip()
        if s.startswith("- `") and "`" in s[3:]:
            verdicts.append(s.split("`")[1])
    return verdicts


def _read_intake() -> List[Dict[str, str]]:
    if not INTAKE_CSV.exists():
        return []
    with INTAKE_CSV.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _counts(rows: List[Dict[str, str]]) -> Dict[str, int]:
    out = {"commit": 0, "reloop": 0, "reject": 0}
    for r in rows:
        g = (r.get("gate", "") or "").lower()
        if g in out:
            out[g] += 1
    return out


def _top(rows: List[Dict[str, str]], gate: str, n: int = 10) -> List[Dict[str, str]]:
    subset = [r for r in rows if (r.get("gate", "") or "").lower() == gate]
    subset.sort(
        key=lambda x: (
            int(x.get("score", "0") or "0"),
            int(x.get("duplicate_count", "0") or "0"),
            int(x.get("bytes", "0") or "0"),
        ),
        reverse=True,
    )
    return subset[:n]


def main() -> None:
    plan = _read(PLAN_MD)
    gov = _read(GOV_MD)
    rows = _read_intake()

    phases = _extract_phase_tasks(plan)
    verdicts = _extract_verdicts(gov)
    c = _counts(rows)
    top_commit = _top(rows, "commit", 12)
    top_reloop = _top(rows, "reloop", 12)

    lines: List[str] = []
    lines.append("# Greco Next-Step Loop")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Plan source: `{PLAN_MD}`")
    lines.append(f"Governor source: `{GOV_MD}`")
    lines.append(f"Intake source: `{INTAKE_CSV}`")
    lines.append("")
    lines.append("## Alignment Snapshot")
    lines.append("- New design reviewed this cycle: `greco-program-evaluation-and-task-plan-v0.1` + `green-zone-governor-v0.1`.")
    lines.append(f"- Governor verdict contract found: {', '.join(verdicts) if verdicts else 'not parsed'}")
    lines.append(f"- Intake gates: commit={c['commit']}, reloop={c['reloop']}, reject={c['reject']}")
    lines.append("")
    lines.append("## Commit This Cycle (top 12)")
    for i, r in enumerate(top_commit, start=1):
        lines.append(
            f"{i}. score={r.get('score')} feature={r.get('feature')} topic={r.get('topic')} `{r.get('file_name')}`"
        )
        lines.append(f"   source=`{r.get('full_path')}`")
    lines.append("")
    lines.append("## Reloop Next (top 12)")
    for i, r in enumerate(top_reloop, start=1):
        lines.append(
            f"{i}. score={r.get('score')} feature={r.get('feature')} topic={r.get('topic')} `{r.get('file_name')}`"
        )
        lines.append(f"   reason={r.get('reason')}")
    lines.append("")
    lines.append("## Program-Phase Hooks")
    for phase in ("Phase A", "Phase B", "Phase C", "Phase D"):
        tasks = phases.get(phase, [])
        lines.append(f"### {phase}")
        if not tasks:
            lines.append("- no tasks parsed")
        else:
            for t in tasks[:6]:
                lines.append(f"- {t}")
    lines.append("")
    lines.append("## Deterministic Loop Rule")
    lines.append("1. Pull top `commit` items into current wave.")
    lines.append("2. Run OCR/cache or access fixes on top `reloop` items, then rerun intake.")
    lines.append("3. Keep governor verdict contract fixed (`COMMIT/SNAP/DAMP/RELOOP/REJECT`).")
    lines.append("4. Promote only artifacts with traceable source path + stable gate outcome.")
    lines.append("")

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"WROTE={OUT_MD}")


if __name__ == "__main__":
    main()
