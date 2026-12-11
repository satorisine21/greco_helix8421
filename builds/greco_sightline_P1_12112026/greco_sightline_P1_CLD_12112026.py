#!/usr/bin/env python3
"""GRECO SIGHT-LINE P1 (CLD 12-11-2026): Joe's drawing, read as exact geometry. Candidate; the coordinates are read off the picture.
Canvas 9x12 (3:4). Center O0=(9/2,6). Diagonals: red (0,12)->(9,0), green (0,0)->(9,12).
Sight point S (crosshair, upper left) and the magenta rail through G R E C O are knobs K1-K3."""
from fractions import Fraction as F
import json, sys
W, H = F(9), F(12); C0 = (W/2, H/2)
S = (F(3,4), F(41,4))                     # K1: crosshair read at (0.75, 10.25)
rail = lambda x: F(49,8) + x/8            # K2: magenta rail, slope 1/8, passes y=49/8 at the west wall
XS = {"G": F(3,2), "R": F(3), "E": F(9,2), "C": F(6), "O": F(15,2)}   # K3: letters 3/2 apart; E on the orange axis
LETTER = {c: ord(c) - 59 for c in "GRECO"}   # Pacific Soul v01 letter map: A=6 ... Z=31
def kiss6(v):
    t = []
    while v >= 3: q, r = divmod(v + 3, 6); t.append(r); v = q
    return t, v + 3
def d2(p, q): return (p[0]-q[0])**2 + (p[1]-q[1])**2
def side(p, a, b): return (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])
red, green = ((F(0),H),(W,F(0))), ((F(0),F(0)),(W,H))
rows = []
for k, x in XS.items():
    P = (x, rail(x))
    L2 = d2(S, P)
    rows.append({"letter": k, "map": LETTER[k], "point": [str(P[0]), str(P[1])],
                 "ray_len2_from_S": str(L2), "ray_slope": str((P[1]-S[1])/(P[0]-S[0])),
                 "ring_r2_from_center": str(d2(P, C0)),
                 "crosses_red_diag": (side(S,*red) * side(P,*red)) < 0,
                 "crosses_green_diag": (side(S,*green) * side(P,*green)) < 0,
                 "kiss6_of_map": kiss6(LETTER[k])})
word = sum(LETTER[c] for c in "GRECO")
out = {"canvas": "9x12", "center": ["9/2","6"], "S": ["3/4","41/4"],
       "S_ring_r2": str(d2(S, C0)), "rows": rows,
       "GRECO_letter_sum": word, "GRECO_sum_is_prime": all(word % p for p in range(2, int(word**.5)+1)),
       "GRECO_concat": int("".join(str(LETTER[c]) for c in "GRECO")),
       "rail_hits_center?": rail(W/2) == H/2, "rail_offset_at_center": str(rail(W/2) - H/2)}
c = out["GRECO_concat"]; out["GRECO_concat_kiss6"] = kiss6(c)
print(json.dumps(out, indent=1))
