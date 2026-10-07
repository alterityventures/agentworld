import re
t = open("is-full.txt").read()
probes = ["Contents", "PREFACE", "Introduction", "Kanzi", "ludic", "Land",
          "panpsychis", "swiss", "Superintelligence", "Girard", "Brandom",
          "Sellars", "Normativity", "sociality", "flat", "picture of mind"]
lines = t.split("\n")
for pat in probes:
    hits = []
    for ln, s in enumerate(lines):
        if pat.lower() in s.lower():
            # find nearest page marker
            hits.append(ln)
    print(f"{pat}: {len(hits)} line-hits, first at lines {hits[:6]}")
# page-marker index for mapping line -> page
pages = {}
for ln, s in enumerate(lines):
    m = re.match(r"<<<PAGE (\d+)>>>", s)
    if m:
        pages[ln] = int(m.group(1))
def page_of(ln):
    best = 0
    for l2 in sorted(pages):
        if l2 <= ln:
            best = pages[l2]
        else:
            break
    return best
probe_pages = {}
for pat in probes:
    pls = []
    for ln, s in enumerate(lines):
        if pat.lower() in s.lower():
            pls.append(page_of(ln))
    probe_pages[pat] = pls
print()
for pat in probes:
    print(pat, "pages:", probe_pages[pat][:14], ("..." if len(probe_pages[pat]) > 14 else ""))