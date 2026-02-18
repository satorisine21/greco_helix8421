#!/usr/bin/env python3
import json
import sys
from collections import deque
from dataclasses import dataclass


@dataclass
class RollingMetrics:
    h1: deque[float]
    seam_e: deque[float]
    overlap: deque[float]


def moving_average(values: deque[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)


def verdict(metrics: dict, thresholds: dict) -> str:
    if metrics["lock_violations"] > thresholds["v_max"]:
        return "REJECT"
    if metrics["H1"] > thresholds["h_max"]:
        return "SNAP"
    if metrics["overlap"] > thresholds["o_max"]:
        return "DAMP"
    if metrics["E"] <= thresholds["eps_e"]:
        return "COMMIT"
    if metrics["E"] <= thresholds["kappa_e"]:
        return "SNAP"
    return "REJECT"


def safe_cmd(cmd_vel: dict, v: str) -> dict:
    if v == "COMMIT":
        return cmd_vel
    if v == "DAMP":
        return {
            "linear": cmd_vel.get("linear", 0.0) * 0.5,
            "angular": cmd_vel.get("angular", 0.0) * 0.5,
        }
    return {"linear": 0.0, "angular": 0.0}


def evaluate_message(msg: dict, rolling: RollingMetrics, thresholds: dict) -> dict:
    metrics = msg["metrics"]
    rolling.h1.append(float(metrics["H1"]))
    rolling.seam_e.append(float(metrics["E"]))
    rolling.overlap.append(float(metrics["overlap"]))

    effective_metrics = {
        **metrics,
        "H1": moving_average(rolling.h1),
        "E": moving_average(rolling.seam_e),
        "overlap": moving_average(rolling.overlap),
    }

    v = verdict(effective_metrics, thresholds)
    return {
        "cmd_vel_safe": safe_cmd(msg["cmd_vel"], v),
        "green_zone": {
            "verdict": v,
            "metrics": effective_metrics,
            "thresholds": thresholds,
        },
    }


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        print(json.dumps({"error": "no input"}))
        return 1

    thresholds = {"eps_e": 0.05, "kappa_e": 0.12, "h_max": 0.75, "v_max": 0, "o_max": 0.65}
    rolling = RollingMetrics(h1=deque(maxlen=16), seam_e=deque(maxlen=16), overlap=deque(maxlen=16))

    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    outputs: list[dict] = []
    for line in lines:
        msg = json.loads(line)
        outputs.append(evaluate_message(msg, rolling, thresholds))

    if len(outputs) == 1:
        print(json.dumps(outputs[0], indent=2))
    else:
        print(json.dumps(outputs, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
