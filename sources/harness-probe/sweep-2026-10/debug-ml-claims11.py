#!/usr/bin/env python3
"""Print Table 7's actual body (the table AFTER idx of 'Table 7:')."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
raw = open("millicent-li-13316-html.html", errors="ignore").read()
i = raw.find("Table 7:")
# table may PRECEDE the caption in LaTeXML: find the nearest <table before caption
tbl_start = raw.rfind("<table", 0, i)
print("tbl_start:", tbl_start, "caption idx:", i, "gap:", i - tbl_start)
# Try AFTER the caption too
nxt = raw.find("<table", i)
print("next <table after caption:", nxt)
if nxt >= 0:
    tbl_end = raw.find("</table>", nxt)
    tbl = raw[nxt:tbl_end]
    vis = re.sub(r"<semantics>.*?</semantics>", " ", tbl, flags=re.S)
    vis = re.sub(r"<[^>]+>", " ", vis)
    vis = re.sub(r"\s+", " ", vis)
    print(vis[:900])