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
- Explain restart condition (`CenterLocked && AxisLocked && AngleSnapped`).
- Show one `report.json` and `report.md` run.
- Show acceptance thresholds from `docs/greco-verify.md`.

## Slide 7: Release workflow
- Checklist-driven release from `docs/greco-release-checklist-v1.md`.
- Outputs: docs packet, evidence packet, and command log.

## Slide 8: Next phase
- Automated dedupe resolution assistant.
- Supabase-backed provenance query surface.
- One-click regeneration of all docs/brief artifacts.
