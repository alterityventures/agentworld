"""read-abs-interface-r110.py — the cross-model INTERFACE family's
abs-state reader (file to file): the four neighbors in one pass + a
one-line register each."""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PAPERS = [
    ("2606.03280", "neg-result: cross-model activation transfer (Pythia)"),
    ("2609.33702", "confab: NLA confabulation / Flow-NLA"),
    ("2609.34033", "confab: AVPO DPO-on-inverter"),
    ("2608.09521", "bus: Universal Activation Bus (KAIST)"),
    ("2502.03714", "usae: Universal Sparse Autoencoders"),
    ("2507.06265", "sparc: Concept-aligned SAEs (TMLR 2026)"),
    ("2510.27413", "atlas: Atlas-Alignment (Procrustes)"),
]
for aid, register in PAPERS:
    p = os.path.join(HERE, f"abs-{aid}.html")
    if not os.path.exists(p):
        print("=", aid, "MISSING")
        continue
    t = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(
        r'<blockquote class="abstract[^"]*">(.*?)</blockquote>', t, re.S)
    abstract = ""
    if m:
        abstract = html.unescape(
            re.sub(r"<[^>]+>", "", m.group(1))).strip()
    m2 = re.search(r"Submitted on ([^;<]+)", t)
    m3 = re.search(r'<h1 class="title[^"]*">(.*?)</h1>', t, re.S)
    title = html.unescape(re.sub(r"<[^>]+>", "", m3.group(1))).strip() \
        if m3 else "?"
    authors = re.findall(r"class=\"[^\"]*authors[^\"]*\">(.*?)</div>",
                         t, re.S)
    auth = html.unescape(re.sub(r"<[^>]+>", "", authors[0])).strip() \
        if authors else "?"
    v = re.findall(r"\[v(\d)\]", t)
    print("=", aid, "|", register)
    print("Title:", title)
    print("Authors:", auth[:300])
    print("Submitted:", m2.group(1) if m2 else "?", "| versions:", sorted(set(v)) if v else "?")
    # provenance-stem scan (the campaign's gate-class probes at abs level)
    tl = abstract.lower()
    stems = ["which of these", "trigger", "keep or revert",
             "privileg", "introspect", "conceal", "provenance"]
    hits = {s: tl.count(s) for s in stems if tl.count(s)}
    print("provenance-stem hits:", hits if hits else "NONE")
    print("Abstract[:400]:", abstract[:400].replace("\n", " "))
    print()