#!/usr/bin/env python3
"""GRECO Hourglass / Logarithmic Growth Machine P1 (CLD, 12-11-2026). Exact integers and Fractions only.
Joe's words (12-11): 1 crease, 1 canvas; 6 tacoed canvases fed through a repel state, bulb front, swing.
The 6 get compared: rejected back out the 6th level down to the 9, or accepted, and the whole system grows
by the ratio of the 1. Stored up top at the next fold up; maybe quarters at the 3. A 3 never rejects (it builds
the bowl). It spits out at 88 to the wall. The mirror closes at halfway.
Every reading CLD had to choose is a knob K#, for Joe to rule on. Status of the whole build: candidate.
"""
from fractions import Fraction as F
import json, sys

# ---- KISS-6 (team definition: +3, /6, remainder = tether, while >= 3; rebuild 6q + r - 3) ----
def kiss6(v):
    t = []
    while v >= 3:
        q, r = divmod(v + 3, 6); t.append(r); v = q
    return t, v + 3
def rebuild(t, tail):
    v = tail - 3
    for r in reversed(t): v = 6 * v + r - 3
    return v

def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

# ---- knobs ----
K1_FEED   = "master prime ladder 11, 13, 17, ... (primes void of 1, 2, 3, 5, 7)"
K2_REPEL  = F(6, 25)          # repel-state footing 0.24; intake seat x = (p mod 25)/25
K2_FIX    = (F(2, 5), F(3, 5))# fixed points of z -> z^2 + 6/25 (attract 2/5, repel 3/5)
K3_ACCEPT = "KISS-6 tail 4 accepted, tail 5 rejected (the two tails are the two hands of the swing)"
K4_GROW   = F(4, 3)           # 'grows by the ratio of the 1': read as Joe's binder step B, x4/3 per accepted six
K5_BOWL_LEVEL = 3             # a 3 never rejects: from level 3 up, every piece is accepted into the bowl
K6_WALL   = 88                # spits out at 88 to the wall
K7_MIRROR = "closes when the accepted count reaches half the wall, 88/2 = 44"

def run():
    log = []; p = 11; radius = F(1); level = 0
    accepted = rejected = 0; bin9 = {s: 0 for s in range(9)}; wall = []; mirror_at = None
    groups = 0; checks = {"rebuild_exact": 0, "rebuild_fail": 0}
    while len(wall) < K6_WALL:
        six = []
        while len(six) < 6:
            if is_prime(p): six.append(p)
            p += 1
        groups += 1
        acc_here = []
        for q in six:
            t, tail = kiss6(q)
            if rebuild(t, tail) == q: checks["rebuild_exact"] += 1
            else: checks["rebuild_fail"] += 1
            x = F(q % 25, 25)
            intake = "flow" if x < K2_FIX[1] else "repel-turned"
            ok = (level >= K5_BOWL_LEVEL) or (tail == 4)
            if ok: accepted += 1; acc_here.append(q); 
            else: rejected += 1; bin9[q % 9] += 1
            if ok and level >= K5_BOWL_LEVEL and len(wall) < K6_WALL: wall.append(q)
            if mirror_at is None and accepted == K6_WALL // 2: mirror_at = (groups, q, level, str(radius))
            log.append({"group": groups, "p": q, "kiss6": [t, tail], "intake_x": str(x), "intake": intake,
                        "level": level, "verdict": "accept" if ok else "reject->9", "seat9": q % 9})
        if len(acc_here) == 6 or (level < K5_BOWL_LEVEL and len(acc_here) >= 3):
            # the unit folds up one level when a group gives at least half its six (K8: half = a fold)
            radius *= K4_GROW; level += 1
    return log, dict(groups=groups, last_fed=p - 1, accepted=accepted, rejected=rejected, bin9=bin9,
                     wall_count=len(wall), wall_first=wall[:6], wall_last=wall[-6:], level=level,
                     radius=str(radius), mirror_closes_at=mirror_at, **checks)

if __name__ == "__main__":
    log, s = run()
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    json.dump({"knobs": {k: str(v) for k, v in globals().items() if k.startswith("K")}, "summary": s, "log": log},
              open(f"{out}/hourglass_P1_output_12112026.json", "w"), indent=1)
    for k, v in s.items(): print(f"{k}: {v}")
