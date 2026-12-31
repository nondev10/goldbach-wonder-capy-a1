"""Numerical profile of the hypothesis (dEH):
   T(X) = sum_{d<=X} max_{y<=X} |S_d(y)|,   S_d(y)=sum_{m<=y, m=N (d)} mu(m)
(the same value for any N coprime-ish; we take N = X).
Splits the sum at d<=sqrt(X) (Bombieri-Vinogradov range) and d>sqrt(X) (the open part).
"""
import sys, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)

X = int(sys.argv[1]) if len(sys.argv) > 1 else 10**5
lam, mu = pf.grundy_sieve(X)
mu = mu.astype(np.int64)
tot = 0.0; head = 0.0
D = int(X**0.5)
for d in range(1, X + 1):
    # indices m == X mod d, m in [1, X]
    r = X % d
    if r == 0: r = d
    idx = np.arange(r, X + 1, d)
    if idx.size == 0: continue
    s = np.cumsum(mu[idx])
    mx = int(np.max(np.abs(s)))
    tot += mx
    if d <= D: head += mx
print("X=%d  T(X)=%.4g  T/X=%.4f  T/(X ln X)=%.4f" % (X, tot, tot / X, tot / (X * np.log(X))))
print("   head (d<=sqrt X, BV range): %.4g  (%.2f%% of T)" % (head, 100 * head / tot))
print("   tail (d>sqrt X):            %.4g" % (tot - head))
print("   trivial tail bound  sum_{d>sqrtX} X/d ~ %.4g" % (X * np.log(X / D)))
