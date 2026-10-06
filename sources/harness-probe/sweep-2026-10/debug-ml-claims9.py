#!/usr/bin/env python3
"""Extract Table 7's value region from the raw HTML: the table body
should lie between 'Table 7:' caption start and the next section; find
value cells like >0.24< in the surrounding table element."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
raw = open("millicent-li-13316-html.html", errors="ignore").read()
i = raw.find("Table 7:")
tbl_start = raw.rfind("<table", 0, i)
tbl_end = raw.find("</table>", i)
tbl = raw[tbl_start:tbl_end]
print("table span:", tbl_start, tbl_end, "len", len(tbl))
vals = re.findall(r">([0-9]\.[0-9]+)<", tbl)
row_labels = re.findall(r">([a-z_]+)<", tbl)
print("row labels:", row_labels[:12])
print("values:", vals)
# check order sequence: country 0.24 0.12 ...
seq = ["country", "0.24", "0.12", "fav_food", "0.38", "0.45",
       "fav_drink", "0.34", "0.28", "fav_music_gen", "0.42", "0.23",
       "fav_sport", "0.35", "0.26", "fav_game", "0.50", "0.28"]
pos, last, ok = 0, -1, True
joined = re.sub(r"<[^>]+>", " ", tbl)
joined = re.sub(r"\s+", " ", joined)
# strip math annotations: they may duplicate; use tag-stripped only
jpos = [joined.find(x) for x in seq]
print("positions:", jpos)
ok = all(b > a for a, b in zip(jpos, jpos[1:])) and all(x >= 0 for x in jpos)
print("T7 rows ordered-verbatim:", ok)