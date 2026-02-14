#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.commit_ledger import append_commit_record, build_commit_record
from lib.governor import Metrics, Params, RFA, govern


def to_rfa(d):
    return RFA(**d)


def run(fixture_name: str):
    root = ROOT
    payload = json.loads((root / "fixtures" / fixture_name).read_text())
    params = Params(eps_e=0.05, kappa_e=0.12, h_max=0.75, v_max=0, o_max=0.4)
    decision = govern(
        from_rfa=to_rfa(payload["from_rfa"]),
        observed_rfa=to_rfa(payload["observed_rfa"]),
        metrics=Metrics(**payload["metrics"]),
        params=params,
    )
    record = build_commit_record(f"vision_{fixture_name}", to_rfa(payload["from_rfa"]), to_rfa(payload["observed_rfa"]), decision, payload)
    ledger_path = ROOT / "examples" / "logs" / "commit_ledger.jsonl"
    append_commit_record(ledger_path, record)
    print(f"fixture={fixture_name} verdict={decision.verdict} damp_mask={decision.damp_mask} ledger={ledger_path}")


if __name__ == "__main__":
    run("damp.json")
<<<<<<< ours
    run("reloop.json")
=======
    run("reloop.json")
>>>>>>> theirs
