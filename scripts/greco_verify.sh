#!/usr/bin/env bash
set -euo pipefail

python3 greco-governor-examples/tests/test_fixtures.py
python3 greco-governor-examples/tests/test_master_equations.py
python3 greco-governor-examples/tests/test_commit_ledger.py
python3 greco-governor-examples/examples/ssm-mamba/run_example.py
python3 greco-governor-examples/examples/vision-scan/run_example.py
python3 greco-governor-examples/examples/robotics/run_example.py
python3 greco-green-zone-robotics/track-a/stdio_governor.py <<'JSON'
{"cmd_vel": {"linear": 0.5, "angular": 0.1}, "metrics": {"E": 0.03, "H1": 0.4, "overlap": 0.2, "lock_violations": 0}}
{"cmd_vel": {"linear": 0.7, "angular": 0.2}, "metrics": {"E": 0.08, "H1": 0.7, "overlap": 0.3, "lock_violations": 0}}
JSON
(
  cd app
  npm run lint
)

echo "GRECO verification suite completed successfully."
