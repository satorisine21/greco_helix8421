#!/usr/bin/env python3
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib import master_equations as me


def approx(a: float, b: float, eps: float = 1e-9) -> bool:
    return abs(a - b) <= eps


def run() -> int:
    failures: list[str] = []

    if not approx(me.JL, math.pi):
        failures.append("JL != pi")
    if not approx(me.primary_radius_scaling(4), 4 * math.pi):
        failures.append("primary_radius_scaling")

    r = 10.0
    if not approx(me.scaled_radius(r), r * 1.225):
        failures.append("scaled_radius")

    distortion = me.shell_distortion(16, r)
    if me.green_zone_law(distortion, 0.0):
        failures.append("green_zone_law strict false case")

    if not me.snap_lock_law(0.1, 0.05, 0.2):
        failures.append("snap_lock_law true case")

    rot = me.rotate_45((1.0, 0.0))
    if not approx(rot[0], math.sqrt(0.5)) or not approx(rot[1], math.sqrt(0.5)):
        failures.append("rotate_45")

    lanes = me.fio421_route(12.0)
    if not approx(me.fio421_merge(lanes), 3.0):
        failures.append("fio421 merge")

    gfh = me.gfh_hash((1.0, 2.0, 3.0, 4.0), 16)
    if len(gfh) != 64:
        failures.append("gfh hash length")

    if not me.dock_condition(gz=True, pa=False, sl=False):
        failures.append("dock_condition true")

    if me.dock_condition(gz=False, pa=False, sl=False):
        failures.append("dock_condition false")

    if not me.spendability_constraint(10, 5):
        failures.append("spendability_constraint")

    csr = me.cscl_shard_root("ledger")
    anchor = me.cscl_monthly_anchor(csr, 16, 0.02)
    if anchor["sigma1"] != me.SIGMA_1:
        failures.append("cscl_monthly_anchor sigma")

    if failures:
        print("Master equation failures:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Master equation checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
