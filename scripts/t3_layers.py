"""Split T3 (U=V=N^{1/4}) by d-range: does the 'BV-able' part (d <= N^{1/2}) look small?"""
import sys, math
from t3_check import sieve


def main():
    for N in [int(x) for x in sys.argv[1:]] or [10 ** 5, 10 ** 6]:
        mu, lam = sieve(N)
        U = V = max(1, int(round(N ** 0.25)))
        cuts = [U, int(N ** (1 / 3)), int(N ** 0.5), N]
        tot = [0.0] * (len(cuts) - 1)
        for k in range(V + 1, N):
            lk = lam[k]
            if lk == 0.0:
                continue
            for d in range(U + 1, (N - 1) // k + 1):
                md = mu[d]
                if md == 0:
                    continue
                s = 0.0
                for m in range(1, (N - 1) // (d * k) + 1):
                    v = mu[N - d * k * m]
                    if v:
                        s += v
                val = md * lk * s
                for i in range(len(tot)):
                    if cuts[i] < d <= cuts[i + 1]:
                        tot[i] += val
                        break
        print(f"N={N} U=V={U} cuts={cuts}")
        for i in range(len(tot)):
            print(f"   d in ({cuts[i]}, {cuts[i+1]}]: T3_part/N = {tot[i]/N:+.5f}")
        print(f"   total T3/N = {sum(tot)/N:+.5f}")


if __name__ == "__main__":
    main()
