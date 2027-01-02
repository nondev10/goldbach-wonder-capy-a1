"""Numpy version of band_check (lower memory): S_m stats for m in (N^{1/3}, N^{1/2}]."""
import sys, math
import numpy as np
import importlib.util
spec = importlib.util.spec_from_file_location("pf", "parity_fft.py")
pf = importlib.util.module_from_spec(spec); spec.loader.exec_module(pf)


def main():
    for N in [int(x) for x in sys.argv[1:]] or [80000000]:
        lam, mu = pf.grundy_sieve(N)
        mu = mu.astype(np.int64)
        lam = lam.astype(np.float64)
        U = V = max(1, int(round(N ** 0.25)))
        c = np.zeros(N + 1, dtype=np.float32)
        for d in range(U + 1, N):
            md = mu[d]
            if md == 0:
                continue
            k = np.arange(V + 1, (N - 1) // d + 1)
            lk = lam[k]
            msk = lk != 0
            if msk.any():
                c[d * k[msk]] += md * lk[msk]
        lo, hi = int(N ** (1 / 3)) + 1, int(N ** 0.5)
        vals = []
        for m in range(lo, hi + 1):
            X = (N - 1) // m
            cf = c[1:X + 1]
            mv = mu[N - m * np.arange(1, X + 1)]
            s = float(np.dot(cf.astype(np.float64), mv.astype(np.float64)))
            vals.append((abs(s) / math.sqrt(X), m, s))
        vals.sort(reverse=True)
        r = [v[0] for v in vals]
        print(f"N={N} band m in ({lo},{hi}]: {len(r)} values")
        print(f"  max |S_m|/sqrt(X) = {r[0]:.3f} (m={vals[0][1]}), mean = {sum(r)/len(r):.3f}")
        print(f"  sum S_m / N = {sum(v[2] for v in vals)/N:+.5f},  sum |S_m| / N = {sum(abs(v[2]) for v in vals)/N:.5f}")
        print(f"  sum S_m^2 / N = {sum(v[2]**2 for v in vals)/N:.4f}")


if __name__ == "__main__":
    main()
