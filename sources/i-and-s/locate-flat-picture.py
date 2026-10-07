#!/usr/bin/env python3
"""Locate the flat-picture / reducibility passages in the on-disk I&S extract.
Cites as IS:pNNN using the extract's page markers."""
import re

HERE = "/Users/curtisfox/agentworld/sources/i-and-s"
with open(HERE + "/is-full.txt", errors="ignore") as f:
    t = f.read()

for needle in ["rock", "swiss cheese", "given in nature", "reducible to",
               "anything can be furnished with mind", "substrata"]:
    idxs = [m.start() for m in re.finditer(needle, t, re.I)]
    print("%s  occurrences: %d" % (needle, len(idxs)))
    for ix in idxs[:4]:
        page = t.count("<<<PAGE", 0, ix)
        ctx = t[max(0, ix - 180):ix + 240].replace("\n", " ")
        print("   p~%d: ...%s..." % (page, ctx[:380]))
    print()