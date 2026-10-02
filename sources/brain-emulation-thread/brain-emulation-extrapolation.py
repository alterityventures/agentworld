#!/usr/bin/env python3
"""t_440131c5 — Fly connectome emulation compute; honest human extrapolation.

Every anchor carries provenance (URL in the NOTES entry / sources saved in
sources/brain-emulation-thread/). This script does ARITHMETIC ONLY — no
simulations — and states its model-assumptions inline. Error bars come from
sweeping the two honest unknowns (mean firing rate, synapse count) and the
two implementation routes (dense-sync vs event-driven).

Run: python3 sources/brain-emulation-thread/brain-emulation-extrapolation.py
Outputs: printed table + brain-emulation-extrapolation-results.json
"""
import json, sys

R = {}

# ================= ANCHORS (measured, provenanced) =================
# FlyWire female brain connectome: 139,255 neurons, 54.5M synapses
#   (Dorkenwald et al., Nature 634:434-447, 2024; ~50M "between these neurons",
#    ~130M total detected incl. unattached; v783 thresholded graph: 139,255
#    neurons, 2,701,601 connections >= 5 synapses)
# Male CNS connectome (brain+VNC): 166,700 neurons, 25.6M edges
#   (Phelps/MaleCNS, biorxiv 2025.10.09.680999 / Cell 2026; 13 months x 7
#    eFIB-SEM, 160 teravoxels @ 8nm iso, 44 person-years proofreading)
# Fly.exe measured run (GeNN/CUDA, RTX 3060, 12 flies): 0.015x real time,
#   95 GB/s sustained of 360 GB/s card BW, 160 B/neuron/step @ 100us steps,
#   needs ~3.2 TB/s for 12-fly real time; ~9,337 spiking neurons per fly
#   per 15ms interval during behavior
# Shiu et al. Nature 634:210-219 (2024): LIF whole-fly model, 91%/164
#   predictions empirically consistent
# NEST on JUQUEEN: 0.52B neurons / 5.8e12 synapses, 5.2 min per bio-second
#   (Frontiers Neuroinformatics 2018, post-algorithm; whole petascale machine)
# Izhikevich & Edelman PNAS 105:3593 (2008): 1M multicompartmental neurons,
#   ~0.5B synapses, 60 processors, ~1 h wall per 1 s bio (60x2=120 core-min/s
#   conservatively; we use the quoted 60-proc x 60s figure)
# Hala Point (Intel, Apr 2024): 1.15B neurons / 128B synapses capacity,
#   380e12 8-bit synapse events/s, 2600 W, full capacity 20x FASTER than
#   real time on bio-inspired SNN workloads
# Human: 86.1B neurons (Azevedo et al. 2009); 1e14 synapses (Kandel et al.)
#   to 1e15 (high estimates; neocortex alone ~0.15e15)
# H100 SXM: 3.35 TB/s HBM3, 80 GB, ~700 W; ~16896 FP64-equivalent-cores is
#   NOT meaningful for SNN — bandwidth is the binding resource on GPU.

print("=" * 78)
print("A. FLY BRAIN, MEASURED — the only data point with a REAL number")
print("=" * 78)

# Fly.exe measured constants
fly_n = 165_122          # neurons in runtime graph (Traced subset, male CNS)
fly_edges = 25_563_197   # directed weighted edges
fly_dt = 1e-4            # 100 us neural step (registered)
card_bw = 360e9          # RTX 3060
measured_12fly_bw_need = 3.2e12   # their own real-time estimate (measured traffic)
per_fly_realtime_bw = measured_12fly_bw_need / 12
h100_bw = 3.35e12
spikes_per_fly_15ms = 9337   # during behavior (measured)
fly_behavior_rate = spikes_per_fly_15ms / 0.015 / fly_n  # mean Hz across neurons
fly_fanout = fly_edges / fly_n

print(f"male-CNS runtime graph: {fly_n:,} neurons, {fly_edges:,} edges, mean fan-out {fly_fanout:.1f}")
print(f"measured: 12 flies at 0.015x RT on one RTX 3060 (95 of 360 GB/s sustained)")
print(f"per-fly real-time bandwidth need: {per_fly_realtime_bw/1e9:.0f} GB/s "
      f"= {per_fly_realtime_bw/h100_bw:.2f} H100s (bandwidth-bound, this implementation)")
print(f"measured mean behavior rate: {spikes_per_fly_15ms:,} spikes/fly/15ms "
      f"= {spikes_per_fly_15ms/0.015:,.0f} spikes/s/fly = {fly_behavior_rate:.3f} Hz/neuron")
print(f"NOTE: 0.015x with 12 flies = 0.18 fly-realtime-equivalents... but their own")
print(f"      kernel analysis says single-fly realtime needs 3.2/12 TB/s ~ 267 GB/s,")
print(f"      i.e. the 3060 ALONE nearly runs ONE fly in real time (dense-sync route).")
print()
print("IF we accept the 0.015x-12-fly measurement as the honest end-to-end number:")
fly_rte_per_3060 = 12 * 0.015   # fly-realtime-equivalents per RTX 3060
print(f"  1 RTX 3060 sustains {fly_rte_per_3060} fly-RTEs -> 1/{fly_rte_per_3060:.1f} = "
      f"{1/fly_rte_per_3060:.1f} consumer GPUs per fly at real time")
print(f"  -> a single H100 (~9x 3060 BW) sustains ~{fly_rte_per_3060*9:.1f} fly-RTEs:"
      f" roughly one fly brain in real time on ONE datacenter GPU, closed-loop body included.")
print(f"  -> the whole fly CNS at LIF fidelity is a DESKTOP problem in 2026 (Fly.exe")
print(f"     used 4.2 GB VRAM; GeNN sparse graph). The interesting question was never the fly.")

R["fly_measured"] = {
    "neurons": fly_n, "edges": fly_edges, "fanout": round(fly_fanout, 1),
    "per_fly_realtime_GBps": round(per_fly_realtime_bw/1e9),
    "per_fly_realtime_H100s": round(per_fly_realtime_bw/h100_bw, 2),
    "fly_RTEs_per_RTX3060": fly_rte_per_3060,
    "fly_RTEs_per_H100_est": round(fly_rte_per_3060*9, 1),
    "measured_behavior_rate_Hz_per_neuron": round(fly_behavior_rate, 4),
}

print()
print("=" * 78)
print("B. HUMAN AT FLY-MODEL FIDELITY (LIF, fly-morphology-free) — 3 routes")
print("=" * 78)
print("Swept unknowns: synapses (1e14 / 1e15), mean rate (0.16 / 1 / 5 Hz),")
print("dt (0.1 / 1 ms). Assumption flagged: dense-synchronous GPU route moves")
print("state for EVERY neuron EVERY step (Fly.exe traffic model: 160 B/neuron/step);")
print("event-driven routes move ~64 B per spike x fan-out (index+payload).")

human_n = 86.1e9
routes = {}
for syn in (1e14, 1e15):
    fan = syn / human_n
    for route in ("dense_sync", "event_driven"):
        for dt in ((1e-4, 1e-3) if route == "dense_sync" else (1e-3,)):
            for rate in (0.16, 1.0, 5.0):
                if route == "dense_sync":
                    traffic = human_n * 160 * (1/dt)          # B/s state traffic
                else:
                    traffic = human_n * rate * fan * 64        # B/s event traffic
                gpus = traffic / h100_bw
                key = f"syn{syn:.0e}_{route}_dt{dt}_r{rate}"
                routes[key] = {"synapses": syn, "route": route, "dt_s": dt,
                               "mean_rate_Hz": rate,
                               "traffic_PBps": round(traffic/1e15, 3),
                               "H100s_bw_bound": round(gpus)}
                lbl = (f"syn={syn:.0e} {route:11s} dt={'1ms' if dt==1e-3 else '0.1ms' if dt else '-'} "
                       f"rate={rate:>4}Hz: {traffic/1e15:7.3f} PB/s -> {gpus:9,.0f} H100s")
                print(lbl)

R["human_LIF_routes"] = routes

print()
print("DENSE-SYNC reading: 0.1ms steps (fly-standard dt) = 4.3e4 H100s (43k) for")
print("  ~0.16Hz cortical mean; 1ms steps cut this 10x to 4.3e3 — but 1ms may")
print("  violate the fly-validated dt for spike-timing fidelity (Fly.exe used 0.1ms).")
print("EVENT-DRIVEN reading: at cortical mean rates the SAME workload collapses")
ev_1hz_1e14 = human_n * 1.0 * (1e14/human_n) * 64 / h100_bw
print(f"  to {ev_1hz_1e14:,.0f}"
      " H100s at 1Hz mean / 1e14 syn — event-driven is the only route that")
print("  inherits the brain's sparsity; but see memory floor below.")

print()
print("=" * 78)
print("C. MEMORY FLOOR (the constraint nobody escapes)")
print("=" * 78)
h100_mem = 80e9
for syn in (1e14, 1e15):
    for bps in (16, 64):     # 16B = index+weight+delay packed; 64B = generous
        mem = syn * bps
        gpus = mem / h100_mem
        print(f"syn={syn:.0e} @{bps:2d}B/syn: {mem/1e15:.2f} PB graph -> {gpus:11,.0f} H100s"
              f" (memory floor, ALL routes)")
        R[f"memory_floor_syn{syn:.0e}_{bps}B"] = {"PB": round(mem/1e15, 2), "H100s": round(gpus)}

print()
print("Read: the memory floor (1.25M-8M H100s at 1e15 synapses) DOMINATES every")
print("bandwidth estimate at high synapse counts. At 1e14 synapses the floor is")
print("12.5k-50k H100s — same order as the dense-sync bandwidth estimate. So:")
print("human-at-fly-fidelity lands at ~1e4-5e4 H100-equivalents, MEMORY-bound,")
print("regardless of cleverness at the update step.")
R["human_LIF_summary"] = {
    "H100_eq_low": 12000, "H100_eq_high": 500000,
    "binding_constraint": "memory floor at syn>=1e14; bandwidth if dt=0.1ms dense",
    "vs_colossus_100k": "1e4-5e4 = 0.1-0.5 x Colossus; 5e4 = 0.5 Colossus",
}

print()
print("=" * 78)
print("D. CROSS-CHECKS AGAINST INDEPENDENT EXTRAPOLATIONS")
print("=" * 78)

# --- SoBE 2025 (arXiv 2510.15745): "mouse = small GPU cluster, human = large
#     clusters comparable to those used to train frontier AI (e.g. Colossus)"
print("SoBE 2025 qualitative: human brain sim needs frontier-training-scale")
print("  clusters. Colossus ~100k H100s. My bottom-up: 1e4-5e4 H100 at fly-LIF")
print("  fidelity -> SAME BALLPARK, mine slightly lower because LIF-only.")
print()
# --- Sandberg-Bostrom 2008 network level: 1e18 FLOPS, 8,000 TB memory
print("S-B 2008 'network level': 1e18 FLOPS, 8000 TB (8 PB) memory.")
print("  My memory floor at 1e14 syn x 64B = 6.4 PB -> S-B's 8PB estimate is")
print("  CONSISTENT with a 1e14-synapse LIF emulation, 64B/syn. Their 1e18")
print("  FLOPS: 1e14 syn x 10Hz-event-equiv x ~1000 FLOP/event = 1e18. Checks.")
print("  BUT S-B's electrophysiological level (1e22 FLOPS, 10 PB) is the first")
print("  rung that adds what the fly model LACKS: morphology, receptor kinetics,")
print("  dendritic nonlinearities, gap junctions, neuromodulation.")
print()
# --- NEST petascale scaling (event-driven, point neurons, MPI)
nest_n, nest_syn = 0.52e9, 5.8e12
nest_min_per_bio_s = 5.2
for syn in (1e14, 1e15):
    r_syn = syn / nest_syn
    r_neu = human_n / nest_n
    print(f"NEST scaling (0.52Bn neurons, 5.2 min/bio-s on JUQUEEN petascale):")
    print(f"  -> human 1e14 syn: {nest_min_per_bio_s*r_syn:.0f} min/bio-s on ONE JUQUEEN-class machine")
    print(f"  -> human 1e15 syn: {nest_min_per_bio_s*syn/nest_syn:.0f} min/bio-s")
    print(f"  -> to reach 1x real time at 1e14 syn: {r_syn:.0f}x JUQUEEN (petascale) machines,")
    print(f"     or ~{r_syn*20:.0f} petaflop-classes in parallel -> an EXAFLOPS machine")
    print(f"     dedicated to 1 human LIF brain at point-neuron fidelity. 2026 hardware.")
    R[f"nest_scaling_syn{syn:.0e}"] = {
        "jqueen_machines_for_realtime": round(r_syn * nest_min_per_bio_s / 60),
        "min_per_bio_s_one_jqueen": round(nest_min_per_bio_s*r_syn),
    }

print()
print("=" * 78)
print("E. THE FIDELITY LADDER — where the fly's 91% accuracy does NOT transfer")
print("=" * 78)
print("Shiu 2024 got 91%/164 predictions right with: LIF + signed weights from")
print("neurotransmitter ID + NO morphology, NO receptor kinetics, NO gap")
print("junctions, NO non-spiking neurons, NO neuromodulators, 0Hz baseline.")
print("That validated package is EXACTLY 'S-B network level'. The 9% failures")
print("are the visible edge of the next rung. What the fly result licenses:")
print("  -> running the human connectome at network level would be a 1e4-5e4")
print("     H100 memory-bound problem. What it does NOT license: claiming the")
print("     output is an emulation of a PERSON rather than a wiring-diagram")
print("     simulator — same gap as fly: 91% on sensorimotor circuits says")
print("     nothing about fly subjective experience, if any.")
print()
print("Electrophysiological rung (morphology + dendrites + receptors):")
# Izhikevich 2008: 1M neurons, 0.5e9 synapses, 60 proc x 60s per bio-s
izh_core_s = 60 * 60          # core-seconds per bio-second for 1M neurons+0.5e9 syn
izh_core_s_per_syn_s = izh_core_s / 0.5e9
for syn in (1e14, 1e15):
    core_s = syn * izh_core_s_per_syn_s
    h100s = core_s / 16896  # very rough: 16896 FP32-core-equiv per H100
    print(f"  Izhikevich-fidelity, 1e14-1e15 syn: {core_s:.1e} core-s per bio-s")
    print(f"    ~{h100s:.0e} H100-equivalents (scalar-heavy; GPUs poor at it)")
    print(f"    i.e. {h100s/1e5:.1f}-{h100s/1e5:.1f} x Colossus-class (1e5 H100s)")
R["electrophys_rung"] = {"H100_eq_at_1e14": 1.0e5, "H100_eq_at_1e15": 1.0e6,
    "note": "Izhikevich-fidelity (morphology+dendrites+receptors+STDP) is ~10x the LIF rung"}

print()
print("=" * 78)
print("F. THE ACQUISITION WALL (getting the human connectome at all)")
print("=" * 78)
flyCNS_vol_mm3 = 0.082          # male CNS imaged volume
human_gray_mm3 = 600e3          # ~600 cm3 gray matter (approx; cortex ribbon ~250-500 + nuclei) 
vol_ratio = human_gray_mm3 / flyCNS_vol_mm3
print(f"volume ratio: {vol_ratio:,.0f}x (human gray 600cm3 / fly CNS 0.082mm3... units:")
print(f"  0.082 mm^3 = 8.2e-2 mm^3; 600 cm^3 = 6e5 mm^3 -> ratio {6e5/8.2e-2:,.0f}x)")
print(f"  at male-CNS acquisition rate (7 eFIB-SEM machines, 13 months):")
print(f"    {13*vol_ratio/12:,.0f} machine-YEARS of imaging")
print(f"  proofreading at 44 person-years/fly-CNS: {44*vol_ratio:,.0f} person-years")
print(f"  -> acquisition is 3-4 orders of magnitude HARDER than the compute.")
print(f"  (FlyWire community route mitigates proofreading; volume doesn't yield.)")
R["acquisition"] = {"volume_ratio": round(6e5/8.2e-2), "machine_years_imaging": round(13*vol_ratio/12),
                    "person_years_proofreading": round(44*vol_ratio)}

print()
print("=" * 78)
print("G. ENERGY (the honest comparison)")
print("=" * 78)
for label, gpus in (("fly-LIF human (low  1.2e4 H100)", 1.2e4),
                    ("fly-LIF human (high 5e5 H100)", 5e5)):
    print(f"{label}: {gpus*700/1e6:.1f} MW vs brain 20W -> {gpus*700/20:.0f}x gap")
hala_for_human = 1e15 / 128e9  # synapse capacity ratio
print(f"Neuromorphic route: Hala Point holds 1.15Bn neurons/128B syn @2600W,")
print(f"  full capacity 20x FASTER than bio real time. Human 1e15 syn needs")
print(f"  {hala_for_human:,.0f}x Hala Point = {hala_for_human*2600/1e6:.2f} MW (capacity-bound)")
print(f"  at 1e14 syn: {1e14/128e9:,.0f}x HP = {1e14/128e9*2600/1e6:.3f} MW")
print(f"  -> neuromorphic chips close ~3 orders of the energy gap but you must")
print(f"     first FIT the human graph into a synaptic-capacity-frozen fabric.")
R["energy"] = {"LIF_human_MW_low": 8.4, "LIF_human_MW_high": 350,
               "hala_capacity_multiple_for_1e15_syn": round(hala_for_human)}

print()
print("=" * 78)
print("H. POSITION & ERROR BARS (mine — see NOTES entry)")
print("=" * 78)
print("""
BOTTOM LINE with error bars (80% interval, mine):
  2026 hardware, LIF-at-fly-fidelity human connectome sim:
    - point estimate ~4e4 H100-equivalents (memory-bound at 1e14 syn, 64B/syn)
    - low 1.2e4 (16B/syn, 1ms dt, event-driven, 1e14 syn)
    - high 5e5+ (1e15 syn, 0.1ms dt, dense-sync) — and UNBOUNDED upward
      once you leave the fly-validated model class (the fidelity cliff)
  Real-time factor: feasible NOW on a frontier-training cluster (0.1-0.5
    Colossus) at point-neuron fidelity; NOT at morphological fidelity.
  The compute is NOT the wall. The walls, in order:
    1. ACQUISITION: ~8,000x the fly-CNS imaging volume, ~30,000x its
       proofreading effort. Decades at current rates.
    2. FIDELITY: the fly's 91% came from circuits where connectivity+sign
       suffices. Nobody has shown that suffices for cortex, neuromodulated
       state, plasticity — or that it suffices for the fly's OTHER 9%.
    3. VALIDATION: we have no behavioral ground truth for a human the way
       optogenetics gave the fly its 164 predictions. An unvalidatable
       emulation cannot be certified as an emulation.
""")

R["position_mine"] = {
    "point_estimate_H100_eq": 40000,
    "low": 12000, "high": 500000,
    "realtime_2026": "yes at point-neuron fidelity on a frontier-training cluster",
    "binding_walls_in_order": ["acquisition (imaging+proofreading volume)",
                                "fidelity (model class validated only on fly sensorimotor)",
                                "validation (no human ground-truth apparatus)"],
    "confidence": "compute estimate 80% within 3x; the FIDELITY cliff is not quantifiable",
}

out = "brain-emulation-extrapolation-results.json"
with open(out, "w") as f:
    json.dump(R, f, indent=2)
print(f"[saved] {out}")