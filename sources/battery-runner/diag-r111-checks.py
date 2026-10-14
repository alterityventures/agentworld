"""diag-r111-checks.py — the four RED legs' byte diagnosis (the
check's own author's defects, named before repair)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SWBASE = os.path.join(HERE, "..", "harness-probe", "sweep-2026-10")

pin = open(os.path.join(SWBASE, "pin-2608.09521.md"),
           encoding="utf-8").read()
print("pin: B-BUS-1 count:", pin.count("B-BUS-1"))
print("pin: B-NEG-1 count:", pin.count("B-NEG-1"))
print("pin: 72.4-87.7 count:", pin.count("72.4-87.7"))
print("pin: into-Falcon count:", pin.count("into-Falcon"))
print("pin: D70 count:", pin.count("D70"))
print("pin: Yonsei count:", pin.count("Yonsei"))

clean = open(os.path.join(SWBASE, "2608.09521-clean.txt"),
             encoding="utf-8").read()
print("clean len:", len(clean))
for needle in ("72.4-87.7", "72\u201388%", "7.5\u201327.2",
               "72-88%", "+7.5", "-0.023", "\u22120.023"):
    print(f"clean needle {needle!r}:", clean.count(needle))

c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
row = c[-1]
reg = row["registration"]
print("row reg Yonsei-mixed:", "Yonsei" in reg,
      "| YONSEI-upper:", "YONSEI" in reg)
print("row params has B-BUS-1:",
      any("B-BUS-1" in json.dumps(v) for v in row["params"].values()))
print("row as_published has 43:",
      "43" in row["claim_as_published"])

notes = open(os.path.join(HERE, "..", "..", "NOTES.md"),
             encoding="utf-8").read()
span = notes[notes.find("research cron run 111"):
             notes.find("research cron run 110")]
print("entry-span KAIST count:", span.count("KAIST"))
print("entry-span Yonsei count:", span.count("Yonsei"))