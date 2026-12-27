"""Numerics for Lu-Wang-Wu Theorem 1: H_h(x) = sum_{n<=x} Lambda(n) mu(n+h).
Uses the sieve from parity_fft.py."""
import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10**6
lam, mu = pf.grundy_sieve(N)
assert abs(lam[1:N+1].sum() / N - 1) < 0.02
print("N=%d  sum Lambda/x = %.4f" % (N, lam[1:N+1].sum() / N))
for h in (2, 4, 6, -2, -4, -6):
    n = np.arange(1, N + 1); j = n + h
    mask = (j >= 1) & (j <= N)
    a = lam[n[mask]] * mu[j[mask]]
    cs = np.cumsum(a); xs = n[mask]
    v = [cs[np.searchsorted(xs, x) - 1] / x for x in (10**3, 10**4, 10**5, 10**6)]
    print("h=%+d  H/x at x=1e3,1e4,1e5,1e6: %s   max|H|/x = %.4g"
          % (h, " ".join("%+.3g" % t for t in v), np.max(np.abs(cs) / xs)))

# --- primes version: sum_{p<=x} mu(p+2) / pi(x)  (LWW Thm 1 / Lichtman bound)
pr = np.where(lam[1:N+1] > 0)[0] + 1
vals = mu[np.minimum(pr + 2, N)]
cs = np.cumsum(vals)
for x in (10**3, 10**4, 10**5, 10**6):
    k = np.searchsorted(pr, x)
    print("x=%7d  sum_{p<=x}mu(p+2)=%+6d  pi=%6d  ratio=%+.4f" % (x, cs[k-1], k, cs[k-1]/k))
