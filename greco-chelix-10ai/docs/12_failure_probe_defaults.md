# FAILURE PROBE DEFAULTS

## Goal
Run equation structures through deterministic breakdown geometry tests.
Do not chase final "answers"; inspect what the equation is composed of and where it fails.

## Default loop
- Baseline path: canonical radius and one-start shell index.
- Reverse path: `R_rev = max(R - alpha*|v|, r_min)`.
- Compare:
- `deltaS`
- Green Zone / Snap-Lock / Precision Alignment
- lane index shift

## Breakdown labels
- `snap_zone_intersection`
- `radius_contraction_drift`
- `precision_loss`
- `index_bridge_test`
- `stable_bridge`

## Side test policy
- Zero-start shell numbering is allowed only as side test.
- Canonical lane policy remains one-start.

## Run
```bash
npm run probe:failure
```
