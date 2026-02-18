import {
  dock_condition,
  green_zone,
  precision_alignment,
  reverse_radius,
  shell_distortion,
  shell_lane_index,
  snap_lock,
} from "./equations.js";
import { IndexBase, Real, ReverseRadiusConfig, ShellN, Thresholds } from "./terms.js";

export type BreakdownLabel =
  | "snap_zone_intersection"
  | "radius_contraction_drift"
  | "precision_loss"
  | "index_bridge_test"
  | "stable_bridge";

export type ProbeInput = {
  case_id: string;
  R: Real;
  shell: ShellN;
  theta: Real;
  magnitude: Real;
  thresholds: Thresholds;
  reverse?: ReverseRadiusConfig;
  index_base?: IndexBase;
};

export type ProbeMetrics = {
  R: Real;
  deltaS: Real;
  GZ: boolean;
  SL: boolean;
  PA: boolean;
  Dock: boolean;
  lane_index: number;
};

export type ProbeResult = {
  case_id: string;
  shell: ShellN;
  magnitude: Real;
  baseline: ProbeMetrics;
  reverse: ProbeMetrics;
  breakdown: BreakdownLabel;
  bridge_hint: string;
};

function evaluate_metrics(
  R: Real,
  shell: ShellN,
  theta: Real,
  thresholds: Thresholds,
  index_base: IndexBase
): ProbeMetrics {
  const traj: readonly [Real, Real, ShellN] = [theta, R, shell];
  return {
    R,
    deltaS: shell_distortion(shell, R),
    GZ: green_zone(shell, R, thresholds),
    SL: snap_lock(shell, R, thresholds),
    PA: precision_alignment(shell, R),
    Dock: dock_condition(traj, R, thresholds),
    lane_index: shell_lane_index(shell, index_base),
  };
}

function classify_breakdown(
  baseline: ProbeMetrics,
  reverse: ProbeMetrics,
  index_base: IndexBase
): BreakdownLabel {
  if (!baseline.SL && reverse.SL) return "snap_zone_intersection";
  if (reverse.deltaS > baseline.deltaS && !reverse.GZ) return "radius_contraction_drift";
  if (baseline.PA && !reverse.PA) return "precision_loss";
  if (index_base === 0) return "index_bridge_test";
  return "stable_bridge";
}

function bridge_hint(label: BreakdownLabel): string {
  if (label === "snap_zone_intersection") return "reduce alpha or reduce |v| before shell docking";
  if (label === "radius_contraction_drift") return "raise r_min and apply staged retrojection";
  if (label === "precision_loss") return "switch to PA recovery lane and tighten epsilon";
  if (label === "index_bridge_test") return "compare zero-start and one-start lane trace for drift";
  return "retain lane and continue deterministic replay";
}

export function probe_case(input: ProbeInput): ProbeResult {
  const reverse_cfg: ReverseRadiusConfig = input.reverse ?? {
    alpha: 0.25,
    r_min: Math.max(0.25, input.R * 0.2),
    index_base: 1,
  };
  const baseline_index = input.index_base ?? 1;
  const reverse_index = reverse_cfg.index_base ?? baseline_index;

  const baseline = evaluate_metrics(input.R, input.shell, input.theta, input.thresholds, baseline_index);
  const r_rev = reverse_radius(input.R, input.magnitude, reverse_cfg.alpha, reverse_cfg.r_min);
  const reverse = evaluate_metrics(r_rev, input.shell, input.theta, input.thresholds, reverse_index);

  const breakdown = classify_breakdown(baseline, reverse, reverse_index);
  return {
    case_id: input.case_id,
    shell: input.shell,
    magnitude: input.magnitude,
    baseline,
    reverse,
    breakdown,
    bridge_hint: bridge_hint(breakdown),
  };
}

export function build_default_probe_series(thresholds: Thresholds): ProbeInput[] {
  const shells: readonly ShellN[] = [4, 8, 16, 64];
  const magnitudes: readonly Real[] = [0.0, 0.25, 0.5, 0.75, 1.0];
  const out: ProbeInput[] = [];
  for (const shell of shells) {
    for (const magnitude of magnitudes) {
      out.push({
        case_id: `S${shell}_M${magnitude.toFixed(2)}`,
        R: Math.PI,
        shell,
        theta: 0.0,
        magnitude,
        thresholds,
        reverse: {
          alpha: 0.30,
          r_min: Math.PI / 4,
          index_base: 1,
        },
        index_base: 1,
      });
    }
  }
  // Side test: same shell, alternate lane indexing base.
  out.push({
    case_id: "S8_zero_start_side_test",
    R: Math.PI,
    shell: 8,
    theta: 0.0,
    magnitude: 0.5,
    thresholds,
    reverse: {
      alpha: 0.30,
      r_min: Math.PI / 4,
      index_base: 0,
    },
    index_base: 1,
  });
  return out;
}
