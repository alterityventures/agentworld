#!/usr/bin/env python3
"""pin-r129-facts.py — pin two facts from read bytes (D87/D88): the
parent watch's print line repr (the stale-leaf ghost, byte-exact) and
the claims row count."""
import json

src = open("/Users/curtisfox/agentworld/sources/battery-runner/"
           "watch-sweep30-r127.py", encoding="utf-8").read()
i = src.find("SWEEP-30 CRAWL COMPLETE")
line_start = src.rfind("\n", 0, i) + 1
line_end = src.find("\n", i)
print("print line repr:")
print(repr(src[line_start:line_end]) + "\n")
rows = json.load(open("/Users/curtisfox/agentworld/sources/battery-runner/"
                      "CLAIMS.json"))
print("claims rows:", len(rows))
print("last row name:", rows[-1]["name"])
print("last row sha_prev:", rows[-1]["sha_prev"])