#!/usr/bin/env python3
import json
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib.governor import Metrics, Params, RFA, govern


PARAMS = Params(eps_e=0.05, kappa_e=0.12, h_max=0.75, v_max=0, o_max=0.65)


def to_rfa(payload: dict) -> RFA:
    return RFA(**payload)


def run() -> int:
    fixture_dir = ROOT / "fixtures"
    failures: list[str] = []

    for fixture_file in sorted(fixture_dir.glob("*.json")):
        payload = json.loads(fixture_file.read_text())
        decision = govern(
            from_rfa=to_rfa(payload["from_rfa"]),
            observed_rfa=to_rfa(payload["observed_rfa"]),
            metrics=Metrics(**payload["metrics"]),
            params=PARAMS,
        )
        expected = payload["expected_verdict"]
        actual = decision.verdict.value
        if actual != expected:
            failures.append(f"{fixture_file.name}: expected {expected}, got {actual}")

    if failures:
        print("Fixture mismatches:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("All fixture verdicts matched expected outputs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
