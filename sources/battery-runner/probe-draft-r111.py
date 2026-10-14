"""probe-draft-r111.py — the sweep-16 DRAFT record's forensics (the
aborted-fire probe; per the register: the DRAFT is disclosed, not a
record — read the err/pages fields and the class signature)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sw = json.load(open(os.path.join(HERE, "results",
                                 "r111-watch-sweep16.json")))
print("run field:", sw["run"], "| sweep_n:", sw["sweep_n"])
print("org:", {k: sw["org"][k] for k in
               ("pages", "unique", "n_new", "n_gone", "err")})
errclasses = {}
pages_histo = {}
for section, obj in sw.items():
    if not isinstance(obj, dict):
        continue
    for k, v in obj.items():
        if isinstance(v, dict) and "err" in v:
            e = repr(v["err"]) if v["err"] else "null"
            errclasses[e] = errclasses.get(e, 0) + 1
            p = v.get("pages")
            pages_histo[p] = pages_histo.get(p, 0) + 1
print("err classes across every leg:", errclasses)
print("pages histogram:", pages_histo)
print("fetch_census declared:", sw["fetch_census"]["total"])
# the certificate-arithmetic verdict: the DRAFT's own signature
print("draft-signature: org unique", sw["org"]["unique"],
      "!= certificate 5136 ->", sw["org"]["unique"] != 5136)
epoch = sw["sweep15_certificate_legs"]["2_epoch"]
print("2_epoch draft:", epoch["search_count"], "pages", epoch["pages"],
      "err", repr(epoch["err"]), "-> vs certificate 4678:",
      epoch["search_count"] != 4678)