"""Sweep the Lubana 2511.01836v3 appendix (proofs + theory sections) for the claims
the NOTES entry will carry — especially the Appendix H/I prior results, the
Tuckute/neuro citations, and anything bearing on the campaign's frame/position,
channel, and TIC (predictable/novel split) machinery.
"""
import re
import os

HERE = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(HERE, "2511.01836-clean.txt"), encoding="utf-8").read()
norm = re.sub(r"\s+", " ", txt)

CHECKS = [
    # appendix H theory
    ("H1 iid prior for ReLU SAE (sparsity constraint factorizes)", r"[Ii]ndependence prior"),
    ("H2 JumpReLU in prior family", r"JumpReLU"),
    ("H3 temporal correlations between concepts allowed under TFA prior", r"correlations between the total codes"),
    ("H4 residual iid assumption acknowledged as assumption", r"residuals need not be i\.i\.d\."),
    ("H5 support-switching proposition name", r"[Ss]upport [Ss]witching"),
    ("H6 feature splitting named as SAE pathology", r"feature splitting"),
    # intrinsic-dimension machinery
    ("H7 U-statistic estimator", r"U-statistic"),
    ("H8 intrinsic dimension expected to grow monotonically", r"monotonic manner with time"),
    ("H9 80% variance from context", r"80 ?%"),
    ("H10 attention maps low-rank", r"low-rank"),
    ("H11 middle-layer claim (SAEs right for deeper layers?)", r"SAEs have the right inductive biases for interpreting deeper layers"),
    # neuro links
    ("H12 temporal straightening named", r"temporal straightening"),
    ("H13 Henaff/perceptual straightening cited", r"H[eé]naff"),
    ("H14 event segmentation neuro lineage (Baldassano)", r"Baldassano"),
    ("H15 Kalman filter parallel", r"Kalman filters"),
    ("H16 slow feature analysis lineage (Wiskott)", r"Slow feature analysis|Wiskott"),
    # authorship/shared-mind
    ("H17 Bigelow co-author (same cluster as 2511.00617)", r"Eric J\. Bigelow"),
    ("H18 Goodfire acknowledgments", r"Goodfire"),
    ("H19 Lindsey thanks (his comments on this paper)", r"thanks Jack Lindsey for useful comments"),
    ("H20 Wattenberg/Mueller group (Harvard SEAS)", r"Wattenberg"),
]

passed = 0
out = []
for desc, pat in CHECKS:
    m = re.search(pat, norm)
    ok = m is not None
    passed += ok
    out.append(f"[{'PASS' if ok else 'FAIL'}] {desc}\n      {m.group(0)[:200] if m else ''}")

print(f"\n===== {passed}/{len(CHECKS)} PASS =====")
for line in out:
    print(line)

with open(os.path.join(HERE, "verify-lubana-appendix.txt"), "w") as fh:
    fh.write(f"lubana appendix verify: {passed}/{len(CHECKS)} PASS\n\n")
    fh.write("\n".join(out))