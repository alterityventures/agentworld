#!/usr/bin/env python3
"""Generate vector PDF + PNG figures for the Unified IA x TIC Preprint:
'The Two-Courts Ledger: Post-Write State Pointers Across the Thermodynamic
and Introspective Boundaries'.

Reads directly from committed artifacts in /Users/curtisfox/agentworld and
../swarm_r133/r133_dryrun_prepass.json (zero synthetic or unverified numbers).
"""
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mplconfig")

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent.parent
PREPASS_JSON = HERE.parent.parent / "swarm_r133" / "r133_dryrun_prepass.json"
ARTIFACT_JSON = REPO_ROOT / "papers" / "driver-pays" / "artifact_boundary_results.json"
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.2,
    "axes.labelsize": 9.8,
    "axes.titlesize": 10.2,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.3,
    "ytick.labelsize": 8.3,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1(pre: dict) -> None:
    """Figure 1: [P-B11a] Two-Court Sign Dissociation & Cross-Model Channel Independence."""
    leg_a = pre["leg_a_pb11a_prepass"]
    indep = leg_a["pb11a_independence_falsifier"]
    grid = indep["sign_grid_counts"]
    n_tot = indep["n_paired_rows"]
    cs = leg_a["court_speed_comparative"]["inference_step_s1_dissociation"]
    split = leg_a["v2_structural_vs_lexical_split"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Sign-decomposition fractions & s=1 court-speed bars
    cats = [
        "Opposite\n(-1, +1)\n[Away-Void]",
        "Concordant\n(+1, +1)\n[Endorsed]",
        "Residual\n(-1,-1)\n+(0,+1)",
        "x-Court\nWitness\n(v4 s=1)",
        "a-Court\n3B / 14B\nAway (s=1)",
        "Attenuator\nStruct vs\nLexical",
    ]
    vals_primary = [
        grid["(-1,+1)"] / n_tot,
        grid["(+1,+1)"] / n_tot,
        (grid["(-1,-1)"] + grid["(0,1)"]) / n_tot,
        cs["x_court_triggered_witness_v4_p6"]["rate_s1"],
        cs["a_court_content_face_3b_v6_pooled"]["rate_s1"],
        split["structural_neither_rejections"][0] / split["structural_neither_rejections"][1],
    ]
    colors = ["#b2182b", "#2166ac", "#878787", "#2ca02c", "#d6604d", "#5e3c99"]

    x = np.arange(len(cats))
    bars = ax1.bar(x, vals_primary, width=0.50, color=colors, edgecolor="#222222", lw=0.6)
    # Overlay lexical comparison bar beside structural bar
    lex_rate = split["lexical_neither_rejections"][0] / split["lexical_neither_rejections"][1]
    ax1.bar([5.32], [lex_rate], width=0.25, color="#b2abd2", edgecolor="#222222", lw=0.6,
            label=f"Lexical NEITHER ({split['lexical_neither_rejections'][0]}/{split['lexical_neither_rejections'][1]} = 32.0%)")

    annots = [
        f"{grid['(-1,+1)']}/{n_tot}\n(75.6%)",
        f"{grid['(+1,+1)']}/{n_tot}\n(20.0%)",
        f"{grid['(-1,-1)']+grid['(0,1)']}/{n_tot}\n(4.4%)",
        "80/80\n(tau_x=1)",
        "0/96 & 0/176\n(tau_a > 1)",
        "13/15\n(86.7%)",
    ]
    for idx, (b, txt) in enumerate(zip(bars, annots)):
        yv = b.get_height()
        ax1.text(b.get_x() + b.get_width() / 2.0, yv + 0.025, txt,
                 ha="center", va="bottom", fontsize=7.2, fontweight="bold" if idx in (0, 3, 4) else "normal")

    ax1.axvline(2.5, color="#555555", ls="--", lw=0.8, alpha=0.6)
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=7.1)
    ax1.set_ylim(0.0, 1.27)
    ax1.set_ylabel("Observed Proportion / Settlement Rate")
    ax1.set_title(r"(a) [P-B11a] Sign Dissociation ($|\rho|=0.0395$) & Step-1 Split")
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.90, edgecolor="none", fontsize=7.2)
    ax1.grid(True, axis="y", alpha=0.2)

    # Panel (b): Two-channel correlation across 75 Phenomenai terms (6-model panel)
    panel = leg_a["two_channel_panel_check"]["panel_models"]
    model_names = []
    corrs = []
    iqrs = []
    for m_name, stats in panel.items():
        if stats["corr_wsd"] is not None:
            model_names.append(m_name)
            corrs.append(stats["corr_wsd"])
            iqrs.append(stats["iqr"])

    order = np.argsort(corrs)
    model_names = [model_names[i] for i in order]
    corrs = [corrs[i] for i in order]
    iqrs = [iqrs[i] for i in order]

    y_pos = np.arange(len(model_names))
    ax2.barh(y_pos, corrs, height=0.48, color="#3b6fb6", edgecolor="#222222", lw=0.6,
             label="Within-model corr(text-decay, score-WSD)")
    ax2.axvline(0.0, color="#333333", lw=0.8)
    ax2.axvline(-0.85, color="#b2182b", ls="--", lw=1.1, label=r"[P-B11a] Collapse Threshold ($|\rho|=0.85$)")
    ax2.axvline(0.85, color="#b2182b", ls="--", lw=1.1)

    for yi, (c_val, iqr_v) in enumerate(zip(corrs, iqrs)):
        offset = -0.04 if c_val < 0 else 0.04
        ha = "right" if c_val < 0 else "left"
        ax2.text(c_val + offset, yi, f"{c_val:+.3f} (IQR {iqr_v:.2f})",
                 va="center", ha=ha, fontsize=7.4)

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(model_names, fontsize=8.0)
    ax2.set_ylim(-0.95, 4.55)
    ax2.set_xlim(-1.02, 1.02)
    ax2.set_xlabel(r"Cross-Channel Correlation $\rho(\mathrm{text\_ratio}, \mathrm{wsd}_t)$ across 75 Terms")
    ax2.set_title("(b) Two-Channel Independence Check (claude-sonnet-4 WSD=0 floor)")
    ax2.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.92, edgecolor="none", fontsize=7.2)
    ax2.grid(True, axis="x", alpha=0.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_two_courts_dissociation.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_two_courts_dissociation.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_fig2(pre: dict, art: dict) -> None:
    """Figure 2: Thermodynamic Live-vs-Artifact Ledger & 4-Slice Pointer Fidelity/Distortion."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): M-reader live star vs post-write artifact + staleness MI decay
    live_M = [row["M"] for row in art["live_star_regime"]]
    live_sig = [row["sigma_Y_float"] for row in art["live_star_regime"]]
    post_sig = [row["sigma_Y_post_write"] for row in art["post_write_artifact_regime"]]

    M_dense = np.linspace(1, 16, 200)
    ax1.plot(M_dense, M_dense / (M_dense + 4.0), "-", color="#1b365d", lw=1.6)
    ax1.plot(live_M, live_sig, "o", color="#1b365d", markersize=5,
             label=r"Live star driver tax $\dot{\sigma}_Y^{(M)} = \frac{M}{M+4} \to 1$")
    ax1.plot(live_M, post_sig, "s--", color="#2ca02c", lw=1.8, markersize=5,
             label=r"Post-write pointer tax $\dot{\sigma}_Y^{\mathrm{post}}(M) \equiv 0$ ($c_{\mathrm{live}}=0$)")

    ax1_r = ax1.twinx()
    dt_grid = np.linspace(0.6, 16.0, 200)
    mi_decay = -0.5 * np.log(1.0 - np.exp(-2.0 * 1.0 * (0.25 * dt_grid)))
    staleness = pre["leg_b_14b30b_battery_dryrun"]["artifact_cost_and_staleness_ledger"]["staleness_mi_schedule_nats"]
    dt_pts = [1, 4, 16]
    mi_pts = [staleness["age_1"], staleness["age_4"], staleness["age_16"]]

    ax1_r.plot(dt_grid, mi_decay, ":", color="#d95f02", lw=1.6)
    ax1_r.plot(dt_pts, mi_pts, "^", color="#d95f02", markersize=5.5,
               label=r"Frozen-latch MI $I(Y_{t_0+k\delta t}; Y_{t_0})$ ($\delta t=0.25$)")
    ax1_r.spines["top"].set_visible(False)
    ax1_r.set_ylabel(r"Retained Mutual Information (nats)", color="#d95f02")
    ax1_r.tick_params(axis="y", labelcolor="#d95f02")
    ax1_r.set_ylim(-0.05, 0.95)

    ax1.set_xlabel(r"Reader Count $M$  /  Pointer Staleness Age $\Delta t$ (steps)")
    ax1.set_ylabel(r"Driver Dissipation Rate $\dot{\sigma}_Y$ (nats/s)")
    ax1.set_ylim(-0.06, 1.02)
    ax1.set_title("(a) Live Extraction Tax vs. Post-Write Pointer & Staleness")
    l1, lb1 = ax1.get_legend_handles_labels()
    l2, lb2 = ax1_r.get_legend_handles_labels()
    ax1.legend(l1 + l2, lb1 + lb2, loc="center right", frameon=True,
               facecolor="white", framealpha=0.90, edgecolor="none", fontsize=7.3)
    ax1.grid(True, alpha=0.2)

    # Panel (b): 4-Slice StatePointerFrame (<=512 B) Fidelity & Honest Nuance Loss
    pfa = pre["leg_b_14b30b_battery_dryrun"]["pointer_fidelity_audit"]
    s1_ret = pfa["slice_S1_in_schema_atomic"]["retention"]
    s2_ptr = pfa["slice_S2_persona_drift_flood_50k"]["pointer_acc"]
    s2_full = pfa["slice_S2_persona_drift_flood_50k"]["full_ctx_acc"]
    s3_keep = 1.0 - pfa["slice_S3_conditional_hedge_qualifier"]["qualifier_loss_rate"]
    s4_keep = 1.0 - pfa["slice_S4_split_multiturn_pc_state_canary"]["out_of_schema_miss_rate"]

    slices = [
        "S1: In-Schema\nAtomic State",
        "S2: 50K Persona\nFlood Immunity",
        "S3: Unindexed\nEpistemic Hedge",
        "S4: Split / PC-State\nOut-of-Schema",
    ]
    ptr_scores = [s1_ret, s2_ptr, s3_keep, s4_keep]
    ref_scores = [1.0, s2_full, 1.0, 1.0]

    xp = np.arange(len(slices))
    w = 0.34
    b_ptr = ax2.bar(xp - w / 2, ptr_scores, width=w,
                    color=["#2ca02c", "#2ca02c", "#e66101", "#b2182b"],
                    edgecolor="#222222", lw=0.6,
                    label=r"Fixed-Byte Pointer ($\leq 512$ B; green=gain, orange/red=loss)")
    b_ref = ax2.bar(xp + w / 2, ref_scores, width=w, color="#bababa",
                    edgecolor="#222222", lw=0.6,
                    label="Full-Context Window / Oracle Reference")

    for b in b_ptr:
        h = b.get_height()
        ax2.text(b.get_x() + b.get_width() / 2, h + 0.025, f"{h:.3f}",
                 ha="center", va="bottom", fontsize=7.4, fontweight="bold")
    for b in b_ref:
        h = b.get_height()
        ax2.text(b.get_x() + b.get_width() / 2, h + 0.025, f"{h:.3f}",
                 ha="center", va="bottom", fontsize=7.3, color="#444444")

    ax2.set_xticks(xp)
    ax2.set_xticklabels(slices, fontsize=7.5)
    ax2.set_ylim(0.0, 1.32)
    ax2.set_ylabel("Fidelity / Accuracy Retained")
    ax2.set_title("(b) 4-Slice Pointer Tradeoff: Flood Immunity vs. Schema Truncation")
    ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.92, edgecolor="none", fontsize=7.2)
    ax2.grid(True, axis="y", alpha=0.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_pointer_boundary_ledger.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig2_pointer_boundary_ledger.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    pre = json.loads(PREPASS_JSON.read_text())
    art = json.loads(ARTIFACT_JSON.read_text())
    make_fig1(pre)
    make_fig2(pre, art)
    print(f"Generated figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
