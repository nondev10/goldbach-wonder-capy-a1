#!/usr/bin/env python3
"""The ceiling of the Goldbach comet  (paper: Prop 3.11, Remark 3.12).

For even n <= X:
  * the divisor product  D(n) = prod_{p|n, p>2} (p-1)/(p-2)   (exact, by sieve),
  * its maximum over n and the argmax  -> location of the top ray,
  * the measured top ray: max over n of  r(n) ln^2 n / n  with r the unordered
    Goldbach count, computed by an FFT convolution of the odd-prime indicator.
The model predicts the top ray at height  P_2 * D(n*)  (see the paper).

usage: python comet_ray.py [X]        default X = 10^7   (runtime ~2 min)
"""
import sys
import numpy as np

X = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
PI2 = 0.6601618197151

# ---------- D(n) by sieve ----------
s = np.ones(X + 1, bool)
s[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if s[i]:
        s[i * i:: i] = False
Pint = np.nonzero(s)[0]
Pint = Pint[Pint > 2]

D = np.ones(X + 1)
for p in Pint:
    D[p::p] *= (p - 1) / (p - 2)

ev = np.arange(4, X + 1, 2)
Dk = D[ev]
k = int(np.argmax(Dk))
print(f"argmax of D over even n <= {X}: n = {int(ev[k])}   D = {Dk[k]:.6f}")
print(f"  model height P_2*D = {PI2 * Dk[k]:.4f}")
order = np.argsort(Dk)[-6:][::-1]
print("  runners-up:", [(int(ev[t]), round(float(Dk[t]), 6)) for t in order[1:]])

# ---------- measured top ray: FFT convolution ----------
ind = np.zeros(X + 1)
ind[3::2] = s[3::2]
F = np.fft.rfft(ind, 2 * (X + 1))
conv = np.fft.irfft(F * F, 2 * (X + 1))
ordered = np.rint(conv[4:X + 1:2]).astype(np.int64)
half = np.array([1 if (s[m // 2] and m // 2 > 2) else 0 for m in ev], dtype=np.int64)
un = (ordered + half) // 2
norm = un * np.log(ev.astype(np.float64)) ** 2 / ev
j = int(np.argmax(norm))
print(f"measured top ray max r(n)ln^2 n/n = {norm[j]:.4f} at n = {int(ev[j])}")
print(f"  ratio measured/model = {norm[j] / (PI2 * D[int(ev[j])]):.4f}")
print(f"  mean of r(n)/model over the range is reported by scripts/verify_numpy.py")
