# Where / When / Why

## WHY

This repository exists to build a deterministic, audit-friendly archive for IBM technical documents and vintage collectibles. Every ingest and processing run produces witness logs so that results are reproducible.

## WHERE

Input files live under `data/_inbox` and are ingested into `data/_store`. Reports and manifests live alongside stored assets and in `data/_reports`.

## WHEN

Each command records a UTC timestamp in the witness log and per-asset manifest. These timestamps, coupled with the Git commit hash, allow replaying any run.
