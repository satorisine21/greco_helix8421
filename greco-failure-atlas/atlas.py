#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

Point = Tuple[float, float]
BASE_DIR = Path(__file__).resolve().parent


@dataclass
class Edge:
    src: str
    dst: str
    weight: float


@dataclass
class CaseGraph:
    name: str
    description: str
    vars: Dict[str, float]
    events: Dict[str, float]
    bars: List[Edge]


def _stable_unit(name: str) -> float:
    digest = hashlib.sha256(name.encode("utf-8")).digest()
    num = int.from_bytes(digest[:8], "big")
    return (num % 10_000_000) / 10_000_000.0


def _node_points(nodes: Iterable[str], vars_map: Dict[str, float], events: Dict[str, float]) -> Dict[str, Point]:
    points: Dict[str, Point] = {}
    event_scale = sum(abs(v) for v in events.values()) / max(len(events), 1)
    event_scale = max(0.5, min(3.0, event_scale if event_scale > 0 else 1.0))

    for node in nodes:
        u = _stable_unit(node)
        angle = 2.0 * math.pi * u
        mag_seed = vars_map.get(node, vars_map.get("risk", 1.0))
        radius = max(0.2, min(4.5, abs(mag_seed) * 0.8 + event_scale * 0.35 + 0.2))
        points[node] = (radius * math.cos(angle), radius * math.sin(angle))
    return points


def _intersect(a1: Point, a2: Point, b1: Point, b2: Point) -> Optional[Point]:
    x1, y1 = a1
    x2, y2 = a2
    x3, y3 = b1
    x4, y4 = b2

    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-12:
        return None

    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    u = ((x1 - x3) * (y1 - y2) - (y1 - y3) * (x1 - x2)) / den
    if 0.0 < t < 1.0 and 0.0 < u < 1.0:
        x = x1 + t * (x2 - x1)
        y = y1 + t * (y2 - y1)
        return (x, y)
    return None


def _snap_angle(angle_deg: float, step_deg: float = 22.5) -> float:
    return round(angle_deg / step_deg) * step_deg


def parse_gbv(path: Path) -> CaseGraph:
    name = path.stem
    description = "GBV imported"
    vars_map: Dict[str, float] = {}
    events: Dict[str, float] = {}
    bars: List[Edge] = []

    for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue

        upper = line.upper()
        if upper.startswith("ALGO "):
            name = line.split(" ", 1)[1].strip()
            continue

        if upper.startswith("VAR "):
            _, rhs = line.split("VAR", 1)
            key, val = rhs.split("=", 1)
            vars_map[key.strip()] = float(val.strip())
            continue

        if upper.startswith("EVENT "):
            _, rhs = line.split("EVENT", 1)
            key, val = rhs.split("=", 1)
            events[key.strip()] = float(val.strip())
            continue

        if upper.startswith("BAR "):
            _, rhs = line.split("BAR", 1)
            left, w = rhs.split(":", 1)
            src, dst = left.split("->", 1)
            bars.append(Edge(src=src.strip(), dst=dst.strip(), weight=float(w.strip())))
            continue

    return CaseGraph(name=name, description=description, vars=vars_map, events=events, bars=bars)


def evaluate_case(case: CaseGraph) -> Dict[str, object]:
    nodes = sorted({e.src for e in case.bars} | {e.dst for e in case.bars})
    points = _node_points(nodes, case.vars, case.events)

    transitions = []
    for e in case.bars:
        a = points[e.src]
        b = points[e.dst]
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        ang = math.degrees(math.atan2(dy, dx))
        snap = _snap_angle(ang)
        residual = ((ang - snap + 180.0) % 360.0) - 180.0
        transitions.append(
            {
                "src": e.src,
                "dst": e.dst,
                "weight": e.weight,
                "angle_deg": round(ang, 4),
                "snapped_deg": round(snap, 4),
                "residual_deg": round(residual, 4),
            }
        )

    intersections = []
    for i in range(len(case.bars)):
        for j in range(i + 1, len(case.bars)):
            a = case.bars[i]
            b = case.bars[j]
            if len({a.src, a.dst, b.src, b.dst}) < 4:
                continue
            p = _intersect(points[a.src], points[a.dst], points[b.src], points[b.dst])
            if p is not None:
                intersections.append({"pair": [i, j], "x": round(p[0], 6), "y": round(p[1], 6)})

    residual_mean = (
        sum(abs(t["residual_deg"]) for t in transitions) / max(len(transitions), 1)
        if transitions
        else 0.0
    )
    weight_sum = sum(abs(e.weight) for e in case.bars)
    density = len(intersections) / max(len(case.bars), 1)

    snap_zone_score = min(1.0, 0.55 * min(1.0, density / 2.0) + 0.45 * min(1.0, residual_mean / 35.0))
    cascade_risk = min(1.0, 0.5 * min(1.0, weight_sum / 20.0) + 0.5 * snap_zone_score)

    if cascade_risk >= 0.75:
        recommendation = "Apply strong damp + seam lock + commit gate."
    elif cascade_risk >= 0.45:
        recommendation = "Apply medium damp + snap correction and replay checks."
    else:
        recommendation = "Stable enough for monitored commit with light damp."

    return {
        "name": case.name,
        "description": case.description,
        "node_points": {k: [round(v[0], 6), round(v[1], 6)] for k, v in points.items()},
        "transitions": transitions,
        "intersections": intersections,
        "metrics": {
            "edge_count": len(case.bars),
            "intersection_count": len(intersections),
            "intersection_density": round(density, 6),
            "mean_snap_residual_deg": round(residual_mean, 6),
            "weight_sum": round(weight_sum, 6),
            "snap_zone_score": round(snap_zone_score, 6),
            "cascade_risk": round(cascade_risk, 6),
        },
        "greco_rework": {
            "recommendation": recommendation,
            "deterministic_gate": "commit" if cascade_risk < 0.7 else "reloop",
            "damp_factor": round(1.0 - 0.6 * cascade_risk, 4),
        },
    }


def load_builtin_cases(path: Path) -> List[CaseGraph]:
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    cases = []
    for item in raw.get("cases", []):
        edges = [Edge(src=e["src"], dst=e["dst"], weight=float(e["weight"])) for e in item.get("bars", [])]
        cases.append(
            CaseGraph(
                name=item["name"],
                description=item.get("description", ""),
                vars={k: float(v) for k, v in item.get("vars", {}).items()},
                events={k: float(v) for k, v in item.get("events", {}).items()},
                bars=edges,
            )
        )
    return cases


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Greco Failure Atlas evaluator")
    p.add_argument("--cases", default="data/failure_cases.json", help="Built-in cases JSON path")
    p.add_argument("--gbv", default="", help="Optional .gbv script")
    p.add_argument("--out", default="output/atlas_report.json", help="Output report path")
    p.add_argument("--all", action="store_true", help="Evaluate all built-in cases")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    cases_path = Path(args.cases)
    if not cases_path.is_absolute():
        cases_path = BASE_DIR / cases_path
    base_cases = load_builtin_cases(cases_path)

    selected = base_cases if args.all else base_cases[:2]
    if args.gbv:
        gbv_path = Path(args.gbv)
        if not gbv_path.is_absolute():
            gbv_path = BASE_DIR / gbv_path
        selected.append(parse_gbv(gbv_path))

    results = [evaluate_case(c) for c in selected]
    results.sort(key=lambda r: r["metrics"]["cascade_risk"], reverse=True)

    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = BASE_DIR / out_path
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps({"results": results}, indent=2) + "\n", encoding="utf-8")

    for r in results:
        m = r["metrics"]
        print(
            f"{r['name']}: risk={m['cascade_risk']:.3f} snap_zone={m['snap_zone_score']:.3f} intersections={m['intersection_count']} gate={r['greco_rework']['deterministic_gate']}"
        )


if __name__ == "__main__":
    main()
