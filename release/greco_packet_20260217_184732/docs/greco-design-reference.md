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
1. **Deterministic state discipline** over latent drift.
2. **Geometry-aware legitimacy** via seam/heat/lock/overlap checks.
3. **GFV/GFH identity rails** for auditable ratification.
4. **CPU-dominant reproducibility first**, optional accelerators later.

---
>>>>>>> theirs

## Source-of-truth map (current)

### 1) Core equations
- TS implementation: `app/src/lib/grecoChelix10ai.ts`
- Python implementation: `greco-governor-examples/lib/master_equations.py`
- Equation overview doc: `app/docs/greco-chelix-10ai-master-equations.md`

### 2) Governor decision layer
- TS governor interface/spec: `app/src/lib/greenZoneGovernor.ts`
- Interface doc: `app/docs/green-zone-governor-v0.1.md`
- Python reference governor: `greco-governor-examples/lib/governor.py`

<<<<<<< ours
### 3) Ratification and identity
=======
### 3) Ratification & identity
>>>>>>> theirs
- Commit ledger module: `greco-governor-examples/lib/commit_ledger.py`
- Ledger test: `greco-governor-examples/tests/test_commit_ledger.py`

### 4) Adapter demos
- SSM/Mamba example: `greco-governor-examples/examples/ssm-mamba/run_example.py`
- Vision scan example: `greco-governor-examples/examples/vision-scan/run_example.py`
- Robotics example: `greco-governor-examples/examples/robotics/run_example.py`
- Robotics runtime fast path: `greco-green-zone-robotics/track-a/stdio_governor.py`

### 5) Program planning
- Program evaluation: `app/docs/greco-program-evaluation-and-task-plan-v0.1.md`
- Machine-readable backlog: `app/docs/greco-program-task-backlog.yaml`

### 6) Operator verification
- Checklist: `docs/greco-verify.md`
- One-command helper: `scripts/greco_verify.sh`

<<<<<<< ours
=======
---

>>>>>>> theirs
## Priority interpretations (what to trust first)

If docs diverge from code, prefer in this order:
1. Tests
2. Library implementations
3. Interface/spec docs
4. Planning docs

Rationale: determinism must be proven by executable outcomes.

<<<<<<< ours
## What was added recently

1. Master-equation codification in both TS and Python.
2. Commit-only append discipline via ledger utilities.
3. GFV/GFH-bearing records in example flows.
4. Stream-mode robotics fast path with rolling metrics.
5. Program-level phased backlog for continuation and handoff.

## Immediate next build targets
=======
---

## What was added recently (latest architectural moves)

1. **Master-equation codification** in both TS + Python.
2. **Commit-only append discipline** via ledger utilities.
3. **GFV/GFH-bearing records** in example flows.
4. **Stream-mode robotics fast path** with rolling metrics.
5. **Program-level phased backlog** for continuation and handoff.

---

## Immediate next build targets (recommended)
>>>>>>> theirs

1. Add `CommitRecord` integration to all governor paths (not just examples).
2. Add invariance/property tests for seam transforms and threshold monotonicity.
3. Add deterministic replay corpus with stable hash snapshots.
4. Add claim-to-test-to-artifact matrix generator for evidence packaging.
5. Add a single app-based demo page that plays back ledgered runs.

<<<<<<< ours
## Handoff note format

When handing off, include:
1. current commit hash
2. what changed (3-5 bullets)
3. what passed (exact commands)
4. open risks/gaps
5. next 1-2 concrete tasks

This keeps design leadership continuity intact while preserving deterministic rigor.

## Archive-derived high-signal threads

Generated from local synced Google Drive/Word/scan review artifacts in `archive_roundups/knowledge`.

- Geometry-first governance is consistent across specs and equations: snap lattice, mirror symmetry, damp gates, seam locks.
- Historical archive scans reinforce provenance and continuity requirements.
- GPT image/document corpus is large, so future value depends on deterministic triage and canonicalization.

### Immediate powerful moves
- Keep deterministic gate outputs (`commit`, `reloop`, `reject`) as first-class artifacts.
- Treat "snap zone" as a measurable intersection plane, not just a visual concept.
- Link every derived claim to source path plus hash/size manifest row.

### Future-powerful moves
- Add OCR plus equation normalization pipeline for scanned PDFs into `docs/equations`.
- Add multi-run drift dashboards across atlas/governor outputs.
- Add policy simulation with replay-based counterfactuals.

### Reference assets
- Harvest manifest: `archive_roundups/knowledge/greco_satori_manifest_2026-02-14T04-06-39.csv`
- Curated shortlist: `docs/greco_repo_ingest_shortlist.md`
- Duplicate heuristics: `archive_roundups/knowledge/manifest_name_size_duplicates.csv`
- Scanner dedupe run: `archive_roundups/archive_ibm_scanner_usb_2026-02-14T10-32-32.177Z.summary.json`
=======
---

## Handoff note format (for GPT-5 continuity)

When handing off, include:
1. current commit hash
2. what changed (3–5 bullets)
3. what passed (exact commands)
4. open risks/gaps
5. next 1–2 concrete tasks

This keeps design leadership continuity intact while preserving deterministic rigor.
>>>>>>> theirs
