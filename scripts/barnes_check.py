"""barnes_check.py -- numeric check of the Dirichlet-series ('Barnes') side of F.

Prop 6.12: for Re s > 2,
    Phi(s) := sum_N F(N) N^{-s} = (1/2 pi i) int_(c) Gamma(z) Gamma(s-z)/Gamma(s)
                                     * (-zeta'/zeta(z)) / zeta(s-z) dz,   1 < c < Re s - 1.
Shifting the line across the pole of -zeta'/zeta at z = 1 picks up the residue

    (1/(s-1)) */  1/zeta(s-1)

whose coefficient sequence is: sum_{N<=X} N mu(N)  (Dirichlet series 1/zeta(s-1) * 1/(s-1)).

So the 'main term' prediction is S(X) = sum_{N<=X} F(N)  vs  T(X) = sum_{N<=X} N mu(N).
This script compares them (both are o(X^{3/2}) by Prop 6.9 / partial summation).
"""
import sys
import numpy as np
import importlib.util

spec = importlib.util.spec_from_file_location('pf', 'parity_fft.py')
pf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pf)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 20
    lam, mu = pf.grundy_sieve(N - 1)
    a = lam[1:].astype(np.complex128)
    b = mu[1:].astype(np.complex128)
    M = 1
    while M < 2 * (N - 2):
        M *= 2
    conv = np.fft.ifft(np.fft.fft(a, M) * np.fft.fft(b, M)).real
    F = np.zeros(N)
    F[2:N] = conv[0:N - 2]
    Ns = np.arange(N)
    muN = np.zeros(N)
    muN[1:] = mu[1:N]
    T = np.cumsum(Ns * muN)
    S = np.cumsum(F)
    print(f"{'X':>10} {'S(X)':>18} {'T(X)=sum N mu(N)':>18} {'S-T':>18} {'(S-T)/X^1.5':>13} {'S/X^1.5':>10} {'T/X^1.5':>10}")
    for X in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        if X >= N:
            continue
        print(f"{X:>10} {S[X]:>18.2f} {T[X]:>18.2f} {S[X]-T[X]:>18.2f} "
              f"{(S[X]-T[X])/X**1.5:>13.4f} {S[X]/X**1.5:>10.4f} {T[X]/X**1.5:>10.4f}")


if __name__ == "__main__":
    main()
