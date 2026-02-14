# ibm-treasure-pipeline

Pipeline for ingesting scanned PDFs/images, deduplicating by content hash, classifying IBM relevance, and exporting an IBM-focused review set.

## Outputs

- `output/manifest.jsonl` : per-file record (`hash`, `dates`, `source`, `ocr_status`, `tags`)
- `output/ibm_hits.csv` : ranked IBM-relevant assets
- `output/contact_sheets/` : lightweight review artifacts
- `output/top_100/` : curated copies/symlinks for top ranked items

## Usage

```bash
python3 pipeline.py --input samples --output output
```

## Notes

- This version avoids heavy OCR dependencies; it records OCR status as `pending`.
- Classification is rule-based and intended as a first-pass triage stage.


## Artifact policy

`output/` contents are generated per run and should not be treated as source of truth in version control.
