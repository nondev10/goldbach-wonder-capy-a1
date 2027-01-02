"""Off-diagonal kernel K(n1,n2)=sum_{m<=N/max(n1,n2)} mu(N-m n1) mu(N-m n2).
Does |K| look like sqrt(#m) (random signs) or bigger?"""
import sys, math, random
from t3_check import sieve


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000000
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
    ns = [n for n in range(1, N) if c[n] != 0]
    random.seed(1)
    vals = []
    for _ in range(300):
        n1, n2 = random.sample(ns, 2)
        if n1 > n2: n1, n2 = n2, n1
        Mm = (N - 1) // n2
        K = 0.0
        for m in range(1, Mm + 1):
            v = mu[N - m * n1] * mu[N - m * n2]
            if v: K += v
        vals.append(abs(K) / math.sqrt(Mm))
    vals.sort()
    print(f"N={N}: {len(ns)} n's with c!=0; sampled 300 pairs")
    print(f"  |K|/sqrt(#m): mean {sum(vals)/len(vals):.3f}  median {vals[len(vals)//2]:.3f}  max {vals[-1]:.3f}")


if __name__ == "__main__":
    main()
