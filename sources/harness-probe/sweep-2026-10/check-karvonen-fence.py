# RUN28-KARVONEN-INDEPENDENCE-FENCE.md — the authorship-graph check
# behind the fence verdict in pin-2512.15674.md + watch ADDENDUM 11 §49.1
#
# Question: is Karvonen 2512.15674 independent of the Transluce/MIT
# cluster (Li 2511.08579, Guo 2606.32038) for the self-advantage /
# alignment question? Method: citation_author metadata + §10 Author
# Contributions read from the v2 HTML (already on disk, verified 35/35).

import re, html, pathlib

RAW = "karvonen-15674-html.html"
LI = "abs-2511.08579.html"
GUO = "abs-2606.32038.html"

def norm(t):
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).lower()

karv = norm(pathlib.Path(RAW).read_text(errors="replace"))
li = norm(pathlib.Path(LI).read_text(errors="replace"))
guo = norm(pathlib.Path(GUO).read_text(errors="replace"))

karvonen_authors = ["adam karvonen","james chua","clément dumas","kit fraser-taliente",
    "subhash kantamneni","julian minder","euan ong","arnab sen sharma",
    "daniel wen","owain evans","samuel marks"]
li_authors = ["belinda z. li","zackary c. guo","vinid huang","jacob steinhardt","jacob andreas"]

# 0. locate the REAL references section: search from the back (the first
#    'references' hit in this render is the TOC entry at char 295).
toc = karv.find("references")
refs = karv.rfind("references")
print(f"'references' first(TOC) at {toc}, last(section) at {refs} of {len(karv)}")

# 1. Karvonen's own author list present in its HTML?
k_found = [a for a in karvonen_authors if a in karv]
print("Karvonen authors found in karvonen HTML:", len(k_found), "/", len(karvonen_authors))
print("  missing:", [a for a in karvonen_authors if a not in karv])

# 2. Transluce/MIT author names in Karvonen's NON-reference body?
#    body = after the affiliations block, before the References section.
affil = karv.find("activation oracles:")
body = karv[affil:refs] if affil > 0 and refs > affil else karv
li_in_body = [a for a in li_authors if a in body]
print("Transluce/MIT author names in Karvonen body (pre-References):", li_in_body or "NONE")

# also: surname surnames anywhere in body (catches e.g. 'andreas' in §7)
for name in ["steinhardt","andreas","zackary","vinid"]:
    hits = [m.start() for m in re.finditer(name, body)]
    print(f"  '{name}' in body: {len(hits)} hits", (body[hits[0]-100:hits[0]+80] if hits else ""))

# 3. confirm Karvonen's cluster-shares live where claimed (Minder/Dumas in
#    body = §4.2 scaffold; Marks in body = auditing games §4 + §C.2)
for name in ["minder","cywiński","nanda","lindsey","marks"]:
    hits = [m.start() for m in re.finditer(name, body)]
    print(f"  '{name}' in body: {len(hits)} hits", (body[hits[0]-100:hits[0]+80] if hits else ""))

# 4. Li/Guo abs pages: confirm the author lists we compare against
for label, txt, names in [("LI", li, li_authors), ("GUO", guo, li_authors)]:
    found = [a for a in names if a in txt]
    print(f"{label} abs-page authors found:", len(found), "/", len(names), found[:3], "...")