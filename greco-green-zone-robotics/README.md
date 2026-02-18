# greco-green-zone-robotics

Robotics-first runtime package that places Green Zone between planner/policy outputs and actuation.

## Tracks

- **Track A (fast)**: ROS2-like message contract over stdin/stdout for immediate evaluation.
- **Track B (real)**: ROS2 node scaffold (`/cmd_vel` -> `/cmd_vel_safe`, with verdict telemetry).

## Runtime role

- subscribe/read proposed motion intent
- compute/update rolling metrics (`H1`, seam `E`, overlap, lock violations)
- emit deterministic verdict
- publish safe command and debug verdict

## Quick start (Track A)

```bash
python3 track-a/stdio_governor.py <<'JSON'
{"cmd_vel": {"linear": 0.5, "angular": 0.1}, "metrics": {"E": 0.03, "H1": 0.4, "overlap": 0.2, "lock_violations": 0}}
JSON
```


### Track A stream mode

You can provide multiple newline-delimited JSON messages in one run to use rolling averages across samples.
