"""T3 with U=V=N^{1/4}: check |T3|/N vs N (is the remaining block itself small?).

F(N) = sum_{n<N} mu(N-n) Lambda(n) = T1 - T2 + T3 + O(V ln N)  (Vaughan, k>V in T3).
"""
import sys, math


def sieve(n):
    mu = [1] * (n + 1)
    lam = [0.0] * (n + 1)
    primes = []
    is_comp = bytearray(n + 1)
    log = [0.0] * (n + 1)
    for i in range(2, n + 1):
        log[i] = math.log(i)
    for i in range(2, n + 1):
        if not is_comp[i]:
            primes.append(i)
            lam[i] = log[i]
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            is_comp[i * p] = 1
            if i % p == 0:
                lam[i * p] = lam[i]
                mu[i * p] = 0
                break
            else:
                lam[i * p] = 0.0
                mu[i * p] = -mu[i]
    return mu, lam


def T_split(N, mu, lam, U, V):
    """Direct evaluation of T1,T2,T3 in the Vaughan decomposition of F(N)=sum_{n<N} mu(N-n) Lambda(n)."""
    T1 = 0.0
    for d in range(1, U + 1):
        md = mu[d]
        if md == 0:
            continue
        s = 0.0
        for k in range(2, (N - 1) // d + 1):  # ln k, k>=2 (k=1 gives 0)
            v = mu[N - d * k]
            if v:
                s += math.log(k) * v
        T1 += md * s
    T2 = 0.0
    for d in range(1, U + 1):
        md = mu[d]
        if md == 0:
            continue
        for k in range(2, V + 1):
            lk = lam[k]
            if lk == 0.0:
                continue
            s = 0.0
            for m in range(1, (N - 1) // (d * k) + 1):
                v = mu[N - d * k * m]
                if v:
                    s += v
            T2 += md * lk * s
    T3 = 0.0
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
            T3 += lk * md * s
    return T1, T2, T3


def main():
    Ns = [int(x) for x in sys.argv[1:]] or [10 ** 5, 3 * 10 ** 5, 10 ** 6]
    nmax = max(Ns)
    mu, lam = sieve(nmax)
    for N in Ns:
        U = V = max(1, int(round(N ** 0.25)))
        F = sum(mu[N - n] * lam[n] for n in range(2, N))
        T1, T2, T3 = T_split(N, mu, lam, U, V)
        print(f"N={N} U=V={U}  T1/N={T1/N:+.5f} T2/N={T2/N:+.5f} T3/N={T3/N:+.5f}  F/N={F/N:+.2e}  (T1-T2+T3)/N={(T1-T2+T3)/N:+.5f}", flush=True)


if __name__ == "__main__":
    main()
