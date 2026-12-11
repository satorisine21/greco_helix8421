# RECEIPT: KISS-6 Fast Collapse P1 (CLD, 12-11-2026)
- **The idea (theorem):** KISS-6 is balanced base 6. Shift the number by the all-3s number, split it into plain base-6 digits by divide-and-conquer, and read the tethers straight off the digits.
- **Agreement with the naive loop: 20200/20200** (20000 small values, 200 values of 100–4000 bits).
- **Speed** (Python 3.13, no extra libraries):

| bits | tethers | fast | naive | rebuild exact |
|---|---|---|---|---|
| 10,000 | 3,868 | 0.001 s | 0.005 s | yes |
| 100,000 | 38,685 | 0.024 s | 0.560 s | yes |
| 300,000 | 116,056 | 0.060 s | skipped | yes |
| 1,000,000 | 386,853 | 0.397 s | skipped | yes |

- **Miss, kept:** the 10,000,000-bit run timed out at 900 s. The stall is in the plain rebuild check (it's quadratic), not in the fast collapse. Lap 2 fix: rebuild by divide-and-conquer as well.
- **Honesty note:** there's no official world record for this. The fair claim is **23× the naive loop at 100k bits**, with the gap widening as numbers grow (quadratic vs subquadratic).
