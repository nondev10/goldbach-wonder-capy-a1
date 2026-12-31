"""Vaughan-style split of  F_h(N) = sum_{n<N} Lambda(n) mu(n+h)  via  Lambda = mu * ln:
   F_h(N) = sum_{d<N} mu(d) sum_{k<N/d} ln(k) mu(dk+h)  =:  S_1 (d<=D) + S_2 (d>D).
Compares h=2 (Lu-Wang-Wu setting) and h=-N (our diagonal), at the same N, with D = N^{1/5} and D = N^{1/2}.
"""
import sys, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
lam, mu = pf.grundy_sieve(3 * N + 10)
mu = mu.astype(np.int64); lam = lam.astype(np.float64)

def Fh(h, n):
    # sum_{n'<n} Lambda(n') mu(n'+h)  (h may be negative; need n'+h>=1)
    idx = np.arange(1, n)
    j = np.abs(idx + h)
    m = (j >= 1) & (j < len(mu))
    return float(np.dot(lam[idx[m]], mu[j[m]]))

def parts(h, n, D):
    s1 = 0.0; s2 = 0.0
    for d in range(1, n):
        K = (n - 1) // d
        if K < 1: break
        k = np.arange(1, K + 1)
        j = np.abs(d * k + h)
        m = (j >= 1) & (j < len(mu))
        if not m.any(): continue
        val = float(np.dot(np.log(k[m]), mu[j[m]]))
        if d <= D: s1 += mu[d] * val
        else: s2 += mu[d] * val
    return s1, s2

for Dname, D in (("N^{1/5}", int(N ** 0.2)), ("N^{1/2}", int(N ** 0.5))):
    for h in (2, -N):
        s1, s2 = parts(h, N, D)
        print("N=%d D=%s h=%s:  S1=%.4g  S2=%.4g   sum=%.4g  (Fh=-%.4g)" % (N, Dname, h, s1, s2, s1 + s2, Fh(h, N)))
