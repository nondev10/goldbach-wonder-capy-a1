#!/usr/bin/env python3
"""Plot the Goldbach comet: r(n) against the Hardy-Littlewood prediction.

Input: CSV from `goldbach_verify.exe comet M` with columns n,r,hl.
The upper/lower split of the "comet tail" is the singular-series factor
prod_{p|n, p>2} (p-1)/(p-2): n divisible by 3 sits high, n divisible by
a large prime sits low.  Nothing here is a proof; it is the standard
numerical picture of the conjecture.
"""
import sys
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

path = sys.argv[1] if len(sys.argv) > 1 else "comet.csv"
out = sys.argv[2] if len(sys.argv) > 2 else "goldbach_comet.png"

with open(path) as f:
    lines = [ln for ln in f if ln and ln[0].isdigit()]
rows = np.array([[float(x) for x in ln.strip().split(",")[:3]] for ln in lines])
data = rows
n, r, hl = data[:, 0], data[:, 1], data[:, 2]

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), dpi=140)

ax = axes[0]
ax.plot(n, r, ",", color="#2b6cb0", alpha=0.8)
ax.set_title("Goldbach comet: number of partitions r(n)")
ax.set_xlabel("n")
ax.set_ylabel("r(n)")
ax.grid(alpha=0.2)

ax = axes[1]
mask = n % 6 == 0
ax.plot(n[~mask], r[~mask] / hl[~mask], ",", color="#c05621", alpha=0.6, label="6 ∤ n")
ax.plot(n[mask], r[mask] / hl[mask], ",", color="#2f855a", alpha=0.6, label="6 | n")
ax.axhline(1.0, color="black", lw=0.8, ls="--")
ax.set_ylim(0, 2.6)
ax.set_title("r(n) / Hardy–Littlewood prediction")
ax.set_xlabel("n")
ax.set_ylabel("ratio")
ax.legend(markerscale=6, frameon=False)
ax.grid(alpha=0.2)

fig.suptitle("Numerical evidence for Goldbach's conjecture (not a proof)", fontsize=11)
fig.tight_layout()
fig.savefig(out)
print("wrote", out)
