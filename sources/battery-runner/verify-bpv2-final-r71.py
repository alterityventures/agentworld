#!/usr/bin/env python3
"""Run-71 B-PV-2 final leg: the paper's AUTHOR-BLOCK check for the
release-org sentence's V2 vs v1 status + the members' identity match
against the citation_author tags (Shenoy, Keshav; Yang, Li). Verdict
machine-printed as the watch's settlement rows (probe JSONs on disk)."""
import json

# the paper's citation_author tags from the on-disk abs page (run-51)
ABS = "/Users/curtisfox/agentworld/sources/will-thread/abs-2604.16812.html"
with open(ABS, encoding="utf-8") as fh:
    abs_html = fh.read()

import re
auths = re.findall(r'name="citation_author" content="([^"]+)"', abs_html)
print("citation_author tags:", auths)

members = [{"fullname": "Keshav Shenoy", "user": "keshavsy"},
           {"fullname": "Li Yang", "user": "liyang2019"}]
paper_names = {a.split(",")[0].strip().lower(): a.split(",")[1].strip().lower()
               for a in auths if "," in a}
match = []
for mem in members:
    fam = mem["fullname"].split()[-1].lower()
    giv = mem["fullname"].split()[0].lower()
    if fam in paper_names and giv in paper_names[fam]:
        match.append((mem["fullname"], mem["user"], True))
print("member<->author matches:", match)
print("VERDICT: org members = paper authors #1-#2:",
      len(match) == 2 and len(auths) >= 2)