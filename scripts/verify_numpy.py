#!/usr/bin/env python3
"""Independent cross-check of the Goldbach ladder with a *different algorithm*.

The C program (`goldbach_verify.c`) searches, for each even n, a small prime p
and tests n - p for primality.  This script does the opposite: it fixes a set of
small primes p and marks the whole translated set {p + q : q prime} as covered,
block by block, then looks for uncovered even numbers.

Two different algorithms agreeing on the same range is much stronger evidence
than one program run twice.

Usage: python verify_numpy.py N [BLOCK]
"""
import sys
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**9
BLOCK = int(sys.argv[2]) if len(sys.argv) > 2 else 100_000_000

# primes below 2000 (covers the observed record minimal summand 1877 up to 1e10)
LIM = 2000
sieve = np.ones(LIM, bool)
sieve[:2] = False
for i in range(2, int(LIM**0.5) + 1):
    if sieve[i]:
        sieve[i * i :: i] = False
small = np.flatnonzero(sieve)
print(f"cross-check with {len(small)} small primes < {LIM}, range to {N:,}", flush=True)

max_p_min = 0
argmax = 0
for base in range(0, N + 1, BLOCK):
    lo, hi = base, min(base + BLOCK, N)
    wlo = max(0, lo - LIM)          # sieve window starts a bit early so that
    size = hi - wlo + 1             # witnesses q = n - p with q < lo are seen
    covered = np.zeros(hi - lo + 1, bool)
    is_p = np.ones(size, bool)
    if wlo == 0:
        is_p[0] = False
        is_p[1] = False
    root = int(hi**0.5) + 1
    for d in range(2, root):
        start = max(d * d, ((wlo + d - 1) // d) * d)
        if start <= hi:
            is_p[start - wlo :: d] = False
    qv = np.flatnonzero(is_p) + wlo
    qv = qv[qv >= 2]
    nlo = max(4, lo + (lo % 2))
    for p in small:
        nv = p + qv
        nv = nv[(nv >= nlo) & ((nv & 1) == 0) & (nv <= hi)]
        if nv.size:
            covered[nv - lo] = True
    evens = np.arange(max(4, lo + (lo % 2)), hi + 1, 2)
    if evens.size == 0:
        continue
    bad = evens[~covered[evens - lo]]
    if bad.size:
        print("COUNTEREXAMPLE CANDIDATE:", bad[:5], flush=True)
        sys.exit(3)
    print(f"  [{lo:,}, {hi:,}] ok", flush=True)

print("all even n <= N covered by p + q with p < %d: OK" % LIM)
