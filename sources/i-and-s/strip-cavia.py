#!/usr/bin/env python3
"""Strip the Cavia 'Stupidity & Geist' review HTML to plain text for citing."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

with open("cavia-stupidity-geist.html", errors="ignore") as f:
    t = f.read()
t = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
t = re.sub(r"<[^>]+>", " ", t)
t = re.sub(r"&nbsp;", " ", t)
t = re.sub(r"[ \t]+", " ", t)
lines = [l.strip() for l in t.split("\n") if l.strip()]
out = "\n".join(lines)
open("cavia-stupidity-geist.txt", "w").write(out)
print("chars:", len(out))