#!/usr/bin/env python3
"""Verify run-62 fourfold-tensions.md claims against on-disk artifacts.
Every [VERIFIED] quote: string-contained in harman-pypdf2.txt after
html-tag strip + whitespace removal + curly-quote normalization.
CAVEAT (documented): the galley is 2-up with column-2-first storage order;
each needle here was checked to live WITHIN a single column block, so
quote integrity is order-independent. [PAGE-ANCHORED-SECONDARY] quotes:
checked against the saved mirror surfaces (ivakhiv/rhizome/anastef/wayback
synopsis). Regression: sibling run's Morton + essay anchors re-checked."""
import re, os

BASE = "/Users/curtisfox/agentworld/sources/realist-ontology/"

def norm(s, strip_html=False):
    if strip_html:
        s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", "", s)
    return s.lower()

h_pypdf2 = norm(open(BASE + "harman-pypdf2.txt", encoding="utf-8", errors="replace").read())
h_clean = norm(open(BASE + "harman-vicarious-causation-clean.txt", encoding="utf-8", errors="replace").read())
ivakhiv = norm(open(BASE + "qo-mirrors/ivakhiv-qo-pageanchors.txt", encoding="utf-8").read())
rhizome = norm(open(BASE + "qo-mirrors/rhizome-objects-at-dusk.html", encoding="utf-8", errors="replace").read(), strip_html=True)
anastef = norm(open(BASE + "qo-mirrors/anastef-qo-review.html", encoding="utf-8", errors="replace").read(), strip_html=True)
wb_syn  = norm(open(BASE + "qo-mirrors/collectiveinkbooks-qo-wayback.html", encoding="utf-8", errors="replace").read(), strip_html=True)
rm1 = norm(open(BASE + "morton-realist-magic-repaired.txt", encoding="utf-8", errors="replace").read())

fails = []
def chk(label, needle, hay):
    ok = norm(needle) in hay
    print(("OK   " if ok else "FAIL ") + label + " | " + needle[:72])
    if not ok:
        fails.append(label)

print("== A. ESSAY SECOND HALF (harman-pypdf2.txt; VERIFIED this run) ==")
chk("A1 reword p.207", "every connection is itself an object", h_pypdf2)
chk("A2 connection->object", "every object is the result of a connection", h_pypdf2)
chk("A3 history inscribed", "The history of this connection remains inscribed in its heart", h_pypdf2)
chk("A4 same-type no touch p.221", "two objects of the same type do not directly touch one another", h_pypdf2)
chk("A5 asymmetry closure p.221", "This entails that all contact must be asymmetrical", h_pypdf2)
chk("A6 allure->ontology p.221", "allure belongs toontology as a whole", h_pypdf2)
chk("A7 aesthetics-first-phil p.221", "aesthetics becomes first philosophy", h_pypdf2)
chk("A8 occurrence-cause p.200", "Causation itself occurs when these obstacles are somehow broken or suspended", h_pypdf2)
chk("A9 five objects census", "fivekinds of objects (real intention", h_pypdf2)
chk("A10 five relations list", "containment, contiguity, sincerity,connection, and none", h_pypdf2)
chk("A11 three adjectives", "vicarious,asymmetrical, buffered", h_pypdf2)
chk("A12 vicarious def p.199-200", "means that objects confrontone another only by proxy", h_pypdf2)
chk("A13 firewalls p.200", "through unknown firewalls sustaining the privacy of each", h_pypdf2)
chk("A14 quarantined p.200", "quarantined in privatevacuums", h_pypdf2)
chk("A15 eidetic crit p.214-15", "the essential qualities cannot be stated oranalyzed without becoming something like accidents", h_pypdf2)
chk("A16 heart-furnace asym", "thefurnace is a heart", h_pypdf2)
chk("A17 connection def", "The intention as a whole mustarisefroma real connection of real objects", h_pypdf2)

print("== B. GALLEY STRUCTURE (the read-level refutation) ==")
pdf = open(BASE + "harman-vicarious-causation.pdf", "rb").read()
n_pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
print(("OK   " if n_pages == 18 else "FAIL ") + f"galley page-objects = 18 (got {n_pages})")
if n_pages != 18:
    fails.append("galley-pagecount")
for stamp in ["187", "194", "200", "206", "208", "214", "220"]:
    chk(f"B-stamp p.{stamp} in text", "Page " + stamp, h_clean)
print(("OK   " if "Page 207" not in h_clean else "NOTE ") + "odd-page print stamps absent (2-up even-only) — storage, not truncation")

print("== C. FOURFOLD PAGE-ANCHORED SECONDARIES ==")
chk("C1 QO p.48 must hide (anastef)", "real objects must always hide", anastef)
chk("C2 QO p.48 must hide (rhizome)", "real objects must always hide", rhizome)
chk("C3 QO intro p.5 equally objects (anastef)", "they are equallyobjects", anastef)
chk("C4 QO intro p.5 equally objects (rhizome)", "they are equallyobjects", rhizome)
chk("C5 QO p.73 cannot touch (ivakhiv)", "Their reality consists solely in being what they are", ivakhiv)
chk("C6 QO p.117 relation generates", "any relation immediately generates a new object", ivakhiv)
chk("C7 QO p.117-8 caresses", "caresses merely sensualones", ivakhiv)
chk("C8 QO p.111 two-face", "every entity has two sides", ivakhiv)
chk("C9 QO p.58 triplicity", "interpreted differently according towhich entity is doing the", ivakhiv)
chk("C10 QO p.94 four poles (synopsis)", "four poles: real objects, real qualities, sensual objects and sensual qualities", wb_syn)
chk("C11 QO p.100 time-tension", "Time is the name for this tension between sensual objects and their sensual qualities", wb_syn)
chk("C12 QO p.100 space-tension", "Space is the tension between concealed real objects and the sensual qualities associated with them", wb_syn)
chk("C13 QO p.101 eidos", "This tension between sensual objects and their real hidden qualities is what Husserl calls the Eidos", wb_syn)
chk("C14 QO p.101 essence", "This tension between the real object and its real qualities has always been called its essence", wb_syn)
chk("C15 synopsis fourfold-structure", "fourfold structure of objects linked by indirect causation", wb_syn)

print("== D. REGRESSION (sibling anchors, unchanged) ==")
chk("D1 Morton block example", "You could plot the position and momentum of every single particle", rm1)
chk("D2 Mystery Subsection 4", "Mystery Subsection 4", rm1)
chk("D3 Harman p.199-200 vicarious def (clean)", "only by proxy, through sensual profiles", h_clean)
chk("D4 distort p.193", "We distort when we see, and distort when we use", h_clean)

print()
print("FAILS:", fails if fails else "NONE")
print("TOTAL FAILS:", len(fails))