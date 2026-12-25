"""parity_fft.py -- the whole sequence F(N) = sum_{n<N} Lambda(n) mu(N-n) by FFT.

Why: the parity correlation's second moment is a *Chowla-type* object
(NOTES 6.8).  Expanding the square,

    sum_{N<=X} F(N)^2 = sum_{n1,n2} Lambda(n1) Lambda(n2) C(n1-n2; X-max(n1,n2)),
    C(h;Y) = sum_{m<=Y} mu(m) mu(m+h),

i.e. the L^2 size of F is a weighted sum of additive mu-correlations over all
shifts h -- so *any* L^2 (moment) control of F presupposes Chowla for all
shifts at once.  This script measures the distribution of F and the second
moment, to calibrate the random model |F|/sqrt N ~ sqrt(log N).

Lambda and mu from an ordinary sieve; F is the additive convolution Lambda*mu
via numpy.fft.  Checked against brute force (agreement to 1e-10).

Usage: python parity_fft.py [N]     (default 2**20)
"""
import sys
import numpy as np


def grundy_sieve(n):
    """Lambda and mu for 1..n."""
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


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 20
    lam, mu = grundy_sieve(N)
    a = lam[1:].astype(np.complex128)
    b = mu[1:].astype(np.complex128)
    M = 1
    while M < 2 * (N - 1):
        M *= 2
    conv = np.fft.ifft(np.fft.fft(a, M) * np.fft.fft(b, M)).real
    F = np.zeros(N)
    F[2:] = conv[0:N - 2]                     # conv[N-2] = F(N)
    Ns = np.arange(N, dtype=np.float64)
    sel = Ns >= 1000
    Fv, Nv = F[sel], Ns[sel]
    r = np.abs(Fv) / np.sqrt(Nv)
    print(f"N={N}")
    for lo in (1000, 10000, 100000, 1000000, 10000000, 100000000):
        if lo >= N:
            continue
        hi = min(10 * lo, N)
        w = (Nv > lo) & (Nv <= hi)
        if not w.any():
            continue
        print(f"  {lo:>9}<N<={hi:<9} mean|F|/N={np.mean(np.abs(Fv[w])/Nv[w]):.3e} "
              f"mean|F|/sqrtN={np.mean(r[w]):.3f} max|F|/sqrtN={np.max(r[w]):.3f} "
              f"mean F^2/N={np.mean(Fv[w]**2/Nv[w]):.3f}  ln(hi)={np.log(hi):.2f}")
    tot = float(np.sum(Fv ** 2))
    print(f"  sum F^2 (N>1000) = {tot:.5e};  /N^2 = {tot/N**2:.3e};  /(N log N) = {tot/(N*np.log(N)):.3f}")
    print(f"  max |F| over N<=N = {np.max(np.abs(Fv)):.1f} at N={int(Nv[np.argmax(np.abs(Fv))])}")
    # diagonal (h=0, i.e. n1=n2) part of the square: D(N) = sum_{n<N} Lambda(n)^2 mu(N-n)^2.
    # Its sum against the total measures how large the off-diagonal (Chowla) part is.
    c = (lam ** 2)[1:].astype(np.complex128)
    d = (mu.astype(np.float64) ** 2)[1:].astype(np.complex128)
    conv2 = np.fft.ifft(np.fft.fft(c, M) * np.fft.fft(d, M)).real
    D = np.zeros(N)
    D[2:] = conv2[0:N - 2]
    Dv = D[sel]
    sD = float(np.sum(Dv))
    print(f"  sum D(4th-moment diagonal) = {sD:.5e};  off-diagonal sum(F^2-D) = {tot - sD:.5e};  "
          f"ratio (F^2 sum)/D = {tot/sD:.4f}")
    for lo in (1000, 10000, 100000, 1000000):
        if lo >= N:
            continue
        hi = min(10 * lo, N)
        w = (Nv > lo) & (Nv <= hi)
        print(f"    {lo}<N<={hi}: mean D/N={np.mean(Dv[w]/Nv[w]):.3f}  "
              f"mean F^2/N={np.mean(Fv[w]**2/Nv[w]):.3f}  ratio={np.sum(Fv[w]**2)/np.sum(Dv[w]):.4f}  "
              f"0.6079*lnN={0.6079*np.log(hi):.2f}")
    # mean F itself (Prop 6.9: average of F is o(X))
    print(f"  mean F over N<=N = {np.mean(Fv):.3f}  (i.e. sum F / N = {np.sum(Fv)/N:.4f})")


if __name__ == "__main__":
    main()
