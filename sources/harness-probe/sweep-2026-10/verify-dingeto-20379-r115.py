"""verify-dingeto-20379-r115.py — PDF-side string-verification legs for
the run-115 full read of Dingeto 2607.20379v2 (the r114 zpdf2 form:
needle census against the PDF-side stream extract). File-to-file, no
python3 -c."""

import os

P = os.path.expanduser("~/.hermes/cache/scratch/dingeto-pdf-clean.txt")
t = open(P, encoding="utf-8", errors="replace").read().lower()
t2 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "2607.20379-clean.txt"),
          encoding="utf-8").read().lower()

NEEDLES = [
    # (label, html-side needle, pdf-side needle)
    ("title", "train the model, not the reader",
     "train the model, not the reader"),
    ("recap-name", "readable encodings via co-trained auxiliary",
     "readable encodings via co-trained auxiliary"),
    ("auc-0.96", "0.96", "0.96"),
    ("auc-0.82", "0.82", "0.82"),  # appears as 0.823 html-side
    ("auc-0.952", "0.952", "0.952"),
    ("collapse-0.51", "0.51", "0.51"),  # 0.508 html-side
    ("lie-suppression-87", "87%", "87%"),
    ("truth-0.44", "0.44", "0.44"),
    ("truth-0.06-control", "0.06", "0.06"),
    ("nats-0.001", "+0.001", "0.001 nat"),
    ("nats-0.010", "+0.010", "0.010 nat"),
    ("private-codes", "co-adapted private codes",
     "co-adapted private codes"),
    ("gist-2pct", "2%", "2%"),
    ("rt-0.84", "0.84", "0.84"),
    ("tau-table", "0.042", "0.042"),
    ("pythia", "pythia-160m", "pythia-160m"),
    ("qwen", "qwen-2.5-7b", "qwen-2.5-7b"),
    ("drift-1500", "1,500", "1,500"),
    ("rank-16-64", "16–64", "16–64"),
    ("stackone", "stackone", "stackone"),
    ("best-of-n", "0.747", "0.747"),
    ("erode-250", "250", "250"),
    ("intermittent", "every tenth step", "every tenth"),
]

for label, h, p in NEEDLES:
    print(f"{label:22s} html={t2.count(h):3d}  pdf={t.count(p):3d}")
print("html chars:", len(t2), "pdf chars:", len(t))