#!/usr/bin/env python3
"""Erdos #301: exact values f(76) = 56 (and any further witnesses below).

f(N) = largest size of A subset of {1..N} with no solution to
    1/a = 1/b_1 + ... + 1/b_k   (k >= 2, a, b_1..b_k distinct in A).

Claim verified here, unconditionally: the explicit set A76 below has
56 elements, lies in {1..76}, and contains no such equation, so
f(76) >= 56.  Combined with the VERIFIED value f(75) = 55
(erdosproblemaday.com/submission/sa0bzi, 24 Dec 2026) and
f(76) <= f(75) + 1 (delete 76 from any A in {1..76}), this gives
f(76) = 56.  The upper bound is NOT re-proved here; the witness and
its equation-freeness are.

How equation-freeness is checked exactly (stdlib only):
For each head a in A, any solution must use b > a (b < a gives
1/b > 1/a).  Two exact reductions, then an exact subset-sum:
 1. p-adic filter, iterated: if b is the unique remaining candidate
    with v_p(b) >= e > v_p(a) for some prime p, b cannot occur:
    in sum 1/b_i = 1/a the term 1/b would be the unique term of
    p-adic valuation -e < -v_p(a), forcing v_p(sum) = -e, impossible.
 2. Scale by a*L, L = lcm of the remaining candidates: the equation
    becomes the integer subset-sum sum(a*L/b_i) = L, decided by
    subset-sum DP, with a meet-in-the-middle fallback when the DP
    set grows too large.  Both are exact; no floating point anywhere.

Controls (must all behave as stated, else the script fails):
 - {1,2,3,6} is detected as containing 1 = 1/2 + 1/3 + 1/6.
 - A previously found 56-subset of {1..76} that DOES contain an
   equation (head 2) is detected as bad: the checker is not vacuous
   at this size.
 - Sensitivity: adding 3 to A76 creates an equation and is detected.

Run: python3 verify_erdos301.py   (seconds)
"""
import math
import time
from fractions import Fraction

A76 = [1, 2, 13, 17, 19, 23, 25, 26, 27, 28, 29, 31, 32, 33, 34, 35,
       36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51,
       53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68,
       69, 70, 71, 72, 73, 74, 75, 76]

# Control: a 56-subset of {1..76} that contains an equation (head 2).
BAD56 = [2, 4, 11, 13, 17, 19, 23, 25, 26, 27, 28, 29, 31, 32, 33, 34,
         35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
         51, 53, 54, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68,
         69, 70, 71, 72, 73, 74, 75, 76]

PRIMES = [p for p in range(2, 200)
          if all(p % d for d in range(2, int(p ** .5) + 1))]


def vp(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def filtered(A, a):
    cand = [b for b in A if b > a]
    changed = True
    while changed:
        changed = False
        keep = []
        for b in cand:
            bad = any(vp(b, p) > vp(a, p) and
                      sum(1 for c in cand if vp(c, p) >= vp(b, p)) == 1
                      for p in PRIMES if p <= max(cand))
            if bad:
                changed = True
            else:
                keep.append(b)
        cand = keep
    return cand


def find_equation(A, a):
    """Return B with sum(1/b) = 1/a, b in A, b > a, or None. Exact."""
    cand = filtered(A, a)
    if not cand:
        return None
    L = 1
    for b in cand:
        L = L * b // math.gcd(L, b)
    vals = [a * L // b for b in cand]
    target = L
    sums = {0: 0}
    overflow = False
    for i, v in enumerate(vals):
        new = {}
        for s, m in sums.items():
            ns = s + v
            if ns <= target and ns not in sums and ns not in new:
                new[ns] = m | (1 << i)
        sums.update(new)
        if target in sums:
            m = sums[target]
            return [cand[i] for i in range(len(cand)) if m >> i & 1]
        if len(sums) > 1500000:
            overflow = True
            break
    if not overflow:
        return None
    h = len(vals) // 2

    def subs(vs, offset):
        out = [(0, 0)]
        for i, v in enumerate(vs):
            out += [(s + v, m | (1 << (offset + i)))
                    for s, m in out if s + v <= target]
        return out

    right = {}
    for s, m in subs(vals[h:], h):
        right.setdefault(s, m)
    for s, m in subs(vals[:h], 0):
        if target - s in right:
            mm = m | right[target - s]
            return [cand[i] for i in range(len(cand)) if mm >> i & 1]
    return None


def first_equation(A):
    for a in sorted(A):
        B = find_equation(A, a)
        if B is not None:
            assert len(B) >= 2
            assert sum(Fraction(1, b) for b in B) == Fraction(1, a)
            return a, B
    return None


def main():
    t0 = time.time()
    # Controls first: the checker must catch known equations.
    hit = first_equation([1, 2, 3, 6])
    assert hit is not None, "control {1,2,3,6} not detected"
    print(f"control 1 ok: {{1,2,3,6}} contains 1/{hit[0]} = "
          + " + ".join(f"1/{b}" for b in hit[1]))
    hit = first_equation(BAD56)
    assert hit is not None, "control BAD56 not detected"
    print(f"control 2 ok: bad 56-set contains 1/{hit[0]} = "
          + " + ".join(f"1/{b}" for b in hit[1]))
    hit = first_equation(sorted(A76 + [3]))
    assert hit is not None, "sensitivity control A76+{{3}} not detected"
    print(f"control 3 ok: A76 + {{3}} contains 1/{hit[0]} = "
          + " + ".join(f"1/{b}" for b in hit[1]))

    assert len(A76) == 56 and len(set(A76)) == 56
    assert min(A76) >= 1 and max(A76) == 76
    hit = first_equation(A76)
    assert hit is None, f"equation in A76: {hit}"
    print(f"A76: 56 elements in {{1..76}}, no equation "
          f"1/a = sum 1/b_i  =>  f(76) >= 56")
    print("With f(75) = 55 (sa0bzi, VERIFIED 24 Dec 2026) and "
          "f(76) <= f(75) + 1:  f(76) = 56")
    print(f"PASS in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
