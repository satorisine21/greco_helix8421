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
1. Refresh inventory (`archive:roundup`).
2. Refresh knowledge harvest (`harvest-greco-assets.ps1 -Hash`).
3. Rebuild brief (`scripts/build-greco-finalization.py`).
4. Resolve highest-priority duplicate clusters.
5. Publish updated `docs` summaries with dated change notes.

## Optional Deep Analysis
- `greco-failure-atlas/` can be run for deterministic failure-route simulation and additional evidence.
- Atlas use is advisory for deeper diagnosis, not required for baseline release readiness.
