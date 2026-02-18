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
