# GRECO Finalization Brief

Generated: 2026-02-18T01:47:49

## Executive Summary
- This brief is derived from local inventory and harvested index artifacts already in this repository.
- Scope includes OneDrive, Google Drive imports mirrored into OneDrive, scanner exports, and Android photo matches.
- Total indexed rows: 25679
- Unique file paths observed: 9223
- Aggregate indexed bytes: 57,041,525,802

## Decision Set
- Decision 1: Treat `priority_media_matches.csv` as the canonical intake queue for curation.
- Decision 2: Separate outputs into four publish tracks: `specs`, `equations`, `patent`, `archive/scans`.
- Decision 3: Keep provenance intact by preserving original full paths and size metadata in every derived artifact.
- Decision 4: Use `docs/greco-verify.md` + `greco_verify.py` as the verification gate before packaging claims.
- Decision 5: Keep cloud-source processing local-first; this repo operates on synced/indexed files, not direct cloud APIs.

## Focus Distribution
- equations: 4
- general: 16639
- gpt_assets: 2269
- patent: 17
- scans: 6731
- specs: 19

## Priority Intake Samples
- `greco10ai chpt 19 -.pdf` :: `C:\Users\Sator\OneDrive\Documents\greco10ai chpt 19 -.pdf`
- `20251223_145648.jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\20251223_145648.jpg`
- `2025_08_05 1_04 AM Office Lens (1).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_05 1_04 AM Office Lens (1).jpg`
- `2025_08_05 1_04 AM Office Lens (2).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_05 1_04 AM Office Lens (2).jpg`
- `2025_08_05 1_22 AM Office Lens.jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_05 1_22 AM Office Lens.jpg`
- `2025_08_05 1_28 AM Office Lens.jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_05 1_28 AM Office Lens.jpg`
- `2025_08_05 1_45 AM Office Lens (1).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_05 1_45 AM Office Lens (1).jpg`
- `2025_08_05 4_06 AM Office Lens.jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_05 4_06 AM Office Lens.jpg`
- `2025_08_07 2_00 PM Office Lens (1).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_07 2_00 PM Office Lens (1).jpg`
- `2025_08_07 2_00 PM Office Lens (2).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_07 2_00 PM Office Lens (2).jpg`
- `2025_08_07 2_00 PM Office Lens (3).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_07 2_00 PM Office Lens (3).jpg`
- `2025_08_07 2_00 PM Office Lens (4).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_07 2_00 PM Office Lens (4).jpg`
- `2025_08_07 2_00 PM Office Lens (5).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_07 2_00 PM Office Lens (5).jpg`
- `2025_08_07 2_00 PM Office Lens (6).jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_07 2_00 PM Office Lens (6).jpg`
- `2025_08_07 2_01 PM Office Lens.jpg` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\2025_08_07 2_01 PM Office Lens.jpg`

## Most Recent Indexed Files
- 2026-02-13 14:27:10 :: `20260118_130749.jpg`
- 2026-02-11 16:31:44 :: `greco_staircase_diagram.png`
- 2026-01-24 16:26:47 :: `icon.png`
- 2026-01-24 16:26:45 :: `2025_06_28 2_57 PM Office Lens (5).jpg`
- 2026-01-24 16:26:25 :: `2025_06_30 5_33 AM Office Lens (2) 1.jpg`
- 2026-01-24 16:26:22 :: `2025_06_30 5_33 AM Office Lens (2).jpg`
- 2026-01-24 16:26:09 :: `2025_08_30 7_14 AM Office Lens (3).jpg`
- 2026-01-24 16:25:26 :: `20251224_172105.jpg`
- 2026-01-24 16:25:10 :: `20251229_123218.jpg`
- 2026-01-24 16:24:15 :: `20251229_155912.jpg`
- 2026-01-24 16:23:24 :: `20251230_145326.jpg`
- 2026-01-24 16:22:37 :: `20260104_143754.jpg`

## Largest Indexed Files
- 33,075,399 bytes :: `scan0018 (1).pdf`
- 33,075,399 bytes :: `scan0018.pdf`
- 31,977,077 bytes :: `scan0017 (1).pdf`
- 31,977,077 bytes :: `scan0017.pdf`
- 28,449,024 bytes :: `Scanned_20251119-2209.pdf`
- 26,800,573 bytes :: `scan0019 (1).pdf`
- 26,800,573 bytes :: `scan0019.pdf`
- 23,295,885 bytes :: `scan0016 (1).pdf`
- 23,295,885 bytes :: `scan0016.pdf`
- 20,136,927 bytes :: `2025_08_21 9_55 PM Office Lens.pdf`
- 19,948,030 bytes :: `scan0020 (1).pdf`
- 19,948,030 bytes :: `scan0020.pdf`

## Finalization Runbook
1. Refresh inventory: `npm run archive:roundup` (from `grecoarmour21/`) and optionally run scanner/hash mode.
2. Refresh knowledge harvest: `powershell -ExecutionPolicy Bypass -File .\scripts\harvest-greco-assets.ps1 -Hash`.
3. Rebuild this brief: `python .\scripts\build-greco-finalization.py`.
4. Verify geometry/event claims: `python .\greco_verify.py --in points.json --out report.json --md report.md`.
5. Stage curated docs into versioned folders under `docs/` with provenance line items.

## Notes
- The repository has visibility into local/synced files and generated indexes.
- If additional external locations are needed, export/sync them locally and rerun the harvest scripts.

