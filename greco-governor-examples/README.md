# greco-governor-examples

Canonical, domain-specific examples and fixtures for validating Green Zone Governor behavior in three target domains:

- SSM/Mamba adapter gating under synthetic drift
- Vision scan scheduling over 16/32 wedges with damp masks
- Robotics command gating with replay logs

## Layout

- `lib/` shared deterministic governor implementation (Python)
- `fixtures/` JSON test vectors (`COMMIT`, `SNAP`, `DAMP`, `RELOOP`, `REJECT`)
- `examples/ssm-mamba/` synthetic hidden-state drift adapter
- `examples/vision-scan/` scan-schedule + wedge damping adapter
- `examples/robotics/` action gating + replay output
- `docs/` where/when guidance

## Quick start

```bash
python3 examples/ssm-mamba/run_example.py
python3 examples/vision-scan/run_example.py
python3 examples/robotics/run_example.py
python3 tests/test_fixtures.py
python3 tests/test_master_equations.py
python3 tests/test_commit_ledger.py
```

## Notes

- Examples are deterministic and fixture-backed for repeatable demos.
- These examples complement (not replace) model/controller logic.

<<<<<<< ours
=======

>>>>>>> theirs
## Artifact policy

Generated files such as `examples/robotics/replay_log.json` are runtime outputs and are ignored in git.

<<<<<<< ours
## Commit ledger

Examples emit COMMIT-ratified entries into `examples/logs/commit_ledger.jsonl` with GFV/GFH identity fields.
=======

## Commit ledger

Examples now emit COMMIT-ratified entries into `examples/logs/commit_ledger.jsonl` with GFV/GFH identity fields.
>>>>>>> theirs
