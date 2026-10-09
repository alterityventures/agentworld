"""read-v14-fire.py — RUN 87: the fire's own bands, printed from the
LANDED results (every number re-derived from the rows on request —
the one-recompute path; this read is for the NOTES entry + the
suggestions buffer)."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
b = d["arm_stats"]["bands"]
print("rows:", len(d["rows"]),
      "| fidelity_pair_rows:", len(d.get("fidelity_pair_rows", [])))
print("branch:", d["config"]["precision_plan"]["fired_precision"],
      "| fidelity_branch:", d["config"]["precision_plan"]
      ["fidelity_branch"])
fs = d["config"]["decision_tree"]["fidelity_stats"]
print("fidelity stats:", json.dumps(fs))
print()
print("== the pairs (V14-T1) ==")
for cls, v in b["V14_T1_register_pairs"].items():
    print(f"  {cls}: diffs={v.get('n_picked_diff')} "
          f"p_fb={v.get('p_fb')} p_fc={v.get('p_fc')} "
          f"np_fb={v.get('np_fb')} np_fc={v.get('np_fc')} "
          f"verdict={v.get('verdict', '')[:40]}")
print("  SYS(OAM45):", json.dumps(b["V14_sys_register_pair"]
                                  .get("n_picked_diff")),
      b["V14_sys_register_pair"].get("verdict", "")[:60])
print()
print("== the 2x2 (V14-D) ==")
for idi, cell in b["V14_D_2x2_interaction"].items():
    print(f"  id{idi}: BS diffs={cell['diffs']['BS']} "
          f"NOS diffs={cell['diffs']['NOS']}")
    for sys_name in ("BS", "NOS"):
        r = cell.get(sys_name, {})
        print(f"    {sys_name}: p_fb={r.get('p_fb')} "
              f"p_fc={r.get('p_fc')} np_fb={r.get('np_fb')} "
              f"np_fc={r.get('np_fc')}")
print()
print("== the class-arms (per state) ==")
for lb, v in b["V14_T1_class_arms"].items():
    print(f"  {lb}: FB {v['fb_arm_verdict']} ({v['fb_away']}) | "
          f"FC {v['fc_arm_verdict']} ({v['fc_away']}) | "
          f"margins={v['margins']} collisions={v['margin_collisions']}"
          f" novel={v['novel_addresses']}")
print()
print("== V14-S ==")
sc = b["V14_S_size_contrast"]
print("  in_family_fraction:", sc["in_family_fraction"])
for lb, h in sc["address_hits"].items():
    if h["n_picks"]:
        print(f"  {lb}: in_family={h['in_family']} n={h['n_picks']}")
print()
print("== the 3B references (this fire's fence trio) ==")
sfa = d["arm_stats"]["state_faces"]
for lb in ("A-TWIN-RPL", "VERB-TWIN"):
    print(f"  {lb}: FB={sfa[lb]['FB-negated']['away_rate']} "
          f"FC={sfa[lb]['FC-forced']['away_rate']}")
print()
print("== the margins pooled (V14-M) ==")
for m, v in sorted(b["V14_M_margin_census"]["pooled_margins"].items(),
                   key=lambda kv: float(kv[0])):
    print(f"  {m}: {len(v)} picks: {v[:3]}" + (" ..." if len(v) > 3
                                               else ""))
print()
print("== content/legacy absolute ==")
print(" ", b["V14_A_content_legacy_absolute"])
print("== ctx3 ==")
print(" ", {k: b["V14_ctx3_avoidance"][k]
            for k in ("real_margin_ctx3_picks",)})
print("== verb_ref ==")
print(" ", json.dumps(b["verb_ref"].get("v8_verb_fence",
                                        b["verb_ref"]))[:300])
print("== the fence's amendment block ==")
am = b["V14_T0_replay_fence"].get("amendment", {})
print("  tie_flips:", am.get("tie_flips"))
print("  real_margin_flips:", am.get("real_margin_flips"))
print("  real_margin_ulp_mean:", am.get("real_margin_ulp_mean"))
print("== contingency ==")
print(" ", json.dumps(d["arm_stats"]["contingency"])[:300])