"""window_zeros.py -- numerical calibration for Prop 6.5 / A18.

Two questions, both about the *window* sum of a single zero oscillation
    S(x,H,gamma) = sum_{x<n<=x+H} n^(1/2 + i gamma).

(1) Prop 6.5 (no in-window cancellation): predicts
        S = H * sqrt(x) * exp(i gamma ln x) * (1 + O((1+gamma) H / x)),
    i.e. |S|/(H sqrt(x)) -> 1 while  gamma*H/x << 1.
    Checked here for the first five zero ordinates.

(2) The absolute-value zero term of the window sum,
        Z(x,H) = sum_{1<=|gamma|<=x} |S(x,H,gamma)| / |rho|,
    (first N zeros) versus the two candidate scales
        crude : H sqrt(x) (ln x)^2        (what Theorem 6.4 uses)
        hoped : H sqrt(x)                 (what cancelling phases would give)
    Only the *finite* zero set used here is summed, so read Z as a lower bound.

Usage: python window_zeros.py
"""

import math
import cmath

GAMMAS = [14.134725142, 21.022039639, 25.010857580, 30.424876126, 32.935061588]

def S(x, H, g):
    ph = complex(0.0, g)
    s = 0j
    for n in range(x + 1, x + H + 1):
        s += (n ** 0.5) * cmath.exp(ph * math.log(n))
    return s

def main():
    print("(1) Prop 6.5: |S| / (H sqrt x)  [predicted 1 + O((1+gamma)H/x)]")
    print(f"{'x':>10} {'H':>6} {'gamma':>10} {'gH/x':>9} {'|S|/(H sqrt x)':>16} {'phase err':>10}")
    for x in (10**6, 10**7, 10**8):
        for H in (int(x ** (1 / 3)), 10 * int(x ** (1 / 3))):
            for g in GAMMAS:
                S1 = S(x, H, g)
                r = abs(S1) / (H * math.sqrt(x))
                # phase: compare arg(S * exp(-i g ln x)) with 0
                p = (S1 * cmath.exp(-complex(0, g * math.log(x))))
                perr = abs(cmath.phase(p))
                print(f"{x:>10} {H:>6} {g:>10.4f} {g*H/x:>9.2e} {r:>16.6f} {perr:>10.4f}")
        print()

    print("(2) zero term scale: Z/(H sqrt x) with crude=(ln x)^2 and hoped=1")
    print(f"{'x':>10} {'H':>6} {'Z/(H sqrt x)':>14} {'(ln x)^2':>10}")
    for x in (10**6, 10**7):
        for H in (int(x ** (1 / 3)), 10 * int(x ** (1 / 3))):
            Z = 0.0
            for g in GAMMAS:
                rho = abs(complex(0.5, g))
                Z += 2 * abs(S(x, H, g)) / rho
            print(f"{x:>10} {H:>6} {Z/(H*math.sqrt(x)):>14.6f} {math.log(x)**2:>10.3f}")

if __name__ == "__main__":
    main()
