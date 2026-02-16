#!/usr/bin/env python3
"""Verification-first GRECO XYZ folding intake checks.

Usage:
  python3 greco_verify.py --in points.json --out report.json --md report.md
"""

from __future__ import annotations

import argparse
import json
import math
<<<<<<< ours
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple

Point = Tuple[float, float]
=======
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

Point = Tuple[float, float]
Segment = Tuple[str, str]
>>>>>>> theirs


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
<<<<<<< ours
        return 22.5 if self.mode.upper() == "L16" else 5.625
=======
        mode = self.mode.upper()
        if mode == "L16":
            return 22.5
        if mode == "L64":
            return 5.625
        raise VerificationError(f"Unsupported lattice mode '{self.mode}'. Use L16 or L64.")


@dataclass
class Thresholds:
    center_lock_tol: float = 1.0
    axis_lock_tol: float = 1.0
    angle_snap_ratio_min: float = 0.75
    tangency_stddev_max: float = 0.5
>>>>>>> theirs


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


<<<<<<< ours
def load_input(path: Path) -> Tuple[Canvas, Dict[str, Point], Lattice, List[str], str]:
=======
def _to_segment(raw: Sequence[str]) -> Segment:
    if not isinstance(raw, (list, tuple)) or len(raw) != 2:
        raise VerificationError("Each segment must be ['P1','P2']")
    return (str(raw[0]), str(raw[1]))


def load_input(path: Path) -> Tuple[Canvas, Dict[str, Point], Lattice, List[str], str, Thresholds, List[Segment], Dict[str, Any]]:
>>>>>>> theirs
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

<<<<<<< ours
    return canvas, points, lattice, axes, center_name
=======
    thresholds_data = data.get("thresholds", {})
    thresholds = Thresholds(
        center_lock_tol=float(thresholds_data.get("center_lock_tol", 1.0)),
        axis_lock_tol=float(thresholds_data.get("axis_lock_tol", 1.0)),
        angle_snap_ratio_min=float(thresholds_data.get("angle_snap_ratio_min", 0.75)),
        tangency_stddev_max=float(thresholds_data.get("tangency_stddev_max", 0.5)),
    )

    segments_raw = data.get("segments", [])
    segments = [_to_segment(s) for s in segments_raw]

    diagnostics = data.get("diagnostics", {})
    if not isinstance(diagnostics, dict):
        raise VerificationError("'diagnostics' must be a JSON object when present")

    return canvas, points, lattice, axes, center_name, thresholds, segments, diagnostics
>>>>>>> theirs


def distance(a: Point, b: Point) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


<<<<<<< ours
=======
def dot(a: Point, b: Point) -> float:
    return a[0] * b[0] + a[1] * b[1]


def sub(a: Point, b: Point) -> Point:
    return (a[0] - b[0], a[1] - b[1])


>>>>>>> theirs
def snap_angle_deg(theta_deg: float, step_deg: float) -> float:
    return round(theta_deg / step_deg) * step_deg


def wrap_180(theta_deg: float) -> float:
    wrapped = theta_deg % 180.0
    return wrapped if wrapped >= 0 else wrapped + 180.0


<<<<<<< ours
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
=======
def build_segments(points: Dict[str, Point], declared_segments: List[Segment]) -> List[Segment]:
    if declared_segments:
        missing = [s for s in declared_segments if s[0] not in points or s[1] not in points]
        if missing:
            raise VerificationError(f"Segments reference unknown points: {missing}")
        return declared_segments

    labels = sorted(points.keys())
    return [(labels[i], labels[j]) for i in range(len(labels)) for j in range(i + 1, len(labels))]


def segment_angles(points: Dict[str, Point], segments: Sequence[Segment]) -> List[float]:
    angles: List[float] = []
    for a_label, b_label in segments:
        a = points[a_label]
        b = points[b_label]
        if distance(a, b) < 1e-9:
            continue
        angle = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        angles.append(wrap_180(angle))
>>>>>>> theirs
    return angles


def angle_clustering(angles: Iterable[float], lattice: Lattice) -> Dict[str, object]:
    step = lattice.step_deg
    clusters = []
<<<<<<< ours
=======
    bucket_counts: Dict[str, int] = {}
>>>>>>> theirs
    within = 0
    angles_list = list(angles)
    for angle in angles_list:
        snapped = snap_angle_deg(angle, step)
        err = min(abs(angle - snapped), 180.0 - abs(angle - snapped))
        ok = err <= lattice.tolerance_deg
        within += 1 if ok else 0
<<<<<<< ours
        clusters.append({"angle_deg": round(angle, 6), "snapped_deg": round(snapped, 6), "error_deg": round(err, 6), "within_tolerance": ok})

    ratio = (within / len(angles_list)) if angles_list else 0.0
=======
        bucket = f"{snapped:.6f}"
        bucket_counts[bucket] = bucket_counts.get(bucket, 0) + 1
        clusters.append(
            {
                "angle_deg": round(angle, 6),
                "snapped_deg": round(snapped, 6),
                "error_deg": round(err, 6),
                "within_tolerance": ok,
            }
        )

    ratio = (within / len(angles_list)) if angles_list else 0.0
    dominant = sorted(bucket_counts.items(), key=lambda item: item[1], reverse=True)[:8]
>>>>>>> theirs
    return {
        "mode": lattice.mode,
        "step_deg": step,
        "tolerance_deg": lattice.tolerance_deg,
        "within_tolerance_count": within,
        "total_angles": len(angles_list),
        "within_tolerance_ratio": ratio,
<<<<<<< ours
=======
        "dominant_snap_buckets": [{"angle_deg": float(a), "count": c} for a, c in dominant],
>>>>>>> theirs
        "samples": clusters[:120],
    }


def reflect_about_center(point: Point, center: Point) -> Point:
    return (2 * center[0] - point[0], 2 * center[1] - point[1])


def reflect_about_axis(point: Point, axis: str, center: Point) -> Point:
    x, y = point
    cx, cy = center
    axis = axis.upper()
<<<<<<< ours
    if axis == "A0":  # horizontal axis through center
        return (x, 2 * cy - y)
    if axis == "A90":  # vertical axis through center
=======
    if axis == "A0":
        return (x, 2 * cy - y)
    if axis == "A90":
>>>>>>> theirs
        return (2 * cx - x, y)
    raise VerificationError(f"Unknown axis '{axis}'")


def nearest_neighbor_error(target: Point, cloud: Sequence[Point]) -> float:
    return min(distance(target, p) for p in cloud)


def symmetry_error(points: Dict[str, Point], center: Point, axes: Sequence[str]) -> Dict[str, object]:
    cloud = list(points.values())
<<<<<<< ours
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
=======
    center_err = sum(nearest_neighbor_error(reflect_about_center(p, center), cloud) for p in cloud) / max(len(cloud), 1)

    axis_errors: Dict[str, float] = {}
    for axis in axes:
        total = sum(nearest_neighbor_error(reflect_about_axis(p, axis, center), cloud) for p in cloud)
        axis_errors[axis] = total / max(len(cloud), 1)

    return {"center_mean_error": center_err, "axis_mean_error": axis_errors}


def order_vertices_clockwise(vertices: Sequence[Point]) -> List[Point]:
    cx = sum(v[0] for v in vertices) / len(vertices)
    cy = sum(v[1] for v in vertices) / len(vertices)
    return sorted(vertices, key=lambda p: math.atan2(p[1] - cy, p[0] - cx))


def fit_diamond(vertices: Sequence[Point]) -> Dict[str, object]:
    if len(vertices) != 4:
        raise VerificationError("Diamond fit requires exactly 4 vertices")

    cyc = order_vertices_clockwise(vertices)
>>>>>>> theirs
    sides = [distance(cyc[i], cyc[(i + 1) % 4]) for i in range(4)]
    mean_side = sum(sides) / 4.0
    side_dev = math.sqrt(sum((s - mean_side) ** 2 for s in sides) / 4.0)

    diag1 = distance(cyc[0], cyc[2])
    diag2 = distance(cyc[1], cyc[3])
<<<<<<< ours

    return {
=======
    diagonal_ratio = (max(diag1, diag2) / min(diag1, diag2)) if min(diag1, diag2) > 1e-12 else float("inf")

    return {
        "ordered_vertices": [[round(p[0], 6), round(p[1], 6)] for p in cyc],
>>>>>>> theirs
        "side_lengths": [round(s, 6) for s in sides],
        "mean_side": mean_side,
        "side_stddev": side_dev,
        "diagonal_13": diag1,
        "diagonal_24": diag2,
<<<<<<< ours
=======
        "diagonal_ratio": diagonal_ratio,
>>>>>>> theirs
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


<<<<<<< ours
=======
def line_intersection(p1: Point, p2: Point, p3: Point, p4: Point) -> Optional[Point]:
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-12:
        return None
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
    return (px, py)


>>>>>>> theirs
def polygon_incenter(vertices: Sequence[Point]) -> Tuple[Point, float]:
    if len(vertices) != 4:
        raise VerificationError("Incenter currently supports quadrilateral diamond vertices")

<<<<<<< ours
    p1, p2, p3, p4 = vertices
    # Use intersection of diagonals as center estimate for rhombus-like diamond.
    a1 = (p1[0] + p3[0]) / 2.0
    a2 = (p1[1] + p3[1]) / 2.0
    b1 = (p2[0] + p4[0]) / 2.0
    b2 = (p2[1] + p4[1]) / 2.0
    center = ((a1 + b1) / 2.0, (a2 + b2) / 2.0)

    dists = [line_distance(center, vertices[i], vertices[(i + 1) % 4]) for i in range(4)]
    return center, math.sqrt(sum((d - (sum(dists) / 4.0)) ** 2 for d in dists) / 4.0)
=======
    cyc = order_vertices_clockwise(vertices)
    c1 = ((cyc[0][0] + cyc[2][0]) / 2.0, (cyc[0][1] + cyc[2][1]) / 2.0)
    c2 = ((cyc[1][0] + cyc[3][0]) / 2.0, (cyc[1][1] + cyc[3][1]) / 2.0)
    center = ((c1[0] + c2[0]) / 2.0, (c1[1] + c2[1]) / 2.0)

    dists = [line_distance(center, cyc[i], cyc[(i + 1) % 4]) for i in range(4)]
    avg = sum(dists) / 4.0
    spread = math.sqrt(sum((d - avg) ** 2 for d in dists) / 4.0)
    return center, spread
>>>>>>> theirs


def pythagorean_invariants(scale_k: float = 1.0) -> Dict[str, float]:
    return {
        "a": 3.0 * scale_k,
        "b": 4.0 * scale_k,
        "c": 5.0 * scale_k,
        "altitude_to_hypotenuse": 2.4 * scale_k,
        "inradius": 1.0 * scale_k,
        "circumradius": 2.5 * scale_k,
    }


<<<<<<< ours
def restart_condition(points: Dict[str, Point], canvas: Canvas, angle_data: Dict[str, object], symmetry_data: Dict[str, object], tol: float = 1.0) -> Dict[str, object]:
    observed_center = points.get("O", canvas.center)
    center_locked = distance(observed_center, canvas.center) <= tol

    axis_errors = symmetry_data["axis_mean_error"]
    axis_locked = any(err <= tol for err in axis_errors.values()) if axis_errors else False

    angle_snapped = angle_data["within_tolerance_ratio"] >= 0.75

    return {
=======
def chord_arc_bridge(radius: float, theta_deg: float) -> Dict[str, float]:
    theta_rad = math.radians(theta_deg)
    chord = 2.0 * radius * math.sin(theta_rad / 2.0)
    arc = radius * theta_rad
    return {
        "radius": radius,
        "theta_deg": theta_deg,
        "theta_rad": theta_rad,
        "chord": chord,
        "arc": arc,
        "arc_minus_chord": arc - chord,
        "chord_over_arc": (chord / arc) if arc > 1e-12 else 0.0,
    }


def infer_right_triangle(points: Dict[str, Point], labels: Sequence[str]) -> Dict[str, Any]:
    if len(labels) != 3:
        raise VerificationError("Triangle diagnostic requires exactly 3 point labels")
    a, b, c = [points[label] for label in labels]
    va = sub(b, a), sub(c, a)
    vb = sub(a, b), sub(c, b)
    vc = sub(a, c), sub(b, c)
    candidates = [(labels[0], abs(dot(*va))), (labels[1], abs(dot(*vb))), (labels[2], abs(dot(*vc)))]
    right_vertex, orthogonality_residual = min(candidates, key=lambda item: item[1])

    dists = {
        (labels[0], labels[1]): distance(a, b),
        (labels[1], labels[2]): distance(b, c),
        (labels[0], labels[2]): distance(a, c),
    }
    hypotenuse = max(dists, key=dists.get)
    return {
        "labels": list(labels),
        "right_vertex": right_vertex,
        "orthogonality_residual": orthogonality_residual,
        "hypotenuse": list(hypotenuse),
        "edge_lengths": {f"{k[0]}-{k[1]}": v for k, v in dists.items()},
    }


def fold_event_diagnostics(points: Dict[str, Point], canvas_center: Point, diagnostics: Dict[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}

    arc_block = diagnostics.get("arc_bridge")
    if isinstance(arc_block, dict) and "radius" in arc_block and "theta_deg" in arc_block:
        out["arc_bridge"] = chord_arc_bridge(float(arc_block["radius"]), float(arc_block["theta_deg"]))

    tri_block = diagnostics.get("triangle_fold")
    if isinstance(tri_block, dict) and "triangle" in tri_block:
        labels = [str(x) for x in tri_block["triangle"]]
        tri = infer_right_triangle(points, labels)
        right_vertex = points[tri["right_vertex"]]

        hyp_a_label, hyp_b_label = tri["hypotenuse"]
        hyp_a = points[hyp_a_label]
        hyp_b = points[hyp_b_label]
        hyp_vec = sub(hyp_b, hyp_a)
        normal_dir = (-hyp_vec[1], hyp_vec[0])

        bisector_deg = float(tri_block.get("bisector_deg", 45.0))
        bisector_origin_label = str(tri_block.get("bisector_origin", "O"))
        bisector_origin = points.get(bisector_origin_label, canvas_center)
        bisector_dir = (math.cos(math.radians(bisector_deg)), math.sin(math.radians(bisector_deg)))

        normal_line_b = (right_vertex[0] + normal_dir[0], right_vertex[1] + normal_dir[1])
        bisector_line_b = (bisector_origin[0] + bisector_dir[0], bisector_origin[1] + bisector_dir[1])

        intersection = line_intersection(right_vertex, normal_line_b, bisector_origin, bisector_line_b)

        tri_out: Dict[str, Any] = {"triangle_inference": tri, "bisector_deg": bisector_deg, "bisector_origin": [bisector_origin[0], bisector_origin[1]]}
        if intersection is None:
            tri_out["normal_bisector_intersection"] = None
        else:
            altitude = line_distance(right_vertex, hyp_a, hyp_b)
            leg_lengths = sorted(
                [v for k, v in tri["edge_lengths"].items() if tri["right_vertex"] in k],
            )
            scale_k = leg_lengths[0] / 3.0 if leg_lengths and leg_lengths[0] > 1e-12 else 0.0
            expected_alt = 2.4 * scale_k
            tri_out["normal_bisector_intersection"] = [intersection[0], intersection[1]]
            tri_out["altitude_to_hypotenuse"] = altitude
            tri_out["expected_altitude_3_4_5_scaled"] = expected_alt
            tri_out["altitude_error"] = abs(altitude - expected_alt)
        out["triangle_fold"] = tri_out

    return out


def restart_condition(
    points: Dict[str, Point],
    center_name: str,
    canvas: Canvas,
    angle_data: Dict[str, object],
    symmetry_data: Dict[str, object],
    thresholds: Thresholds,
) -> Dict[str, object]:
    observed_center = points.get(center_name, canvas.center)
    center_locked = distance(observed_center, canvas.center) <= thresholds.center_lock_tol

    axis_errors: Dict[str, float] = symmetry_data["axis_mean_error"]
    axis_locked = any(err <= thresholds.axis_lock_tol for err in axis_errors.values()) if axis_errors else False

    angle_snapped = angle_data["within_tolerance_ratio"] >= thresholds.angle_snap_ratio_min

    return {
        "thresholds": {
            "center_lock_tol": thresholds.center_lock_tol,
            "axis_lock_tol": thresholds.axis_lock_tol,
            "angle_snap_ratio_min": thresholds.angle_snap_ratio_min,
        },
>>>>>>> theirs
        "center_locked": center_locked,
        "axis_locked": axis_locked,
        "angle_snapped": angle_snapped,
        "restart": bool(center_locked and axis_locked and angle_snapped),
    }


<<<<<<< ours
def build_report(canvas: Canvas, points: Dict[str, Point], lattice: Lattice, axes: List[str], center_name: str) -> Dict[str, object]:
    center = points.get(center_name, canvas.center)
    angles = segment_angles(points)
=======
def build_report(
    canvas: Canvas,
    points: Dict[str, Point],
    lattice: Lattice,
    axes: List[str],
    center_name: str,
    thresholds: Thresholds,
    segments_declared: List[Segment],
    diagnostics_cfg: Dict[str, Any],
) -> Dict[str, object]:
    center = points.get(center_name, canvas.center)
    segments = build_segments(points, segments_declared)
    angles = segment_angles(points, segments)
>>>>>>> theirs
    angle_data = angle_clustering(angles, lattice)
    symmetry_data = symmetry_error(points, center, axes)

    diamond_vertices = [points[k] for k in ("D1", "D2", "D3", "D4") if k in points]
<<<<<<< ours
    diamond_data = fit_diamond(diamond_vertices) if len(diamond_vertices) == 4 else {"status": "missing D1..D4"}

    tangency = {"status": "skipped"}
    if len(diamond_vertices) == 4:
=======
    if len(diamond_vertices) == 4:
        diamond_data = fit_diamond(diamond_vertices)
>>>>>>> theirs
        incenter, spread = polygon_incenter(diamond_vertices)
        tangency = {
            "incenter": [round(incenter[0], 6), round(incenter[1], 6)],
            "distance_to_sides_stddev": spread,
<<<<<<< ours
            "tangent_consistent": spread <= 0.5,
        }

    restart = restart_condition(points, canvas, angle_data, symmetry_data)

    return {
        "canvas": {"W": canvas.width, "H": canvas.height, "center": [canvas.center[0], canvas.center[1]]},
        "inputs": {"point_count": len(points), "axes": axes, "center_name": center_name},
=======
            "threshold": thresholds.tangency_stddev_max,
            "tangent_consistent": spread <= thresholds.tangency_stddev_max,
        }
    else:
        diamond_data = {"status": "missing D1..D4"}
        tangency = {"status": "skipped"}

    restart = restart_condition(points, center_name, canvas, angle_data, symmetry_data, thresholds)
    diagnostics = fold_event_diagnostics(points, canvas.center, diagnostics_cfg)

    return {
        "canvas": {"W": canvas.width, "H": canvas.height, "center": [canvas.center[0], canvas.center[1]]},
        "inputs": {
            "point_count": len(points),
            "segment_count": len(segments),
            "axes": axes,
            "center_name": center_name,
            "thresholds": thresholds.__dict__,
        },
>>>>>>> theirs
        "diamond_fit": diamond_data,
        "tangency_test": tangency,
        "angle_clustering": angle_data,
        "symmetry": symmetry_data,
        "restart_condition": restart,
<<<<<<< ours
=======
        "fold_event_diagnostics": diagnostics,
>>>>>>> theirs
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
<<<<<<< ours
=======
    diagnostics = report.get("fold_event_diagnostics", {})
>>>>>>> theirs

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
<<<<<<< ours
        f"- Mode: `{angle['mode']}` ({angle['step_deg']} deg)",
        f"- In tolerance: {angle['within_tolerance_count']} / {angle['total_angles']} ({angle['within_tolerance_ratio']:.2%})",
=======
        f"- Mode: `{angle['mode']}` ({angle['step_deg']}°)",
        f"- In tolerance: {angle['within_tolerance_count']} / {angle['total_angles']} ({angle['within_tolerance_ratio']:.2%})",
        f"- Dominant snap buckets: {angle['dominant_snap_buckets']}",
>>>>>>> theirs
        "",
        "## Symmetry error",
        f"- Center mean error: {symmetry['center_mean_error']:.6f}",
        f"- Axis mean error: {symmetry['axis_mean_error']}",
        "",
        "## Diamond fit",
        f"- Data: {diamond}",
<<<<<<< ours
=======
        "",
        "## Diagnostics",
        f"- Data: {diagnostics if diagnostics else 'none'}",
>>>>>>> theirs
    ]
    path.write_text("\n".join(lines) + "\n")


<<<<<<< ours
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
=======
def main() -> int:
    args = parse_args()
    try:
        canvas, points, lattice, axes, center_name, thresholds, segments, diagnostics_cfg = load_input(Path(args.input_path))
        report = build_report(canvas, points, lattice, axes, center_name, thresholds, segments, diagnostics_cfg)

        out_path = Path(args.output_path)
        out_path.write_text(json.dumps(report, indent=2) + "\n")
        write_markdown(report, Path(args.markdown_path))
        return 0
    except VerificationError as err:
        print(f"verification error: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
>>>>>>> theirs
