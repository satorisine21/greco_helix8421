#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.governor import Metrics, Params, RFA, govern


def to_rfa(d):
    return RFA(**d)


if __name__ == "__main__":
    root = ROOT
    fixture = json.loads((root / "fixtures" / "reject.json").read_text())

    decision = govern(
        from_rfa=to_rfa(fixture["from_rfa"]),
        observed_rfa=to_rfa(fixture["observed_rfa"]),
        metrics=Metrics(**fixture["metrics"]),
        params=Params(eps_e=0.05, kappa_e=0.12, h_max=0.75, v_max=0, o_max=0.65),
    )

    replay_log = {
        "proposal": "forward_step",
        "verdict": decision.verdict,
        "reasons": decision.reasons,
        "safe_action": "stop" if decision.verdict != "COMMIT" else "forward_step",
    }
    out = root / "examples" / "robotics" / "replay_log.json"
    out.write_text(json.dumps(replay_log, indent=2))
    print(f"wrote {out}")
