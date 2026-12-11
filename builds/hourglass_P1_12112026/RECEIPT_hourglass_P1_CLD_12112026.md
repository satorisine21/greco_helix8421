# RECEIPT: Hourglass / Logarithmic Growth Machine P1 (CLD, 12-11-2026)
Status: **candidate** (CLD's reading of Joe's 12-11 words; every choice is a knob K1–K8 for Joe to rule on).
Exact integers and Fractions only. 114/114 KISS-6 rebuilds exact, 0 failures.

## Joe's words (12-11)
"1 crease, 1 canvas, 6 tacoed canvases get fed into the machine through a repel state, bulb front, swing. 6 gets compared, rejected back out the 6th level down to the 9, or accepted, and the whole system grows by the ratio of the 1 ... maybe we're working in quarters at the 3 ... Does it ever reject from a 3? No ... it's spitting it out, I guess, at 88 to the wall."

## Search first (Drive)
- HIT: GRECO_TACO_BLACKHAWK_THICKNESS_OFFSET_REPORT_v0_1 (09-02). Black Hawk = the exact inverse of each accepted one-thickness step: P' = P + σh·n, back by P = P' − σh·n. The order is center-in → incenter first kiss → tangent-first → offset → Black Hawk inverse. Four 90° steps close: n0+n1+n2+n3 = 0.
- HIT: GRECO_TACO_PEEL_SIX_STACK_NOTE_v0_1. Six peel stages from 1 down to the 0.24 gate; 6 folds + 1 start = 7 recorded states.
- HIT: 04_HOURGLASS_963369. Hourglass stack dial, 3-4-5 half-stack, mirrored total 5n(n+1).
- HIT: scoop_machine_v0_CLD (12-11 night). Mandelbrot footing z → z² + 6/25, fixed points 2/5 (attract) and 3/5 (repel).
- MISS: "Wisdom Tree up/down", "CAMY", "360 playbook" by those names: 0 hits. The playbook still needs writing.

## Knobs (CLD's reading)
| K | Reading |
|---|---|
| K1 feed | master prime ladder 11, 13, 17, ... in tacoed sixes |
| K2 intake | repel footing 6/25; intake seat x = (p mod 25)/25 flows if x < 3/5 (logged only, not a gate in P1) |
| K3 compare | KISS-6 tail 4 = accept, tail 5 = reject (the two hands of the swing) |
| K4 grow | "ratio of the 1" read as ×4/3 per fold (Joe's binder B) |
| K5 bowl | from level 3 up, nothing is rejected ("a 3 never rejects") |
| K6 wall | stop when 88 pieces reach the wall |
| K7 mirror | the mirror closes when accepted = 88/2 = 44 |
| K8 fold | the unit folds up one level when a six gives ≥ half accepted (below the bowl) or all six (in the bowl) |

## Results (exact)
- 19 sixes fed (ladder primes 11 to 647). 104 accepted, 10 rejected to the 9.
- **Rejects by seat on the 9:** {1:1, 2:2, 4:2, 5:1, 7:2, 8:2}. **Seats 3, 6 and 0 got nothing.** That's a theorem, not luck: a ladder prime never sits on a wall.
- Reached the bowl (level 3) after the third six. 88 pieces to the wall: from 109 out to **641**.
- **The mirror closes at six 9, on prime 271, at level 7, radius (4/3)^7 = 16384/2187.**
- Final: level 18, radius (4/3)^18 = 68719476736/387420489.

## Surprise: "they all end in 9" is now a theorem
The Dec 7–9 harvest found a second reading of the immovables: **primes written only with the digits 0, 4, 6, 8, 9** (OEIS A061372): 89, 409, 449, 499, 809, 4049, ... There are 626 below a million.
**Every one ends in 9, forced.** A prime above 2 ends in an odd digit, and 9 is the only odd digit in {0, 4, 6, 8, 9}. That's your lock. Catch: 11 and 13 aren't in this set, so the "11 and 13 start the run" ladder and the "locked on 9" set are two different objects. Joe rules which one is "immovable", or both (ladder = road, digit set = locked seats).

## OPEN (Joe)
K1–K8; the "360 playbook" (not on Drive yet); where Black Hawk sits in the hourglass (candidate: the exact way back down for each accepted piece); whether the bowl at 88 is the equator.

## Files
hourglass_P1_CLD_12112026.py · hourglass_P1_output_12112026.json (every piece logged) · this receipt · hourglass_P1_download_all_12112026.zip
