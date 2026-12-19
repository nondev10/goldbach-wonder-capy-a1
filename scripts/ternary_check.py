#!/usr/bin/env python3
"""Ternary (three-prime) check of the local-density product  --  OPEN THREAD.

The paper (Thm 2.9, 2.11, Cor 2.12) uses the odd-prime local-density product
    A_k(n) = prod_{p>2} alpha_p(n),
    alpha_p(n) = 1 - (-1)^k/(p-1)^k      if p does not divide n,
                 1 + (-1)^k/(p-1)^(k-1)  if p divides n,
and claims nothing about the *absolute* normalisation of the k-summand main
term.  This script measures how far that normalisation is from the naive

    R_k(n) ~ S_k(n) n^{k-1}/((k-1)! log^k n),   S_k = 2 * A_k  (p = 2 factor)

for k = 3, by exact counting.  Result (n ~ 10^5): the quotient is ~3.1 and
*constant* across n with very different divisor structure, i.e. A_3 gets the
shape right (the ratio between n = 99999 and n = 100001 is predicted 1.50,
measured 1.49) but the absolute constant is not accounted for by the p = 2
factor alone.  Left as an explicit open item: do not quote a ternary main-term
constant until this is derived.

usage: python ternary_check.py [N]
"""
import sys
import math
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100001

s = np.ones(N + 1, bool)
s[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if s[i]:
        s[i * i:: i] = False
P = np.nonzero(s)[0]
arr = P.astype(np.int64)

# A_3 on all integers <= N, by a multiplicative sieve
A = np.ones(N + 1)
for p in P[P > 2]:
    pp = float(p)
    a = 1 + 1 / (pp - 1) ** 3      # eps = (-1)^3 = -1
    b = 1 - 1 / (pp - 1) ** 2
    A[p::p] *= b / a
A *= float(np.prod(1 + 1 / (P[P > 2].astype(float) - 1) ** 3))


def R3(n):
    tot = 0
    for p in arr[arr <= n]:
        rem = n - p
        if rem < 4:
            break
        idx = arr[arr <= rem]
        tot += int(np.sum(s[rem - idx]))
    return tot


print(f"n      R3(n)          n^2/(2ln^3n)    A_3(n)    R3/(A_3*model)   3 | n ?")
for n in (9999, 10001, 99999, 100001, 100003):
    if n % 2 == 0 or n > N:
        continue
    r = R3(n)
    m = n * n / (2 * math.log(n) ** 3)
    print(f"{n:<7d}{r:<14d}{m:<15.1f}{A[n]:<10.5f}{r / (A[n] * m):<18.4f}{n % 3 == 0}")
print()
print("quotient is ~3.1 and stable -> constant missing from the normalisation,")
print("not from the local factors.  See docs/CLAIMS.md, 'open threads'.")
