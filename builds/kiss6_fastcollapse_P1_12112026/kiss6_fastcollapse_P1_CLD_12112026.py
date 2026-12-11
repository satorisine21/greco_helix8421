#!/usr/bin/env python3
"""KISS-6 FAST COLLAPSE P1 (CLD, 12-11-2026). The same tethers as the naive loop, made fast.
Naive:  while v>=3: q,r = divmod(v+3,6); tethers.append(r); v=q ; tail=v+3      -> O(n^2)
Fast:   KISS-6 = balanced base 6. Shift v by the all-3s number, take plain base-6 digits by
        divide-and-conquer over 6^(2^k) (subquadratic), then read the tethers straight off.
Every result is checked against the naive loop and by exact rebuild."""
import sys, time, random
sys.set_int_max_str_digits(0)
sys.setrecursionlimit(10000)

def naive(v):
    t = []
    while v >= 3:
        q, r = divmod(v + 3, 6); t.append(r); v = q
    return t, v + 3

def base6_digits(n, ndig):
    """Little-endian base-6 digits of 0 <= n < 6^ndig, padded to ndig. Divide and conquer."""
    if ndig <= 64:
        out = []
        for _ in range(ndig):
            n, r = divmod(n, 6); out.append(r)
        return out
    pw = [6]
    while (1 << len(pw)) < ndig: pw.append(pw[-1] * pw[-1])
    def rec(n, k):                      # n < 6^(2^(k+1)); split at 6^(2^k)
        if k < 6:
            out = []
            for _ in range(1 << (k + 1)):
                n, r = divmod(n, 6); out.append(r)
            return out
        hi, lo = divmod(n, pw[k])
        return rec(lo, k - 1) + rec(hi, k - 1)
    k = len(pw) - 1
    return rec(n, k)[:ndig]

def fast(v):
    if v < 3: return [], v + 3
    # number of tethers: smallest L with the loop ending; bound by digit count, then trim
    L = 1
    while 6 ** L < 2 * v: L *= 2
    ndig = L + 2
    M = 3 * (6 ** ndig - 1) // 5        # 333...3 in base 6
    d = base6_digits(v + M, ndig)        # balanced digit i = d[i]-3, i.e. tether r_i = d[i]
    # emulate the stop rule: the remaining value after i tethers is sum_{j>=i} (d[j]-3)*6^(j-i)
    # it stays >= 3 exactly while there are tethers left; find where the naive loop stops
    # tail value v_i = remaining; from the top, accumulate until the first i with v_i < 3
    # From the top, the remainder stays small until it first reaches >= 3. With digits in -3..2,
    # once it reaches 1 it stays >= 3 all the way down, so scan from the top with small ints only (O(n)).
    rem = 0; prev = 0; stop = 0
    for i in range(ndig - 1, -1, -1):
        prev = rem
        rem = rem * 6 + (d[i] - 3)
        if rem >= 3:
            stop = i + 1; break
    tail_val = prev
    # tethers are d[0..stop-1]; the tail = vals[stop] + 3
    return d[:stop], tail_val + 3

def rebuild(t, tail):
    v = tail - 3
    for r in reversed(t): v = 6 * v + r - 3
    return v

if __name__ == "__main__":
    random.seed(963369)
    # correctness: naive == fast on 20000 small and 200 big values
    for _ in range(20000):
        v = random.randrange(0, 10 ** random.randrange(1, 40))
        assert naive(v) == fast(v), v
    for _ in range(200):
        v = random.getrandbits(random.randrange(100, 4000))
        assert naive(v) == fast(v)
    print("agree with naive: 20200/20200")
    for bits in [10**4, 10**5, 3*10**5, 10**6]:
        v = random.getrandbits(bits) | (1 << (bits - 1))
        t0 = time.perf_counter(); t, tail = fast(v); tf = time.perf_counter() - t0
        ok = rebuild(t, tail) == v
        tn = None
        if bits <= 10**5:
            t0 = time.perf_counter(); assert naive(v) == (t, tail); tn = time.perf_counter() - t0
        print(f"bits {bits:>9,}  tethers {len(t):>9,}  fast {tf:8.3f}s  naive {('%8.3f s' % tn) if tn else '   (skip)'}  rebuild_exact {ok}")
