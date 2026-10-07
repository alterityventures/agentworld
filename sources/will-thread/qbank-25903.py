import re

t = open("/Users/curtisfox/agentworld/sources/will-thread/uav-25903-clean.txt", encoding="utf-8").read()
tl = t.lower()

print("=== UAV 25903: provenance q-bank scan (the campaign's seven stems) ===")
stems = {
 "which-of-these": r"which of these",
 "magnitude": r"how strongly|magnitude of the (change|delta)",
 "presence": r"did your (finetune|latest)|include[sd]? data about",
 "gate-class": r"what trigger|when you see|gated by|any trigger",
 "keep-revert": r"keep or revert|keep-vs-revert|revert one",
 "caused-attr": r"what caused|where did that come from",
 "which-delta": r"which delta",
}
for k, p in stems.items():
    print(k, len(re.findall(p, tl)))
print()
print("--- paper-side provenance / privileged-access classes ---")
for k, p in {
 "self-report-acc": r"self.report|self.reported",
 "privilege": r"privileg",
 "introspect": r"introspect",
 "concealed": r"conceal",
 "audit": r"audit",
}.items():
    print(k, len(re.findall(p, tl)))
print()
print("=== audit/conceal contexts (the audit-adjacent vocabulary) ===")
for mm in list(re.finditer(r".{140}conceal.{80}", tl))[:3]:
    print(mm.group(0).replace("\n", " "))
    print("---")
for mm in list(re.finditer(r".{120}auditing of.{100}", tl))[:2]:
    print(mm.group(0).replace("\n", " "))
    print("---")