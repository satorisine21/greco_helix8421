# Where / When

## Where this repo fits

This is the **proof + adoption layer** for Green Zone Governor. It demonstrates behavior and integration shape before production wiring.

## When to use it

Use this repo when you need to show in under a minute:

1. Deterministic gate order (`lock -> heat -> overlap -> seam`)
2. Explicit verdict outputs (`COMMIT/SNAP/DAMP/RELOOP/REJECT`)
3. How domain adapters consume verdicts

## Typical lifecycle

1. Validate new governor parameter profile against `fixtures/`
2. Re-run domain examples to ensure no regressions
3. Promote stable profile into runtime repos (e.g., robotics package)
