PYTHON=python3
VENV=.venv

venv:
	$(PYTHON) -m venv $(VENV)
	. $(VENV)/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

ingest:
	. $(VENV)/bin/activate && $(PYTHON) -m src.cli.main ingest --src data/_inbox --collection ibm_archive --copy

thumbs:
	. $(VENV)/bin/activate && $(PYTHON) -m src.cli.main thumbs --collection ibm_archive

dedupe:
	. $(VENV)/bin/activate && $(PYTHON) -m src.cli.main dedupe --collection ibm_archive

export:
	. $(VENV)/bin/activate && $(PYTHON) -m src.cli.main export --collection ibm_archive --out data/_reports/ibm_archive_export
