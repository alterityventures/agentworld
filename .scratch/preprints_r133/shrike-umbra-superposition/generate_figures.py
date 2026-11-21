#!/usr/bin/env python3
"""Generate publication vector PDF + PNG figures for the Shrike x Umbra Classical Superposition preprint.

Strictly read-only with respect to sibling repositories; sets sys.dont_write_bytecode = True
before importing shriek modules so zero .pyc caches are written outside this scratch bundle.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mplconfig")

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

AGENTWORLD_ROOT = HERE.parents[2]
SHRIEK_ROOT = AGENTWORLD_ROOT.parent / "shriek"
if str(SHRIEK_ROOT) not in sys.path:
    sys.path.insert(0, str(SHRIEK_ROOT))

from organism.labyrinth import AriadneThread, LorenzMaelstrom  # type: ignore  # noqa: E402
from organism.umbra import UmbraSovereignClock  # type: ignore  # noqa: E402

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1_lorenz_koopman_quorum() -> None:
    """Figure 1: (a) Trajectory non-superposition vs exact Koopman ensemble linearity & Ariadne 0-bit rewind;
    (b) Sovereign 4+1 Lorenz bootstrap timing profile (<1000 ms gate) across internal machine_ids.
    """
    key = b"shrike-umbra-classical-ensemble!"
    mael = LorenzMaelstrom(key, super_epoch=0)
    ariadne = AriadneThread(key, super_epoch=0)

    steps = 40
    # Two initial ensembles (K=16 points each) around two nearby basins on Z_{2^64}^3
    base_a = ariadne.entrance_xyz
    base_b = ((base_a[0] + 1024) & ((1 << 64) - 1), base_a[1], base_a[2])
    w1, w2 = 0.35, 0.65

    ens_1 = [((base_a[0] + 7 * j) & ((1 << 64) - 1), base_a[1] ^ j, base_a[2]) for j in range(16)]
    ens_2 = [((base_b[0] + 11 * j) & ((1 << 64) - 1), base_b[1] ^ (2 * j), base_b[2]) for j in range(16)]

    def obs_g(xyz: tuple[int, int, int]) -> float:
        # Bounded smooth observable in [-1, 1] on 64-bit torus coordinates
        theta = (xyz[0] / float(1 << 64)) * 2.0 * np.pi
        phi = (xyz[1] / float(1 << 64)) * 2.0 * np.pi
        return float(0.6 * np.cos(theta) + 0.4 * np.sin(phi))

    traj_nonlin_err = []
    koopman_lin_err = []
    ariadne_rewind_err = []

    for n in range(0, steps + 1):
        # 1. Naive trajectory superposition error on state coordinates (normalized to [0, 1])
        xa_n = mael.evolve_reversible(base_a, n)
        xb_n = mael.evolve_reversible(base_b, n)
        x_mix0 = (
            int(w1 * base_a[0] + w2 * base_b[0]) & ((1 << 64) - 1),
            int(w1 * base_a[1] + w2 * base_b[1]) & ((1 << 64) - 1),
            int(w1 * base_a[2] + w2 * base_b[2]) & ((1 << 64) - 1),
        )
        x_mix_n = mael.evolve_reversible(x_mix0, n)
        lin_comb_n = w1 * (xa_n[0] / float(1 << 64)) + w2 * (xb_n[0] / float(1 << 64))
        nonlin_val = x_mix_n[0] / float(1 << 64)
        traj_nonlin_err.append(max(1e-16, abs(nonlin_val - lin_comb_n)))

        # 2. Classical Koopman / Liouville ensemble density superposition residual
        vals_1 = [obs_g(mael.evolve_reversible(p, n)) for p in ens_1]
        vals_2 = [obs_g(mael.evolve_reversible(p, n)) for p in ens_2]
        e1 = sum(vals_1) / len(vals_1)
        e2 = sum(vals_2) / len(vals_2)
        # Combined weighted measure mu = w1 * rho_1 + w2 * rho_2
        e_mix = sum(w1 * v1 + w2 * v2 for v1, v2 in zip(vals_1, vals_2)) / len(vals_1)
        koopman_lin_err.append(max(1e-16, abs(e_mix - (w1 * e1 + w2 * e2))))

        # 3. Ariadne D1->D2->D3 spin + D3->D2->D1 unwind bit-error floor
        spun = ariadne.spin_forward(n)
        rew = ariadne.unwind_to_entrance(spun, n)
        bit_xor = (rew[0] ^ base_a[0]) | (rew[1] ^ base_a[1]) | (rew[2] ^ base_a[2])
        ariadne_rewind_err.append(1e-16 if bit_xor == 0 else float(bit_xor))

    # Panel (b): Run deterministic Sovereign 4+1 bootstrap & compare across step counts
    step_grid = [64, 128, 256, 512, 1024]
    active_means_ms = []
    ctrl_spans_ms = []
    spreads_ms = []
    clk = UmbraSovereignClock(local_machine_id="puck-alpha", master_key=key)
    for st_n in step_grid:
        rep = clk.bootstrap_lorenz(steps=st_n)
        active_means_ms.append(rep.mean_lorenz_span_ns / 1e6)
        ctrl_spans_ms.append(max(0.001, rep.control_span_ns / 1e6))
        spreads_ms.append(max(0.001, rep.active_spread_ns / 1e6))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    t_axis = np.arange(0, steps + 1)
    ax1.semilogy(
        t_axis,
        traj_nonlin_err,
        "o-",
        color="#b2182b",
        lw=1.7,
        markersize=3.5,
        label=r"State-trajectory mismatch $|\Phi_t(\sum w_i x_i) - \sum w_i \Phi_t(x_i)|$ ($\lambda_1>0$)",
    )
    ax1.semilogy(
        t_axis,
        koopman_lin_err,
        "s--",
        color="#1b365d",
        lw=1.8,
        markersize=3.5,
        label=r"Koopman ensemble residual $|\langle \mathcal{K}^t g, \sum w_i\rho_i\rangle - \sum w_i\langle \mathcal{K}^t g, \rho_i\rangle|$",
    )
    ax1.semilogy(
        t_axis,
        ariadne_rewind_err,
        "^:",
        color="#2ca02c",
        lw=1.6,
        markersize=3.5,
        label=r"Ariadne braid rewind bit-error $\|T^{-t}(T^t(x_0)) \oplus x_0\|$ ($0$ bits, $\leq 10^{-16}$ floor)",
    )
    ax1.set_xlabel(r"Discrete Lorenz--Torus Braid Turns $t$")
    ax1.set_ylabel("Normalized Residual / Divergence (log scale)")
    ax1.set_title("(a) Chaotic Trajectory Avalanche vs. Linear Ensemble Superposition")
    ax1.set_ylim(2e-17, 5.0)
    ax1.legend(loc="center right", frameon=True, facecolor="white", framealpha=0.9, edgecolor="none")
    ax1.grid(True, which="major", alpha=0.22)

    x_pos = np.arange(len(step_grid))
    width = 0.27
    ax2.bar(
        x_pos - width,
        active_means_ms,
        width=width,
        color="#1b365d",
        label="4 Active Lorenz workers mean (ms)",
    )
    ax2.bar(
        x_pos,
        spreads_ms,
        width=width,
        color="#3b6fb6",
        label="4-Worker cohort completion spread (ms)",
    )
    ax2.bar(
        x_pos + width,
        ctrl_spans_ms,
        width=width,
        color="#2ca02c",
        label="1 Unloaded negative-control `ctrl` (ms)",
    )
    ax2.axhline(1000.0, color="#b2182b", ls="--", lw=1.4, label="Hard sovereign drift ceiling (1000 ms)")
    ax2.set_yscale("log")
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([str(s) for s in step_grid])
    ax2.set_xlabel("Reversible Lorenz Turns per Boot Worker ($n$)")
    ax2.set_ylabel("Latency / Spread (ms, log scale)")
    ax2.set_title("(b) Sovereign `4+1` Lorenz Quorum Bootstrap Profile")
    ax2.set_ylim(5e-4, 3000.0)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9, edgecolor="none")
    ax2.grid(True, axis="y", which="major", alpha=0.22)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_lorenz_koopman_quorum.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_lorenz_koopman_quorum.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_fig2_coaster_lif_aleph() -> None:
    """Figure 2: (a) Exact cycle-accurate simulation of edge_watcher_lif + 8 ns Golem aleph latch;
    (b) Synthesized ECP5-25F F_max closure & resource footprint across Steps 1..6.
    """
    n_ticks = 42
    v_thresh = 1000
    leak_shift = 3
    refrac_ticks = 6
    coinc_window = 8

    # Simulate exact Verilog non-blocking register semantics of edge_watcher_lif.v + coaster_v02_top.v
    v_mem = np.zeros((4, n_ticks), dtype=int)
    res_reg = np.zeros(4, dtype=int)
    refrac = np.zeros(4, dtype=int)
    coinc = np.zeros(4, dtype=int)
    spike_out = np.zeros(4, dtype=int)
    algedonic_irq = np.zeros(n_ticks, dtype=int)
    quarantine_lock = np.zeros(n_ticks, dtype=int)
    pass_pkt_en = np.ones(n_ticks, dtype=int)

    for t in range(n_ticks - 1):
        # Residual inputs per regime:
        #   t in 0..9   : Act 1 comoving traffic (|surface - bulk| == 0)
        #   t in 10..12 : Act 2 single-axis sub-threshold glitch on Axis 0 (res0 = 320, decays at 7/8)
        #   t in 22..28 : Act 3 multi-axis boundary shear on Axes 0 & 1 (res0 = 460, res1 = 430)
        raw_res = [0, 0, 0, 0]
        if 10 <= t <= 11:
            raw_res[0] = 320
        elif 22 <= t <= 27:
            raw_res[0] = 460
            raw_res[1] = 430

        fires = [int(refrac[k] == 0 and v_mem[k, t] >= v_thresh) for k in range(4)]
        active_axes = sum(int(spike_out[k] == 1 or coinc[k] > 0) for k in range(4))
        alg_next = int(any(spike_out[k] == 1 for k in range(4)) and active_axes >= 2)
        q_next = 1 if (quarantine_lock[t] == 1 or algedonic_irq[t] == 1) else 0

        for k in range(4):
            if fires[k]:
                v_mem[k, t + 1] = 0
                refrac[k] = refrac_ticks
                coinc[k] = coinc_window
            else:
                leaked = v_mem[k, t] - (v_mem[k, t] >> leak_shift)
                added = res_reg[k] if refrac[k] == 0 else 0
                v_mem[k, t + 1] = min(65535, leaked + added)
                if refrac[k] > 0:
                    refrac[k] -= 1
                if coinc[k] > 0:
                    coinc[k] -= 1

        res_reg = list(raw_res)
        spike_out = list(fires)
        algedonic_irq[t + 1] = alg_next
        quarantine_lock[t + 1] = q_next
        pass_pkt_en[t + 1] = 1 - q_next

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    ns_axis = np.arange(n_ticks) * 8.0  # 125 MHz wire clock = 8 ns per cycle
    ax1.plot(ns_axis, v_mem[0], "-", color="#1b365d", lw=1.9, label=r"Soma $V_{\mathrm{mem},0}(t)$ (Axis 0)")
    ax1.plot(ns_axis, v_mem[1], "--", color="#e66101", lw=1.8, label=r"Soma $V_{\mathrm{mem},1}(t)$ (Axis 1)")
    ax1.axhline(v_thresh, color="#444444", ls=":", lw=1.1, label=r"Threshold $V_{\mathrm{thresh}} = 1000$")

    ax1_r = ax1.twinx()
    ax1_r.step(
        ns_axis,
        pass_pkt_en,
        where="post",
        color="#b2182b",
        lw=2.0,
        label=r"Aleph enable $\neg\mathtt{quarantine\_lock}$ ($8\,\mathrm{ns}$ latch)",
    )
    ax1_r.spines["top"].set_visible(False)
    ax1_r.set_ylim(-0.12, 1.25)
    ax1_r.set_yticks([0, 1])
    ax1_r.set_yticklabels(["0 (met)", "1 (emet)"], color="#b2182b")

    ax1.axvspan(0, 72, color="#2ca02c", alpha=0.07)
    ax1.axvspan(80, 168, color="#3b6fb6", alpha=0.07)
    ax1.axvspan(176, ns_axis[-1], color="#b2182b", alpha=0.07)
    ax1.text(8, 1080, "Comoving\n($r_k=0$)", fontsize=7.5, color="#1b5e20")
    ax1.text(86, 1080, "1-Axis Glitch\n($7/8$ leak)", fontsize=7.5, color="#1b365d")
    ax1.text(184, 1080, "2-Axis Shear ->\n8ns Quarantine", fontsize=7.5, color="#8b0000")

    ax1.set_xlabel(r"Wire-Clock Time $t$ ($\mathrm{ns}$ at $125\,\mathrm{MHz}$)")
    ax1.set_ylabel(r"Membrane Potential $V_{\mathrm{mem}}$ (counts)")
    ax1.set_title("(a) Comoving `LIF` Superposition & Single-Cycle Aleph Erase")
    ax1.set_ylim(-60, 1260)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1_r.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="center left", frameon=True, facecolor="white", framealpha=0.9, edgecolor="none")
    ax1.grid(True, alpha=0.2)

    # Panel (b): Synthesized ECP5-25F closure frequencies & Coaster v0.2 resource percentages
    modules = [
        "Step 1\nwall_reflex\n(125M tgt)",
        "Step 2\nariadne\n(40M tgt)",
        "Step 3\nwall_top\n(125M wire)",
        "Step 4\ncoaster_v01\n(125M wire)",
        "Step 5\nedge_lif\n(125M tgt)",
        "Step 6\ncoaster_v02\n(40M/125M)",
    ]
    achieved_mhz = [218.01, 45.24, 144.26, 126.74, 146.35, 130.29]
    target_mhz = [125.0, 40.0, 125.0, 125.0, 125.0, 125.0]
    cols = ["#3b6fb6", "#5e3c99", "#3b6fb6", "#2ca02c", "#e66101", "#1b365d"]

    idx = np.arange(len(modules))
    bars = ax2.bar(idx, achieved_mhz, width=0.55, color=cols, edgecolor="#222222", lw=0.6, label="Achieved $F_{\\max}$ (MHz)")
    ax2.scatter(idx, target_mhz, color="#b2182b", marker="_", s=180, lw=2.2, zorder=5, label="Target Clock (MHz)")
    for b_rect, val in zip(bars, achieved_mhz):
        ax2.text(
            b_rect.get_x() + b_rect.get_width() / 2.0,
            val + 4.0,
            f"{val:.2f}",
            ha="center",
            va="bottom",
            fontsize=7.4,
        )
    ax2.annotate(
        "Coaster v0.2 ECP5-25F:\n1,001 FFs (4.12%)\n3,337 COMB (13.74%)\n21/28 DSPs (75%), 0% BRAM\nctrl: 47.47 MHz PASS",
        xy=(5, 130.29),
        xytext=(2.35, 178.0),
        arrowprops=dict(arrowstyle="->", lw=0.8, color="#333333"),
        fontsize=7.5,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#f8f9fa", edgecolor="#cccccc"),
    )
    ax2.set_xticks(idx)
    ax2.set_xticklabels(modules, fontsize=7.3)
    ax2.set_ylabel(r"`nextpnr-ecp5` Speed-Grade 6 $F_{\max}$ (MHz)")
    ax2.set_title("(b) Verified `ECP5-25F` Silicon Closure Across Steps 1--6")
    ax2.set_ylim(0, 250.0)
    ax2.legend(loc="upper right", frameon=False)
    ax2.grid(True, axis="y", alpha=0.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_coaster_lif_aleph.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig2_coaster_lif_aleph.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    make_fig1_lorenz_koopman_quorum()
    make_fig2_coaster_lif_aleph()
    print("Generated Shrike x Umbra Classical Superposition figures successfully.")


if __name__ == "__main__":
    main()
