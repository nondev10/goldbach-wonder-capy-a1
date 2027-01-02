"""Balanced band of T3: S_m = sum_{n<=N/m} c_n mu(N-mn), c = mu_{>U} * Lambda_{>V}, m in (N^{1/3}, N^{1/2}].
Question: does each S_m look like a random sum of size sqrt(N/m)?"""
import sys, math
from t3_check import sieve


def main():
    for N in [int(x) for x in sys.argv[1:]] or [2000000]:
        mu, lam = sieve(N)
        U = V = max(1, int(round(N ** 0.25)))
        c = [0.0] * (N + 1)
        for d in range(U + 1, N):
            md = mu[d]
            if md == 0:
                continue
            for k in range(V + 1, (N - 1) // d + 1):
                if lam[k]:
                    c[d * k] += md * lam[k]
        lo, hi = int(N ** (1 / 3)) + 1, int(N ** 0.5)
        vals = []
        for m in range(lo, hi + 1):
            X = (N - 1) // m
            s = 0.0
            for n in range(1, X + 1):
                cn = c[n]
                if cn:
                    v = mu[N - m * n]
                    if v:
                        s += cn * v
            vals.append((abs(s) / math.sqrt(X), m, s))
        vals.sort(reverse=True)
        r = [v[0] for v in vals]
        print(f"N={N} band m in ({lo},{hi}]: {len(r)} values", flush=True)
        print(f"  max |S_m|/sqrt(X) = {r[0]:.3f} (m={vals[0][1]}), mean = {sum(r)/len(r):.3f}", flush=True)
        print(f"  sum S_m / N = {sum(v[2] for v in vals)/N:+.5f},  sum |S_m| / N = {sum(abs(v[2]) for v in vals)/N:.5f}", flush=True)
        print(f"  sum sqrt(X) / N = {sum(math.sqrt((N-1)//m) for m in range(lo,hi+1))/N:.5f}", flush=True)
        print(f"  sum S_m^2 / N = {sum(v[2]**2 for v in vals)/N:.4f}", flush=True)


if __name__ == "__main__":
    main()
