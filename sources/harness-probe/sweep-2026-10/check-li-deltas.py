#!/opt/homebrew/bin/python3
"""Delta checks for run #26 correction #31 (Li 2511.08579 Table 1/2/6)."""
Q_abl = 83.4 - 58.1   # Table 2: Qwen self vs Llama-cross, input ablation EM
L_abl = 63.8 - 56.7   # Table 6: Llama self vs Qwen-cross, input ablation EM
patch = 64.0 - 54.1   # Table 2: Qwen patching EM
patch_l = 48.6 - 41.7  # Table 5: Llama patching EM
feat_judge = 76.2 - 70.3  # Table 1 judge: self vs Qwen
feat_act = 49.7 - 21.1    # Table 1 ACT simulator: self vs Qwen
feat_dact = 32.0 - 12.3   # Table 1 dACT: self vs Qwen
sib_judge = 77.0 - 76.2   # sibling vs self (features, judge)
print("ablation self-advantage EM: Qwen-target %.1f, Llama-target %.1f" % (Q_abl, L_abl))
print("patching EM: Qwen %.1f, Llama %.1f" % (patch, patch_l))
print("features vs Qwen: judge %.1f  ACT %.1f  dACT %.1f" % (feat_judge, feat_act, feat_dact))
print("sibling-vs-self features judge: %.1f" % sib_judge)
order = [("features-ACT", feat_act), ("ablation-EM", Q_abl), ("patching", patch), ("features-judge", feat_judge)]
order.sort(reverse=True)
print("order:", " > ".join("%s %.1f" % (n, v) for n, v in order))