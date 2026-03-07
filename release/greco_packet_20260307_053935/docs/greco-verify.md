<<<<<<< ours
# GRECO Verify Checklist (Deterministic Readiness)

## Goal

Provide a repeatable verification gate proving that Green Zone governance, GFV/GFH identification, and commit discipline remain deterministic across repos.

## Required checks

<<<<<<< ours
1. Governor fixture verdict determinism
   - Command: `python3 greco-governor-examples/tests/test_fixtures.py`
2. Master equation consistency
   - Command: `python3 greco-governor-examples/tests/test_master_equations.py`
3. Commit-ledger discipline
   - Command: `python3 greco-governor-examples/tests/test_commit_ledger.py`
4. Adapter execution sanity
=======
1. **Governor fixture verdict determinism**
   - Command: `python3 greco-governor-examples/tests/test_fixtures.py`
2. **Master equation consistency**
   - Command: `python3 greco-governor-examples/tests/test_master_equations.py`
3. **Commit-ledger discipline**
   - Command: `python3 greco-governor-examples/tests/test_commit_ledger.py`
4. **Adapter execution sanity**
>>>>>>> theirs
   - Commands:
     - `python3 greco-governor-examples/examples/ssm-mamba/run_example.py`
     - `python3 greco-governor-examples/examples/vision-scan/run_example.py`
     - `python3 greco-governor-examples/examples/robotics/run_example.py`
<<<<<<< ours
5. Robotics stream-mode rolling behavior
   - Command: `python3 greco-green-zone-robotics/track-a/stdio_governor.py` with newline-delimited JSON inputs
6. App lint gate
=======
5. **Robotics stream-mode rolling behavior**
   - Command: `python3 greco-green-zone-robotics/track-a/stdio_governor.py` with newline-delimited JSON inputs
6. **App lint gate**
>>>>>>> theirs
   - Command: `cd app && npm run lint`

## Pass criteria

- Tests pass without nondeterministic variance.
- Only `COMMIT` records are appended into commit ledger logs.
- GFV/GFH values are present in committed records.
- Robotics stream mode outputs expected verdict transitions under rolling averages.

<<<<<<< ours
=======

>>>>>>> theirs
## One-command mode

Run all checks with:

- `./scripts/greco_verify.sh`
<<<<<<< ours

## Legacy geometry verifier reference

`greco_verify.py` is a verification-first CLI for fold-event geometry checks from marked points.

### Run
=======
# GRECO XYZ verifier

`greco_verify.py` is a verification-first CLI for fold-event geometry checks from marked points.

## Run
>>>>>>> theirs

```bash
python3 greco_verify.py --in points.json --out report.json --md report.md
```

<<<<<<< ours
### Input shape
=======
## Input shape
>>>>>>> theirs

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
<<<<<<< ours
    "D4": [5.5, 7.0]
  },
  "lattice": {"mode": "L16", "tolerance_deg": 2.0},
  "symmetry": {"center": "O", "axes": ["A0", "A90"]}
}
```

### Output checks

- Rhombus/diamond side-equality fit error.
- Incenter tangency consistency from D1..D4.
- Angle clustering to L16/L64 snap lattice.
- Reflection symmetry error about A0/A90 and center O.
- Restart condition: `CenterLocked && AxisLocked && AngleSnapped`.
=======
>>>>>>> theirs
=======
    "D4": [5.5, 7.0],
    "T1": [0, 0],
    "T2": [6, 0],
    "T3": [0, 8]
  },
  "segments": [["C1", "C3"], ["C2", "C4"], ["D1", "D3"], ["D2", "D4"]],
  "lattice": {"mode": "L16", "tolerance_deg": 2.0},
  "symmetry": {"center": "O", "axes": ["A0", "A90"]},
  "thresholds": {
    "center_lock_tol": 1.0,
    "axis_lock_tol": 1.0,
    "angle_snap_ratio_min": 0.75,
    "tangency_stddev_max": 0.5
  },
  "diagnostics": {
    "arc_bridge": {"radius": 4.0, "theta_deg": 22.5},
    "triangle_fold": {
      "triangle": ["T1", "T2", "T3"],
      "bisector_origin": "O",
      "bisector_deg": 45
    }
  }
}
```

## Output checks

- Rhombus/diamond side-equality fit error (auto vertex ordering).
- Incenter tangency consistency from D1..D4 with configurable threshold.
- Angle clustering to L16/L64 snap lattice, including dominant snap buckets.
- Reflection symmetry error about A0/A90 and center O.
- Restart condition: `CenterLocked && AxisLocked && AngleSnapped` with configurable lock thresholds.
- Optional fold diagnostics:
  - Arc/chord bridge (`chord = 2R sin(theta/2)`, `arc = R*theta`).
  - Triangle fold event: right-vertex inference, hypotenuse-normal / bisector intersection, altitude vs scaled `2.4k` reference.

## Quick WSL loop

```bash
mkdir -p ~/greco/verify_runs/run_0001
cd ~/greco/verify_runs/run_0001
python3 /workspace/Icould--B-SATO-SHI-/greco_verify.py --in points.json --out report.json --md report.md
```
>>>>>>> theirs
