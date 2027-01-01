#!/usr/bin/env python3
"""Empirical check of (H1): |S_q(N)| <=_eps N^eps sqrt(N/q), S_q(N)=sum_{k<N/q} mu(N-qk).

Run: python h1_check.py [N ...]
Observed (2027-01-01): N=1e4 -> max 2.49, mean 0.480; N=2e4 -> 2.40/0.480; N=5e4 -> 2.86/0.482.
"""
import math, sys

def mu_sieve(n):
    mu = [1] * (n + 1); mu[0] = 0; isp = [True] * (n + 1)
    for p in range(2, n + 1):
        if isp[p]:
            for m in range(p, n + 1, p):
                isp[m] = False; mu[m] = -mu[m]
            pp = p * p
            while pp <= n:
                for m in range(pp, n + 1, pp):
                    mu[m] = 0
                pp *= p
    return mu

for N in [int(a) for a in sys.argv[1:]] or [10000]:
    mu = mu_sieve(N)
    best = 0.0; bq = 0; tot = 0.0; cnt = 0
    for q in range(1, N + 1):
        s = sum(mu[N - q * k] for k in range(1, N // q + 1))
        r = abs(s) / math.sqrt(N / q)
        tot += r; cnt += 1
        if r > best: best, bq = r, q
    print(f"N={N}: max |S_q|/sqrt(N/q) = {best:.3f} (q={bq}), mean = {tot/cnt:.3f}")
