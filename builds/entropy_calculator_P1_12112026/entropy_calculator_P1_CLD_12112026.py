#!/usr/bin/env python3
"""GRECO Entropy Calculator P1 (CLD, 12-11-2026). One machine, five layers. Exact integers / Fractions.
Joe's words: "putting a true 369 signature KISS6 into the 963 then mirrored 369 hourglass and running an equal
opposite billiard from domed ends and comparing where these things are colliding, and by adding a ring in specific
spots and making it more of a shielded flat area, the times that the tether goes into that area and it gets rejected
back to the 6 as a projected value, that value exposes the entropy on long strings exact."
Every choice CLD made is a knob K#. Status: candidate. Display decimals are marked ~ and are never used in a result.

Usage:  python3 entropy_calculator_P1_CLD_12112026.py "any text or whole number"
        python3 entropy_calculator_P1_CLD_12112026.py --study      (does the machine track true entropy?)
"""
from fractions import Fraction as F
from math import factorial, isqrt
import sys, json
sys.set_int_max_str_digits(0)

# ---------- Layer 1: normalize ----------
def normalize(s):
    """K1: a whole number stays itself; text -> lineal ring numerator (a=1..z=26, space=0, base 27)."""
    s = s.strip()
    if s.lstrip('-').isdigit(): return abs(int(s)), "whole number"
    k = 0
    for c in s.lower():
        if 'a' <= c <= 'z': k = k * 27 + (ord(c) - 96)
        elif c == ' ': k = k * 27
    return k, "lineal ring (base 27)"

# ---------- Layer 2: KISS-6 signature ----------
def kiss6(v):
    t = []
    while v >= 3:
        q, r = divmod(v + 3, 6); t.append(r); v = q
    return t, v + 3
def rebuild(t, tail):
    v = tail - 3
    for r in reversed(t): v = 6 * v + r - 3
    return v
SIG369 = {0: 3, 1: 6, 2: 9, 3: 3, 4: 6, 5: 9}   # K2: the 369 face of a tether = 3*(r mod 3)+3; r//3 is the side (in/out)

# ---------- Layer 3: the 963 | 369 hourglass ----------
CELLS = 18                                       # K3: 9 6 3 | 3 6 9, three cells per seat
SEAT = [9]*3 + [6]*3 + [3]*3 + [3]*3 + [6]*3 + [9]*3
RING = {8, 9}                                    # K4: the shielded flat ring sits on the neck (the two 3s meeting)
SIX = {"A": 4, "B": 13}                          # K5: 'rejected back to the 6' = the middle 6-cell on the ball's own side

def bounce(pos, step, d):
    """Domed ends reflect: move step cells, turning around at 0 and CELLS-1."""
    for _ in range(step):
        if not 0 <= pos + d <= CELLS - 1: d = -d
        pos += d
    return pos, d

# ---------- Layer 4: equal-opposite billiard ----------
def billiard(t):
    """Ball A from the top dome reads the tethers forward; ball B from the bottom dome reads them reversed.
    K6: each step moves r+1 cells (a tether of 0 still moves one click)."""
    a, da, b, db = 0, 1, CELLS - 1, -1
    rej = {"A": 0, "B": 0}; proj = []; coll = []
    n = len(t)
    for i in range(n):
        a0, b0 = a, b
        a, da = bounce(a, t[i] + 1, da)
        b, db = bounce(b, t[n - 1 - i] + 1, db)
        for name in ("A", "B"):
            p = a if name == "A" else b
            if p in RING:
                proj.append(SEAT[p] * (1 if name == "A" else -1))   # projected value, signed by side
                rej[name] += 1
                if name == "A": a = SIX["A"]
                else: b = SIX["B"]
        if a == b or (a0 - b0) * (a - b) < 0: coll.append((i, SEAT[a]))
    return rej, proj, coll

# ---------- Layer 5: entropy, exact ----------
def entropy_exact(t):
    """Two exact readings of the tether string (alphabet 0..5):
    W = multinomial N!/prod(c!) = how many strings share these counts (log2 W = combinatorial entropy, exact integer W);
    Shannon: 2^(N*H) = N^N / prod(c^c), an exact rational. Bits shown ~ for display only."""
    n = len(t); c = [t.count(r) for r in range(6)]
    W = factorial(n)
    for x in c: W //= factorial(x)
    num = n ** n; den = 1
    for x in c:
        if x: den *= x ** x
    return c, W, F(num, den)

def bits(q):   # display only: log2 of a positive rational, ~6 places, via integer lengths
    if isinstance(q, int): q = F(q)
    if q <= 1: return 0.0
    import math
    return math.log2(q.numerator) - math.log2(q.denominator)

def run(s):
    v, how = normalize(s)
    if v < 3: return {"input": s, "note": "value below 3: KISS-6 has no tethers"}
    t, tail = kiss6(v)
    assert rebuild(t, tail) == v
    rej, proj, coll = billiard(t)
    c, W, S = entropy_exact(t)
    n = len(t); R = rej["A"] + rej["B"]
    return {
        "1_normalize": {"input": s[:60], "how": how, "digits": len(str(v))},
        "2_kiss6": {"tethers": n, "tail": tail, "rebuild_exact": True, "first_12": t[:12],
                    "sig369_first_12": [SIG369[r] for r in t[:12]]},
        "3_4_billiard": {"rejects_A": rej["A"], "rejects_B": rej["B"], "reject_rate": str(F(R, 2 * n)),
                         "projected_sum": sum(proj), "collisions": len(coll),
                         "collision_seats": {s_: sum(1 for _, x in coll if x == s_) for s_ in (3, 6, 9)}},
        "5_entropy": {"counts_0to5": c, "W_digits": len(str(W)),
                      "log2W_per_tether~": round(bits(W) / n, 6),
                      "shannon_2^(N*H)_digits": len(str(S.numerator)),
                      "H_bits_per_tether~": round(bits(S) / n, 6), "max_bits~(log2 6)": round(bits(6), 6),
                      "machine_reading": str(F(R, 2 * n)), "machine_note": "reject rate; see --study for how well it tracks H"},
    }

# ---------- study: does the reject rate expose entropy? ----------
def isqrt_digits(k):  # sqrt(2) to k digits, exact integer
    return isqrt(2 * 10 ** (2 * k))
def study():
    rows = []
    feeds = [
        ("6^1200 (pure power of 6)", 6 ** 1200),
        ("6^1200 - 1", 6 ** 1200 - 1),
        ("period 012345 x200", int("".join("012345" * 200), 6)),
        ("period 0011 x300", int("0011" * 300, 6)),
        ("period 05 x600", int("05" * 600, 6)),
        ("2^3000", 2 ** 3000), ("3^2000", 3 ** 2000), ("7^1300", 7 ** 1300),
        ("1000!", factorial(1000)),
        ("sqrt2 x 10^900", isqrt_digits(900)),
        ("repunit 10^900/9", (10 ** 900 - 1) // 9),
        ("Fib(4000)", None),
        ("text: one rule", "dont cheat yourself treat yourself and have fun " * 12),
        ("text: x solves", "i dont solve for x x solves for me " * 16),
    ]
    a, b = 0, 1
    for _ in range(4000): a, b = b, a + b
    feeds[11] = ("Fib(4000)", a)
    for name, val in feeds:
        r = run(str(val)) if isinstance(val, int) else run(val)
        e = r["5_entropy"]; m = r["3_4_billiard"]
        rows.append((name, r["2_kiss6"]["tethers"], e["H_bits_per_tether~"], F(m["reject_rate"]), m["collisions"]))
    # rank agreement (exact): over all pairs with different H, how often does a higher H give a higher reject rate?
    agree = disagree = ties = 0
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            dh = rows[i][2] - rows[j][2]; dr = rows[i][3] - rows[j][3]
            if dh == 0 or dr == 0: ties += 1
            elif (dh > 0) == (dr > 0): agree += 1
            else: disagree += 1
    return rows, agree, disagree, ties

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--study":
        rows, ag, dis, ti = study()
        print(f"{'feed':28s} {'N':>5s} {'H~bits':>8s} {'reject rate':>12s} {'coll':>5s}")
        for n_, N, H, R, C in sorted(rows, key=lambda r: r[2]):
            print(f"{n_:28s} {N:5d} {H:8.4f} {str(R):>12s} {C:5d}")
        print(f"pairs: agree {ag}, disagree {dis}, ties {ti}; agreement share = {F(ag, ag + dis) if ag + dis else 'n/a'}")
    else:
        print(json.dumps(run(" ".join(sys.argv[1:]) or "greco"), indent=1))
