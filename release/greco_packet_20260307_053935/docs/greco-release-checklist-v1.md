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
- [ ] Strip secrets from `.env.local` and local-only credentials.
- [ ] Confirm private/patent-adjacent materials are classified before external sharing.
- [ ] Produce final zip/report package with docs + evidence + run commands.
