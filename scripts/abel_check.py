"""Check the Abel bound (Lemma 1 in CONDITIONAL.md):
   |I_d(N)| <= 2 ln(N/d) * max_{y<=N} |S_d(y)|,   I_d(N)=sum_{k<N/d} ln k mu(N-dk),
   S_d(y) = sum_{m<=y, m==N (d)} mu(m).
Also check the exact identity F(N) = sum_d mu(d) I_d(N).
"""
import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
lam, mu = pf.grundy_sieve(N)
mu = mu.astype(np.int64)
F = float(np.dot(lam[1:N], mu[N - 1:0:-1]))   # sum_{n<N} Lambda(n) mu(N-n)
tot = 0.0; bad = 0; worst = 0.0
for d in range(1, N // 2 + 1):
    K = (N - 1) // d
    k = np.arange(1, K + 1)
    I = float(np.dot(np.log(k), mu[N - d * k]))
    idx = np.arange(N % d if N % d else d, N + 1, d)
    mx = float(np.max(np.abs(np.cumsum(mu[idx])))) if idx.size else 0.0
    bd = 2 * np.log(N / d) * mx
    if abs(I) > bd + 1e-9: bad += 1; worst = max(worst, abs(I) - bd)
    tot += mu[d] * I
print("N=%d  F=%.4f  sum_d mu(d) I_d=%.4f  (diff %.2e)" % (N, F, tot, abs(F - tot)))
print("Abel bound violations: %d  (worst excess %.3g)" % (bad, worst))
