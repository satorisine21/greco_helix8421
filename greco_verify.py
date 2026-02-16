#!/usr/bin/env python3
"""Verification-first GRECO XYZ folding intake checks.

Usage:
  python3 greco_verify.py --in points.json --out report.json --md report.md
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple

Point = Tuple[float, float]


@dataclass
class Canvas:
    width: float
    height: float

    @property
    def center(self) -> Point:
        return (self.width / 2.0, self.height / 2.0)


@dataclass
class Lattice:
    mode: str = "L16"
    tolerance_deg: float = 2.0

    @property
    def step_deg(self) -> float:
        return 22.5 if self.mode.upper() == "L16" else 5.625


class VerificationError(ValueError):
    """Raised when required input data is malformed or incomplete."""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Verify GRECO fold geometry from marked points")
    parser.add_argument("--in", dest="input_path", required=True, help="Path to input JSON")
    parser.add_argument("--out", dest="output_path", required=True, help="Path to output report JSON")
    parser.add_argument("--md", dest="markdown_path", required=True, help="Path to output markdown summary")
    return parser.parse_args()


def _to_point(raw: Sequence[float], label: str) -> Point:
    if not isinstance(raw, (list, tuple)) or len(raw) != 2:
        raise VerificationError(f"Point '{label}' must be [x,y]")
    return (float(raw[0]), float(raw[1]))


def load_input(path: Path) -> Tuple[Canvas, Dict[str, Point], Lattice, List[str], str]:
    data = json.loads(path.read_text())

    canvas_block = data.get("canvas")
    if not canvas_block:
        raise VerificationError("Input must contain 'canvas' with W and H")
    canvas = Canvas(width=float(canvas_block["W"]), height=float(canvas_block["H"]))

    points_raw = data.get("points", {})
    if not points_raw:
        raise VerificationError("Input must include at least one named point")
    points = {name: _to_point(coords, name) for name, coords in points_raw.items()}

    lattice_data = data.get("lattice", {})
    lattice = Lattice(
        mode=str(lattice_data.get("mode", "L16")),
        tolerance_deg=float(lattice_data.get("tolerance_deg", 2.0)),
    )

    symmetry_data = data.get("symmetry", {})
    axes = list(symmetry_data.get("axes", ["A0", "A90"]))
    center_name = str(symmetry_data.get("center", "O"))

    return canvas, points, lattice, axes, center_name


def distance(a: Point, b: Point) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def snap_angle_deg(theta_deg: float, step_deg: float) -> float:
    return round(theta_deg / step_deg) * step_deg


def wrap_180(theta_deg: float) -> float:
    wrapped = theta_deg % 180.0
    return wrapped if wrapped >= 0 else wrapped + 180.0


def segment_angles(points: Dict[str, Point]) -> List[float]:
    labels = sorted(points.keys())
    angles: List[float] = []
    for i, a_label in enumerate(labels):
        for b_label in labels[i + 1 :]:
            a = points[a_label]
            b = points[b_label]
            if distance(a, b) < 1e-9:
                continue
            angle = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            angles.append(wrap_180(angle))
    return angles


def angle_clustering(angles: Iterable[float], lattice: Lattice) -> Dict[str, object]:
    step = lattice.step_deg
    clusters = []
    within = 0
    angles_list = list(angles)
    for angle in angles_list:
        snapped = snap_angle_deg(angle, step)
        err = min(abs(angle - snapped), 180.0 - abs(angle - snapped))
        ok = err <= lattice.tolerance_deg
        within += 1 if ok else 0
        clusters.append({"angle_deg": round(angle, 6), "snapped_deg": round(snapped, 6), "error_deg": round(err, 6), "within_tolerance": ok})

    ratio = (within / len(angles_list)) if angles_list else 0.0
    return {
        "mode": lattice.mode,
        "step_deg": step,
        "tolerance_deg": lattice.tolerance_deg,
        "within_tolerance_count": within,
        "total_angles": len(angles_list),
        "within_tolerance_ratio": ratio,
        "samples": clusters[:120],
    }


def reflect_about_center(point: Point, center: Point) -> Point:
    return (2 * center[0] - point[0], 2 * center[1] - point[1])


def reflect_about_axis(point: Point, axis: str, center: Point) -> Point:
    x, y = point
    cx, cy = center
    axis = axis.upper()
    if axis == "A0":  # horizontal axis through center
        return (x, 2 * cy - y)
    if axis == "A90":  # vertical axis through center
        return (2 * cx - x, y)
    raise VerificationError(f"Unknown axis '{axis}'")


def nearest_neighbor_error(target: Point, cloud: Sequence[Point]) -> float:
    return min(distance(target, p) for p in cloud)


def symmetry_error(points: Dict[str, Point], center: Point, axes: Sequence[str]) -> Dict[str, object]:
    cloud = list(points.values())
    center_err = 0.0
    axis_errors: Dict[str, float] = {}

    for p in cloud:
        center_err += nearest_neighbor_error(reflect_about_center(p, center), cloud)
    center_err /= max(len(cloud), 1)

    for axis in axes:
        total = 0.0
        for p in cloud:
            total += nearest_neighbor_error(reflect_about_axis(p, axis, center), cloud)
        axis_errors[axis] = total / max(len(cloud), 1)

    return {
        "center_mean_error": center_err,
        "axis_mean_error": axis_errors,
    }


def fit_diamond(vertices: Sequence[Point]) -> Dict[str, float]:
    if len(vertices) != 4:
        raise VerificationError("Diamond fit requires exactly 4 vertices")

    cyc = list(vertices)
    sides = [distance(cyc[i], cyc[(i + 1) % 4]) for i in range(4)]
    mean_side = sum(sides) / 4.0
    side_dev = math.sqrt(sum((s - mean_side) ** 2 for s in sides) / 4.0)

    diag1 = distance(cyc[0], cyc[2])
    diag2 = distance(cyc[1], cyc[3])

    return {
        "side_lengths": [round(s, 6) for s in sides],
        "mean_side": mean_side,
        "side_stddev": side_dev,
        "diagonal_13": diag1,
        "diagonal_24": diag2,
        "rhombus_fit_error": side_dev,
    }


def line_distance(point: Point, a: Point, b: Point) -> float:
    ax, ay = a
    bx, by = b
    px, py = point
    den = math.hypot(by - ay, bx - ax)
    if den < 1e-12:
        raise VerificationError("Degenerate line segment in tangency test")
    return abs((by - ay) * px - (bx - ax) * py + bx * ay - by * ax) / den


def polygon_incenter(vertices: Sequence[Point]) -> Tuple[Point, float]:
    if len(vertices) != 4:
        raise VerificationError("Incenter currently supports quadrilateral diamond vertices")

    p1, p2, p3, p4 = vertices
    # Use intersection of diagonals as center estimate for rhombus-like diamond.
    a1 = (p1[0] + p3[0]) / 2.0
    a2 = (p1[1] + p3[1]) / 2.0
    b1 = (p2[0] + p4[0]) / 2.0
    b2 = (p2[1] + p4[1]) / 2.0
    center = ((a1 + b1) / 2.0, (a2 + b2) / 2.0)

    dists = [line_distance(center, vertices[i], vertices[(i + 1) % 4]) for i in range(4)]
    return center, math.sqrt(sum((d - (sum(dists) / 4.0)) ** 2 for d in dists) / 4.0)


def pythagorean_invariants(scale_k: float = 1.0) -> Dict[str, float]:
    return {
        "a": 3.0 * scale_k,
        "b": 4.0 * scale_k,
        "c": 5.0 * scale_k,
        "altitude_to_hypotenuse": 2.4 * scale_k,
        "inradius": 1.0 * scale_k,
        "circumradius": 2.5 * scale_k,
    }


def restart_condition(points: Dict[str, Point], canvas: Canvas, angle_data: Dict[str, object], symmetry_data: Dict[str, object], tol: float = 1.0) -> Dict[str, object]:
    observed_center = points.get("O", canvas.center)
    center_locked = distance(observed_center, canvas.center) <= tol

    axis_errors = symmetry_data["axis_mean_error"]
    axis_locked = any(err <= tol for err in axis_errors.values()) if axis_errors else False

    angle_snapped = angle_data["within_tolerance_ratio"] >= 0.75

    return {
        "center_locked": center_locked,
        "axis_locked": axis_locked,
        "angle_snapped": angle_snapped,
        "restart": bool(center_locked and axis_locked and angle_snapped),
    }


def build_report(canvas: Canvas, points: Dict[str, Point], lattice: Lattice, axes: List[str], center_name: str) -> Dict[str, object]:
    center = points.get(center_name, canvas.center)
    angles = segment_angles(points)
    angle_data = angle_clustering(angles, lattice)
    symmetry_data = symmetry_error(points, center, axes)

    diamond_vertices = [points[k] for k in ("D1", "D2", "D3", "D4") if k in points]
    diamond_data = fit_diamond(diamond_vertices) if len(diamond_vertices) == 4 else {"status": "missing D1..D4"}

    tangency = {"status": "skipped"}
    if len(diamond_vertices) == 4:
        incenter, spread = polygon_incenter(diamond_vertices)
        tangency = {
            "incenter": [round(incenter[0], 6), round(incenter[1], 6)],
            "distance_to_sides_stddev": spread,
            "tangent_consistent": spread <= 0.5,
        }

    restart = restart_condition(points, canvas, angle_data, symmetry_data)

    return {
        "canvas": {"W": canvas.width, "H": canvas.height, "center": [canvas.center[0], canvas.center[1]]},
        "inputs": {"point_count": len(points), "axes": axes, "center_name": center_name},
        "diamond_fit": diamond_data,
        "tangency_test": tangency,
        "angle_clustering": angle_data,
        "symmetry": symmetry_data,
        "restart_condition": restart,
        "pythagorean_reference": pythagorean_invariants(1.0),
        "doubling_cascade": {
            "instantaneous_k7": 128,
            "cumulative_to_k7": 255,
            "per_quadrant_instant_total": 512,
            "per_quadrant_cumulative_total": 1020,
        },
    }


def write_markdown(report: Dict[str, object], path: Path) -> None:
    restart = report["restart_condition"]
    angle = report["angle_clustering"]
    symmetry = report["symmetry"]
    diamond = report["diamond_fit"]

    lines = [
        "# GRECO Verification Summary",
        "",
        "## Restart condition",
        f"- CenterLocked: **{restart['center_locked']}**",
        f"- AxisLocked: **{restart['axis_locked']}**",
        f"- AngleSnapped: **{restart['angle_snapped']}**",
        f"- Restart: **{restart['restart']}**",
        "",
        "## Lattice snap",
        f"- Mode: `{angle['mode']}` ({angle['step_deg']} deg)",
        f"- In tolerance: {angle['within_tolerance_count']} / {angle['total_angles']} ({angle['within_tolerance_ratio']:.2%})",
        "",
        "## Symmetry error",
        f"- Center mean error: {symmetry['center_mean_error']:.6f}",
        f"- Axis mean error: {symmetry['axis_mean_error']}",
        "",
        "## Diamond fit",
        f"- Data: {diamond}",
    ]
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    args = parse_args()
    canvas, points, lattice, axes, center_name = load_input(Path(args.input_path))
    report = build_report(canvas, points, lattice, axes, center_name)

    out_path = Path(args.output_path)
    md_path = Path(args.markdown_path)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)

    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    write_markdown(report, md_path)


if __name__ == "__main__":
    main()
