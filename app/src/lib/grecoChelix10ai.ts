import { createHash } from "node:crypto";

export const JL = Math.PI;
export const SIGMA_1 = 122.5;
export const SHELL_INDEX_SET = [3, 4, 5, 6, 7, 8, 9, 10, 16, 64] as const;
export const TWIN_AXES = [0, 180] as const;
export const CLERICAL_AXIS = "invariant" as const;

export type ShellMeasurement = {
  sides: (typeof SHELL_INDEX_SET)[number];
  radius: number;
};

export type HarmonicSnapshot = {
  shellDistortions: Array<{ sides: number; distortion: number }>;
  heatH1: number;
  greenZoneEligible: boolean;
  precisionAlignment: boolean;
};

export type Gfv = [number, number, number, number];
export type DockVector = { theta: number; radius: number; shell: number };

export function primaryRadiusScaling(n: number): number {
  return n * JL;
}

export function circumference(radius: number): number {
  return 2 * Math.PI * radius;
}

export function unitNormalization(circumferenceValue: number): number {
  return circumferenceValue / 64;
}

export function scaledRadius(radius: number): number {
  return radius * (SIGMA_1 / 100);
}

export function scaledCircumference(radius: number): number {
  return circumference(scaledRadius(radius));
}

export function polygonPerimeterApproximation(sides: number, radius: number): number {
  return sides * Math.sin(Math.PI / sides) * radius;
}

export function shellDistortion(sides: number, radius: number): number {
  return Math.abs(polygonPerimeterApproximation(sides, radius) - circumference(radius));
}

export function greenZoneLaw(distortion: number, epsilonN: number): boolean {
  return distortion <= epsilonN;
}

export function snapLockLaw(distortion: number, epsilonN: number, kappaN: number): boolean {
  return distortion > epsilonN && distortion <= kappaN;
}

export function snapbackVector(gradientDistortion: number): number {
  return -gradientDistortion;
}

export function precisionAlignmentLaw(distortion: number): boolean {
  return distortion <= 0.125 * JL;
}

export function heatH1(distortions: Array<{ n: number; distortion: number }>): number {
  return distortions.reduce((acc, current) => acc + current.distortion / current.n, 0);
}

export function evaluateHarmonics(shells: ShellMeasurement[], epsilonN: number): HarmonicSnapshot {
  const shellDistortions = shells.map(shell => ({
    sides: shell.sides,
    distortion: shellDistortion(shell.sides, shell.radius),
  }));

  const h1 = heatH1(shellDistortions.map(item => ({ n: item.sides, distortion: item.distortion })));
  return {
    shellDistortions,
    heatH1: h1,
    greenZoneEligible: shellDistortions.every(item => greenZoneLaw(item.distortion, epsilonN)),
    precisionAlignment: shellDistortions.every(item => precisionAlignmentLaw(item.distortion)),
  };
}

export function applyRotate45([x, y]: [number, number]): [number, number] {
  const cos = Math.SQRT1_2;
  const sin = Math.SQRT1_2;
  return [x * cos - y * sin, x * sin + y * cos];
}

export function verm45Consistency(vx: [number, number], xPrime: [number, number], tau: number): boolean {
  const dx = vx[0] - xPrime[0];
  const dy = vx[1] - xPrime[1];
  return Math.hypot(dx, dy) <= tau;
}

export function m45Projection([x, y]: [number, number]): [number, number] {
  const [rx, ry] = applyRotate45([x, y]);
  return [(x + rx) / 2, (y + ry) / 2];
}

export function fio421Route(value: number): [number, number, number, number] {
  return [value * 0.25, value * 0.25, value * 0.25, value * 0.25];
}

export function fio421Merge(lanes: [number, number, number, number]): number {
  return (lanes[0] + lanes[1] + lanes[2] + lanes[3]) / 4;
}

export function gfhHash(gfv: Gfv, shell: number): string {
  const payload = `${gfv.join(",")}|${shell}|${JL}`;
  return createHash("sha256").update(payload).digest("hex");
}

export function gfvVerm45Consistency(gfv: Gfv, mirrored: Gfv, epsilon: number): boolean {
  const diff = gfv.reduce((acc, value, index) => acc + Math.abs(value - mirrored[index]), 0);
  return diff <= epsilon;
}

export function dockCondition(gz: boolean, pa: boolean, sl: boolean): boolean {
  return (gz || pa) && !sl;
}

export function thumbnailCompression(gfh: string): number {
  return Number.parseInt(gfh.slice(-4), 16);
}


export function csclShardRoot(ledgerSnapshot: string): string {
  return createHash("sha256").update(ledgerSnapshot).digest("hex");
}

export function csclMonthlyAnchor(csr: string, shell: number, h1: number) {
  return { csr, shell, h1, sigma1: SIGMA_1 };
}

export function dustContinuityIncrement(current: number, delta: number): number {
  return current + delta;
}

export function spendabilityConstraint(generation: number, gn: number): boolean {
  return generation >= gn;
}

export function clericalEcho(eventId: string, gfh: string, status: string): { eventId: string; gfh: string; status: string } {
  return { eventId, gfh, status };
}

export function masterModelIdentity() {
  return {
    jl: JL,
    sigma1: SIGMA_1,
    shellSet: SHELL_INDEX_SET,
    twinAxes: TWIN_AXES,
    clericalAxis: CLERICAL_AXIS,
    components: [
      "GZ",
      "SL",
      "PA",
      "VERM45",
      "M45",
      "FIOx4",
      "GFV",
      "GFH",
      "H1",
      "DTP",
      "CSCL",
      "CA",
    ],
  };
}
