#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

# python env for pdf tooling (isolated, deterministic)
rm -rf .venv_pdfs
python3 -m venv .venv_pdfs
source .venv_pdfs/bin/activate
python -m pip install -U pip
pip install reportlab

mkdir -p docs/pdfs

# You control the inputs; defaults below bootstrap the run if notes are missing.
test -f notes/uspto/discussion.txt || cat > notes/uspto/discussion.txt <<'EOF'
paste your discussion notes here (gfv/gfh, greco, armor, shell, etc.)
EOF

# PDF 01: Runbook bootstrap text (replace with your operating runbook as needed).
test -f notes/runbook.txt || cat > notes/runbook.txt <<'EOF'
greco_armour21 runbook
- ./scripts/full_run.sh
- /armor demo
- armor-lab suite
EOF

python scripts/pdf_from_txt.py --title "01 codex full repo runbook" --infile notes/runbook.txt --out docs/pdfs/01-codex-runbook.pdf
python scripts/pdf_from_txt.py --title "02 g5 handoff" --infile notes/uspto/discussion.txt --out docs/pdfs/02-g5-handoff.pdf
python scripts/pdf_from_txt.py --title "03 uspto discussion appendix" --infile notes/uspto/discussion.txt --out docs/pdfs/03-uspto-appendix.pdf

echo "PDFs generated:"
ls -la docs/pdfs

deactivate
