# GRECO Program Evaluation & Task Plan (v0.1)

## Purpose

This document evaluates current conclusions from our discussions against what is implemented in-repo, then defines a concrete task sequence to build a durable, deterministic, CPU-dominant GRECO stack.

## Executive alignment check

### Confirmed aligned conclusions

1. **Governor role is complementary, not replacement**
   - We treat Green Zone as a deterministic legitimacy gate that sits between model/controller proposals and committed truth.
2. **Deterministic decision contract is mandatory**
   - `COMMIT/SNAP/DAMP/RELOOP/REJECT` remains the control vocabulary.
3. **Geometry-first safety framing is the adoption wedge**
   - We continue mapping to CBF/safety-filter language for industrial translation.
4. **Cross-domain adapters are required**
   - SSM/Mamba, vision scan scheduling, and robotics command gating remain first-class lanes.
5. **GFV/GFH should be central identity rails**
   - Commit-worthy state should be tied to deterministic IDs/hashes and auditability.
6. **Master equations must be executable and testable**
   - Laws are implemented and now require stronger property/invariance testing coverage.

### Added refinements (this evaluation)

1. **Program must be staged as a product stack, not just code fragments**
   - Add explicit architecture, demos, docs, and claim-evidence artifacts.
2. **Every repo needs a measurable “Definition of Done”**
   - Include benchmark, determinism checks, and safety traceability outputs.
3. **Patent/claims evidence must be generated from tests/artifacts**
   - Build repeatable evidence outputs (tables, logs, deterministic transcripts).
4. **CPU-dominant path should be explicit in benchmarks**
   - Add CPU-first performance and determinism harnesses before GPU optimizations.

## Current repo status summary

### Strengths already in place

- Green Zone governor API/spec with deterministic gate order.
- Multi-repo scaffolds for examples, robotics runtime, and ingestion pipeline.
- Master-equation codification in TS + Python.
- Baseline fixture tests and equation checks.

### Gaps to close next

1. **GFV/GFH lifecycle integration gap**
   - Hash/id exists in helpers but is not yet enforced throughout governor commit paths.
2. **No unified “commit ledger” abstraction**
   - Need append-only ratification record schema and tooling.
3. **Property tests are thin**
   - Need invariance checks (rotation/mirror consistency, threshold monotonicity).
4. **Demo website and PDF packaging not yet wired**
   - Need one narrative site and one investor/patent-style export pack.
5. **USPTO-ready claim-evidence mapping missing**
   - Need claims table linked to executable tests and artifacts.

## Work breakdown structure (WBS)

## Phase A — Deterministic core hardening

### A1. GFV/GFH commit discipline
- Build `CommitRecord` schema with fields:
  - `proposal_id`, `decision`, `gfv`, `gfh`, `reason_codes`, `timestamp`, `input_digest`
- Enforce: only `COMMIT` can append ratified state.

### A2. Invariance/property test suite
- Add tests for:
  - seam transform invertibility checks
  - monotonic behavior around `eps/kappa`
  - deterministic replay consistency across runs
  - VERM45 and M45 stability constraints

### A3. Deterministic replay harness
- Input corpus + fixed seeds + snapshot outputs.
- CI should fail on non-deterministic drift.

## Phase B — Domain adapters to “demo quality”

### B1. SSM/Mamba adapter demo
- Add synthetic drift/perturbation tracks.
- Report accepted/snapped/rejected rates.

### B2. Vision scan adapter demo
- 16/32 wedge schedules with seam switching stress tests.
- Emit damp masks + heat trajectories as charts.

### B3. Robotics adapter demo
- Track A stream server mode + replay bundles.
- Track B ROS2 node: verdict telemetry payload standardization.

## Phase C — Productization and communication

### C1. Demonstration website
- One narrative app with:
  - interactive governor playground
  - equation explorer
  - adapter demos with downloadable logs

### C2. PDF presentation pack
- exportable deck:
  - problem framing
  - architecture
  - deterministic evidence
  - benchmark summary

### C3. Claim-proof package (USPTO-style support)
- “Claim -> test -> artifact” index.
- auto-generate evidence references from CI outputs.

## Phase D — Bitcoin/security lane

### D1. Wallet/data guardrail profile
- Define strict lock templates and rejection conditions.
- Add offline-first deterministic signing pre-check patterns.

### D2. Security regression set
- adversarial prompt/action attempts
- unauthorized transition attempts
- ledger tamper detection checks

## Definitions of Done (per lane)

### Core
- 100% deterministic replay on fixed corpus.
- property tests passing.
- ratified commit ledger generated.

### Adapters
- reproducible demos with saved artifacts.
- pass/fail acceptance metrics tracked.

### Product/Comms
- website walkthrough runnable locally.
- PDF export generated from source.
- claim-evidence table generated automatically.

## Next 2-sprint recommendation

### Sprint 1
1. Implement `CommitRecord` + append-only ledger tooling.
2. Wire governor decisions to ledger in examples/robotics paths.
3. Add invariance test pack and CI checks.

### Sprint 2
1. Build adapter metrics dashboards (SSM/vision/robotics).
2. Publish first website “deterministic governor” demo pages.
3. Generate first claim-evidence PDF bundle.

## Decision notes for GPT-5 lead handoff

- Preserve current decision contract and gate order as stable base.
- Treat GFV/GFH as mandatory commit-identity rails in next increment.
- Prioritize deterministic replay + claim-evidence generation before feature sprawl.
- Keep CPU-dominant benchmark lanes explicit and first-class.
