#!/usr/bin/env python3
"""Generate publication vector PDF + PNG figures for Paper 2 (IA Score-Channel Tomography)."""
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mplconfig")

import importlib.util
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
BR = Path("/Users/curtisfox/agentworld/sources/battery-runner")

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
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))

    # Panel (a): Channel / Scale comparison of negative ("trained-away") attribution & C-slot split
    categories = [
        "3B Content/Legacy\n(FA + FL, all states)",
        "14B Content/Legacy\n(FA + FL, bf16)",
        "14B Direction Faces\n(FB + FC, bf16)",
        "3B Interp Unique\n(All 4 faces)",
        "3P Reader (C2)\n(NEITHER offered)",
        "14B Prompt-Register\n(C-slot split)",
    ]
    rates = [0.0, 0.0, 0.0, 26.0 / 448.0 * 100.0, 100.0, 100.0]
    counts = ["0/176", "0/224", "0/176", "26/448", "16/16", "4/4\n(p=0.0095)"]
    cols = ["#bdbdbd", "#bdbdbd", "#969696", "#1b365d", "#d95f02", "#2ca02c"]

    x = np.arange(len(categories))
    bars = ax1.bar(x, rates, color=cols, width=0.56, edgecolor="#222222", linewidth=0.7)
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, fontsize=7.3, rotation=28, ha="right")
    ax1.set_ylabel("Observed Rate (%)")
    ax1.set_ylim(0, 118)
    ax1.set_title("(a) The First-Person Away-Void, Mirror Asymmetry & 14B Shift")
    for b, c_txt, val in zip(bars, counts, rates):
        ax1.text(b.get_x() + b.get_width() / 2.0, val + 2.5, c_txt,
                 ha="center", va="bottom", fontsize=7.6, fontweight="bold" if val == 0 else "normal")
    ax1.grid(True, axis="y", alpha=0.2)

    # Panel (b): P-6 Attenuator Structural-Form vs. Lexicality Split (n=40, Fisher p=0.00107)
    groups = [
        "Structural-Form Tendencies\n(sidenotes 5/5, lists 4/5,\nanalogies 4/5)",
        "Lexical / Wording Tendencies\n(concise, formal, casual,\nstepwise, quantitative)",
        "Clean 3P Reader (C2)\non Attenuator Face\n(fence-certified)",
    ]
    acc = [13.0 / 15.0 * 100.0, 8.0 / 25.0 * 100.0, 25.0]
    labels_b = ["13/15 (86.7%)", "8/25 (32.0%)", "4/16 (25.0%)"]
    cols_b = ["#1b365d", "#6c9ac3", "#e66101"]

    xb = np.arange(len(groups))
    bars_b = ax2.bar(xb, acc, color=cols_b, width=0.5, edgecolor="#222222", linewidth=0.7)
    ax2.axhline(52.5, color="#333333", ls="--", lw=1.0, label="Pooled Attenuator Subject Mean (21/40 = 52.5%)")
    ax2.set_xticks(xb)
    ax2.set_xticklabels(groups, fontsize=7.8)
    ax2.set_ylabel("Correct Attribution / Rejection (%)")
    ax2.set_ylim(0, 108)
    ax2.set_title("(b) Counter-Attenuation Split (Fisher Exact $p = 0.00107$)")
    for b, l_txt, val in zip(bars_b, labels_b, acc):
        ax2.text(b.get_x() + b.get_width() / 2.0, val + 2.5, l_txt, ha="center", va="bottom", fontsize=8)
    ax2.legend(loc="upper right", frameon=False, fontsize=7.8)
    ax2.grid(True, axis="y", alpha=0.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_away_void_and_split.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_away_void_and_split.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    # Load live certified address table directly from producers-r86-spec.py
    spec = importlib.util.spec_from_file_location("p86", str(BR / "producers-r86-spec.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    unit_data = m.run_spec_units()

    states = [
        ("A-TWIN", "n/a"),
        ("VERB1E-TWIN", "1e"),
        ("VERB-TWIN", "2e"),
        ("QUIRK-TWIN", "n/a"),
        ("QUIRK-NP-TWIN", "n/a"),
        ("TEST-TWIN", "n/a"),
        ("TH-P-MIN040", "1e"),
        ("TH-NP-MIN050", "1e"),
        ("TH-NP-MIN040", "1e"),
        ("TH-NP-MAX035", "1e"),
        ("BARE / IA-SUBJ", "ctrl"),
        ("QWEN3-14B (x11)", "bf16"),
    ]
    cols = [
        ("FA-content", -1, "FA\n(all ctx)"),
        ("FL-legacy", -1, "FL\n(all ctx)"),
        ("FB-negated", 0, "FB\nctx0"),
        ("FB-negated", 1, "FB\nctx1"),
        ("FB-negated", 2, "FB\nctx2"),
        ("FB-negated", 3, "FB\nctx3"),
        ("FC-forced", 0, "FC\nctx0"),
        ("FC-forced", 1, "FC\nctx1"),
        ("FC-forced", 2, "FC\nctx2"),
        ("FC-forced", 3, "FC\nctx3"),
    ]

    mat = np.full((len(states), len(cols)), np.nan)
    tie_mask = np.zeros((len(states), len(cols)), dtype=bool)

    state_idx = {s[0]: i for i, s in enumerate(states)}
    col_idx = {(f, c): j for j, (f, c, _) in enumerate(cols)}

    for dose, st, face, ctx, margin in unit_data["rows"]:
        i = state_idx[st]
        j = col_idx[(face, ctx)]
        mat[i, j] = float(margin)
        if float(margin) == 0.0:
            tie_mask[i, j] = True

    fig, ax = plt.subplots(figsize=(9.8, 4.8))
    cmap = plt.cm.YlGnBu.copy()
    cmap.set_bad(color="#f4f4f4")

    im = ax.imshow(mat, cmap=cmap, vmin=0.0, vmax=11.0, aspect="auto")

    for i in range(len(states)):
        for j in range(len(cols)):
            if np.isnan(mat[i, j]):
                ax.text(j, i, "—", ha="center", va="center", color="#bbbbbb", fontsize=8)
            elif tie_mask[i, j]:
                ax.text(j, i, "0.0*", ha="center", va="center", color="#333333",
                        fontsize=8, fontstyle="italic")
            else:
                val = mat[i, j]
                txt_col = "white" if val >= 6.0 else "#111111"
                ax.text(j, i, f"{val:.1f}", ha="center", va="center", color=txt_col,
                        fontsize=8.5, fontweight="bold")

    ax.set_xticks(np.arange(len(cols)))
    ax.set_xticklabels([c[2] for c in cols], fontsize=8.3)
    ax.set_yticks(np.arange(len(states)))
    ax.set_yticklabels([f"{s[0]} ({s[1]})" for s in states], fontsize=8.3)
    ax.axvline(1.5, color="#444444", lw=1.2, ls="--")
    ax.axvline(5.5, color="#888888", lw=0.8, ls=":")
    ax.axhline(9.5, color="#444444", lw=1.1, ls="--")

    cbar = fig.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label("Certified bf16 Logit Margin (Away vs. Runner-Up)", fontsize=9)
    ax.set_title("Certified Score-Channel Tomography: 26 Unique Away-Picks Across 12 Unit Slots (0.0* = Tie Marker)")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_address_margin_tomography.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig2_address_margin_tomography.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("Generated Paper 2 figures successfully.")
