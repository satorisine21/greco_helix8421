# Green Zone Governor Interface v0.1

This document defines a buildable governor interface for deterministic legitimacy gating. The governor **does not** replace the model/controller; it evaluates proposals and returns policy actions.

## Decision contract

For each proposal, Green Zone emits one verdict:

- `COMMIT`: accept proposal and ratify state.
- `SNAP`: collapse to parent/safer state.
- `DAMP`: disable unstable wedges/lane subsets.
- `RELOOP`: bounded re-evaluation pass.
- `REJECT`: reject and hold/resample.

## Core types

### RFA (fabric address)

```ts
{
  shell: number;
  level: number;
  horn: 0 | 1 | 2 | 3;
  wedgeMask: number;
  angle?: number;
  orientation: 1 | -1;
  locks: string[];
}
```

### Proposal

```ts
{
  kind: "state_update" | "action" | "scan_switch" | "map_relocalize";
  fromRfa: RFA;
  toRfaPred: RFA;
  payload: unknown;
  confidence?: number;
  timestamp?: number;
  seamRule?: { type: "rotate" | "rotate_mirror"; deltaWedges: number };
}
```

### Observation + Metrics

```ts
{
  toRfaObs: RFA;
  metrics: {
    seamErrorE: number;
    heatH1: number;
    lockViolations: number;
    overlapRatio: number;
    latencyMs?: number;
    driftScore?: number;
    wedgeErrors?: number[];
  };
}
```

### Params

```ts
{
  epsE: number;
  kappaE: number;
  hMax: number;
  vMax: number;
  oMax: number;
  wedgeCount?: 16 | 32;
  heatSnapShellDropThreshold?: number;
  rejectOnLockViolation?: boolean;
}
```

## Normative decision order

1. **Lock gate**: if `lockViolations > vMax`, return `REJECT` (or recovery-first `SNAP`).
2. **Heat gate**: if `heatH1 > hMax`, return `SNAP` or localized `RELOOP`.
3. **Overlap gate**: if `overlapRatio > oMax`, return `DAMP` or `RELOOP`.
4. **Seam legitimacy gate**:
   - `seamErrorE <= epsE` => `COMMIT`
   - `epsE < seamErrorE <= kappaE` => `SNAP` (or `DAMP` if localized)
   - `seamErrorE > kappaE` => `REJECT`

## Seam transforms (16 wedges)

- Rotation only:
  - `k' = (k + 4) mod 16`
  - `i' = (i + 1) mod 4`
  - `sigma' = sigma`

- Rotation + mirror:
  - `k' = (12 - k) mod 16`
  - `i' = (i + 1) mod 4`
  - `sigma' = -sigma`

## API surface (v0.1)

- `greenZoneGovern(proposal, observation, params): Decision`
- `parent(rfa, params): RFA`
- `computeDampMask(metrics): number`
- `makeReloopPlan(mode, focusWedges, steps): ReloopPlan`
- `applySeamRule16(wedgeIndex, horn, orientation, rule)`

## Adapter intent

- **SSM/Mamba adapter**: gate hidden-state transitions before writing trusted state.
- **Vision scan adapter**: gate scan-direction switches and damp unstable wedges.
- **Robotics adapter**: gate actions before execution; snap/reject unsafe commands.
