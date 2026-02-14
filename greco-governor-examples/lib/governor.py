from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class Verdict(str, Enum):
    COMMIT = "COMMIT"
    SNAP = "SNAP"
    DAMP = "DAMP"
    RELOOP = "RELOOP"
    REJECT = "REJECT"


@dataclass
class RFA:
    shell: int
    level: int
    horn: int
    wedge_mask: int
    orientation: int
    locks: List[str] = field(default_factory=list)
    angle: Optional[float] = None


@dataclass
class Metrics:
    seam_error_e: float
    heat_h1: float
    lock_violations: int
    overlap_ratio: float
    wedge_errors: List[float] = field(default_factory=list)


@dataclass
class Params:
    eps_e: float
    kappa_e: float
    h_max: float
    v_max: int
    o_max: float
    reject_on_lock_violation: bool = True


@dataclass
class Decision:
    verdict: Verdict
    reasons: List[str]
    commit_rfa: Optional[RFA] = None
    snap_target_rfa: Optional[RFA] = None
    damp_mask: Optional[int] = None
    reloop_plan: Optional[Dict[str, Any]] = None


def govern(from_rfa: RFA, observed_rfa: RFA, metrics: Metrics, params: Params) -> Decision:
    reasons: List[str] = []

    if metrics.lock_violations > params.v_max:
        reasons.append("lock_violation_gate")
        if params.reject_on_lock_violation:
            return Decision(verdict=Verdict.REJECT, reasons=reasons)
        return Decision(verdict=Verdict.SNAP, reasons=reasons, snap_target_rfa=parent(from_rfa))

    if metrics.heat_h1 > params.h_max:
        reasons.append("heat_gate")
        if metrics.wedge_errors:
            return Decision(
                verdict=Verdict.RELOOP,
                reasons=reasons,
                reloop_plan={"mode": "BFS", "steps": 2, "focus_wedges": compute_damp_mask(metrics.wedge_errors)},
            )
        return Decision(verdict=Verdict.SNAP, reasons=reasons, snap_target_rfa=parent(from_rfa))

    if metrics.overlap_ratio > params.o_max:
        reasons.append("overlap_gate")
        if metrics.wedge_errors:
            return Decision(verdict=Verdict.DAMP, reasons=reasons, damp_mask=compute_damp_mask(metrics.wedge_errors))
        return Decision(
            verdict=Verdict.RELOOP,
            reasons=reasons,
            reloop_plan={"mode": "POST", "steps": 2, "focus_wedges": from_rfa.wedge_mask},
        )

    if metrics.seam_error_e <= params.eps_e:
        reasons.append("seam_legitimate")
        return Decision(verdict=Verdict.COMMIT, reasons=reasons, commit_rfa=observed_rfa)

    if metrics.seam_error_e <= params.kappa_e:
        reasons.append("seam_snap_band")
        if metrics.wedge_errors:
            return Decision(verdict=Verdict.DAMP, reasons=reasons, damp_mask=compute_damp_mask(metrics.wedge_errors))
        return Decision(verdict=Verdict.SNAP, reasons=reasons, snap_target_rfa=parent(from_rfa))

    reasons.append("seam_reject_band")
    return Decision(verdict=Verdict.REJECT, reasons=reasons)


def parent(rfa: RFA) -> RFA:
    return RFA(
        shell=max(1, rfa.shell - 1),
        level=max(0, rfa.level - 1),
        horn=rfa.horn,
        wedge_mask=collapse_mask(rfa.wedge_mask, group_size=2, wedge_count=16),
        orientation=rfa.orientation,
        locks=list(rfa.locks),
        angle=rfa.angle,
    )


def collapse_mask(mask: int, group_size: int, wedge_count: int) -> int:
    collapsed = 0
    for i in range(wedge_count):
        if mask & (1 << i):
            group_start = (i // group_size) * group_size
            for j in range(group_size):
                collapsed |= 1 << (group_start + j)
    return collapsed


def compute_damp_mask(wedge_errors: List[float]) -> int:
    if not wedge_errors:
        return 0
    cutoff = max(wedge_errors) * 0.6
    mask = 0
    for idx, err in enumerate(wedge_errors):
        if err >= cutoff:
            mask |= 1 << idx
    return mask
