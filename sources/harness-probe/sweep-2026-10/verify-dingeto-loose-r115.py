"""verify-dingeto-loose-r115.py — loose PDF-side forms for needles that
miss in the strict count (multi-word phrases fragment in stream space)."""

import os

P = os.path.expanduser("~/.hermes/cache/scratch/dingeto-pdf-clean.txt")
t = open(P, encoding="utf-8", errors="replace").read().lower()

LOOSE = [
    ("title-loose", "not the reader"),
    ("recap-word", "recap"),
    ("nats-001-loose", "0.001"),
    ("nats-010-loose", "0.010"),
    ("private-codes-loose", "private codes"),
    ("co-adapted-loose", "co-adapted"),
    ("rank-loose", "rank 16"),
    ("intermittent-loose", "tenth"),
    ("0.229-loose", "0.229"),
    ("0.022-loose", "0.022"),
    ("0.173-loose", "0.173"),
    ("0.993-loose", "0.993"),
    ("0.909-loose", "0.909"),
    ("0.242-loose", "0.242"),
    ("0.508-loose", "0.508"),
    ("0.37-100-loose", "37%"),
    ("marketplace-loose", "marketplace"),
    ("story-loose", "scenario 1"),
    ("fine-tune-erode", "erodes"),
    ("0.747-loose", "0.747"),
    ("0.688-loose", "0.688"),
]
# colon-form decimals (the PDF font encoding renders some periods as
# colons in stream space: "0:9" = 0.9 — seen in the frag diag)
COLON_JOINS = [
    ("0.001-colon", "0:001"), ("0.010-colon", "0:010"),
    ("0.229-colon", "0:229"), ("0.022-colon", "0:022"),
    ("0.173-colon", "0:173"), ("title-nospace", "notthereader"),
    ("recap-name-join", "cotrainedauxiliar"),
    ("private-codes-nospace", "privatecodes"),
    ("intermittent-join", "everytenth"),
]
for label, p in LOOSE + COLON_JOINS:
    print(f"{label:22s} pdf={t.count(p):3d}")