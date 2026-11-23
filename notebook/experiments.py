"""Ensemble experiments: fundamental diagram with 95% CIs + mean-field check.

Run from the repo root:  python src/experiments.py
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from nasch import flow

SEEDS = range(30)  # 30 independent seeds -> 29 d.o.f.


def ensemble(rho, p, L=500, vmax=5, steps=500, warmup=300, seeds=SEEDS):
    """Mean flow and 95% CI half-width (Student t) over seeds."""
    J = np.array([flow(rho, p, L, vmax, steps, warmup, s, check=False) for s in seeds])
    half = stats.t.ppf(0.975, len(J) - 1) * J.std(ddof=1) / np.sqrt(len(J))
    return J.mean(), half


def vmax1_exact(rho, p):
    """Exact NS flow for vmax=1 (Schadschneider & Schreckenberg 1993; check against the paper)."""
    return 0.5 * (1 - np.sqrt(1 - 4 * (1 - p) * rho * (1 - rho)))


def verify_vmax1(p=0.25):
    """Verification (c): simulated vmax=1 flow matches the exact formula within CI + small tolerance."""
    for rho in (0.1, 0.3, 0.5, 0.7):
        m, h = ensemble(rho, p, vmax=1)
        ex = vmax1_exact(rho, p)
        assert abs(m - ex) < h + 0.005, (rho, m, h, ex)
    print(f"vmax=1 exact-formula check passed (p={p})")


def fundamental_diagram(ps=(0.0, 0.1, 0.25, 0.5), rhos=np.arange(0.02, 0.62, 0.02)):
    os.makedirs("figures", exist_ok=True)
    plt.figure(figsize=(7, 4.5))
    for p in ps:
        res = np.array([ensemble(r, p) for r in rhos])
        plt.errorbar(rhos, res[:, 0], res[:, 1], label=f"p = {p}", capsize=2)
        i = res[:, 0].argmax()
        print(f"p={p}: max flow {res[i, 0]:.3f} +/- {res[i, 1]:.3f} at rho={rhos[i]:.2f}")
    plt.xlabel("density rho [vehicles/cell]")
    plt.ylabel("flow J [vehicles/cell/step]")
    plt.title("NS fundamental diagram (30 seeds, 95% CI)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("figures/fundamental_diagram.png", dpi=150)
    print("saved figures/fundamental_diagram.png")


if __name__ == "__main__":
    verify_vmax1()
    fundamental_diagram()
