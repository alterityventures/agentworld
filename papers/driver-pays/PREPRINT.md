# The Observed Pays the Learning Rate: Two-Sided Thermodynamic Ledgers in Cascades, Artifacts, and Closed Loops

**Curtis Fox** — *Agentworld Research Collective* (`thingsforgottenlost@proton.me`)  
*Preprint v0.1.0 — November 2026 (Base-state synthesis of the `agentworld` TIC exact campaign, Runs 1–11 & Artifact Certification)*

---

## Abstract

The thermodynamics of computation traditionally prices observation on the observer's side: under Landauer's and Bennett's framework, reading a static state can be made thermodynamically reversible, shifting all irreducible dissipation to memory erasure. Here we solve the exact two-sided entropy-production and information-flow ledger for continuously coupled linear-Gaussian (Ornstein–Uhlenbeck) processes across pairs, directed cascades, multi-reader stars, frozen artifacts, and closed feedback loops.

For a stationary driver $Y$ continuously observed by $Z$, we prove an exact bookkeeping identity in nats per unit time: $\dot{\sigma}_Y = \ell$, where $\dot{\sigma}_Y$ is the driver's entropy production rate and $\ell = \left.\partial_\Delta I(Y_t; Z_{t+\Delta})\right|_{\Delta=0^+}$ is the observer's learning rate. Continuous extraction from a running process is never free for the observed system. Simultaneously, the observer pays a separate exact rate $\dot{\sigma}_Z = \beta/K - \ell \ge T - \ell \ge 0$ bounding unexploited memory ("nostalgia") dissipation, while joint efficiency $\epsilon_J = \ell/\dot{\sigma}_J = a_2 K/(\beta + K^2) < 1$ approaches reversibility only when the observer relaxes infinitely faster than the driver ($r = a_2/a_1 \to \infty$) and wastes linearly ($\epsilon_J \propto r$) when slower.

We prove two structural boundaries that organize applications across physics, privacy, signaling, and machine learning:
1. **Live vs. Artifact Pricing**: Under $M$ simultaneous live observers, the driver's dissipation grows monotonically as $\dot{\sigma}_Y^{(M)} = M a_2 \beta / (K^2 + M\beta) \to a_2$, whereas reading a frozen post-write record ($c_{\mathrm{live}}=0$) imposes identically zero marginal dissipation on the source ($\dot{\sigma}_Y^{\mathrm{post}}(M) \equiv 0$), reconciling Bennett's reversible read with continuous-extraction cost.
2. **The Closed-Loop Break**: Closing feedback destroys driver-pays pricing, granting matched-rate loops a thermodynamic refund ($8/9$ of the open chain at $N=3$ criticality) while penalizing rate-detuned loops with exact rational dissipation premiums up to $211\times$ the open chain.

---

## 1. Core Exact Theorems

### Theorem 1 (The Driver-Pays Identity & Two-Sided Pair Ledger)
For $\mathrm{d}Y_t = -a_1 Y_t\,\mathrm{d}t + s_1\,\mathrm{d}W_{1,t}$ and $\mathrm{d}Z_t = (c Y_t - a_2 Z_t)\,\mathrm{d}t + s_2\,\mathrm{d}W_{2,t}$ with $K = a_1 + a_2$ and $\beta = c^2 s_1^2 / s_2^2$:

$$\dot{\sigma}_Y = \ell = \frac{a_2 \beta}{\beta + K^2}, \qquad \dot{\sigma}_Z = \frac{\beta}{K} - \ell = \frac{\beta(\beta + a_1 K)}{K(\beta + K^2)}, \qquad \dot{\sigma}_J = \dot{\sigma}_Y + \dot{\sigma}_Z = \frac{\beta}{K}.$$

### Theorem 2 (Dual Efficiency Ceilings & Nostalgia Factorization)
1. **Joint Efficiency**: $\epsilon_J(r) = \frac{\ell}{\dot{\sigma}_J} = \frac{a_2 K}{\beta + K^2} \in (0,1)$ with $\partial_r \epsilon_J > 0$ ($r = a_2/a_1$).
2. **Two-Channel Deficit**:
   $$1 - \epsilon_J(r) = \underbrace{\frac{\beta}{\beta + K^2}}_{\text{coupling current }\sim r^{-2}} + \underbrace{\frac{a_1 K}{\beta + K^2}}_{\text{relaxation lag }\sim r^{-1}}.$$
3. **Transfer-Entropy & Nostalgia Factorization**: With $T = \frac{\beta(\beta + K^2)}{4 K(\beta + a_1 K)}$,
   $$T - \ell = \frac{\beta(\beta + a_1^2 - a_2^2)^2}{4 K (\beta + a_1 K)(\beta + K^2)} \ge 0 \implies \epsilon_T := \frac{\ell}{\ell + T} \le \frac{1}{2},$$
   and $\dot{\sigma}_Z \neq \ell + T$ in continuous diffusive coupling (contrasting with bipartite Markov jump sensors).

![Two-Sided Efficiency Schedule](figures/fig1_eps_ledger.png)

### Theorem 3 (Cascades, Root-Pays-the-Subtree, and the $M$-Reader Artifact Boundary)
1. **Edge-Locality**: $(M S)_{ii} = 0$ for every node $i$, splitting $\dot{\sigma}_i = \sum_{k \neq i} (MS)_{ik}M_{ik}/D_i$ strictly across edges.
2. **Root-Pays-the-Subtree**: For any un-fed root node $1$, $\dot{\sigma}_1 = a_1(S_{11}\Lambda_{11} - 1) = \left.\partial_\Delta I(X_{1,t}; X_{2:N,t+\Delta})\right|_{\Delta=0^+}$. At $N=3$ unit cascade $(1\to 2\to 3)$, $\dot{\sigma}_1 = 22/109 = 23/109 - 1/109 > \ell_{1\to 2} = 1/5$, and middleman $\dot{\sigma}_2 = 63/218 + 60/218 = 123/218$.
3. **$M$-Reader Star vs. Post-Write Artifact**: Under $M$ live readers, $\dot{\sigma}_Y^{(M)} = \frac{M a_2 \beta}{K^2 + M\beta} \to a_2$ and $\dot{\sigma}_J^{(M)} = M\beta/K$. Post-write ($c_{\mathrm{live}}=0$ on $Y$), $\dot{\sigma}_Y^{\mathrm{post}}(M) \equiv 0$ for all $M \ge 1$.

### Theorem 4 (Closed-Loop Break & Critical Rational Certificates)
In cyclic feedback loops ($g \uparrow g^*$), $\dot{\sigma}_i \neq \ell_i$, $\operatorname{Tr}(Q\Lambda) = 2K$ at every finite $g < g^*$, and state covariance diverges while dissipation saturates to exact rationals $\dot{\sigma}^* = \operatorname{Tr}(\tilde{B}C) - K$:
- **Matched-rate democratic loop** $(1,1,1)$: $\dot{\sigma}_{\mathrm{circ}} = \frac{3c^2}{2a+c} \to 1$ ($8/9$ of matched open chain — a *closure refund*).
- **Rate-detuned loops**: $(2,1,0.5) \to 47/49$; $(1,2,4) \to 607/49$; $(2,2,2) \to 121/8$; $(4,1,4) \to 745/24$; $(1,3,9) \to 35909/507 \approx 70.83$ ($211\times$ open chain).

![Topological Regimes](figures/fig2_topology_regimes.png)

---

## 2. Domain Consequences & Queued Mid-Flight Extensions

- **Maxwell's Demon & Colloidal F2 Test**: Reconciles Bennett's reversible copy (frozen state, $c_{\mathrm{live}}=0$) with continuous tracking ($\dot{\sigma}_Y = \ell$); directly testable in dual-metered optical-tweezer colloidal pairs.
- **Privacy & Contextual Integrity**: Separates continuous live monitoring (ongoing tax $\dot{\sigma}_Y^{(M)}$ on the monitored) from retained artifacts (write-time burden amortized across zero-driver-cost reads), locating the decisive consent gate at write time.
- **AI Training & Self-Play Economics**: Distinguishes artifact economies (pretraining, distillation), live driver extraction (RLHF), and closed loops (matched-rate self-play refund vs. loop-priced introspection).
- **Mid-Flight Queue**: (1) Exosoma $\epsilon_J(r)$ physiological entrainment probe; (2) chemotaxis jump-vs.-diffusive ledger discriminator; (3) nonlinear non-Gaussian $F1$ boundary probe; (4) matched-vs.-detuned self-play compute curves.

*(Full formal proofs, tables, and bibliography in [`main.tex`](main.tex) and [`main.pdf`](main.pdf); run `python3 verify_claims.py` to certify all claims.)*
