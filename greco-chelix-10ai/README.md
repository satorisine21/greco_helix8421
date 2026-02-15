# GRECO-CHELIX-10AI (Canonical Repo)

This repo area is the canonical master reference + minimal implementation scaffold for GRECO → GRECO-CHELIX-10AI.

## Repo Intent
- Single source of truth for:
  - constants
  - shell hierarchy
  - Green Zone / Snap-Lock / Precision Alignment laws
  - VERM45 / VARR45 transforms
  - FIO-421×4 routing
  - GFV/GFH identity vectors
  - heat/stability metrics
  - docking / thumbnail compression
  - shard continuity + dust continuity
  - clerical locked-axis invariance

## Structure
- `docs/` = master references (equation-heavy, minimal explanation)
- `src/`  = minimal TS interfaces + deterministic evaluation hooks
- `examples/` = tiny deterministic runs (input → decision → outputs)

## Canonical Documents
- `docs/10_master_equations.md` is the top authority.
- Terminology must stay synchronized across all docs and code.
- Reverse-radius/IBM geometry side track (non-breaking): `docs/11_reverse_radius_ibm.md`.

## Quick Start
```bash
cd greco-chelix-10ai
npm install
npm run typecheck
npm run dev
npm run probe:failure
```

## Rule: No drift
If a symbol or term appears in code, it must exist in `docs/` first.

Source anchor: master equation list draft.
GRECO NUMBER STACK JHP@! (1)
