"""Numerical illustration of Lemma (Q_Theta): partial sums  M(H;chi) = sum_{n<=H} mu(n) chi(n) n^{it}
for a few characters chi.  GRH would give ~ H^{1/2+o(1)}; we only check that |M|/sqrt(H) stays bounded
(and log-improved bounds are consistent).
"""
import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
lam, mu = pf.grundy_sieve(N)
mu = mu.astype(np.float64)
n = np.arange(1, N + 1)
chars = {
    "chi_3 (mod 3, primitive)": lambda m: np.where(m % 3 == 1, 1.0, np.where(m % 3 == 2, -1.0, 0.0)),
    "chi_4 (mod 4)":            lambda m: np.where(m % 4 == 1, 1.0, np.where(m % 4 == 3, -1.0, 0.0)),
    "chi_5 (mod 5, order 4)":   lambda m: np.where(m % 5 == 1, 1.0, np.where(m % 5 == 4, -1.0, 0.0)),
}
for name, ch in chars.items():
    a = mu[1:] * ch(n)
    cs = np.cumsum(a)
    H = np.array([10**3, 10**4, 10**5, 10**6])
    H = H[H <= N]
    print(name)
    print("   H, |M(H)|, |M|/sqrt(H), max_{h<=H}|M(h)|/sqrt(H):")
    for h in H:
        seg = cs[:h]
        print("   %8d  %10.1f  %8.3f  %8.3f" % (h, cs[h-1], abs(cs[h-1])/np.sqrt(h),
                                                np.max(np.abs(seg))/np.sqrt(h)))
