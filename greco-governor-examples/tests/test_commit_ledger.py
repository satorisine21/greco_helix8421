#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib.commit_ledger import append_commit_record, build_commit_record, compute_input_digest, load_records
from lib.governor import Metrics, Params, RFA, govern


def to_rfa(payload: dict) -> RFA:
    return RFA(**payload)


def run() -> int:
    fixture_dir = ROOT / "fixtures"
    commit_fixture = json.loads((fixture_dir / "commit.json").read_text())
    reject_fixture = json.loads((fixture_dir / "reject.json").read_text())

    params = Params(eps_e=0.05, kappa_e=0.12, h_max=0.75, v_max=0, o_max=0.65)

    commit_decision = govern(
        from_rfa=to_rfa(commit_fixture["from_rfa"]),
        observed_rfa=to_rfa(commit_fixture["observed_rfa"]),
        metrics=Metrics(**commit_fixture["metrics"]),
        params=params,
    )
    reject_decision = govern(
        from_rfa=to_rfa(reject_fixture["from_rfa"]),
        observed_rfa=to_rfa(reject_fixture["observed_rfa"]),
        metrics=Metrics(**reject_fixture["metrics"]),
        params=params,
    )

    ledger = ROOT / "examples" / "logs" / "test_commit_ledger.jsonl"
    if ledger.exists():
        ledger.unlink()

    c_record = build_commit_record(
        "commit_case",
        to_rfa(commit_fixture["from_rfa"]),
        to_rfa(commit_fixture["observed_rfa"]),
        commit_decision,
        commit_fixture,
    )
    r_record = build_commit_record(
        "reject_case",
        to_rfa(reject_fixture["from_rfa"]),
        to_rfa(reject_fixture["observed_rfa"]),
        reject_decision,
        reject_fixture,
    )

    append_commit_record(ledger, c_record)
    append_commit_record(ledger, r_record)

    records = load_records(ledger)
    if len(records) != 1:
        print(f"Expected 1 committed record, got {len(records)}")
        return 1

    first = records[0]
    if first.decision != "COMMIT":
        print(f"Expected COMMIT decision, got {first.decision}")
        return 1

    d1 = compute_input_digest(commit_fixture)
    d2 = compute_input_digest(commit_fixture)
    if d1 != d2:
        print("Input digest is not deterministic")
        return 1

    print("Commit ledger checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
