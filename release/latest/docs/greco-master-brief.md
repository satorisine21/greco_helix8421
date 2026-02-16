# GRECO Master Brief

Generated: 2026-02-16T00:08:46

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

