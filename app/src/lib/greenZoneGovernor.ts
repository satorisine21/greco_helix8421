export type Verdict = "COMMIT" | "SNAP" | "DAMP" | "RELOOP" | "REJECT";

export type ProposalKind =
  | "state_update"
  | "action"
  | "scan_switch"
  | "map_relocalize";

export type SeamRuleType = "rotate" | "rotate_mirror";
export type ReloopMode = "BFS" | "DFS" | "POST";

export type RFA = {
  shell: number;
  level: number;
  horn: 0 | 1 | 2 | 3;
  wedgeMask: number;
  angle?: number;
  orientation: 1 | -1;
  locks: string[];
};

export type Proposal<TPayload = unknown> = {
  kind: ProposalKind;
  fromRfa: RFA;
  toRfaPred: RFA;
  payload: TPayload;
  confidence?: number;
  timestamp?: number;
  seamRule?: SeamRule;
};

export type Metrics = {
  seamErrorE: number;
  heatH1: number;
  lockViolations: number;
  overlapRatio: number;
  latencyMs?: number;
  driftScore?: number;
  wedgeErrors?: number[];
};

export type Observation = {
  toRfaObs: RFA;
  metrics: Metrics;
};

export type SeamRule = {
  type: SeamRuleType;
  deltaWedges: number;
};

export type ReloopPlan = {
  mode: ReloopMode;
  steps: number;
  focusWedges: number;
};

export type Decision = {
  verdict: Verdict;
  commitRfa?: RFA;
  snapTargetRfa?: RFA;
  dampMask?: number;
  reloopPlan?: ReloopPlan;
  reasons: string[];
};

export type Params = {
  epsE: number;
  kappaE: number;
  hMax: number;
  vMax: number;
  oMax: number;
  wedgeCount?: 16 | 32;
  heatSnapShellDropThreshold?: number;
  rejectOnLockViolation?: boolean;
};

const DEFAULT_RELOOP_STEPS = 2;

export function greenZoneGovern<TPayload>(
  proposal: Proposal<TPayload>,
  observation: Observation,
  params: Params,
): Decision {
  const { metrics } = observation;
  const reasons: string[] = [];

  if (metrics.lockViolations > params.vMax) {
    reasons.push("lock_violation_gate");
    return params.rejectOnLockViolation
      ? { verdict: "REJECT", reasons }
      : { verdict: "SNAP", snapTargetRfa: parent(proposal.fromRfa, params), reasons };
  }

  if (metrics.heatH1 > params.hMax) {
    reasons.push("heat_gate");

    if (hasLocalizedWedgeInstability(metrics)) {
      return {
        verdict: "RELOOP",
        reloopPlan: makeReloopPlan("BFS", computeDampMask(metrics), DEFAULT_RELOOP_STEPS),
        reasons,
      };
    }

    return {
      verdict: "SNAP",
      snapTargetRfa: parent(proposal.fromRfa, params),
      reasons,
    };
  }

  if (metrics.overlapRatio > params.oMax) {
    reasons.push("overlap_gate");
    if (hasLocalizedWedgeInstability(metrics)) {
      return { verdict: "DAMP", dampMask: computeDampMask(metrics), reasons };
    }

    return {
      verdict: "RELOOP",
      reloopPlan: makeReloopPlan(
        "POST",
        proposal.fromRfa.wedgeMask,
        DEFAULT_RELOOP_STEPS,
      ),
      reasons,
    };
  }

  if (metrics.seamErrorE <= params.epsE) {
    reasons.push("seam_legitimate");
    return {
      verdict: "COMMIT",
      commitRfa: observation.toRfaObs,
      reasons,
    };
  }

  if (metrics.seamErrorE <= params.kappaE) {
    reasons.push("seam_snap_band");
    if (hasLocalizedWedgeInstability(metrics)) {
      return {
        verdict: "DAMP",
        dampMask: computeDampMask(metrics),
        reasons,
      };
    }

    return {
      verdict: "SNAP",
      snapTargetRfa: parent(proposal.fromRfa, params),
      reasons,
    };
  }

  reasons.push("seam_reject_band");
  return { verdict: "REJECT", reasons };
}

export function parent(rfa: RFA, params: Pick<Params, "wedgeCount" | "heatSnapShellDropThreshold">): RFA {
  const wedgeCount = params.wedgeCount ?? 16;
  const groupSize = wedgeCount === 32 ? 4 : 2;
  const collapseMask = collapseToSupergroup(rfa.wedgeMask, groupSize, wedgeCount);

  return {
    ...rfa,
    level: Math.max(0, rfa.level - 1),
    wedgeMask: collapseMask,
    shell:
      params.heatSnapShellDropThreshold !== undefined &&
      params.heatSnapShellDropThreshold > 0
        ? Math.max(1, rfa.shell - 1)
        : rfa.shell,
  };
}

export function computeDampMask(metrics: Pick<Metrics, "wedgeErrors">): number {
  const wedgeErrors = metrics.wedgeErrors;
  if (!wedgeErrors || wedgeErrors.length === 0) {
    return 0;
  }

  const max = Math.max(...wedgeErrors);
  const cutoff = max * 0.6;

  return wedgeErrors.reduce((mask, value, index) => {
    if (value >= cutoff) {
      return mask | (1 << index);
    }

    return mask;
  }, 0);
}

export function makeReloopPlan(
  mode: ReloopMode,
  focusWedges: number,
  steps: number,
): ReloopPlan {
  return {
    mode,
    focusWedges,
    steps: Math.max(1, steps),
  };
}

export function applySeamRule16(wedgeIndex: number, horn: number, orientation: 1 | -1, rule: SeamRuleType): {
  wedgeIndex: number;
  horn: number;
  orientation: 1 | -1;
} {
  if (rule === "rotate") {
    return {
      wedgeIndex: mod(wedgeIndex + 4, 16),
      horn: mod(horn + 1, 4),
      orientation,
    };
  }

  return {
    wedgeIndex: mod(12 - wedgeIndex, 16),
    horn: mod(horn + 1, 4),
    orientation: orientation === 1 ? -1 : 1,
  };
}

function hasLocalizedWedgeInstability(metrics: Pick<Metrics, "wedgeErrors">): boolean {
  return Boolean(metrics.wedgeErrors && metrics.wedgeErrors.length > 0);
}

function collapseToSupergroup(mask: number, groupSize: number, wedgeCount: number): number {
  let collapsedMask = 0;

  for (let index = 0; index < wedgeCount; index += 1) {
    if ((mask & (1 << index)) === 0) {
      continue;
    }

    const groupStart = Math.floor(index / groupSize) * groupSize;
    for (let g = 0; g < groupSize; g += 1) {
      collapsedMask |= 1 << (groupStart + g);
    }
  }

  return collapsedMask;
}

function mod(value: number, divisor: number): number {
  return ((value % divisor) + divisor) % divisor;
}
