"""phi_bound.py -- the first unconditional pointwise bound on the parity correlation.

Prop 6.11: for even N,
    |F(N)| <= E(N) := sum_{n<N} Lambda(n) mu^2(N-n) = c(N) N (1+o(1)),
    c(N) = sum_{(d,2N)=1} mu(d)/phi(d^2) = prod_{p>=3, p nmid N} (1 - 1/(p(p-1))).

Proof: mu^2(m) = sum_{d^2|m} mu(d); write E(N) = sum_{d<=sqrt N} mu(d) psi(N; d^2, N)
(psi over n<N, n = N mod d^2).  Siegel-Walfisz for d <= (ln N)^A gives
psi = N/phi(d^2) + O(N exp(-c sqrt(ln N))), so the d<=D part is N*c(N) + o(N);
the tail uses the trivial bound psi <= (N/d^2 + 1) ln N, giving N ln N/D = o(N).

This script computes E(N) by FFT convolution Lambda * mu^2 and compares E(N)/N with c(N),
to check the main term of the upper bound (i.e. that the bound is not just an artefact).

Usage: python phi_bound.py [N]   (default 2**22)
"""
import sys
import numpy as np


def sieve(n):
    spf = np.zeros(n + 1, dtype=np.int32)
    for p in range(2, int(n ** 0.5) + 1):
        if spf[p] == 0:
            seg = spf[p * p::p]
            spf[p * p::p] = np.where(seg == 0, p, seg)
    lam = np.zeros(n + 1, dtype=np.float64)
    mu = np.ones(n + 1, dtype=np.int8)
    mu[0] = 0
    for m in range(2, n + 1):
        p = int(spf[m]) if spf[m] else m
        t, cnt = m, 0
        while t % p == 0:
            t //= p
            cnt += 1
        lam[m] = np.log(p) if t == 1 else 0.0
        mu[m] = 0 if cnt > 1 else -mu[m // p]
    return lam, mu


PRIMES = [p for p in range(3, 200) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def c_of(N, prod_all):
    """c(N) = prod_{p>=3, p nmid N} (1 - 1/(p(p-1))), computed as prod_all / (factors that divide N)."""
    c = prod_all
    for p in PRIMES:
        if N % p == 0:
            c /= (1 - 1.0 / (p * (p - 1)))
    return c


def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 22
    lam, mu = sieve(Nmax)
    # prod_all = prod_{p>=3} (1 - 1/(p(p-1))), computed with a truncation + tail estimate
    prod_all = 1.0
    for p in PRIMES:
        prod_all *= (1 - 1.0 / (p * (p - 1)))
    # NB: the value above is TRUNCATED at p<200; the true limit is 0.7479116...
    #   (log tail = -sum_{p>200} 1/(p(p-1)) ~ -1/(200 log 200) = -9.4e-4).
    print(f"prod_{{p>=3}} (1-1/(p(p-1))) = {prod_all:.5f}  (truncated at p<200; true limit 0.7479116)")
    a = lam[1:].astype(np.complex128)
    b = (mu.astype(np.float64) ** 2)[1:].astype(np.complex128)
    M = 1
    while M < 2 * (Nmax - 1):
        M *= 2
    conv = np.fft.ifft(np.fft.fft(a, M) * np.fft.fft(b, M)).real
    E = np.zeros(Nmax)
    E[2:] = conv[0:Nmax - 2]
    for k in (3, 4, 5, 6):
        N = 10 ** k
        if N >= Nmax:
            continue
        print(f"N={N:>9}  E(N)/N={E[N]/N:.4f}  c(N)={c_of(N, prod_all):.4f}  "
              f"E(N)/(N ln N)={E[N]/(N*np.log(N)):.4f}")
    for N in (2 ** 10, 2 ** 14, 2 ** 18, 2 ** 22, 3 * 10 ** 5, 7 * 10 ** 5, 11 * 10 ** 5, 13 * 10 ** 5):
        if N >= Nmax:
            continue
        print(f"N={N:>9}  E(N)/N={E[N]/N:.4f}  c(N)={c_of(N, prod_all):.4f}")
    # mean of E(N)/N over the whole range
    sel = np.arange(Nmax) >= 1000
    print(f"mean over N<=Nmax of E(N)/N = {np.mean(E[sel]/np.arange(Nmax)[sel]):.4f}")


if __name__ == "__main__":
    main()
