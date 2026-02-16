import { build_default_probe_series, probe_case } from "../src/failure_probe.js";
import { Thresholds } from "../src/terms.js";

const th: Thresholds = {
  eps_n: {
    3: 0.01,
    4: 0.01,
    5: 0.01,
    6: 0.01,
    7: 0.01,
    8: 0.01,
    9: 0.01,
    10: 0.01,
    16: 0.01,
    64: 0.01,
  },
  kappa_n: {
    3: 0.05,
    4: 0.05,
    5: 0.05,
    6: 0.05,
    7: 0.05,
    8: 0.05,
    9: 0.05,
    10: 0.05,
    16: 0.05,
    64: 0.05,
  },
  tau: 1e-6,
};

const cases = build_default_probe_series(th);
const results = cases.map(probe_case);

for (const r of results) {
  console.log(
    [
      r.case_id,
      `break=${r.breakdown}`,
      `dS0=${r.baseline.deltaS.toFixed(6)}`,
      `dS1=${r.reverse.deltaS.toFixed(6)}`,
      `lane0=${r.baseline.lane_index}`,
      `lane1=${r.reverse.lane_index}`,
      `hint=${r.bridge_hint}`,
    ].join(" | ")
  );
}
