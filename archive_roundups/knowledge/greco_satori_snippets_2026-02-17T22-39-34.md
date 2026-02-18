# Greco/Satori Text Snippets

## greco-command-center.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-command-center.md

```text
# GRECO Command Center v1

## Mission
Turn distributed GRECO/Satori assets into a verified, provenance-preserving, presentation-grade body of work.

## Operating Decisions
- Canonical intake source: `priority_media_matches.csv`.
- Canonical verification tool: `greco_verify.py`.
- Canonical curation output location: `docs/`.
- Canonical evidence strategy: always retain original path, size, and timestamp metadata.
- Deterministic gate outputs (`commit`, `reloop`, `reject`) are first-class release artifacts.
- Snap-zone is treated as a measurable intersection metric.

## Work Tracks
1. `specs`: manuals, frameworks, whitepapers.
2. `equations`: formula packs and math references.
3. `patent`: invention summaries and USPTO-oriented material.
4. `archive`: scanner records, historical scans, and photo-indexed evidence.

## Gate Criteria
1. `Traceable`: each item maps to source path and index row.
2. `Verified`: any geometry/fold claims produce a `greco_verify.py` report.
3. `Deduped`: duplicate clusters resolved before final packaging.
4. `Explainable`: each track has a short plain-language summary.

## Weekly Execution Loop
1. Refresh inventory (`archive:roundup`...
```

## greco-design-reference.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-design-reference.md

```text
# GRECO Design Reference (Living)

## Why this document exists

<<<<<<< ours
This is the single orientation reference that connects:
=======
This is the **single orientation reference** that connects:
>>>>>>> theirs
- earlier conceptual work (geometry-first deterministic safety)
- current executable implementation (governor/equations/ledger/adapters)
- near-term roadmap (claim-evidence, demos, productization)

Use this when resuming after long gaps.

<<<<<<< ours
## Design north star

GRECO is implemented as a deterministic legitimacy layer for model/controller outputs.
=======
---

## Design north star

GRECO is implemented as a **deterministic legitimacy layer** for model/controller outputs.
>>>>>>> theirs

Core contract:
- proposal in
- deterministic decision out (`COMMIT | SNAP | DAMP | RELOOP | REJECT`)
- only ratified (`COMMIT`) state can become durable truth

Key principles:
<<<<<<< ours
1. Deterministic state discipline over latent drift.
2. Geometry-aware legitimacy via seam/heat/lock/overlap checks.
3. GFV/GFH identity rails for auditable ratification.
4. CPU-dominant reproducibility first, optional accelerators later.
=======
1. **D...
```

## greco-finalization-brief.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-finalization-brief.md

```text
# GRECO Finalization Brief

Generated: 2026-02-17T19:40:05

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
- `greco10ai chpt 19 -.pdf` :: `C:\Users\Sator\OneDrive\Docum...
```

## greco-finishup-intake.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-finishup-intake.md

```text
# Greco Finish-Up Intake

Generated: 2026-02-17T22:38:25
Source: `C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
OCR cache: `C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\archive_roundups\consolidated\pdf_text_cache.csv`
Applied Greco feature: `Green Zone Governor` as intake gate (`commit/reloop/reject`).

## Totals
- Selected candidates: 240
- `commit`: 21
- `reloop`: 219
- `reject`: 0

## Commit Queue (top 30)
1. score=7 feature=bridge_lane topic=scans dup=2 size=9,148,751 `2025_08_08 11_00 PM Office Lens.pdf`
   modified=2025-11-11T04:47:43 cache=pypdf has_text=true
   source=`C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\Pictures\Satori_Shiden_Archive_Uploads\2025_08_08 11_00 PM Office Lens.pdf`
2. score=7 feature=snap_zone topic=scans dup=2 size=1,020,100 `scanibm internal0001.pdf`
   modified=2025-11-14T16:19:38 cache=ocr has_text=true
   source=`C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\HPSCANS\scanibm internal0001.pdf`
3. score=7 feature=snap_zone topic=scans dup=2 size=786,287 `scan0034.pdf`
   modified=2025-11-04T15:4...
```

## greco-inclusion-decision.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-inclusion-decision.md

```text
# Inclusion Decision: Design Reference and Failure Atlas

## Decision
- Include `docs/greco-design-reference.md` as strategic guidance.
- Include `greco-failure-atlas/` as an optional advanced lab, not a release blocker.

## Why this decision
- The design reference reinforces existing direction (deterministic gates, provenance, snap-zone measurability).
- The failure atlas adds analytical depth and deterministic replay value.
- Neither asset conflicts with current core flow (`archive roundup` + `harvest` + `verify` + `finalization brief`).

## Scope boundaries
- Core release path remains unchanged and should not depend on `greco-failure-atlas`.
- Atlas outputs are "advanced evidence" artifacts when needed for deeper analysis.
- Claims in core docs should continue to anchor to source path + manifest metadata.

## Distilled facts now treated as first-class
- Deterministic gate outputs (`commit`, `reloop`, `reject`) remain primary decision artifacts.
- Snap-zone is a measurable intersection surface, not only a visual metaphor.
- Provenance continuity is mandatory for every promoted artifact.

```

## greco-master-brief.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-master-brief.md

```text
# GRECO Master Brief

Generated: 2026-02-17T19:40:06

## Executive Position
- GRECO now runs as a deterministic, provenance-first program with a presentable consolidation pipeline.
- The IBM archive track is actively consolidated and can include ASSUR local sources as supplemental manifests.

## Program Snapshot
- Finalization indexed rows: 25679
- Finalization unique paths: 9223
- Finalization indexed bytes: 57,041,525,802
- IBM consolidated files: 2448
- IBM consolidated bytes: 3,143,312,430
- Scanner duplicate hash groups: 57

## Decision Backbone
- Deterministic gate outputs are first-class artifacts (`commit`, `reloop`, `reject`).
- Snap-zone is treated as a measurable intersection surface.
- Provenance is mandatory for every promoted artifact (source path, size, timestamp).

## One-Command Execution
`powershell -ExecutionPolicy Bypass -File .\scripts\run-full-consolidation.ps1`

## Source Artifacts
- `docs\greco-finalization-brief.md`
- `docs\ibm-archive-consolidation-brief.md`
- `docs/greco-design-reference.md`
- `docs/greco-command-center.md`
- `docs/greco-presentation-outline-v1.md`


```

## greco-next-step-loop.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-next-step-loop.md

```text
# Greco Next-Step Loop

Generated: 2026-02-17T19:40:06
Plan source: `C:\Users\Sator\macro-maestro\greco_helix8421\app\docs\greco-program-evaluation-and-task-plan-v0.1.md`
Governor source: `C:\Users\Sator\macro-maestro\greco_helix8421\app\docs\green-zone-governor-v0.1.md`
Intake source: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\greco_finishup_intake.csv`

## Alignment Snapshot
- New design reviewed this cycle: `greco-program-evaluation-and-task-plan-v0.1` + `green-zone-governor-v0.1`.
- Governor verdict contract found: COMMIT, SNAP, DAMP, RELOOP, REJECT
- Intake gates: commit=21, reloop=219, reject=0

## Commit This Cycle (top 12)
1. score=7 feature=bridge_lane topic=scans `2025_08_08 11_00 PM Office Lens.pdf`
   source=`C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\Pictures\Satori_Shiden_Archive_Uploads\2025_08_08 11_00 PM Office Lens.pdf`
2. score=7 feature=snap_zone topic=scans `scanibm internal0001.pdf`
   source=`C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\HPSCANS\scanibm internal0001.pdf`
3. score=7 feature=snap_zone topic=scans `scan0034.pdf`
   source=`C:\Users\Sator\One...
```

## greco-presentation-outline-v1.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-presentation-outline-v1.md

```text
# GRECO Presentation Outline v1

## Slide 1: Title and thesis
- GRECO: deterministic verification and provenance-first curation.
- One-sentence thesis: "We convert distributed raw artifacts into verifiable, decision-ready intelligence."

## Slide 2: Problem statement
- Artifacts are spread across OneDrive, Google Drive imports, scanner outputs, and photo captures.
- Manual sorting loses provenance and slows decision cycles.

## Slide 3: System approach
- Intake/index (`archive:roundup`, media CSVs).
- Harvest/classification (`harvest-greco-assets.ps1`).
- Verification gate (`greco_verify.py`).
- Finalization brief (`scripts/build-greco-finalization.py`).

## Slide 4: Hard decisions already made
- Canonical intake queue: `priority_media_matches.csv`.
- Four-track publishing model: specs, equations, patent, archive/scans.
- Release gates must include verification output + provenance fields.

## Slide 5: Evidence snapshot
- Show top counts from `docs/greco-finalization-brief.md`.
- Show recent-file and large-file highlights.
- Show one duplicate-resolution example.

## Slide 6: Verification credibility
- Explain restart condition (`CenterLocked && AxisLocked...
```

## greco-release-checklist-v1.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-release-checklist-v1.md

```text
# GRECO Release Checklist v1

## 1) Intake and inventory
- [ ] `priority_media_matches.csv` reviewed for top 25 candidates.
- [ ] Duplicate clusters reviewed from `archive_roundups/knowledge/*duplicates*.csv`.
- [ ] Provenance fields captured for each promoted artifact: full path, bytes, modified timestamp.

## 2) Verification gates
- [ ] Run `python .\greco_verify.py --in points.json --out report.json --md report.md`.
- [ ] Confirm thresholds in `docs/greco-verify.md` are satisfied or documented as exceptions.
- [ ] Attach the latest `report.json` and `report.md` to release evidence.

## 3) Documentation package
- [ ] Refresh `docs/greco-finalization-brief.md` using `python .\scripts\build-greco-finalization.py`.
- [ ] Ensure `docs/greco-command-center.md` decisions match current operating mode.
- [ ] Add dated release notes summarizing what changed since prior package.

## 4) Demo readiness
- [ ] Validate container flow (`docker compose up --build`) and `/api/greco` command path.
- [ ] Prepare one short demo of vertical/horizontal command usage.
- [ ] Prepare one short demo of verification-first output and restart condition.

## 5) Publish readiness
- [ ] S...
```

## greco-verify.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco-verify.md

```text
<<<<<<< ours
# GRECO Verify Checklist (Deterministic Readiness)

## Goal

Provide a repeatable verification gate proving that Green Zone governance, GFV/GFH identification, and commit discipline remain deterministic across repos.

## Required checks

<<<<<<< ours
1. Governor fixture verdict determinism
   - Command: `python3 greco-governor-examples/tests/test_fixtures.py`
2. Master equation consistency
   - Command: `python3 greco-governor-examples/tests/test_master_equations.py`
3. Commit-ledger discipline
   - Command: `python3 greco-governor-examples/tests/test_commit_ledger.py`
4. Adapter execution sanity
=======
1. **Governor fixture verdict determinism**
   - Command: `python3 greco-governor-examples/tests/test_fixtures.py`
2. **Master equation consistency**
   - Command: `python3 greco-governor-examples/tests/test_master_equations.py`
3. **Commit-ledger discipline**
   - Command: `python3 greco-governor-examples/tests/test_commit_ledger.py`
4. **Adapter execution sanity**
>>>>>>> theirs
   - Commands:
     - `python3 greco-governor-examples/examples/ssm-mamba/run_example.py`
     - `python3 greco-governor-examples/examples/vision-scan/run_example....
```

## greco_repo_ingest_shortlist.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\greco_repo_ingest_shortlist.md

```text
# Greco Repo Ingest Shortlist

Generated: 2026-02-14T04:20:08

This list prioritizes docs worth normalizing into repository docs/data, based on filename/topic signals.

## Specs / Manuals
- GRECO_CPU_First_Hybrid_Whitepaper.pdf :: C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\GRECO_CPU_First_Hybrid_Whitepaper.pdf
- greco_developer_integration_manual_phase_omega1 (1) (1).pdf :: C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_developer_integration_manual_phase_omega1 (1) (1).pdf
- greco_developer_integration_manual_phase_omega1 (1) (2).pdf :: C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_developer_integration_manual_phase_omega1 (1) (2).pdf
- greco_developer_integration_manual_phase_omega1 (1) (3).pdf :: C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_developer_integration_manual_phase_omega1 (1) (3).pdf
- greco_developer_integration_manual_phase_omega1 (1).pdf :: C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_developer_integration_manual_phase_omega1 (1).pdf
- greco_developer_integration_manual_phase_omega1.pdf :: C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_developer_integration_...
```

## ibm-archive-consolidation-brief.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\ibm-archive-consolidation-brief.md

```text
# IBM Archive Consolidation Brief

Generated: 2026-02-17T19:40:04
Source manifests:
- `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\knowledge\greco_satori_manifest_2026-02-14T04-06-39.csv`
- `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\assur_ibm_inventory.csv`
Master CSV: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\ibm_archive_master.csv`

## Consolidation Snapshot
- Consolidated files: 2448
- Aggregate bytes: 3,143,312,430
- Name+size duplicate groups: 1061
- Name+size duplicate rows: 3262
- Scanner hash run rows: 269
- Scanner hash duplicate groups: 57
- Scanner hash duplicate files: 132

## Topic Mix
- archive: 1486
- general: 589
- scans: 317
- spec: 37
- gpt_assets: 9
- equations: 6
- patent: 4

## File Type Mix
- markdown: 1237
- image: 632
- pdf: 380
- word_docx: 126
- text: 73

## Top Roots
- 1433 :: `C:\Users\ASSUR\OneDrive\Documents`
- 952 :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive`
- 63 :: `C:\Users\Sator\CrossDevice`

## Largest Priority Files
- 33,075,399 bytes :: `scan0018 (1).pdf` :: `C:\Users\Sator\OneDrive\Imports\a...
```

## reference-material-index.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\reference-material-index.md

```text
# Reference Material Index

Generated: 2026-02-17T22:38:25
Source master: `C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\archive_roundups\consolidated\ibm_archive_master.csv`
Canonical map: `C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`

## Canonical Counts
- Total canonical references: 1105
- general: 588
- scans: 298
- archive: 174
- spec: 26
- gpt_assets: 9
- equations: 6
- patent: 4

## Spec Top References
- dup=3 size=6,916 :: `greco_developer_integration_manual_phase_omega1 (1) (1).pdf` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21\greco_developer_integration_manual_phase_omega1 (1) (1).pdf`
- dup=3 size=6,916 :: `greco_developer_integration_manual_phase_omega1 (1) (2).pdf` :: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21\greco_developer_integration_manual_phase_omega1 (1) (2).pdf`
- dup=2 size=6,916 :: `greco_developer_integration_manual_phase_omega1 (1) (3).pdf` :: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_developer_integration_manual_phase_omega1 (1) (3).pdf`
- dup=2 size=6,916 :: `greco_de...
```

## reverse-radius-ibm-brief.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\reverse-radius-ibm-brief.md

```text
# Reverse Radius IBM Brief

Generated: 2026-02-14T19:41:00
Canonical source: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
PDF cache source: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\pdf_text_cache.csv`
Selected references: 24

## Side Model
- Reverse-radius test equation: `R_rev = max(R - alpha*|v|, r_min)`
- Canonical law remains unchanged; this is an analysis side-track.
- Zero-start shell numbering is optional side test only and should remain off by default.

## Failure Geometry Map
1. `early education 1969-70s[b].pdf` :: dup=2 bytes=17,641,639
   topic=archive modified=2025-10-14T14:53:03
   geometry=Legacy manifold -> bridge vector (curriculum to system abstraction)
   source=`C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21MASTERIBMARCHIVE\early education 1969-70s[b].pdf`
2. `early education 1969-70s.pdf` :: dup=2 bytes=12,564,383
   topic=archive modified=2025-10-14T14:38:33
   geometry=Legacy manifold -> bridge vector (curriculum to system abstraction)
   source=`C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21...
```

## archive-summary.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\references\archive-summary.md

```text
# Archive Reference Summary

Generated: 2026-02-14T23:46:26
Source canonical map: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
Total references: 174

## Ranked References
1. dup=2 size=17,641,639 `early education 1969-70s[b].pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21MASTERIBMARCHIVE\early education 1969-70s[b].pdf`
   modified: `2025-10-14T14:53:03`
2. dup=2 size=12,564,383 `early education 1969-70s.pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21MASTERIBMARCHIVE\early education 1969-70s.pdf`
   modified: `2025-10-14T14:38:33`
3. dup=2 size=11,379,734 `IBM@!@!@21.pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21MASTERIBMARCHIVE\IBM@!@!@21.pdf`
   modified: `2025-10-14T15:58:51`
4. dup=2 size=11,021,191 `early education 1969-70s[g].pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21MASTERIBMARCHIVE\early education 1969-70s[g].pdf`
   modified: `2025-10-14T15:22:49`
5. dup=2 size=585,128 `v10065-012-0012-4.pdf`
   path: `C:\Users\Sator\OneDri...
```

## equations-summary.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\references\equations-summary.md

```text
# Equations Reference Summary

Generated: 2026-02-14T19:11:16
Source canonical map: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
Total references: 6

## Ranked References
1. dup=1 size=84,134 `Grecochelix latex main list (1).pdf`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\Grecochelix latex main list (1).pdf`
   modified: `2025-12-04T11:41:12`
2. dup=1 size=84,134 `Grecochelix latex main list.pdf`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\Grecochelix latex main list.pdf`
   modified: `2025-11-30T20:19:36`
3. dup=1 size=15,254 `greco_master_equations_full.pdf`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_master_equations_full.pdf`
   modified: `2025-11-24T13:33:21`
4. dup=1 size=14,847 `greco_helix_equations_pipeline.pdf`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_helix_equations_pipeline.pdf`
   modified: `2025-11-24T13:45:05`
5. dup=1 size=10,132 `Grecochelix latex main list.docx`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\Grecochelix latex main list.docx`
  ...
```

## gpt_assets-summary.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\references\gpt_assets-summary.md

```text
# Gpt_Assets Reference Summary

Generated: 2026-02-15T09:05:04
Source canonical map: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
Total references: 9

## Ranked References
1. dup=1 size=5,869,357 `chatgpt-1760647161009 - SATORI_SANDBOX.jpg`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Pictures\Pictures\ChatGPT\chatgpt-1760647161009 - SATORI_SANDBOX.jpg`
   modified: `2025-10-16T15:39:20`
2. dup=1 size=5,768,665 `chatgpt-1760342945784 - SATORI_SANDBOX.jpg`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Pictures\Pictures\ChatGPT\chatgpt-1760342945784 - SATORI_SANDBOX.jpg`
   modified: `2025-10-13T03:09:06`
3. dup=1 size=4,499,957 `chatgpt-1759667241387 - SATORI_SANDBOX.jpg`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Pictures\Pictures\ChatGPT\chatgpt-1759667241387 - SATORI_SANDBOX.jpg`
   modified: `2025-10-05T07:27:20`
4. dup=1 size=4,348,242 `chatgpt-1754611800954 - SATORI_SANDBOX.jpg`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Pictures\Pictures\ChatGPT\chatgpt-1754611800954 - SATORI_SANDBOX.jpg`
   modified: `2025-08-07T19:10:00`
5. dup=1 size=3,840,8...
```

## patent-summary.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\references\patent-summary.md

```text
# Patent Reference Summary

Generated: 2026-02-14T19:11:16
Source canonical map: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
Total references: 4

## Ranked References
1. dup=1 size=22,147 `GrecoChelix_InventionSummary 3.pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\GrecoChelix_InventionSummary 3.pdf`
   modified: `2025-12-09T07:24:06`
2. dup=1 size=18,836 `USPTO PROMPT DEFENSE KERNEL.docx`
   path: `C:\Users\ASSUR\OneDrive\Documents\USPTO PROMPT DEFENSE KERNEL.docx`
   modified: `2025-12-24T04:47:16`
3. dup=1 size=2,601 `GRECO_USPTO_Spec.pdf`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\FEF1-A987\Download\GRECO_USPTO_Spec.pdf`
   modified: `2025-12-10T15:46:38`
4. dup=1 size=1,977 `GRECO_CPU_First_Hybrid_USPTO.pdf`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\GRECO_CPU_First_Hybrid_USPTO.pdf`
   modified: `2025-12-26T12:54:43`

## Snippets (first 12)
### GrecoChelix_InventionSummary 3.pdf
Source: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\GrecoChelix_InventionSummary 3.pdf`
```text
GRECO-CHELIX...
```

## README.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\references\README.md

```text
# Topic Summaries Index

Generated from canonical reference map:
`archive_roundups/consolidated/canonical_reference_map.csv`

## Files
- `docs/references/spec-summary.md`
- `docs/references/equations-summary.md`
- `docs/references/patent-summary.md`
- `docs/references/archive-summary.md`
- `docs/references/scans-summary.md`
- `docs/references/gpt_assets-summary.md`

## Rebuild
`python .\scripts\build-topic-summaries.py`

```

## scans-summary.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\references\scans-summary.md

```text
# Scans Reference Summary

Generated: 2026-02-15T09:05:04
Source canonical map: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
Total references: 298

## Ranked References
1. dup=3 size=989,746 `2025_08_17 5_46 AM Office Lens (7).jpg`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Pictures (1)\Pictures\ChatGPT\2025_08_17 5_46 AM Office Lens (7).jpg`
   modified: `2025-08-17T05:46:32`
2. dup=2 size=9,556,138 `2025_08_08 11_21 PM Office Lens.docx`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Pictures\ChatGPT\2025_08_08 11_21 PM Office Lens.docx`
   modified: `2025-08-26T01:49:52`
3. dup=2 size=9,148,751 `2025_08_08 11_00 PM Office Lens.pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\Pictures\Satori_Shiden_Archive_Uploads\2025_08_08 11_00 PM Office Lens.pdf`
   modified: `2025-11-11T04:47:43`
4. dup=2 size=1,020,100 `scanibm internal0001.pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\HPSCANS\scanibm internal0001.pdf`
   modified: `2025-11-14T16:19:38`
5. dup=2 size=892,426 `Copy of Scanned_20250516-0620-13.jp...
```

## spec-summary.md
Path: C:\Users\Sator\OneDrive\Documents\GitHub\greco_helix8421\docs\references\spec-summary.md

```text
# Spec Reference Summary

Generated: 2026-02-14T09:16:10
Source canonical map: `C:\Users\Sator\macro-maestro\greco_helix8421\archive_roundups\consolidated\canonical_reference_map.csv`
Total references: 26

## Ranked References
1. dup=3 size=6,916 `greco_developer_integration_manual_phase_omega1 (1) (1).pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21\greco_developer_integration_manual_phase_omega1 (1) (1).pdf`
   modified: `2025-11-28T05:34:08`
2. dup=3 size=6,916 `greco_developer_integration_manual_phase_omega1 (1) (2).pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21\greco_developer_integration_manual_phase_omega1 (1) (2).pdf`
   modified: `2025-11-28T05:35:14`
3. dup=2 size=6,916 `greco_developer_integration_manual_phase_omega1 (1) (3).pdf`
   path: `C:\Users\Sator\CrossDevice\Joseph's A16\storage\Download\greco_developer_integration_manual_phase_omega1 (1) (3).pdf`
   modified: `2025-12-04T11:43:15`
4. dup=2 size=6,916 `greco_developer_integration_manual_phase_omega1 (1).pdf`
   path: `C:\Users\Sator\OneDrive\Imports\assuranceairmt@gmail.com - Google Drive\21\greco_developer_integr...
```

