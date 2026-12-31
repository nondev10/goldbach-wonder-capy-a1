"""Weighted version: T_w(X) = sum_{d<=X/2} ln(X/d) * max_{y<=X} |S_d(y)|,  S_d(y)=sum_{m<=y, m=X (d)} mu(m).
Also the 'actual' sum A(X) = sum_{d<=X/2} |I_d|, I_d = sum_{k<X/d} ln(k) mu(X-dk).
"""
import sys, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)
X = int(sys.argv[1]) if len(sys.argv) > 1 else 10**5
lam, mu = pf.grundy_sieve(X)
mu = mu.astype(np.int64); lam = lam.astype(np.float64)
Tw = 0.0; Astar = 0.0
for d in range(1, X // 2 + 1):
    r = X % d
    if r == 0: r = d
    idx = np.arange(r, X + 1, d)
    s = np.cumsum(mu[idx])
    mx = int(np.max(np.abs(s)))
    Tw += np.log(X / d) * mx
    # I_d = sum_{k<X/d} ln(k) mu(X-dk)
    K = (X - 1) // d
    if K >= 1:
        k = np.arange(1, K + 1)
        I = float(np.dot(np.log(k), mu[X - d * k]))
        Astar += abs(I)
print("X=%d  T_w/X=%.4f  T_w/(X ln X)=%.4f   A*/X=%.4f  |F|/X=%.4f" % (
    X, Tw / X, Tw / (X * np.log(X)), Astar / X,
    abs(sum(mu[X - d * k] * np.log(k) for d in range(1, X) for k in [1])) if False else 0))
