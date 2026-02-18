export type Real = number;
export type IndexBase = 0 | 1;

/** Core constants */
export const JL: Real = Math.PI; // John Law
export const SIGMA_1: Real = 122.5; // σ₁

/** Shell index domain (as specified) */
export type ShellN = 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 16 | 64;

/** Canonical "accessory" buckets (strict grouping) */
export type Accessory =
  | "CORE_CONSTANTS"
  | "SIGMA1_SCALING"
  | "SHELLS_S_INDEX"
  | "GREEN_ZONE_GZ"
  | "SNAP_LOCK_SL"
  | "PRECISION_ALIGNMENT_PA"
  | "VERM45_VARR45"
  | "M45_PROJECTION"
  | "FIO_421X4"
  | "GFV_GFH"
  | "HEAT_H1"
  | "TWIN_AXIS_CA"
  | "DTP_DOCKING"
  | "TN_THUMBNAIL"
  | "CSCL_SHARD"
  | "DUST_CONTINUITY"
  | "MASTER_IDENTITY";

/** Vectors / tuples */
export type GFV = readonly [Real, Real, Real, Real]; // ⟨d₁,d₂,d₃,d₄⟩
export type Trajectory = readonly [theta: Real, r: Real, shell: ShellN]; // (θ,r,Sₙ)

/** Law thresholds */
export type Thresholds = {
  eps_n: Partial<Record<ShellN, Real>>; // εₙ
  kappa_n: Partial<Record<ShellN, Real>>; // κₙ
  tau: Real; // τ
};

/** Experimental only: reverse-radius side test config (law-preserving default via index_base=1) */
export type ReverseRadiusConfig = {
  alpha: Real;
  r_min: Real;
  index_base?: IndexBase;
};
