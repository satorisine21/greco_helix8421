#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.commit_ledger import append_commit_record, build_commit_record
from lib.governor import Decision, Metrics, Params, RFA, govern


def to_rfa(d):
    return RFA(**d)


def run_fixture(path: Path) -> Decision:
    payload = json.loads(path.read_text())
    params = Params(eps_e=0.05, kappa_e=0.12, h_max=0.75, v_max=0, o_max=0.65)
    return govern(
        from_rfa=to_rfa(payload["from_rfa"]),
        observed_rfa=to_rfa(payload["observed_rfa"]),
        metrics=Metrics(**payload["metrics"]),
        params=params,
    )


if __name__ == "__main__":
    fixture = Path(__file__).resolve().parents[2] / "fixtures" / "commit.json"
    payload = json.loads(fixture.read_text())
    result = run_fixture(fixture)
    record = build_commit_record("ssm_commit_fixture", to_rfa(payload["from_rfa"]), to_rfa(payload["observed_rfa"]), result, payload)
    ledger_path = ROOT / "examples" / "logs" / "commit_ledger.jsonl"
    append_commit_record(ledger_path, record)
<<<<<<< ours
    print(f"fixture=commit verdict={result.verdict} reasons={result.reasons} ledger={ledger_path}")
=======
    print(f"fixture=commit verdict={result.verdict} reasons={result.reasons} ledger={ledger_path}")
>>>>>>> theirs
