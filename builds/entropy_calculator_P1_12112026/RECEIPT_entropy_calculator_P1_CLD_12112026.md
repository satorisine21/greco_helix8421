# RECEIPT: Entropy Calculator P1 (CLD, 12-11-2026)
Status: **candidate**. One machine, five layers. Exact integers and fractions; any number marked ~ is for display only.

## Layers
1. **Normalize** (K1). A whole number stays as itself. Text becomes a base-27 lineal number (a=1..z=26, space=0).
2. **KISS-6** with the 369 face (K2: r → 3,6,9,3,6,9). The rebuild is exact on every run.
3. **Hourglass 963|369** (K3). 18 cells: 9 9 9 6 6 6 3 3 3 | 3 3 3 6 6 6 9 9 9.
4. **Equal-opposite billiard.** Ball A starts at the top dome and reads the tethers forward. Ball B starts at the bottom dome and reads them in reverse. Each step moves r+1 cells (K6), and the balls bounce off the domed ends.
   - Ring shield on the neck cells {8,9} (K4). A ball that lands there is a **reject**. It is sent back to its own 6-cell (A→4, B→13, K5) and logs a projected value (the seat number, signed by side).
   - A **collision** is counted when the balls land on the same cell or cross each other.
5. **Entropy, exact.**
   - W = N!/Πc! is an exact integer.
   - Shannon is given as 2^(N·H) = N^N/Πc^c, an exact rational.

## Single run: "dont cheat yourself treat yourself"
- 62 tethers, tail 4, rebuild exact.
- Rejects: A 9, B 5. Reject rate 7/62. Projected sum 12.
- 14 collisions (seat 3: 2, seat 6: 8, seat 9: 4).
- H ~2.475 bits/tether (the max is log2 6 ~2.585).

## Study: does the reject rate expose the entropy? (14 long strings, 1,028–3,300 tethers)
**Result: MISS as stated. Pair agreement = 1/3 (30 agree, 60 disagree, 1 tie).**
- **Observed:** the relation runs *backwards*. Low entropy means many rejects:
  - 6^1200 (H=0): 1199/1200
  - period 0011: 793/798
  - The high-entropy strings sit at about 1/6 to 1/12.
- **Why (observed):** a constant tether makes the same step every time, so the ball falls into a fixed loop through the ring. So the ring detects *loops / periodicity*, not entropy as such.
- **Second miss:** period 05 x600 has H = 1 bit but a reject rate of only 75/1199, because its step-1/step-6 loop happens to miss the ring. The reading depends on where the ring sits relative to the period.
- **Among the high-H group** (H from 2.51 to 2.585), the reject rate spreads from 88/537 to 617/2200. That spread is noise, not resolution.
- **Ruling (CLD):** as built, the reject rate is a *loop detector*. The exact entropy comes from layer 5 (W and 2^(NH)), not from the billiard.

## Knobs for Joe's ruling
| Knob | P1 choice | Options |
|---|---|---|
| K1 | base-27 lineal normalize | A: keep · B: bytes base 256 · C: your 9-12-15 canvas reading |
| K2 | face = 3·(r mod 3)+3 | A: keep · B: drop (use raw tether) · C: your 369 rule |
| K3 | 18 cells, three per seat | A: keep · B: 9 cells · C: 36 cells |
| K4 | ring on the neck {8,9} | A: keep · B: ring at the 6s · C: two rings (lap-2 pick) |
| K5 | reject → own 6-cell | A: keep · B: → mirror 6 · C: → 9 dome |
| K6 | step = r+1 | A: keep · B: step = face (3/6/9) · C: step = r, and 0 means hold |

**CLD pick for lap 2:** K4-C plus K6-B, and score the *collision* pattern instead of the reject rate. Collisions rose with H in this study (0 → 2 → 4 … ~300), which looks like the better entropy signal. Candidate; not yet tested.

## Files
- `entropy_calculator_P1_CLD_12112026.py`. Usage: `python3 … "text or number"`, or `--study`.
- `entropy_calculator_P1_output_12112026.json`
- `study_output_12112026.txt`
- `entropy_calculator_P1_download_all_12112026.zip`
