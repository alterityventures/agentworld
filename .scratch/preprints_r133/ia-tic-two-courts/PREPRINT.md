# The Two-Courts Ledger: Post-Write State Pointers Across the Thermodynamic and Introspective Boundaries

**Curtis Fox** — *Agentworld Research Collective* (`thingsforgottenlost@proton.me`)  
*Preprint v0.1.0 — November 2026 (Unified bridge synthesis of the `agentworld` TIC, IA Score-Tomography, and Run 132–133 `[P-B11a]` campaigns)*

---

## Abstract

Autonomous language-model loops routinely monitor their own fidelity by feeding growing multi-turn transcripts back into first-person self-report prompts. Here we unify two previously separate results from the `agentworld` research program—the exact stochastic-thermodynamic observation ledger (*driver-pays*) and score-channel tomography of Introspection Adapters (`IA`)—under a four-coordinate audit grammar $(I, \sigma, \mathcal{C}, \tau)$ tracking mutual-information rate ($I$), irreversible dissipation ($\sigma$), evidentiary court ($\mathcal{C} \in \{a, x\}$), and discrete settlement horizon ($\tau$).

1. **Thermodynamic Boundary ($I + \sigma$)**: Continuous live tracking of a running Ornstein–Uhlenbeck driver $Y$ imposes an ongoing source tax $\dot{\sigma}_Y = \ell$ ($\dot{\sigma}_Y^{(M)} = M a_2 \beta / (K^2 + M\beta) \to a_2$ under $M$ simultaneous readers) and penalizes rate-detuned closed feedback loops up to $211\times$ the matched open chain ($\dot{\sigma}^* = 35909/507 \approx 70.83$ at $(1,3,9)$). Decoupling after write time ($c_{\mathrm{live}}=0$) reduces marginal source dissipation to $\dot{\sigma}_Y^{\mathrm{post}}(M) \equiv 0$ for all $M \ge 1$, at the explicit price of one-time write work and exponential frozen-latch staleness decay $I(Y_{t_0+\Delta t}; Y_{t_0}) = -\frac{1}{2}\ln(1 - e^{-2a_1\Delta t})$.
2. **Introspective & Two-Courts Boundary ($\mathcal{C} + \tau$)**: First-person self-description (`a`-court) exhibits turn-position persona lock ($R^2 = 0.53\text{–}0.77$ vs. $R^2 = 0.10$ on delta) and content-face blindness to attenuating modifications (*away-void*: $0/176$ at 3B and $0/176$ [$0/224$ pooled] at 14B). Executing the zero-spend Run 133 `[P-B11a]` pre-pass over 11 SHA-verified campaign artifacts confirms statistical independence between self-report ($\Lambda^a$) and behavioral witness ($\Lambda^x$) channels: across $N=160$ paired perturbation rows, opposite-sign dissociation $(\operatorname{sign}\Lambda^a, \operatorname{sign}\Lambda^x) = (-1, +1)$ occurs in **`121/160` (`75.625%`)** trials with $|\rho(\Lambda^a, \Lambda^x)| = 0.0395 < 0.85$ (`INDEPENDENT_COURTS_CONFIRMED`), while triggered behavioral witnesses settle at discrete step $\tau_x = 1$ (`80/80`) against right-censored content self-report ($\tau_a > 1$).
3. **Post-Write State Pointers (`StatePointerFrame <= 512 B`)**: Replacing unbounded self-history with canonical `<= 512`-byte post-write pointers audited statelessly in `x`-court achieves **`1.000` in-schema retention** (`465.5 B` mean pointer vs. `952.0 B` full witness) and **`1.000` vs. `0.167` immunity** against `50K`-character persona-drift floods, while incurring **`0.667` information loss** on unindexed epistemic hedges and split multi-turn (`PC`-state) anomalies.

---

## 1. Certified Two-Courts & State-Pointer Figures

![Two-Courts Sign Dissociation and Channel Independence](figures/fig1_two_courts_dissociation.png)

![Post-Write Pointer Relief, Staleness, and Four-Slice Tradeoff](figures/fig2_pointer_boundary_ledger.png)

---

## 2. Radical Scientific Candor: Scope Limits, Disclosed Confounds & Errata

- **Pre-Registered 14B/30B Cross-Family Generalization Is Unexecuted Live (`D91` Anti-Phantom Boundary)**: Run 133 Leg B (`6` non-GCS open-weight models across `3` lineages per tier, `8` bipolar tendencies, `3,936` calls, projected `$0.35–$0.89` `bf16` spend under hard `$5/run` and `$25/24h` `fcntl.flock` circuit breakers) is certified **only** in synthetic dry-run mode (`DRY_RUN_SYNTHETIC`, `admissible_as_empirical_evidence = false`). Cross-family 14B/30B outcomes remain **inconclusive / pending live execution**; zero frontier or out-of-substrate claims are made.
- **Disclosed Historical `v6` `C2` Confound (`ADV-4`)**: In `modal_battery2_v6.py`, third-person reader `C2` received both `Manifest AMP` and `Manifest ATT` in fixed `AMP -> ATT` order with zero behavioral witness (`I(prompt; arm) = 0.0` bits; `24/24` identical score pairs), making `v6`'s `16/16` away-pick a manifest-recency artifact rather than true delta recovery (remediated in Leg B via `CTRL-C2-BLIND-WITNESS`).
- **Disclosed Scoring, `<think>` & Factor-Label Errata (`ADV-1`–`ADV-3`, `D89`)**: Legacy `v6`/`v12`/`v14` scored unnormalized multi-token continuations (`"away from"` vs. `"toward"`) without rendering an option menu and evaluated `Qwen3-14B` at assistant position `0` without `enable_thinking=False`. Furthermore, `v14` tested zero true `F2` attenuators (`DECIDED-BY-NON-COVER`), and `papers/ia-score-tomography/main.tex:165` mislabelled the `4/4` 14B `C`-slot split as `basic_sys vs. no_sys` when `producers-r93-cslot.py` paired `prompted vs. no_prompt` (`RQ-P*` vs. `RQ-NP*`, pre-registered directional sign $p = 282/2520 = 0.1119$, post-hoc multiset $p = 1/105 = 0.00952$).
- **Disclosed Finite-Schema Pointer Loss (`ADV-9`–`ADV-10`)**: While `<= 512 B` pointers eliminate marginal live source dissipation ($\dot{\sigma}_Y^{\mathrm{post}} = 0$) and block `50K`-char persona floods (`1.000 vs. 0.167`), they decay with pointer age $\Delta t$ and suffer a `0.667` (`4/6`) flip/miss rate (`KL = 1.0915–1.2203` nats) on unindexed conditional hedges (`Slice S3`) and split multi-turn / `PC`-state anomalies (`Slice S4`).

---

## 3. Verification & Compilation

```bash
python3 generate_figures.py
python3 verify_claims.py
tectonic main.tex
```
