"""eh_mu_check.py -- measure the EH_mu discrepancy numerically.

Huang-Li (arXiv:2005.03811v2) assume, for 0<theta<1 and any A>0,

  EH_mu(N^theta):  sum_{q<=N^theta} max_{y<N} max_{(a,q)=1}
        | sum_{n<=y, n=a(q)} Lambda(n) mu(N-n) - (1/phi(q)) sum_{n<=y} Lambda(n) mu(N-n) |
        << N/(log N)^A.

This script computes, for a given even N, the *inner* discrepancy for each q<=Q
(taking y=N, so the constraint y<N is relaxed) and compares it with the random-sign
heuristic sqrt( sum_{n<N} Lambda(n)^2 mu^2(N-n) / phi(q) ).

Usage: python eh_mu_check.py [N] [Q]
"""
import sys
import numpy as np
import importlib.util

spec = importlib.util.spec_from_file_location('pf', 'parity_fft.py')
pf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pf)


def phi_table(Q):
    ph = list(range(Q + 1))
    for p in range(2, Q + 1):
        if ph[p] == p:
            for k in range(p, Q + 1, p):
                ph[k] -= ph[k] // p
    return ph


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 16
    Q = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    lam, mu = pf.grundy_sieve(N - 1)
    # weights w(n) = Lambda(n) mu(N-n), n = 1..N-1
    w = lam[1:N] * mu[N - 1:0:-1].astype(np.float64)
    tot = w.sum()
    V = float(np.sum(lam[1:N] ** 2))          # sum Lambda(n)^2 (for the heuristic)
    ph = phi_table(Q)
    print(f"N={N}, F(N)=sum w = {tot:.1f}, sum Lambda^2 = {V:.1f}")
    print(f"{'q':>4} {'phi':>5} {'max_a |S_a - S/phi|':>22} {'heuristic sqrt(V/phi)':>24} {'ratio':>8}")
    for q in range(2, Q + 1):
        idx = np.arange(1, N) % q
        S = np.bincount(idx, weights=w, minlength=q)[:q]
        # classes (a,q)=1
        cop = [a for a in range(q) if np.gcd(a, q) == 1]
        dev = np.array([S[a] - tot / ph[q] for a in cop])
        mx = np.max(np.abs(dev))
        heur = np.sqrt(V / ph[q])
        print(f"{q:>4} {ph[q]:>5} {mx:>22.1f} {heur:>24.1f} {mx/heur:>8.2f}")


if __name__ == "__main__":
    main()
