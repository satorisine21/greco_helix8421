import { JL, SIGMA_1, Real, ShellN, GFV, Trajectory, Thresholds, IndexBase } from "./terms.js";

/** Rₙ = n · JL */
export function radius_n(n: Real): Real {
  return n * JL;
}

/** Reverse-radius side model: R_rev = max(R - alpha*|v|, r_min). */
export function reverse_radius(R: Real, magnitude: Real, alpha: Real, r_min: Real): Real {
  return Math.max(R - alpha * Math.abs(magnitude), r_min);
}

/** Cₙ = 2πRₙ */
export function circumference(r: Real): Real {
  return 2 * Math.PI * r;
}

/** U = Cₙ / 64 */
export function unit_normalization(c: Real): Real {
  return c / 64;
}

/** Rσ = R · (σ₁ / 100) */
export function scaled_radius(R: Real): Real {
  return R * (SIGMA_1 / 100);
}

/** Cσ = 2πRσ */
export function scaled_circumference(R: Real): Real {
  return circumference(scaled_radius(R));
}

/** Pₙ = n · sin(π / n) · R */
export function perimeter_approx(n: ShellN, R: Real): Real {
  return n * Math.sin(Math.PI / n) * R;
}

/** ΔSₙ = |Pₙ − C|  (C is circumference at R) */
export function shell_distortion(n: ShellN, R: Real): Real {
  const Pn = perimeter_approx(n, R);
  const C = circumference(R);
  return Math.abs(Pn - C);
}

/** Experimental index mapping helper; canonical is base=1. */
export function shell_lane_index(shell: ShellN, index_base: IndexBase = 1): number {
  const canonical: readonly ShellN[] = [3, 4, 5, 6, 7, 8, 9, 10, 16, 64];
  const pos = canonical.indexOf(shell);
  if (pos < 0) return -1;
  return index_base === 0 ? pos : pos + 1;
}

/** GZₙ = ΔSₙ ≤ εₙ */
export function green_zone(n: ShellN, R: Real, th: Thresholds): boolean {
  const dS = shell_distortion(n, R);
  const eps = th.eps_n[n];
  if (eps === undefined) return false;
  return dS <= eps;
}

/** SLₙ = ΔSₙ > εₙ ∧ ΔSₙ ≤ κₙ */
export function snap_lock(n: ShellN, R: Real, th: Thresholds): boolean {
  const dS = shell_distortion(n, R);
  const eps = th.eps_n[n];
  const kap = th.kappa_n[n];
  if (eps === undefined || kap === undefined) return false;
  return dS > eps && dS <= kap;
}

/** PAₙ = ΔSₙ ≤ 0.125 · JL */
export function precision_alignment(n: ShellN, R: Real): boolean {
  const dS = shell_distortion(n, R);
  return dS <= 0.125 * JL;
}

/** Heat: H₁ = Σ ΔSₙ / n  (over a supplied shell set) */
export function heat_H1(shells: readonly ShellN[], R: Real): Real {
  let sum = 0;
  for (const n of shells) sum += shell_distortion(n, R) / n;
  return sum;
}

/** Dock ⇔ { GZ ∨ PA } ∧ ¬SL */
export function dock_condition(
  traj: Trajectory,
  R: Real,
  th: Thresholds
): boolean {
  const [, , n] = traj;
  const GZ = green_zone(n, R, th);
  const PA = precision_alignment(n, R);
  const SL = snap_lock(n, R, th);
  return (GZ || PA) && !SL;
}

/** TN = GFH mod 2¹⁶  (GFH represented as bigint) */
export function thumbnail_reduce(gfh: bigint): number {
  return Number(gfh & BigInt(0xffff));
}

/** Helper: canonical GFH preimage serialization (placeholder; hash function supplied by adapter) */
export function gfh_preimage(gfv: GFV, shell: ShellN): string {
  return `GFV=${gfv.join(",")}|S=${shell}|JL=${JL}`;
}
