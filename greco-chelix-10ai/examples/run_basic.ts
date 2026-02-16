import { decide } from "../src/governor.js";
import { Thresholds } from "../src/terms.js";

const th: Thresholds = {
  eps_n: { 3: 0.01, 4: 0.01, 5: 0.01, 6: 0.01, 8: 0.01, 10: 0.01, 16: 0.01, 64: 0.01 },
  kappa_n: { 3: 0.05, 4: 0.05, 5: 0.05, 6: 0.05, 8: 0.05, 10: 0.05, 16: 0.05, 64: 0.05 },
  tau: 1e-6,
};

const obs = {
  R: 3.141592653589793,
  shell: 8 as const,
  shells_for_heat: [3, 4, 5, 6, 8, 10, 16, 64] as const,
  traj: [0.0, 1.0, 8] as const,
  gfv: [1, 2, 3, 4] as const,
};

console.log(JSON.stringify(decide(obs, th), null, 2));
