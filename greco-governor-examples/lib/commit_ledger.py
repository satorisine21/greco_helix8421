from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from lib.governor import Decision, RFA
from lib.master_equations import gfh_hash


@dataclass(frozen=True)
class CommitRecord:
    proposal_id: str
    decision: str
    gfv: tuple[float, float, float, float]
    gfh: str
    reason_codes: list[str]
    timestamp: str
    input_digest: str
    commit_rfa: dict[str, Any] | None


def make_gfv(from_rfa: RFA, observed_rfa: RFA) -> tuple[float, float, float, float]:
    return (
        float(from_rfa.shell),
        float(observed_rfa.shell),
        float(observed_rfa.level),
        float(observed_rfa.wedge_mask),
    )


def compute_input_digest(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def build_commit_record(
    proposal_id: str,
    from_rfa: RFA,
    observed_rfa: RFA,
    decision: Decision,
    payload: dict[str, Any],
) -> CommitRecord:
    gfv = make_gfv(from_rfa, observed_rfa)
    gfh = gfh_hash(gfv, observed_rfa.horn)

    return CommitRecord(
        proposal_id=proposal_id,
        decision=decision.verdict.value,
        gfv=gfv,
        gfh=gfh,
        reason_codes=list(decision.reasons),
        timestamp=datetime.now(timezone.utc).isoformat(),
        input_digest=compute_input_digest(payload),
        commit_rfa=asdict(decision.commit_rfa) if decision.commit_rfa else None,
    )


def append_commit_record(path: Path, record: CommitRecord) -> bool:
    if record.decision != "COMMIT":
        return False

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(record), sort_keys=True) + "\n")
    return True


def load_records(path: Path) -> list[CommitRecord]:
    if not path.exists():
        return []

    records: list[CommitRecord] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        payload = json.loads(line)
        records.append(CommitRecord(**payload))
    return records
