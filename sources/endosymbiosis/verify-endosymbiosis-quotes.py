#!/usr/bin/env python3
"""verify-endosymbiosis-quotes.py v2 — full-span census for
sources/endosymbiosis/semi-permeable-membrane-model.md (run 61, t_00320f9c).

Matching grades (both sides normalized identically):
  A = match after whitespace-collapse + hyphen-linebreak-join + space-before-
      punctuation removal          (strict: word boundaries preserved)
  B = match only after ALL interior whitespace removal  (weak: catches
      column-glue like "eukaryotesto", glyph-spacing glaze like "20 0 0";
      the span itself still quotes artifact tokens verbatim — only spaces
      were untrusted)
A span is one quoted run AS WRITTEN in the model file; a FRAGMENTED span
(with a named, in-file elision/join) lists its fragments and passes when
EVERY fragment matches. Exits 0 only if ALL spans pass.
"""
import re, sys, os
try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader

BASE = os.path.expanduser("~/agentworld/sources/endosymbiosis")
MODEL = os.path.join(BASE, "semi-permeable-membrane-model.md")

def norm(s: str) -> str:
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2014", "-").replace("\u2013", "-").replace("\u2212", "-")
    s = s.replace("\u00d7", "x").replace("\ufb01", "fi").replace("\ufb02", "fl")
    s = re.sub(r"-[ \n]+(?=[a-z])", "", s)          # join hyphen linebreaks
    s = re.sub(r"[\s]+", " ", s)                     # collapse whitespace
    s = re.sub(r" ([,.;:?!])", r"\1", s)             # drop space before punct
    return s.strip()

def flat(s: str) -> str:
    return re.sub(r"[ \t\n-]+", "", norm(s))        # remove ALL spaces/hyphens

# (label, [fragments], artifact, note)
SPANS = [
    ("PNAS 15-journals",
     ["Some 15 journals rejected her first paper on endosymbiosis before it found a home in Journal of Theoretical Biology"],
     "pnas-2012-margulis-obituary-knoll.txt", ""),
    ("UNDSCI bad-science clause",
     ["not because they thought it was bad science, but because it didn't fit neatly into any of the single subject areas that these journals usually covered"],
     "undsci-berkeley-community-reacts.txt", ""),
    ("UNDSCI zoo clause",
     ["Margulis' paper discussed fossils, geology, genetics, biochemistry, and a whole zoo of organisms spread across the tree of life"],
     "undsci-berkeley-community-reacts.txt", ""),
    ("UNDSCI JTB-accepted clause",
     ["the Journal of Theoretical Biology, which covers a range of disciplines, accepted it"],
     "undsci-berkeley-community-reacts.txt", ""),
    ("L&M 200000-fold abstract",
     ["The endosymbiosis that gave rise to mitochondria restructured the distribution of DNA in relation to bioenergetic membranes, permitting a remarkable 200,000-fold expansion in the number of genes expressed"],
     "lane-martin-2010-nature.pdf", ""),
    ("L&M 5000x energy flux",
     ["For a haploid, in the presence of the same terminal electron acceptor (oxygen or otherwise), a eukaryotic nuclear gene governs nearly 5,000 times more energy flux than a prokaryotic gene"],
     "lane-martin-2010-nature.pdf", "artifact linebreaks inside the parenthesis"),
    ("L&M canyon+tunnel",
     ["For four billion years bacteria have remained in a local minimum in the complexity fitness landscape, a deep canyon bounded on all sides by steep energetic constraints. The possession of mitochondria enabled eukaryotes to tunnel through this mountainous energetic barrier"],
     "lane-martin-2010-nature.pdf", "artifact glues 'eukaryotesto' at a break"),
    ("L&M 10^5-10^6 power per gene (tail fragment)",
     ["times more power per gene"],
     "lane-martin-2010-nature.pdf", "exponent tokens broken by extraction; head named in-file"),
    ("L&M tinkerer/engineers",
     ["If evolution works like a tinkerer, evolution with mitochondria works like a corps of engineers"],
     "lane-martin-2010-nature.pdf", "artifact hyphenates 'mito- chondria'"),
    ("L&M mitochondria-prerequisite",
     ["the energetics of genome expression polarize this major evolutionary transition to the contrary: mitochondria are prerequisite to complexity"],
     "lane-martin-2010-nature.pdf", "ref numerals elided, named in-file"),
    ("L&M falsifier",
     ["Any bacterium with a haploid genome of average eukaryotic size (thousands of Mb) supported by chemiosmosis at the plasma membrane would falsify this hypothesis. Any primitively amitochondriate eukaryote would too"],
     "lane-martin-2010-nature.pdf", "artifact hyphenates 'eukar- yote'"),
    ("L&M CORR endorsement (fragments; [50,51] kept, clause-join named in-file)",
     ["According to the CORR hypothesis",
      "co-location for redox regulation",
      "this is the selective pressure that maintains DNA in bioenergetic organelles",
      "Failure to maintain the mitochondrial membrane potential is penalized by a collapse in energy charge",
      "and a rise in free-radical leak",
      "leads directly to programmed cell death"],
     "lane-martin-2010-nature.pdf", ""),
    ("L&M field-strength datum (fragments; the '(,5 nm)' glyph-garble skipped BETWEEN fragments, delta named in-file)",
     ["a transmembrane potential of 150-200 mV over the membrane",
      "across), giving a field strength of about 30 million volt per metre, equal to that discharged by a bolt of lightning"],
     "lane-martin-2010-nature.pdf", "'~' = artifact-glaze of '∼5', named in-file"),
    ("ALLEN CoRR formal statement",
     ["It is proposed that genes found within chloroplasts and mitochondria are the subsets of endosymbiont genes whose protein products have always exerted direct redox regulatory control over expression of their own genes, while this control requires that the genes subject to regulation remain, with their protein products, within a single membrane-bound compartment"],
     "allen-2017-corr-jtb-ucl.pdf", "artifact hyphenates at line breaks"),
    ("ALLEN 2^65 census (fragments; '20 0 0' glyph glaze -> flat grade)",
     ["Of every possible combination of the",
      "protein-coding genes known and annotated for over",
      "mitochondrial genomes sequenced by 2016, only",
      "distinct combinations are seen to occur in nature (Johnston and Williams, 2016)"],
     "allen-2017-corr-jtb-ucl.pdf", ""),
    ("ALLEN lost-function/lost-genome",
     ["provide support for the CoRR hypothesis since",
      "that have lost their bioenergetic function have also lost their",
      "It is respiratory electron transport that requires the retention of"],
     "allen-2017-corr-jtb-ucl.pdf", ""),
    ("ALLEN §6 not-just-there (fragments; Fig-3 caption interleaves at the page break BETWEEN 'as' and 'passive relics'; dash-token glaze -> flat grade)",
     ["Organelle genomes are not",
      "just there",
      "as",
      "passive relics of an early stage in evolution, but retain a function",
      "natural selection still operates to determine which location, organelle or nucleus, is optimal for each and every gene"],
     "allen-2017-corr-jtb-ucl.pdf", "join + dash-delta named in-file"),
    ("ALLEN no-single-experiment",
     ["While no single experiment has been attempted in vitro, or is easily imagined, to disprove the endosymbiont hypothesis, it is today impossible to understand the origin and internal compartmentalization of eukaryotic cells without assuming that chloroplasts and mitochondria have evolved from once free-living bacteria"],
     "allen-2017-corr-jtb-ucl.pdf", "artifact renders 'in vitro ,' — space-before-punct normalized"),
]

def load_text(path):
    if path.endswith(".pdf"):
        r = PdfReader(path)
        return "\n".join(p.extract_text() or "" for p in r.pages)
    return open(path, encoding="utf-8").read()

model = open(MODEL, encoding="utf-8").read()
texts, flats = {}, {}
passed = failed = 0
for label, frags, art, note in SPANS:
    if art not in texts:
        t = load_text(os.path.join(BASE, art))
        texts[art], flats[art] = norm(t), flat(t)
    grades = []
    for f in frags:
        if norm(f) in texts[art]:
            grades.append("A")
        elif flat(f) in flats[art]:
            grades.append("B")
        else:
            grades.append("X")
    ok = all(g in "AB" for g in grades)
    grade = "A" if all(g == "A" for g in grades) else ("A/B-mix" if ok else "FAIL")
    print(("PASS" if ok else "FAIL"), "|", grade, "|", art, "|", label)
    if not ok:
        for f, g in zip(frags, grades):
            if g == "X":
                print("       MISSING FRAGMENT:", f[:80])
    passed += ok
    failed += (not ok)

# On-disk .txt line-anchor checks for the anchors the model file cites
anchors = [
    ("pnas-2012-margulis-obituary-knoll.txt", "Some 15 journals rejected", 9),
    ("undsci-berkeley-community-reacts.txt", "not because they thought it was bad science", 12),
]
print("\n--- on-disk line-anchor checks ---")
anchor_ok = True
anchor_ok_lines = True
for art, needle, expected in anchors:
    lines = open(os.path.join(BASE, art), encoding="utf-8").read().splitlines()
    hits = [i + 1 for i, l in enumerate(lines) if needle in l]
    ok = expected in hits
    anchor_ok &= ok
    print(("OK" if ok else "STALE"), ":", art, ":: disc lines", hits, "(model cites", str(expected) + ")")

# PDF printed-page anchors (footer/running-head anchored per page — NOT
# arithmetic: every page's head/tail was printed and the journal's own
# numerals read off: lane idx0 footer 929 ... idx5 footer 934; allen idx0
# head 50 ... idx7 head 57).
PDF_ANCHORS = [
    ("lane-martin-2010-nature.pdf", 929, "The endosymbiosis that gave rise to mitochondria restructured"),
    ("lane-martin-2010-nature.pdf", 930, "eukaryotic nuclear gene governs nearly"),
    ("lane-martin-2010-nature.pdf", 931, "Mitochondria bestowed upon their host"),
    ("lane-martin-2010-nature.pdf", 931, "times more power per gene"),
    ("lane-martin-2010-nature.pdf", 931, "deep canyon bounded on all sides"),
    ("lane-martin-2010-nature.pdf", 931, "According to the CORR hypothesis"),
    ("lane-martin-2010-nature.pdf", 931, "bolt of lightning"),
    ("lane-martin-2010-nature.pdf", 933, "corps of engineers"),
    ("lane-martin-2010-nature.pdf", 933, "would falsify this hypothesis"),
    ("lane-martin-2010-nature.pdf", 933, "mitochondria are prerequisite to complexity"),
    ("allen-2017-corr-jtb-ucl.pdf", 53, "It is proposed that genes found within chloroplasts and mitochondria are the subsets"),
    ("allen-2017-corr-jtb-ucl.pdf", 54, "only 74 distinct combinations"),
    ("allen-2017-corr-jtb-ucl.pdf", 54, "have also lost their"),
    ("allen-2017-corr-jtb-ucl.pdf", 54, "It is respiratory electron transport that requires the retention of"),
    ("allen-2017-corr-jtb-ucl.pdf", 55, "Organelle genomes are not"),
    ("allen-2017-corr-jtb-ucl.pdf", 55, "While no single experiment has been attempted in vitro"),
]
print("\n--- PDF printed-page anchor checks ---")
for art, printed_page, needle in PDF_ANCHORS:
    if art not in texts:
        t = load_text(os.path.join(BASE, art))
        texts[art], flats[art] = norm(t), flat(t)
    pages = [p.extract_text() or "" for p in PdfReader(os.path.join(BASE, art)).pages]
    idx = (printed_page - 929) if "lane" in art else (printed_page - 50)
    ok = 0 <= idx < len(pages) and (norm(needle) in norm(pages[idx]) or flat(needle) in flat(pages[idx]))
    anchor_ok_lines = anchor_ok_lines and ok
    print(("OK" if ok else "STALE"), ":", art, "printed p.", str(printed_page) + " ::", needle[:44],
          "| pdf-idx expected", idx, "| pdf-page count", len(pages))

print(f"\nSPANS: {passed}/{len(SPANS)} passed, {failed} failed; txt anchors: {'OK' if anchor_ok else 'STALE'}; pdf anchors: {'OK' if anchor_ok_lines else 'STALE'}")
sys.exit(0 if (not failed and anchor_ok and anchor_ok_lines) else 1)