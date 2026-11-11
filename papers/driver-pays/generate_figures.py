#!/usr/bin/env python3
"""Generate publication vector PDF + PNG figures for Paper 1 (Driver-Pays)."""
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mplconfig")

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "legend.fontsize": 8,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1() -> None:
    r = np.logspace(-2, 3, 500)
    a1 = 1.0
    u = 1.0

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): Efficiencies vs relaxation ratio r = a2 / a1
    for c_val, ls, col in [(0.5, "--", "#3b6fb6"), (1.0, "-", "#1b365d"), (2.0, "-.", "#6c9ac3")]:
        beta = (c_val ** 2) / u
        K = a1 * (1.0 + r)
        a2 = a1 * r
        eps_J = (a2 * K) / (beta + K ** 2)
        ax1.semilogx(r, eps_J, linestyle=ls, color=col, lw=1.8,
                     label=rf"$\epsilon_J(r)$, $c/a_1={c_val:g}$")

    # Reference c=1 observer-only efficiency eps_Z and capacity-algebra eps_T
    beta1 = 1.0
    K1 = 1.0 + r
    a2_1 = r
    ell1 = a2_1 * beta1 / (beta1 + K1 ** 2)
    eps_Z1 = (a2_1 * K1) / (beta1 + a1 * K1)
    T1 = beta1 * (beta1 + K1 ** 2) / (4.0 * K1 * (beta1 + a1 * K1))
    eps_T1 = ell1 / (ell1 + T1)

    ax1.semilogx(r, eps_Z1, color="#2ca02c", lw=1.5, ls=":",
                 label=r"$\epsilon_Z = \ell/\dot{\sigma}_Z$ ($c/a_1=1$)")
    ax1.semilogx(r, eps_T1, color="#d62728", lw=1.6, ls="-",
                 label=r"$\epsilon_T = \ell/(\ell+T) < 1/2$ ($c/a_1=1$)")

    ax1.axhline(1.0, color="#444444", lw=0.8, ls="--", alpha=0.6)
    ax1.axhline(0.5, color="#d62728", lw=0.8, ls="--", alpha=0.5)
    ax1.scatter([1.0, 1.0, 1.0], [0.4, 2.0/3.0, 24.0/49.0], color=["#1b365d", "#2ca02c", "#d62728"],
                zorder=5, s=26)
    ax1.annotate("Reversible ceiling ($\\epsilon_J \\to 1$)", xy=(80, 0.99), xytext=(4, 0.88),
                 fontsize=8, color="#333333")
    ax1.annotate("Capacity ceiling ($\\epsilon_T < 1/2$)", xy=(80, 0.50), xytext=(3.5, 0.53),
                 fontsize=8, color="#b2182b")
    ax1.set_xlabel(r"Observer-to-driver relaxation ratio $r = a_2 / a_1$")
    ax1.set_ylabel("Thermodynamic / Informational Efficiency")
    ax1.set_title("(a) Two-Sided Efficiency Schedule & Dual Ceilings")
    ax1.set_ylim(-0.02, 1.08)
    ax1.legend(loc="upper left", frameon=False)
    ax1.grid(True, which="major", alpha=0.2)

    # Panel (b): Deficit decomposition 1 - eps_J at c/a1 = 1
    def_total = (beta1 + a1 * K1) / (beta1 + K1 ** 2)
    def_curr = beta1 / (beta1 + K1 ** 2)
    def_lag = (a1 * K1) / (beta1 + K1 ** 2)

    ax2.loglog(r, def_total, color="#1b365d", lw=2.0, label=r"Total deficit $1 - \epsilon_J$")
    ax2.loglog(r, def_lag, color="#e66101", lw=1.6, ls="--",
               label=r"Relaxation-lag channel $a_1 K/(\beta+K^2) \sim r^{-1}$")
    ax2.loglog(r, def_curr, color="#5e3c99", lw=1.6, ls="-.",
               label=r"Coupling-current channel $\beta/(\beta+K^2) \sim r^{-2}$")
    ax2.scatter([1.0, 1.0, 1.0], [0.6, 0.4, 0.2], color=["#1b365d", "#e66101", "#5e3c99"], s=26, zorder=5)
    ax2.annotate(r"Ref $(1,1,1)$: $0.4 + 0.2 = 0.6$", xy=(1.0, 0.6), xytext=(1.7, 0.68),
                 arrowprops=dict(arrowstyle="->", lw=0.7, color="#444"), fontsize=8)
    ax2.set_xlabel(r"Observer-to-driver relaxation ratio $r = a_2 / a_1$")
    ax2.set_ylabel(r"Irreversibility Deficit $1 - \epsilon_J$")
    ax2.set_title(r"(b) Exact Deficit Split ($c/a_1=1, u=1$)")
    ax2.legend(loc="lower left", frameon=False)
    ax2.grid(True, which="major", alpha=0.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_eps_ledger.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_eps_ledger.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    art_data = json.loads((HERE / "artifact_boundary_results.json").read_text())
    M_vals = np.arange(1, 17)
    # Exact formula at ref cell (1,1,1,1,1): S_YY=1/2, S_YZ=1/4, off=1/4, denom=1/2 + M/4 = (2+M)/4
    # Q_M = M*(1/16) / ((2+M)/4) = M / (4*(2+M))
    # sigma_Y^(M) = Q_M / (1/2 - Q_M) = [M/(4(2+M))] / [(4+2M - M)/(4(2+M))] = M / (M + 4)
    sig_Y_live = M_vals / (M_vals + 4.0)
    sig_J_live = 0.5 * M_vals
    sig_Y_art = np.zeros_like(M_vals, dtype=float)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    ax1.plot(M_vals, sig_Y_live, "o-", color="#1b365d", lw=1.8, markersize=4.5,
             label=r"Live star driver bill $\dot{\sigma}_Y^{(M)} = \frac{M}{M+4} \to \frac{1}{1}$")
    ax1.plot(M_vals, sig_Y_art, "s--", color="#2ca02c", lw=1.8, markersize=4.5,
             label=r"Post-write artifact driver bill $\dot{\sigma}_Y^{\mathrm{post}}(M) \equiv 0$")
    ax1_twin = ax1.twinx()
    ax1_twin.plot(M_vals, sig_J_live, "^:", color="#b2182b", lw=1.4, markersize=4,
                  label=r"Live joint bill $\dot{\sigma}_J^{(M)} = M\beta/K$")
    ax1_twin.spines["top"].set_visible(False)
    ax1_twin.set_ylabel(r"Total Joint Dissipation $\dot{\sigma}_J^{(M)}$ (nats/s)", color="#b2182b")
    ax1_twin.tick_params(axis="y", labelcolor="#b2182b")

    ax1.set_xlabel(r"Number of Readers $M$")
    ax1.set_ylabel(r"Driver Dissipation Rate $\dot{\sigma}_Y$ (nats/s)")
    ax1.set_title("(a) Live Continuous Monitoring vs. Frozen Artifact")
    ax1.set_ylim(-0.06, 1.05)
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_twin.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True,
               facecolor="white", framealpha=0.88, edgecolor="none", fontsize=7.5)
    ax1.grid(True, alpha=0.2)

    # Panel (b): Certified N=3 loop critical limits sigma* vs matched open chain
    labels = [
        "Democratic\n(1,1,1)",
        "Fwd taper\n(2,1,0.5)",
        "Scaled\n(2,2,2)",
        "Rev taper\n(1,2,4)",
        "Pair-mode\n(4,1,4)",
        "Detuned\n(1,3,9)",
    ]
    # Exact certified sigma* values from tic-critlimit-fractions-results.json & driver-pays-ramifications.md
    sigma_star = [1.0, 47.0/49.0, 121.0/8.0, 607.0/49.0, 745.0/24.0, 35909.0/507.0]
    colors = ["#2ca02c", "#4daf4a", "#3b6fb6", "#e66101", "#d95f02", "#b2182b"]

    x = np.arange(len(labels))
    bars = ax2.bar(x, sigma_star, color=colors, width=0.56, edgecolor="#222222", linewidth=0.6)
    ax2.set_yscale("log")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=7.5)
    ax2.set_ylabel(r"Critical-Limit Loop Dissipation $\dot{\sigma}^*$ (log scale)")
    ax2.set_title(r"(b) Closed-Loop Critical Limits $\dot{\sigma}^*$ (Exact Rationals)")
    exact_strs = ["1\n(8/9 chain)", "47/49", "121/8", "607/49", "745/24", "35909/507\n(211x chain)"]
    for rect, s_txt, val in zip(bars, exact_strs, sigma_star):
        ax2.text(rect.get_x() + rect.get_width() / 2.0, val * 1.15, s_txt,
                 ha="center", va="bottom", fontsize=7.3)
    ax2.set_ylim(0.4, 220.0)
    ax2.grid(True, axis="y", which="major", alpha=0.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_topology_regimes.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig2_topology_regimes.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("Generated Paper 1 figures successfully.")
