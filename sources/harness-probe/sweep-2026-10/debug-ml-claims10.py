#!/usr/bin/env python3
"""Root cause: my earlier T7 zone was bounded too early (key finding 3
sits BEFORE the actual table in the HTML; the T7 caption is in a
<figure> and the table body follows). The values region spans from
'Task Patchscopes LIT country 0.24' pattern around idx 229568+.
Print the tag-stripped zone of table 7 to quote verbatim."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
raw = open("millicent-li-13316-html.html", errors="ignore").read()
i = raw.find("Table 7:")
tbl_end = raw.find("</table>", i)
tbl = raw[raw.rfind("<table", 0, i):tbl_end]
# strip math annotations to keep only visible text: remove <semantics>...</semantics> and <annotation> lines
vis = re.sub(r"<semantics>.*?</semantics>", " ", tbl, flags=re.S)
vis = re.sub(r"<[^>]+>", " ", vis)
vis = re.sub(r"\s+", " ", vis)
print(vis[:1200])