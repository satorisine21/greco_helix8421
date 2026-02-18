<<<<<<< ours
# Recent Repo Summary

Generated: 2026-02-17T19:40:06

## Material Snapshot
- `greco_finishup_intake.csv` rows: 240
- Intake gates: commit=21, reloop=219, reject=0
- `ibm_archive_master.csv` rows: 2448
- `canonical_reference_map.csv` rows: 1105

## Multi-Pass Intake
- Pass 1 (scan): files scanned=36, candidates=24
- Pass 2 (delta): changed/new since previous run=9
- Previous summary timestamp: 2026-02-17T18:50:53
- Pass 3 (application): targets selected=3

## Latest Material Changes
1. `docs/greco-next-step-loop.md` | modified=2026-02-17T19:40:06 | bytes=6,129 [NEW]
2. `docs/greco-finishup-intake.md` | modified=2026-02-17T19:40:05 | bytes=15,659 [NEW]
3. `archive_roundups/consolidated/greco_finishup_intake.csv` | modified=2026-02-17T19:40:05 | bytes=75,257 [NEW]
4. `docs/reference-material-index.md` | modified=2026-02-17T19:40:05 | bytes=23,074 [NEW]
5. `archive_roundups/consolidated/canonical_reference_map.csv` | modified=2026-02-17T19:40:05 | bytes=317,681 [NEW]
6. `docs/greco-finalization-brief.md` | modified=2026-02-17T19:40:05 | bytes=5,347 [NEW]
7. `docs/ibm-archive-consolidation-brief.md` | modified=2026-02-17T19:40:04 | bytes=5,287 [NEW]
8. `archive_roundups/consolidated/ibm_archive_master.csv` | modified=2026-02-17T19:40:04 | bytes=897,452 [NEW]
9. `archive_roundups/consolidated/assur_ibm_inventory.csv` | modified=2026-02-17T19:40:04 | bytes=470,657 [NEW]
10. `docs/greco-master-brief.md` | modified=2026-02-17T18:47:32 | bytes=1,141
11. `archive_roundups/consolidated/out/ibm_archive_master.csv.sha256.txt` | modified=2026-02-15T19:27:22 | bytes=89
12. `archive_roundups/consolidated/out/canonical_reference_map.csv.sha256.txt` | modified=2026-02-15T19:27:22 | bytes=94
13. `archive_roundups/consolidated/out/SHA256SUMS.txt` | modified=2026-02-15T19:27:08 | bytes=251
14. `archive_roundups/consolidated/out/ibm_archive_master.csv` | modified=2026-02-15T19:27:08 | bytes=897,452
15. `archive_roundups/consolidated/out/canonical_reference_map.csv` | modified=2026-02-15T19:27:08 | bytes=317,681
16. `docs/references/gpt_assets-summary.md` | modified=2026-02-15T09:05:04 | bytes=9,554
17. `docs/references/scans-summary.md` | modified=2026-02-15T09:05:04 | bytes=24,164
18. `archive_roundups/consolidated/pdf_text_cache.csv` | modified=2026-02-15T09:05:04 | bytes=22,049
19. `docs/references/archive-summary.md` | modified=2026-02-15T09:05:04 | bytes=22,447
20. `docs/references/patent-summary.md` | modified=2026-02-14T23:46:26 | bytes=5,398
21. `docs/greco-verify.md` | modified=2026-02-14T23:15:48 | bytes=4,794
22. `docs/reverse-radius-ibm-brief.md` | modified=2026-02-14T19:41:00 | bytes=8,690
23. `docs/references/equations-summary.md` | modified=2026-02-14T19:11:16 | bytes=4,570
24. `docs/references/spec-summary.md` | modified=2026-02-14T19:11:16 | bytes=25,343

## Delta Since Last Run
1. `docs/greco-next-step-loop.md` | modified=2026-02-17T19:40:06 | change=updated_since_last_run
2. `docs/greco-finishup-intake.md` | modified=2026-02-17T19:40:05 | change=updated_since_last_run
3. `archive_roundups/consolidated/greco_finishup_intake.csv` | modified=2026-02-17T19:40:05 | change=updated_since_last_run
4. `docs/reference-material-index.md` | modified=2026-02-17T19:40:05 | change=updated_since_last_run
5. `archive_roundups/consolidated/canonical_reference_map.csv` | modified=2026-02-17T19:40:05 | change=updated_since_last_run
6. `docs/greco-finalization-brief.md` | modified=2026-02-17T19:40:05 | change=updated_since_last_run
7. `docs/ibm-archive-consolidation-brief.md` | modified=2026-02-17T19:40:04 | change=updated_since_last_run
8. `archive_roundups/consolidated/ibm_archive_master.csv` | modified=2026-02-17T19:40:04 | change=updated_since_last_run
9. `archive_roundups/consolidated/assur_ibm_inventory.csv` | modified=2026-02-17T19:40:04 | change=updated_since_last_run

## Application Decisions
- `app/docs/recent_repo_summary.md` <- impacted_materials=9 | decision=sync
- `grecoarmour21/public/briefs/recent_repo_summary.json` <- impacted_materials=9 | decision=sync
- `grecoarmour21/public/briefs/recent_repo_summary.md` <- impacted_materials=9 | decision=sync

## Repo Application Map
- Root reporting artifact: `reports/recent_repo_summary.md` + `reports/recent_repo_summary.json`
- App context sync: `app/docs/recent_repo_summary.md`
- Frontend sync: `grecoarmour21/public/briefs/recent_repo_summary.md` + `grecoarmour21/public/briefs/recent_repo_summary.json`

## Loop Command
`python .\scripts\sync-repo-materials.py`
=======
# Mission Handoff v2 (Paste to GPT-5)

Date: 2026-02-14  
Repository: `greco_armour21` (single repo in this workspace)  
Branch observed: `work`

## 1) Topline Situation (30-second read)

This repo currently behaves like a focused platform with one strong backend policy engine and one practical frontend demo:

- **`armor_lab/`** = deterministic policy evaluation + audit + orchestration CLI (**core operational asset**).
- **`app/`** = Next.js UI with a working `/armor` page for deterministic prompt-screening demo (**primary frontend path**).
- **`grecoarmour21/`** = mostly default Next.js scaffold (**decision needed: archive vs repurpose**).

### Strategic stance right now
1. Treat **`armor_lab + app` as primary product line**.
2. Remove friction in Python CLI usage (entrypoint/import ergonomics).
3. Prevent policy drift between Python and TypeScript.
4. Make an explicit decision on `grecoarmour21` to reduce duplicate maintenance.

---

## 2) Current State by Area

### A) `armor_lab/` (Python core)

**What is already working**
- Deterministic rule evaluation with explicit decisions (`allow`, `review`, `block`).
- Audit generation with deterministic metadata and sorted hits.
- YAML suite execution (`injection_smoke`) via runner.
- CLI stages for:
  - armor run
  - app task wrappers (`dev/build/lint`)
  - git wrappers (`status/log`)
  - multi-stage orchestration (git + suite + parallel app tasks).

**Why this matters**
- This is the best foundation for trusted policy behavior, repeatability, and CI automation.

**Primary gap**
- Root-level CLI invocation has import-path friction unless `PYTHONPATH=armor_lab` is set.

### B) `app/` (Next.js demo)

**What is already working**
- `/armor` route supports live prompt input and shows:
  - decision,
  - hit count,
  - per-rule explanation/evidence.

**Why this matters**
- Fast visibility for stakeholder demos and quick policy behavior checks.

**Primary gap**
- Rule logic is local TS and can drift from Python policy authority.

### C) `grecoarmour21/` (secondary app)

**What is already working**
- Project scaffolding only.

**Primary gap**
- No clear differentiated role compared with `app/`.

---

## 3) Confirmed Validation Snapshot

### Passing commands
```bash
PYTHONPATH=armor_lab python -m armor_lab.cli run --suite armor_lab/armor_lab/tests/injection.yaml --pretty true
npm --prefix app run lint
```

### Failing command (important)
```bash
python -m armor_lab.armor_lab.cli run --suite armor_lab/armor_lab/tests/injection.yaml --pretty true
```

Failure class: `ModuleNotFoundError` (package/module path expectation mismatch from repo root).

---

## 4) Priority Plan (Execution Order)

## P0 — Fix root CLI ergonomics (highest leverage)
**Goal:** one clean command from repo root without manual `PYTHONPATH`.  
**Definition of done:** documented command runs locally and in CI.

Suggested approaches:
1. Standardize editable install workflow (`pip install -e armor_lab`) + docs.
2. Normalize module imports/layout so direct module execution is stable.
3. Add a thin repo-root helper script to enforce one canonical invocation path.

## P1 — Establish one policy source of truth
**Goal:** eliminate Python/TS policy drift.  
**Definition of done:** same prompt fixtures yield same decisions across both environments.

Suggested approaches:
1. Canonical policy data (YAML/JSON) + generation to TS/Python.
2. Or make app call Python service endpoint for authoritative decisioning.
3. Add parity fixtures + CI gate.

## P2 — Rationalize frontend surface
**Goal:** reduce duplicated app maintenance.  
**Definition of done:** documented decision for `grecoarmour21` (archive/merge/repurpose).

## P3 — Raise demo + operator quality
**Goal:** improve explainability and operational output.  
**Definition of done:**
- `/armor` adds sample prompts + severity visuals + exportable audit,
- CLI supports CI-friendly report format (e.g., JUnit/NDJSON).

---

## 5) Decision Log (for GPT-5 to continue cleanly)

- **Decision:** `armor_lab` is the deterministic authority anchor.
- **Decision:** `app` is current live demo channel.
- **Open decision:** keep/retire/repurpose `grecoarmour21`.
- **Open decision:** policy source strategy (generate artifacts vs API authority).

---

## 6) Risks and Mitigations

1. **Risk:** rule drift causes inconsistent behavior between UI and backend.  
   **Mitigation:** parity fixtures + single policy authority.

2. **Risk:** CLI usability friction slows onboarding and CI reliability.  
   **Mitigation:** one canonical invocation path + docs + CI command lock.

3. **Risk:** dual frontend trees split effort.  
   **Mitigation:** explicit architecture decision memo + deprecation path.

---

## 7) Ready-to-Paste GPT-5 Prompt

Use this as the first message to GPT-5:

> We are in repo `greco_armour21` with three areas: `armor_lab` (deterministic policy + audit + CLI), `app` (working Next.js `/armor` demo), and `grecoarmour21` (mostly scaffold). Primary direction is `armor_lab + app`. Current top blocker is root CLI ergonomics: `python -m armor_lab.armor_lab.cli ...` fails, while `PYTHONPATH=armor_lab python -m armor_lab.cli ...` passes. Next priorities: (1) normalize CLI entrypoint, (2) define single policy source of truth for Python/TS parity, (3) decide fate of `grecoarmour21`, (4) improve `/armor` explainability and CI report outputs. Propose the minimal-change implementation plan and a CI-safe validation sequence.

---

## 8) Note on external context you mentioned

The referenced `greco-chelix-10ai/` scaffold and commit `dcfca86` are **not present in this checkout**. If needed for unified planning, sync that branch/workspace into this repo context before integrated validation.
>>>>>>> theirs

