#!/usr/bin/env python3
"""RUN #29 fence checks for Goel 2510.05092 (MIT cluster census and
ack-proximity) + the by-construction GT claim + the DIT-vs-audit-games
fence-verbatim ("the key distinction that their game disallows access
to the original un-finetuned model").
Also records: Karvonen clean-text cross-model sentence (verbatim, line
279-280 region) and the Costarelli claim-holder sentence."""
import re, os

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

g = open("goel-05092-clean.txt", errors="ignore").read()
k = open("karvonen-15674-clean.txt", errors="ignore").read()

# ---- census of named people in Goel acks ----
acks = ["Adam Karvonen", "Sam Marks", "Jacob Andreas", "Wes Gurnee",
        "Josh Engels", "Paul Christiano", "Rowan Wang", "Lukas Berglund",
        "Atticus Wang", "Asher Parker-Sartori", "Ben Edelman",
        "Daniel Johnson", "Davis Brown", "Gabe Mukobi", "Josh Clymer",
        "Kaivu Hariharan", "Kellin Pelrine", "Linghao Kong",
        "Lawrence Li", "Shashata Sawmya", "Stewy Slocum", "Tim Kraska"]
found = {a: (a in g) for a in acks}
print("Goel acknowledgements census:")
for a, v in found.items():
    print("  %-24s %s" % (a, v))

# cluster overlap names
campaign_overlap = []
for nm, lab in [("Adam Karvonen", "audit-games cluster"), ("Sam Marks", "audit-games cluster"),
                ("Jacob Andreas", "Transluce/MIT cluster"), ("Wes Gurnee", "Neel-Nanda-adjacent")]:
    if nm in g:
        campaign_overlap.append((nm, lab))
print("\nCAMPAIGN-CLUSTER ACK OVERLAPS:", campaign_overlap)

# ---- by-construction claim ----
i = g.find("must be by construction privileged")
if i < 0:
    i = g.find("by construction privileged")
print("\nBY-CONSTRUCTION SENTENCE (verbatim, found=%s):" % (i >= 0))
if i >= 0:
    print(g[g.rfind("\n", 0, i - 200):i + 240].strip().replace("\n", " "))
# the Li-li citation context
j = g.find("Li et al. (2025a) cautions")
print("\nGOEL-ON-LI-LI (verbatim):")
print(g[j:j + 320].replace("\n", " "))

# ---- DIT vs audit-games fence verbatim ----
j2 = g.find("the key distinction")
print("\nDIT-VS-AUDIT-GAMES (verbatim):")
print(g[j2 - 200:j2 + 200].replace("\n", " ") if j2 >= 0 else "MISS")

# ---- commutativity equation (verbatim) ----
j3 = g.find("App")
j4 = g.find("This commutativity lets us interpret")
print("\nCOMMUTATIVITY SENTENCE (verbatim):")
print(g[j4:j4 + 420].replace("\n", " ") if j4 >= 0 else "MISS")

# ---- Karvonen cross-model verbatim ----
i2 = k.find("Explaining activations from a different model")
print("\nKARVONEN §7 CROSS-MODEL PASSAGE (verbatim):")
print(k[i2:i2 + 700].replace("\n", " ") if i2 >= 0 else "MISS")

# ---- does Karvonen's text contain its OWN sibling arm anywhere? ----
for pat in ["sibling", "aligned sibl", "cross-explainer", "cross model", "cross-model"]:
    c = k.lower().count(pat)
    print("Karvonen '%s': %d" % (pat, c))

# ---- v1->v4 drift records ----
ch = open("goel-05092-changelog.txt", errors="ignore").read() if os.path.exists("goel-05092-changelog.txt") else ""
i3 = g.find("Changelog")
print("\nV1->V2 CHANGE:", "renamed" in g[i3:i3+2000])