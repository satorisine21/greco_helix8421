# REVERSE RADIUS + IBM FAILURE GEOMETRY (SIDE TRACK)

## Intent
- Add a deterministic reverse-radius side model for failure analysis.
- Keep canonical laws unchanged by default.
- Use IBM archive material as evidence lanes for snap-zone mapping.

## Reverse-radius side equation
- `R_rev = max(R - alpha*|v|, r_min)`
- Interpretation:
- `R`: nominal radius
- `|v|`: incoming magnitude proxy (error, divergence, or pressure signal)
- `alpha`: contraction gain
- `r_min`: floor radius

## Snap-zone mapping
- Intersection Plane:
- Where projected constraints collide with `R_rev` shell boundary.
- Snap Zone:
- Region where `deltaS` rises from Green Zone into Snap-Lock range under radius contraction.
- Bridge Vector:
- Corrective direction that lowers `|v|` or lowers `alpha` until zone returns to Green Zone/PA.

## IBM logic usage
- Treat indexed IBM scan packets as deterministic evidence lanes.
- Prioritize deduped and high-confidence OCR snippets from:
- `docs/references/scans-summary.md`
- `docs/references/archive-summary.md`
- Use source path + bytes + duplicate count as traceability anchors.

## Zero-start numbering (side test only)
- Canonical shell lane numbering remains one-based.
- Optional side test can map shells to zero-based lane IDs for analysis tooling.
- This is not a law change and should stay opt-in.
