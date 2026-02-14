# Greco Archive Runbook

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Example usage

```bash
python -m src.cli.main ingest --src data/_inbox --collection ibm_archive --copy
python -m src.cli.main thumbs --collection ibm_archive --max 1600 --thumb 320
python -m src.cli.main dedupe --collection ibm_archive --phash-threshold 6
python -m src.cli.main export --collection ibm_archive --out data/_reports/ibm_archive_export
python -m src.cli.main pdf-notes --in notes --out docs/pdfs
```

## Where to drop files

Place new source files under `data/_inbox` before ingestion.

## Dedupe behavior

Dedupe uses perceptual hashes (pHash) for images. Files within the configured Hamming distance are grouped under a canonical asset ID and variants are linked in each manifest.

## Safety rules

- No deletion by default (`ingest` defaults to copy).
- No silent overwrite (`pdf-notes` skips existing outputs).
- Idempotent ingest by SHA-256: already-known assets are recognized as duplicates and skipped.
- Every command writes witness logs to `data/_reports/witness_<run_id>.json`.

## Backup strategy

Back up both `data/_store` and `data/_reports`; this preserves original bytes, manifests, and witness logs required for full audit replay.
