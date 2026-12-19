#!/usr/bin/env python3
"""Exact moments of the Goldbach singular series  (paper: Thm 3.8, Cor 3.9, Rem 3.10).

Computes, for primes p <= PMAX,
    C_f  = prod (1 + 1/(p(p-2)))                      (mean of f over odd n)
    D_f  = prod (1 + ((p-1)/(p-2))^2 - 1)/p)          (mean of f^2)
    T_f  = prod (1 + ((p-1)/(p-2))^3 - 1)/p)          (mean of f^3)
    kappa_j = cumulants of log f  (j = 1..4)
and compares them with the empirical moments over even n <= NMAX, and with the
log-normal law matched in mean and variance (which the paper refutes).

No third-party dependency beyond numpy.  Runtime ~1-2 min at the defaults.
"""
import sys
import math
import numpy as np

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 2 * 10 ** 6


def primes_upto(n):
    s = np.ones(n + 1, bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i:: i] = False
    return np.nonzero(s)[0]


Pint = primes_upto(PMAX)
Pint = Pint[Pint > 2]
P = Pint.astype(np.float64)
c = (P - 1) / (P - 2)
ell = np.log(c)

Pi2 = float(np.prod(1 - 1 / (P - 1) ** 2))
Cf = float(np.prod(1 + 1 / (P * (P - 2))))
Df = float(np.prod(1 + (c * c - 1) / P))
Tf = float(np.prod(1 + (c ** 3 - 1) / P))
Qf = float(np.prod(1 + (c ** 4 - 1) / P))

k1 = float(np.sum(ell / P))
k2 = float(np.sum(ell ** 2 * (1 / P - 1 / P ** 2)))
k3 = float(np.sum(ell ** 3 * (1 / P - 3 / P ** 2 + 2 / P ** 3)))
k4 = float(np.sum(ell ** 4 * (1 / P - 7 / P ** 2 + 12 / P ** 3 - 6 / P ** 4)))

print(f"primes used: p <= {PMAX}  ({len(P)})")
print(f"P_2                  = {Pi2:.12f}")
print(f"C_f  (mean f)        = {Cf:.12f}")
print(f"D_f  (mean f^2)      = {Df:.12f}")
print(f"T_f  (mean f^3)      = {Tf:.12f}")
print(f"Q_f  (mean f^4)      = {Qf:.12f}")
print(f"P_2 * C_f            = {Pi2 * Cf:.12f}   (= 1 exactly)")
print()
print("Laplace transform M(t) = (2P_2)^t * prod (1 + (c_p^t - 1)/p)")
for t in (1, 2, 3, 4):
    m = (2 * Pi2) ** t * float(np.prod(1 + (c ** t - 1) / P))
    print(f"  M({t}) = {m:.9f}")
print()
print("cumulants of log(S/(2P_2)): the limit law, exact")
print(f"  kappa_1 = {k1:.7f}   kappa_2 = {k2:.7f}   kappa_3 = {k3:.7f}   kappa_4 = {k4:.7f}")
print(f"  mean log S = log(2P_2) + kappa_1 = {math.log(2 * Pi2) + k1:.9f}")
print()
print("log-normal with the same mean and variance would give")
print(f"  E[S^2] = {4 * math.exp(k2):.6f}   (exact {float(np.prod(1 + (c**2 - 1)/P)) * (2*Pi2)**2:.6f})")
print(f"  E[S^3] = {8 * math.exp(3 * k2):.6f}   (exact {(2*Pi2)**3 * Tf:.6f})")

# empirical moments over even n <= NMAX
S = np.ones(NMAX + 1)
for p in Pint[Pint <= NMAX]:
    S[p::p] *= (p - 1) / (p - 2)
ev = np.arange(4, NMAX + 1, 2)
f = S[ev]
print()
print(f"empirical moments of f over the {len(ev)} even n <= {NMAX}")
print(f"  E[f]   = {f.mean():.6f}   (exact {Cf:.6f})")
print(f"  E[f^2] = {(f**2).mean():.6f}   (exact {Df:.6f})")
print(f"  E[f^3] = {(f**3).mean():.6f}   (exact {Tf:.6f})")
print(f"  mean log f = {np.log(f).mean():.6f}  (exact {k1:.6f})")
print(f"  var  log f = {np.log(f).var():.6f}  (exact {k2:.6f})")

# ---------------------------------------------------------------- k-family
# Theorem 2.7 / 2.9 of the paper: local factors, their exact means, and the
# dichotomy between k = 2 (unbounded singular series) and k >= 3 (bounded).
print()
print("k-family: a_p = 1 - (-1)^k/(p-1)^k, b_p = 1 + (-1)^k/(p-1)^(k-1), c_p = b_p/a_p")
print("column 'mean c' is the arithmetic mean of prod_{p|n} c_p, exact and empirical")
for k in (2, 3, 4, 5):
    eps = (-1.0) ** k
    a = 1 - eps / (P - 1) ** k
    b = 1 + eps / (P - 1) ** (k - 1)
    cc = b / a
    prod_a = float(np.prod(a))
    mean_c = float(np.prod(1 + (cc - 1) / P))
    C = np.ones(NMAX + 1)
    for p in Pint[Pint <= NMAX]:
        pp = float(p)
        C[p::p] *= (1 + (-1.0) ** k / (pp - 1) ** (k - 1)) / (1 - (-1.0) ** k / (pp - 1) ** k)
    ns = np.arange(3 if k % 2 else 4, NMAX + 1, 2)   # odd n for odd k, even n for even k
    v = C[ns]
    print(f"  k={k}: prod a_p = {prod_a:.7f}  mean c exact = {mean_c:.7f}"
          f"  empirical = {v.mean():.6f}  sd = {v.std():.4f}"
          f"  product = {prod_a * mean_c:.9f}")
