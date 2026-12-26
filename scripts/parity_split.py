"""parity_split.py -- how finely must the two halves of mu^2 cancel?

Write  F(N) = sum_+(N) - sum_-(N),  where
  sum_+(N) = sum_{n<N, mu(N-n)=+1} Lambda(n),   sum_-(N) = sum_{n<N, mu(N-n)=-1} Lambda(n),
and E(N) = sum_+(N) + sum_-(N) = sum_{n<N} Lambda(n) mu^2(N-n) ~ c(N) N  (Prop 6.11).

So the *whole* of CBG (in Huang-Li's form, F(N)=o(N)) is: the two halves, each of size
~ c(N)N/2 ~ 0.37 N, must agree to within o(N).  This script measures the agreement.

FFT convolutions Lambda * 1_{mu=+1} and Lambda * 1_{mu=-1}.
"""
import sys
import numpy as np
import importlib.util

spec = importlib.util.spec_from_file_location('pf', 'parity_fft.py')
pf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pf)


def conv(M, a, b):
    n = 1
    while n < 2 * (M - 1):
        n *= 2
    return np.fft.ifft(np.fft.fft(a.astype(np.complex128), n) * np.fft.fft(b.astype(np.complex128), n)).real


def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 22
    lam, mu = pf.grundy_sieve(Nmax)
    L = lam[1:Nmax]
    p = (mu[1:Nmax] == 1).astype(float)
    q = (mu[1:Nmax] == -1).astype(float)
    cp = conv(Nmax, L, p)
    cq = conv(Nmax, L, q)
    Sp = np.zeros(Nmax)
    Sm = np.zeros(Nmax)
    Sp[2:] = cp[0:Nmax - 2]
    Sm[2:] = cq[0:Nmax - 2]
    print(f"{'N':>9} {'sum_+':>14} {'sum_-':>14} {'F=sum_+-sum_-':>16} {'E=sum_++sum_-':>14} "
          f"{'|F|/E':>10} {'E/N':>8}")
    for k in (3, 4, 5, 6):
        N = 10 ** k
        if N >= Nmax:
            continue
        print(f"{N:>9} {Sp[N]:>14.1f} {Sm[N]:>14.1f} {Sp[N]-Sm[N]:>16.2f} {Sp[N]+Sm[N]:>14.1f} "
              f"{abs(Sp[N]-Sm[N])/(Sp[N]+Sm[N]):>10.2e} {(Sp[N]+Sm[N])/N:>8.4f}")
    # worst N (max |F|/E) over the range, and the balance distribution
    r = np.abs(Sp - Sm)[2:] / np.maximum(Sp + Sm, 1e-9)[2:]
    print(f"max |F|/E over 2<=N<{Nmax}: {r.max():.4e} at N={int(np.argmax(r))+2}")
    print(f"mean |F|/E: {r.mean():.4e}")
    E = Sp + Sm
    sel = np.arange(2, Nmax)
    print(f"sum |F|/N: {float(np.mean(np.abs(Sp-Sm)[2:]/sel)):.4e}")
    print(f"max |F|/N: {float(np.max(np.abs(Sp-Sm)[2:]/sel)):.4e}")


if __name__ == "__main__":
    main()
