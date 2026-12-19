"""Archimedean (singular-integral) expansion of the Goldbach model, and its test.

For n even,

    J(n) = int_0^1 du / ( log(nu) log(n(1-u)) )
         = (n / log^2 n) * sum_{j>=0} (-1)^j S_j / log^j n ,
    S_j  = int_0^1 (log u + log(1-u))^j du ,

an asymptotic (not convergent) expansion: |S_j| grows like j!.

Hardy-Littlewood pointwise model:   r(n) ~ S(n) * J(n)   (r ordered),
aggregate model:                    A(X) = sum_{n even <=X} r(n) ~ sum_{n even <=X} S(n) J(n).

Inputs (all produced by ./goldbach_verify.exe, checked in under scripts/data/):
    sums_1e9.csv   X,T1,T2,U1..U5  with  U_j = sum_{n even<=X} S(n) n/(2 log^2 n) log^{-j} n
    sumr_1e9.csv   exact ordered count A(X) = #{(p,q): p,q odd prime, p+q<=X} (+1)
    rn_1e9.csv     exact r(n) for n = 10^k

Run:  python arch_model.py
"""
import csv
import math
import os

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))


def s_coefficients(JMAX=6):
    """Exact S_j = int_0^1 (log u + log(1-u))^j du, j = 0..JMAX.

    With f(eps,eta) = B(1+eps,1+eta) one has S_j = (d/dt)^j f(t,t) |_{t=0}, and
    log f(t,t) = sum_{k>=2} (-1)^k zeta(k) 2 t^k (1-2^{k-1}) / k - log(1+2t).
    """
    t = sp.symbols("t")
    logg = -sp.log(1 + 2 * t)
    for k in range(2, JMAX + 1):
        logg += (-1) ** k * sp.zeta(k) * 2 * t ** k * (1 - sp.Integer(2) ** (k - 1)) / k
    g = sp.expand(sp.series(sp.exp(sp.series(logg, t, 0, JMAX + 1).removeO()),
                            t, 0, JMAX + 1).removeO())
    return [sp.nsimplify(sp.expand(sp.factorial(j) * g.coeff(t, j))) for j in range(JMAX + 1)]


def _read(fname):
    rows = {}
    with open(os.path.join(HERE, "data", fname)) as fh:
        for rec in csv.reader(fh):
            if not rec or not rec[0].strip().isdigit():
                continue
            rows[int(rec[0])] = [float(x) for x in rec[1:]]
    return rows


def model_aggregate(X, J, sums, S):
    """sum_{n even<=X} S(n) J(n) truncated at order J (unordered normalisation: /2 of J)."""
    T1, T2, *U = sums[X]                       # U[j-1] = U_j
    m = T1
    for j in range(1, J + 1):
        m += (-1) ** j * float(S[j]) * U[j - 1]
    return m


def main():
    S = s_coefficients()
    print("archimedean coefficients  S_j = int_0^1 (log u + log(1-u))^j du")
    for j, s in enumerate(S):
        print("  S_%d = %-42s = %+.8f" % (j, sp.sstr(s), float(s)))
    S = [float(s) for s in S]
    print("\n  J(n) = (n/log^2 n) [ 1 + 2/log n + %.6f/log^2 n + %.6f/log^3 n + ... ]"
          % (S[2], -S[3]))

    sums = _read("sums_1e9.csv")
    aord = _read("sumr_1e9.csv")
    rn = _read("rn_1e9.csv")

    print("\naggregate: A_unord(X) / [ sum_{n even<=X} S(n) J(n), archimedean order J ]")
    hdr = "".join("      J=%d" % J for J in range(6))
    print("        X      A_unord(X)" + hdr)
    for X in sorted(sums):
        if X not in aord:
            continue
        au = aord[X][0] / 2.0
        print("%9d  %12.5e" % (X, au)
              + "".join("  %8.5f" % (au / model_aggregate(X, J, sums, S)) for J in range(6)))

    print("\nresidual coefficient  (A_unord/M_J - 1) log X   (should go to 0 for a correct model)")
    for J in range(6):
        vals = []
        for X in sorted(sums):
            if X not in aord or X < 10 ** 4:
                continue
            au = aord[X][0] / 2.0
            vals.append((math.log(X), (au / model_aggregate(X, J, sums, S) - 1) * math.log(X)))
        print("  J=%d  " % J + "  ".join("%+.3f" % v for _, v in vals))

    print("\npointwise: r(n)/[S(n) J(n)],  n = 10^k,  S(10^k) = 2Pi2*4/3 = 1.7604315...")
    twopi2 = 2 * 0.6601618158468695739278121100145557784326233602847334133194484233354056423
    s_10k = twopi2 * 4.0 / 3.0
    print("        n         r(n)" + hdr)
    for n in sorted(rn):
        if n < 10 ** 4:
            continue
        l = math.log(n)
        ratio = []
        for J in range(6):
            f = sum((-1) ** j * S[j] / l ** j for j in range(J + 1))
            ratio.append(rn[n][0] / (s_10k * n / l ** 2 * f))
        print("%9d  %12d" % (n, rn[n][0]) + "".join("  %8.5f" % q for q in ratio))


if __name__ == "__main__":
    main()
