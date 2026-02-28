# Manifest Duplicates Audit (2026-02-18)

## Scope
- Source manifest: `archive_roundups/knowledge/greco_satori_manifest_latest.csv`
- Duplicate projection: `archive_roundups/knowledge/manifest_name_size_duplicates.csv`
- Run date: 2026-02-18

## Key Counts
- Duplicate rows in projection: 1365
- Unique `file_name + bytes` duplicate keys: 634
- Keys with more than 2 paths: 41
- Duplicate rows under `node_modules`: 1250 (91.58%)
- Duplicate rows outside `node_modules`: 115 (8.42%)

## Risk Signal
- Duplicate name+size groups in full manifest: 634
- Groups where same name+size maps to multiple `sha256`: 29

Interpretation: most duplicate volume is dependency/vendor noise, but 29 groups are ambiguous by `name + size` and should not be auto-treated as content-identical.

## Highest-Multiplicity Non-Node Duplicates
- `greco-next-step-loop.md, 6129` (5 paths)
- `greco-presentation-outline-v1.md, 1657` (5 paths)
- `greco-release-checklist-v1.md, 1426` (5 paths)
- `greco-design-reference.md, 6329` (5 paths)
- `greco-command-center.md, 1666` (5 paths)
- `greco-master-brief.md, 1141` (5 paths)
- `greco-verify.md, 4794` (5 paths)
- `ibm-archive-consolidation-brief.md, 5287` (5 paths)
- `greco-finalization-brief.md, 5347` (5 paths)

## Example Ambiguous Groups (Same Name+Size, Different SHA)
- `greco-finalization-brief.md` (5347 bytes): 5 paths, 4 distinct SHA
- `ibm-archive-consolidation-brief.md` (5287 bytes): 5 paths, 4 distinct SHA
- `greco-next-step-loop.md` (6129 bytes): 5 paths, 4 distinct SHA
- `greco-master-brief.md` (1141 bytes): 5 paths, 4 distinct SHA
- `README.md` (83 bytes): 6 paths, 2 distinct SHA
- `LICENSE.md` (1077 bytes): 6 paths, 2 distinct SHA

## Recommended Next Adjustments
1. Exclude `**/node_modules/**` from duplicate reporting by default.
2. Keep two classes in outputs:
   - strict duplicates: same SHA
   - weak duplicates: same name+size, different SHA
3. Promote a guardrail in ingestion scripts: never auto-collapse weak duplicates without hash confirmation.
