# GRECO XYZ verifier

`greco_verify.py` is a verification-first CLI for fold-event geometry checks from marked points.

## Run

```bash
python3 greco_verify.py --in points.json --out report.json --md report.md
```

## Input shape

```json
{
  "canvas": {"W": 11.0, "H": 8.5},
  "points": {
    "C1": [0, 0],
    "C2": [11, 0],
    "C3": [11, 8.5],
    "C4": [0, 8.5],
    "O": [5.5, 4.25],
    "D1": [2.75, 4.25],
    "D2": [5.5, 1.5],
    "D3": [8.25, 4.25],
    "D4": [5.5, 7.0]
  },
  "lattice": {"mode": "L16", "tolerance_deg": 2.0},
  "symmetry": {"center": "O", "axes": ["A0", "A90"]}
}
```

## Output checks

- Rhombus/diamond side-equality fit error.
- Incenter tangency consistency from D1..D4.
- Angle clustering to L16/L64 snap lattice.
- Reflection symmetry error about A0/A90 and center O.
- Restart condition: `CenterLocked && AxisLocked && AngleSnapped`.

## Acceptance thresholds (v1 decisions)

- `restart_condition.restart` must be `true` for pass.
- `angle_clustering.within_tolerance_ratio` should be `>= 0.75`.
- `tangency_test.tangent_consistent` should be `true` when D1..D4 are supplied.
- `symmetry.center_mean_error` target is `<= 1.0` (canvas units).
- Any failed threshold requires either:
  - corrected point capture and rerun, or
  - an explicit exception note in the release brief.

## Quick WSL loop

```bash
mkdir -p ~/greco/verify_runs/run_0001
cd ~/greco/verify_runs/run_0001
python3 /workspace/Icould--B-SATO-SHI-/greco_verify.py --in points.json --out report.json --md report.md
```
