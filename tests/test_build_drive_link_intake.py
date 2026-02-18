import csv
import subprocess
import tempfile
import unittest
from pathlib import Path


class BuildDriveLinkIntakeTests(unittest.TestCase):
    def test_dedupes_and_normalizes_google_drive_ids(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        script = repo_root / "scripts" / "build-drive-link-intake.py"
        with tempfile.TemporaryDirectory() as td:
            tdir = Path(td)
            input_path = tdir / "links.txt"
            out_csv = tdir / "intake.csv"
            out_md = tdir / "intake.md"

            input_path.write_text(
                "\n".join(
                    [
                        "https://drive.google.com/open?id=abc123&usp=drive_copy",
                        "https://drive.google.com/file/d/xyz_789/view?usp=sharing",
                        "https://drive.google.com/open?id=abc123",
                        "not-a-drive-link",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    "python",
                    str(script),
                    "--input",
                    str(input_path),
                    "--out-csv",
                    str(out_csv),
                    "--out-md",
                    str(out_md),
                ],
                cwd=repo_root,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertTrue(out_csv.exists())
            self.assertTrue(out_md.exists())

            with out_csv.open("r", encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))

            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["drive_id"], "abc123")
            self.assertEqual(
                rows[0]["canonical_url"], "https://drive.google.com/open?id=abc123"
            )
            self.assertEqual(rows[1]["drive_id"], "xyz_789")
            self.assertEqual(
                rows[1]["canonical_url"], "https://drive.google.com/open?id=xyz_789"
            )


if __name__ == "__main__":
    unittest.main()

