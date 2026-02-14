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

```bash
python3 greco_verify.py --in points.json --out report.json --md report.md
```

### Input shape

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

### Output checks

- Rhombus/diamond side-equality fit error.
- Incenter tangency consistency from D1..D4.
- Angle clustering to L16/L64 snap lattice.
- Reflection symmetry error about A0/A90 and center O.
- Restart condition: `CenterLocked && AxisLocked && AngleSnapped`.
=======
>>>>>>> theirs
