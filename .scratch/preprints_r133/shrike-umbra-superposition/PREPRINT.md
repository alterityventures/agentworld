# Ariadne's Thread and the Golem's Aleph: Classical Ensemble Superposition, Sovereign Lorenz Quorum, and Single-Cycle Quarantine Across Shrike and Umbra

**Curtis Fox** — *Agentworld Research Collective*  
*Preprint v0.1.0 — November 2026 (Cross-organ synthesis of `shrike`/`shriek` Coaster v0.2 RTL, `umbra` v0.5.0 TLA+ Suite, and `agentworld` Run 133 `[P-B11a]`)*

---

## Abstract

Why cannot an adaptive language-model agent serve as its own ultimate safety monitor or temporal anchor? Across the `agentworld` Introspection Auditing campaign (Runs 51–133), fine-tuned models exhibit a structural first-person blind spot (*away-void*: $0/176$ negative-direction selections at 3B, $0/224$ pooled content/legacy reads at 14B, and $121/160 = 75.625\%$ opposite-sign identity-vs.-witness dissociation $(\operatorname{sign}\Lambda^a, \operatorname{sign}\Lambda^x) = (-1, +1)$ under `[P-B11a]`), while conversational persona state locks to the most recent user turn ($R^2 = 0.77$ vs. delta $R^2 = 0.10$).

Here we formalize and verify the deterministic hardware–consensus counter-architecture uniting `umbra` and `shrike` (`Coaster v0.2`) through two strictly **classical** superposition principles—invoking zero quantum mechanics or qubits:
1. **Liouville–Koopman Ensemble Superposition (`UmbraSovereignClock`)**: Individual trajectories on a $192$-bit triangular Lorenz torus diverge exponentially ($\lambda_1 > 0$) yet preserve discrete phase-space volume ($\det J_T \equiv 1 \pmod{2^{64}}$) and superpose linearly at the level of Perron–Frobenius densities and Koopman observables across a sovereign air-gapped `4+1` cohort (`4` active coupled Lorenz micro-instances + `1` unloaded `ctrl` negative control = `5` odd internal `machine_id`s, `< 1000 ms` spread ceiling, zero-`NTP` / zero-`GNSS` hard `ValueError` fence), paired with `umbra`'s network-tier Marzullo / cluster-quorum unification (`MSTF-006` / `WTP-005`), clock-free safety ordering (`CHT-008`), and `OFFLINE != DRIFTED` quarantine (`DQP-007`, verified across `10/10` base and `16/16` extended bounded TLA+ runs).
2. **Multi-Court Boundary Superposition & The Golem's External Aleph (`Coaster v0.2` on Lattice `ECP5-25F`)**: Synthesized and placed-and-routed at `47.47 MHz` (`clk_ctrl`) / `130.29 MHz` (`clk_wire`) (`1,001` FFs = `4.12%`, `3,337` post-pack `TRELLIS_COMB` = `13.74%`, `21/28` DSPs = `75.0%`, `0%` BRAM), `coaster_v02_top.v` fuses Borges's moving `Shifting Wall` conveyor, `Ariadne`'s reversible `192-bit` braid, the `Navidson 5/8` interior-vs.-exterior metric check, a `64-bit` `0xB` Mode-0 SPI nerve, and a 4-channel `(n-1)` comoving `LIF` soma (`146.35 MHz`, `181` FFs, `0` DSPs). Because of the `away-void` (Shelley / Dick / Spare — a self-model cannot reliably report or halt its own drift from inside `a-court`), the Golem's *aleph* enable bit (*emet* `אמת` $\to$ *met* `מת`, `!quarantine_lock`) resides outside cognitive context in an `8 ns` single-cycle hardware latch.

---

## 1. Classical Superposition & Verified Silicon / Formal Results

### Proposition 1 & 2: Reversible Lorenz–Torus Braid & Sovereign `4+1` Koopman Quorum

While continuous dissipative Lorenz flow contracts volume at $\nabla \cdot F = -(\sigma + 1 + \beta) < 0$, `LorenzMaelstrom` and `ariadne_thread.v` factor the bilinear couplings across $\mathbb{Z}_{2^{64}}^3$ into three unitriangular `ARX-mul` shears $T = S_3 \circ S_2 \circ S_1$ (`D1 -> D2 -> D3` forward spin; `D3 -> D2 -> D1` unwind) with $\det J_T \equiv 1 \pmod{2^{64}}$ (`0`-bit rewind error over arbitrary turns) and exact classical Koopman linearity $\langle g, \mathcal{P}^n(w_1\rho_1 + w_2\rho_2)\rangle = w_1\langle \mathcal{K}^n g, \rho_1\rangle + w_2\langle \mathcal{K}^n g, \rho_2\rangle$.

![Classical Ensemble Superposition and Sovereign 4+1 Lorenz Quorum](figures/fig1_lorenz_koopman_quorum.png)

### Synthesized Lattice `ECP5-25F` (`CABGA381`, Speed Grade 6) Closure Summary

| Step / Top Module | Target Clocks | Achieved `nextpnr-ecp5` $F_{\max}$ | `TRELLIS_FF` | Pre-Pack `LUT4` (`COMB`) | `MULT18X18D` DSPs | `DP16KD` BRAM |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `1: wall_reflex` | `125 MHz` | `218.01 MHz PASS` | `85` (`0.35%`) | — | `0/28` | `0/56` |
| `2: ariadne_thread` | `40 MHz` | `45.24 MHz PASS` | — | — | `20/28` | `0/56` |
| `3: coaster_wall_top` | `40 / 125 MHz` | `46.17 / 144.26 MHz PASS` | — | — | `21/28` | `0/56` |
| `4: coaster_v01_top` | `40 / 125 MHz` | `45.96 / 126.74 MHz PASS` | `~3%` | `~10%` | `21/28` | `0/56` |
| `5: edge_watcher_lif` | `125 MHz` | `146.35 MHz PASS` | `181` (`0.75%`) | `466` (`800`, `3.29%`) | `0/28` | `0/56` |
| **`6: coaster_v02_top`** | **`40 / 125 MHz`** | **`47.47 / 130.29 MHz PASS`** | **`1,001` (`4.12%`)** | **`1,995` (`3,337`, `13.74%`)** | **`21/28` (`75.0%`)** | **`0/56` (`0.0%`)** |

![Comoving LIF Boundary Superposition and ECP5-25F Silicon Closure](figures/fig2_coaster_lif_aleph.png)

---

## 2. Disclosed Scope Boundaries & Reproducibility

- **Strictly Classical Ensemble Mechanics**: $O(N)$ parallel classical workers/lanes; zero quantum speedup or qubit claims.
- **Trusted Sovereign Cohort vs. Byzantine Network Layer**: `UmbraSovereignClock` averages trusted known silicon IDs (`< 1000 ms`, zero `NTP`/`GNSS`); adversarial fault tolerance routes through `UmbraEngine` (`MSTF` + `WTP` + `DQP`).
- **Bounded TLA+ Standing Disclosure**: Exhaustive over the stated finite constants (`10` `.tla` modules; `10/10` v0.4.0 base and `16/16` v0.5.0 runs with `7` counterexample traces in `formal/tlc-logs/`); multi-height VDF pipelining remains future work.
- **Out-of-Context Place-and-Route & `3.3V` Hardware Fence**: `ECP5-25F` closure is verified `--out-of-context` prior to board `RGMII` pin constraints; `Colorlight 5A-75B` `74HC245` level-shifter and `3.3V`/`5V` isolation constraints apply on bench hardware.

*(Full formal manuscript, proofs, and bibliography in [`main.tex`](main.tex) and [`main.pdf`](main.pdf); run `python3 verify_claims.py` to certify all claims directly from disk.)*
