import json
import subprocess
import sys
from pathlib import Path


def test_cli_creates_missing_output_directories(tmp_path: Path) -> None:
    payload = {
        "canvas": {"W": 10, "H": 10},
        "points": {"O": [5, 5], "A": [1, 1], "B": [9, 9]},
    }
    input_path = tmp_path / "input.json"
    input_path.write_text(json.dumps(payload), encoding="utf-8")

    out_path = tmp_path / "nested" / "reports" / "report.json"
    md_path = tmp_path / "nested" / "reports" / "report.md"

    result = subprocess.run(
        [
            sys.executable,
            "greco_verify.py",
            "--in",
            str(input_path),
            "--out",
            str(out_path),
            "--md",
            str(md_path),
        ],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert out_path.exists()
    assert md_path.exists()
