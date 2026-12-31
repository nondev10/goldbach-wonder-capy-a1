"""Dyadic breakdown of the Vaughan Type II piece of F(N):
   T3 = sum_{k<=V} Lambda(k) sum_{U<d<N/k} mu(d) sum_{m<N/(dk)} mu(N-dkm).
Reports S(D,K) = |sum_{D<d<=2D} mu(d) sum_{K<k<=2K} Lambda(k) sum_{m<N/(dk)} mu(N-dkm)|
for dyadic D,K with D,K >= N^{1/5}, and compares with N.
"""
import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**5
lam, mu = pf.grundy_sieve(N)
mu = mu.astype(np.int64); lam = lam.astype(np.float64)

def S(D, K):
    tot = 0.0
    for d in range(D, min(2 * D, N) + 1):
        if mu[d] == 0: continue
        for k in range(K, min(2 * K, (N - 1) // d) + 1):
            if lam[k] == 0: continue
            Kmax = (N - 1) // (d * k)
            if Kmax < 1: continue
            m = np.arange(1, Kmax + 1)
            tot += mu[d] * lam[k] * float(np.sum(mu[N - d * k * m]))
    return tot

D = int(N ** 0.2)
rows = []
while D < N:
    K = int(N ** 0.2)
    while K * D < N:
        s = S(D, K)
        rows.append((D, K, s))
        K *= 2
    D *= 2
for D, K, s in rows:
    print("D=%6d K=%6d  S=%12.3f   |S|/N=%.3g" % (D, K, s, abs(s) / N))
print("max |S|/N = %.3g" % max(abs(s) / N for _, _, s in rows))
