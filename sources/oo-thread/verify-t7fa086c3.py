#!/usr/bin/env python3
"""Verify quoted strings against on-disk primaries (t_7fa086c3)."""
import re, sys

BASE = "/Users/curtisfox/agentworld/sources/"
harman = open(BASE + "realist-ontology/harman-vicarious-causation-clean.txt").read()
# page stamps let us locate page ranges: find page number for a hit
def page_of(txt, needle, stamp=r"Page (\d{3})"):
    m = re.search(re.escape(needle), txt)
    if not m:
        return None
    before = txt[: m.start()]
    stamps = re.findall(stamp, before)
    return stamps[-1] if stamps else None

harman_checks = [
    "quarantined in private",
    "firewalls sustaining the privacy of each",
    "only by proxy, through sensual profiles",
    "molten inner core of objects",
    "We distort when we see, and distort when we use",
    "vicarious, asymmetri",
]
print("== HARMAN (on-disk PDF extract):")
for c in harman_checks:
    print(("OK  " if c.replace(" ", "") in harman.replace(" ", "").replace("\n", "") or c in harman else "FAIL"), c, "| page:", page_of(harman, c) if c in harman else "-")

rm = open(BASE + "realist-ontology/morton-realist-magic.txt").read().replace("\n", "")
rm2 = open(BASE + "realist-ontology/morton-realist-magic-repaired.txt").read().replace("\n", "")
print("== MORTON Realist Magic (on-disk DSpace text):")
rm_checks = [
    "You could plot the position and momentum of every single particle",
    "Mystery Subsection 4",
    "Withdrawn doesn’t mean hard to find",
    "for every interobjective system, at least one real object is withdrawn",
    "The interobjective space is the aesthetic dimension",
]
for c in rm_checks:
    flat = c.replace("’", "’")
    ok = flat in rm or flat.replace("’", "'") in rm.replace("’", "'") or flat in rm2 or flat.replace("’", "'") in rm2.replace("’", "'")
    print(("OK  " if ok else "FAIL"), c)

# QCT
qct = open(BASE + "realist-ontology/heidegger-qct-clean.txt").read().replace("\n", " ")
qct_flat = re.sub(r"\s+", " ", qct).replace('"', '"').replace('"', '"')
print("== HEIDEGGER QCT (on-disk UCI pdf):")
qct_checks = [
    "no longer stands over against us as object",
    "The hydroelectric plant is set into the current of the Rhine",
    "until even the object disappears into the objectlessness of standing-reserve",
    "man does not have control over",
    "un-concealment itself",
]
for c in qct_checks:
    flat = re.sub(r"\s+", " ", c)
    print(("OK  " if flat in qct_flat else "FAIL"), c)

# B&T beyng mirror was via web_extract; those were verbatim in tool result (documented). Check hyperobject intro mirrors from search text are not on-disk:
print("== B&T: mirror-verbatim only (web_extract result quoted the passage; not on disk) - documented [MIRROR]")
# hyperobject intro: check the four mirror concordance quote
print('== MORTON Hyperobjects: intro quote is [MIRROR-CONCORDANCE] (not on disk) - documented')