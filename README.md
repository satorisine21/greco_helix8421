# Supabase setup (radar app)

## SQL order (run in Supabase SQL editor)
1) supabase/sql/01_schema.sql
2) supabase/sql/02_leaderboard_view.sql
3) supabase/sql/03_rls_policies.sql

## Environment
Create `.env.local` in repo root:
- NEXT_PUBLIC_SUPABASE_URL
- NEXT_PUBLIC_SUPABASE_ANON_KEY

Do not commit `.env.local`.

## GRECO Lab container testing ground

This repo includes a local container setup for testing Greco-style plain-language commands with vertical/horizontal storage.

## Start
1) From repo root: `docker compose up --build`
2) Open `http://localhost:3000`
3) Use commands like:
- `vertical store notes idea=plain language parser`
- `horizontal store memory text=side-by-side retrieval`
- `vertical read all limit 10`
- `horizontal read all limit 10`
- `help`

## Data model
- SQL init file: `sql/10_greco_lab.sql`
- API endpoint: `POST /api/greco` (body: `{ "command": "..." }`)

## Archive IBM roundup (local or Supabase)

Use this to inventory Android/scanner media from your `assurance` and OneDrive paths.

### 1) Run inventory export
From `grecoarmour21`:

`npm run archive:roundup`

Default roots scanned:
- `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive`
- `C:\Users\Sator\OneDrive\Pictures`
- `E:\HPSCANS`

Output:
- CSV + summary JSON in `archive_roundups/` (repo root)

Scanner-only second pass + hash dedupe (includes USB drives):

`npm run archive:roundup -- --mode scanner --hash --roots "C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive,C:\Users\Sator\OneDrive\Pictures,D:,E:" --profile archive_ibm_scanner_usb`

### 2) Load into local Postgres or Supabase
Run SQL once:
- `sql/11_archive_media_inventory.sql`

Then run with DB URL:

`npm run archive:roundup -- --db-url "postgresql://..."`

It upserts into `public.archive_media_inventory`.

## Greco/Satori knowledge harvest

Build a local dossier from Word/PDF/images tagged around Greco/Satori/GPT:

`powershell -ExecutionPolicy Bypass -File .\scripts\harvest-greco-assets.ps1 -Hash`

Target specific roots (recommended for focused passes that include Google Drive imports, Word docs, saved GPT chats like `clip rip`, and photo folders):

`powershell -ExecutionPolicy Bypass -File .\scripts\harvest-greco-assets.ps1 -Hash -Roots "C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive","C:\Users\Sator\OneDrive\Documents","C:\Users\Sator\OneDrive\Pictures","C:\Users\Sator\CrossDevice"`

Outputs in `archive_roundups/knowledge/`:
- Manifest CSV
- Snippets Markdown (from `.docx`, `.txt`, `.md`)
- Duplicate hash CSV
- Repo-candidate report Markdown

## Google Drive link intake

Queue and dedupe shared Google Drive links into a canonical intake map:

`python .\scripts\build-drive-link-intake.py --input .\archive_roundups\intake\google_drive_links_2026-02-18.txt`

Outputs:
- `archive_roundups/consolidated/google_drive_link_intake.csv`
- `docs/google-drive-link-intake.md`

## Finalization docs

- Verification spec: `docs/greco-verify.md`
- Command-center operating plan: `docs/greco-command-center.md`
- Generated finalization brief: `docs/greco-finalization-brief.md`
- Release checklist: `docs/greco-release-checklist-v1.md`
- Presentation outline: `docs/greco-presentation-outline-v1.md`
- Design reference: `docs/greco-design-reference.md`
- Inclusion decision: `docs/greco-inclusion-decision.md`
- Master brief: `docs/greco-master-brief.md`

Rebuild the brief from current CSV indexes:

`python .\scripts\build-greco-finalization.py`

## IBM archive consolidation brief

Build a consolidated IBM/scan master index + presentation-ready brief:

`python .\scripts\build-ibm-archive-brief.py`

Include additional ASSUR inventory when available:

`powershell -ExecutionPolicy Bypass -File .\scripts\scan-assur-archive.ps1`

`python .\scripts\build-ibm-archive-brief.py --include-csv .\archive_roundups\consolidated\assur_ibm_inventory.csv`

Outputs:
- `archive_roundups/consolidated/ibm_archive_master.csv`
- `docs/ibm-archive-consolidation-brief.md`

## Reverse-radius IBM side brief

Build a failure-geometry side brief that maps IBM/archive references into reverse-radius snap-zone analysis:

`python .\scripts\build-reverse-radius-brief.py`

Output:
- `docs/reverse-radius-ibm-brief.md`

## Greco finish-up intake gate

Build a drive-derived finishing shortlist with Greco Green-Zone gating (`commit/reloop/reject`):

`python .\scripts\build-greco-finishup-intake.py`

Outputs:
- `archive_roundups/consolidated/greco_finishup_intake.csv`
- `docs/greco-finishup-intake.md`

## Greco next-step loop

Build a cycle brief that fuses your program plan + governor contract + intake gates:

`python .\scripts\build-greco-loop-brief.py`

Output:
- `docs/greco-next-step-loop.md`

## Repo material sync loop

Run a 3-pass intake (scan -> delta -> application decisions), then sync a concise summary into consumer repos:

`python .\scripts\sync-repo-materials.py`

Optional:

`python .\scripts\sync-repo-materials.py --limit 40`

Outputs:
- `reports/recent_repo_summary.md`
- `reports/recent_repo_summary.json`
- `app/docs/recent_repo_summary.md`
- `grecoarmour21/public/briefs/recent_repo_summary.md`
- `grecoarmour21/public/briefs/recent_repo_summary.json`

## Canonical reference index

Build a canonical source-of-truth map across duplicate materials:

`python .\scripts\build-reference-index.py`

Outputs:
- `archive_roundups/consolidated/canonical_reference_map.csv`
- `docs/reference-material-index.md`

## Topic reference summaries

Build OCR/text cache for PDF-heavy topics first (so summaries include real extracted text):

`python .\scripts\build-pdf-ocr-cache.py --topics equations,scans --top 24 --pages 2 --max-chars 1800`

Notes:
- OCR cache file: `archive_roundups/consolidated/pdf_text_cache.csv`
- `CrossDevice` paths are marked `skipped_crossdevice` in cache when they are not reliably readable from this host session.

Generate topic-organized reference briefs from canonical materials:

`python .\scripts\build-topic-summaries.py`

Outputs:
- `docs/references/spec-summary.md`
- `docs/references/equations-summary.md`
- `docs/references/patent-summary.md`
- `docs/references/archive-summary.md`
- `docs/references/scans-summary.md`
- `docs/references/gpt_assets-summary.md`

## One-command pipeline

Run full consolidation + briefs + tests:

`powershell -ExecutionPolicy Bypass -File .\scripts\run-full-consolidation.ps1`

Fast path (skip full harvest):

`powershell -ExecutionPolicy Bypass -File .\scripts\run-full-consolidation.ps1 -SkipHarvest`

This loop now also refreshes:
- `archive_roundups/consolidated/google_drive_link_intake.csv`
- `archive_roundups/consolidated/canonical_reference_map.csv`
- `archive_roundups/consolidated/greco_finishup_intake.csv`
- `docs/google-drive-link-intake.md`
- `docs/greco-next-step-loop.md`
- `reports/recent_repo_summary.md` + `.json`
- `app/docs/recent_repo_summary.md`
- `grecoarmour21/public/briefs/recent_repo_summary.md` + `.json`

## Release packet export

Create a clean timestamped presentation packet (`release/`) with:
- master brief
- checklist
- presentation outline
- IBM consolidation brief
- key CSV files

Command:

`powershell -ExecutionPolicy Bypass -File .\scripts\export-release-packet.ps1`

Fast export:

`powershell -ExecutionPolicy Bypass -File .\scripts\export-release-packet.ps1 -SkipHarvest -SkipTests`

Options:
- `-RetainCount 5` keep latest N timestamped packets and prune older ones
- `-NoLatest` skip updating `release/latest`
- `-NoChecksums` skip SHA256 output files

## Optional advanced lab

Use `greco-failure-atlas/` for deterministic failure-mode geometry analysis and replay.
This module is optional and does not gate the core release runbook.
