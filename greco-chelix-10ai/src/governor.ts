import { Real, ShellN, Thresholds, GFV, Trajectory } from "./terms.js";
import { green_zone, snap_lock, precision_alignment, heat_H1, dock_condition } from "./equations.js";

export type Verdict = "COMMIT" | "SNAP" | "DAMP" | "RELOOP" | "REJECT";

export type Observation = {
  R: Real;
  shell: ShellN;
  shells_for_heat: readonly ShellN[];
  traj: Trajectory;
  gfv: GFV;
};

export type Decision = {
  verdict: Verdict;
  reasons: string[];
  metrics: {
    H1: Real;
    GZ: boolean;
    SL: boolean;
    PA: boolean;
    Dock: boolean;
  };
};

export function decide(obs: Observation, th: Thresholds): Decision {
  const reasons: string[] = [];

  const GZ = green_zone(obs.shell, obs.R, th);
  const SL = snap_lock(obs.shell, obs.R, th);
  const PA = precision_alignment(obs.shell, obs.R);
  const H1 = heat_H1(obs.shells_for_heat, obs.R);
  const Dock = dock_condition(obs.traj, obs.R, th);

  if (SL) reasons.push("SL true (ΔSₙ > εₙ ∧ ΔSₙ ≤ κₙ)");
  if (GZ) reasons.push("GZ true (ΔSₙ ≤ εₙ)");
  if (PA) reasons.push("PA true (ΔSₙ ≤ 0.125·JL)");
  if (Dock) reasons.push("Dock true ({GZ∨PA} ∧ ¬SL)");

  // Deterministic ordering (tight + minimal; adjust later)
  if (SL) return { verdict: "SNAP", reasons, metrics: { H1, GZ, SL, PA, Dock } };
  if (Dock && (GZ || PA)) return { verdict: "COMMIT", reasons, metrics: { H1, GZ, SL, PA, Dock } };

  // fallback lanes (placeholders for future “damp mask” + “reloop plan” expansions)
  if (H1 > 0) {
    return {
      verdict: "DAMP",
      reasons: [...reasons, "H₁ > 0 => damp toward stability"],
      metrics: { H1, GZ, SL, PA, Dock },
    };
  }
  return { verdict: "REJECT", reasons: [...reasons, "No acceptance condition met"], metrics: { H1, GZ, SL, PA, Dock } };
}
