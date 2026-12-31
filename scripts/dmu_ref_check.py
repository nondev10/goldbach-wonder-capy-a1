"""Check the refined hypothesis (D_mu)^ref:
   T_w^ref(N) = sum_{d<N/2} ln(N/d) * ( max_y |S_d(y)| - 1/2 ) ,   S_d(y)=sum_{m<=y, m=N(d)} mu(m).
(original (D_mu) is formally false: max_y |S_d(y)| >= 1/2 whenever mu(N) != 0.)
"""
import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)

for X in (3000, 10000, 30000, 100000):
    lam, mu = pf.grundy_sieve(X)
    mu = mu.astype(np.int64)
    Tw = 0.0; Twref = 0.0
    for d in range(1, X // 2 + 1):
        r = X % d or d
        idx = np.arange(r, X + 1, d)
        s = np.cumsum(mu[idx])
        mx = float(np.max(np.abs(s)))
        w = np.log(X / d)
        Tw += w * mx; Twref += w * (mx - 0.5)
    print("X=%7d  T_w/X=%.4f   T_wref/X=%.4f   T_wref/(X/lnX)=%.4f" % (X, Tw / X, Twref / X, Twref * np.log(X) / X))
