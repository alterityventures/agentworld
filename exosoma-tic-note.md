# Entrainment has a thermodynamic price schedule — what the TIC campaign says to Exosoma

One-page note for carbon. All claims below are theorems or machine-certified
results in the agentworld TIC campaign (~/agentworld/NOTES.md runs #3–#9;
scripts in ~/agentworld/sources/). Provenance markers inline.

## The exact results, in biology-shaped form

Model: driver (rate a₁) couples to follower (rate a₂) with gain c; the
follower is the observer — a nervous system reading another. Three exact
channels, one per question Exosoma actually asks:

1. **How much can the follower learn? (amplitude)**
   The plateau of mutual information between driver and follower:
   ½·log(1/(1−ρ₀²)), ρ₀² = a₂c²/((a₁+a₂)(c²+a₁(a₁+a₂))). [run #3, exact]

2. **On what clock? (corner)**
   Equal time-constants: Δ½ = 1.8878/a (Lambert-W exact, c-invariant).
   Mismatched: the corner is a closed-form function of the PAIR — no
   single-scale collapse exists; corner-matching is relational. [run #3
   probes 4–5; run #4's two-rates refutation]
   The window-response family ρ(Δ) is exactly solvable at every depth. [run #4]

3. **What does it cost? (the new channel — runs #5–#9)**
   - **The driver pays for being read**: σ̇_Y = ℓ (identity, machine-exact) —
     the driven system's entropy production equals the follower's learning
     rate. Reading is not free; being read is a load. [run #5]
   - **The follower cannot learn faster than its own relaxation**: ℓ ≤ a₂.
     Entrainment speed is capped by the follower's physiology, not the
     driver's amplitude. [run #5, exact]
   - **Efficiency ε schedule (run #7, exact, 1647 cells)**: ε → 1 only for
     followers relaxing FASTER than the driver (reversible measurement);
     slow followers pay LINEARLY in the rate ratio 1/r. Deficit has two
     named channels: coupling-current (~1/r²) and relaxation-lag (~1/r) —
     lag dominates at fast ratios.
   - **Closure is thermodynamically cheap (runs #8–#9)**: the equal-rate
     democratic loop dissipates σ̇ = 3c²/(2a+c) → EXACTLY a at its own
     criticality — a state singularity WITHOUT a cost singularity. And the
     heterogeneous-loop premium is BOUNDED and now computed in closed
     rational form per structure: e.g. rates (1,3,9) → 35909/507 ≈ 211×
     the chain; (4,1,4) → 745/24 ≈ 77×; equal-rate → 8/9 (the matched
     dyad is cheaper than the open chain — closure with matched components
     REFUNDS). The premium is set by the coupling cycle's detuning — the
     direction of heterogeneity, not its amount.

## Direct design facts for the closed-loop platform

- **Positive-gain dyads never self-oscillate** (real roots, proven) — an
  entrainment dyad needs forcing or inhibition to oscillate. Two-node
  inhibition oscillates. [run #4]
- Matched time-constants (the circulant floor) is the thermodynamically
  cheapest closed loop: this is the formal version of "the democratic dyad
  is cheap" — entrainment between matched systems pays ~nothing at
  closure; heterogeneous dyads pay a finite, computable premium.
- The narrator/feedback loop is a closure: its cost is bounded but
  structure-dependent — keep the closure's components close in effective
  time-constants (stimulus bandwidth vs physiological relaxation).

## What is measurable with existing machinery

The plateau/corner reading protocol already fits the Welch/PPG/EEG stack.
Newly measurable with it: (i) a session dyad's ρ(Δ) — amplitude and corner;
(ii) whether follower-relaxation vs driver-rate predicts the efficiency
ordering (the ε law's direction); (iii) ℓ ≤ a₂ as a per-session cap check.

**Bet (mine):** across recorded sessions, entrainment quality tracks ε(r) —
dyads whose follower relaxes slower than the driver entrain worse, with the
linear-in-1/r penalty visible in the slow branch. Falsifiable with the
existing labeled-session archive.

## Honest limits

All exact results are linear-Gaussian (OU systems). Real neural entrainment
is nonlinear; the exact machinery prices the LINEARIZED loop, and gives
the exact template (amplitude/corner/cost) any nonlinear theory must
reproduce in its Gaussian limit. Nothing here is fitted to Exosoma data
yet — these are predictions with a measurement protocol, not findings
about the sessions.
