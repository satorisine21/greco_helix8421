# Detailed Restart Handoff (Paste to GPT-5)

Date: 2026-02-14  
Repo: `greco_armour21` (single git repo in this workspace)

## 0) Executive state (what matters first)

We are in one monorepo-like workspace with **three active code areas**:

1. `armor_lab/` → Python deterministic policy engine + CLI orchestration.
2. `app/` → Next.js app with a working `/armor` demo UI that evaluates prompt risk client-side.
3. `grecoarmour21/` → secondary Next.js scaffold (mostly default template).

Current practical direction is to prioritize **`armor_lab` + `app`** and make a clear keep/remove decision on `grecoarmour21` to reduce split effort.

---

## 1) What is stable right now

### `armor_lab` (stable core)
- Deterministic rule engine (`allow|review|block`) implemented in `armor_lab/armor_lab/armor/policy.py`.
- Audit object generation in `armor_lab/armor_lab/armor/audit.py`.
- YAML suite runner in `armor_lab/armor_lab/armor/runner.py` using `armor_lab/armor_lab/tests/injection.yaml`.
- CLI command surface in `armor_lab/armor_lab/cli.py`:
  - `run` (suite execution + JSON output)
  - `app` (`dev|build|lint` wrappers)
  - `git` (`status|log` wrappers)
  - `multi` (staged git + suite + parallel app tasks)

### `app` (stable demo path)
- `/armor` page exists and is functional as a deterministic screening demo.
- Local TS policy logic in `app/src/lib/armorPolicy.ts` with rule-hit details shown in UI.
- Useful for product demos and quick behavior verification.

### `grecoarmour21` (low-priority scaffold)
- Mostly default create-next-app structure.
- No comparable project-specific functionality relative to `app`.

---

## 2) Known friction / blockers

1. **Python entrypoint ergonomics**
   - `python -m armor_lab.armor_lab.cli ...` from repo root currently fails module resolution.
   - Working command uses `PYTHONPATH=armor_lab python -m armor_lab.cli ...`.
   - This is the top quality-of-life fix to unblock cleaner CI/dev usage.

2. **Policy drift risk (TS vs Python)**
   - `app/src/lib/armorPolicy.ts` and Python policy rules are not generated from one source.
   - Behavior can diverge over time unless unified.

3. **Frontend split focus**
   - Two Next apps exist (`app` and `grecoarmour21`) without a strict role boundary.

---

## 3) High-value next steps (recommended order)

### P0 — make CLI import robust
- Goal: run armor CLI from repo root without manual `PYTHONPATH`.
- Options:
  - package install workflow (`pip install -e armor_lab`) + updated docs/scripts, or
  - adjust module layout/import expectations and run command wrappers.
- Done when:
  - root-level documented command runs in clean shell and in CI.

### P1 — define single policy source of truth
- Pick authority format (YAML/JSON/Python constants).
- Generate TS and Python artifacts (or route UI to Python API for authoritative evaluation).
- Add parity test fixtures (same prompts, same expected decisions).

### P2 — decide fate of `grecoarmour21`
- Keep only if a clearly separate purpose is declared.
- Otherwise archive/remove to reduce maintenance and confusion.

### P3 — improve product/operator surface
- Add `/armor` UX upgrades: sample prompts, severity badges, audit JSON export.
- Extend `multi` command outputs for CI consumption (JUnit/NDJSON optional).

---

## 4) Commands that worked in this environment

```bash
PYTHONPATH=armor_lab python -m armor_lab.cli run --suite armor_lab/armor_lab/tests/injection.yaml --pretty true
npm --prefix app run lint
```

## 5) Command that failed (important context)

```bash
python -m armor_lab.armor_lab.cli run --suite armor_lab/armor_lab/tests/injection.yaml --pretty true
```

Failure reason: `ModuleNotFoundError` due to current package/import path expectations.

---

## 6) About the GRECO-CHELIX-10AI note you shared

You referenced a prior handoff that mentions a separate scaffold `greco-chelix-10ai/` and commit `dcfca86`.  
In **this current workspace checkout**, that directory and commit are **not present** in git history/files. Treat that as a parallel or external branch/workspace context unless/until it is added here.

Action if needed: provide/sync that branch into this repo so we can include it in the same operational summary and validation runbook.

---

## 7) Paste-ready short brief for GPT-5

We are in `greco_armour21` with three code areas: `armor_lab` (Python deterministic policy + CLI), `app` (working Next.js `/armor` client demo), and `grecoarmour21` (mostly default scaffold). Current stable path is `armor_lab + app`. Top fix: remove `PYTHONPATH` requirement for root CLI usage. Second: prevent policy drift by introducing one canonical policy source (or API-backed authoritative policy evaluation). Third: decide whether to archive/merge `grecoarmour21`. Validation currently passes via `PYTHONPATH=armor_lab python -m armor_lab.cli run --suite armor_lab/armor_lab/tests/injection.yaml --pretty true` and `npm --prefix app run lint`. The command `python -m armor_lab.armor_lab.cli ...` fails due to module path layout and should be normalized.

