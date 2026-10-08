#!/usr/bin/env python3
"""Run-71 B-PV-2 verifier: does the org's OWN card layer name the paper?
Grep across the fetched cards + fresh fetches of the ORG PAGE + the
github repo README for: 2604.16812 / arxiv links / Shenoy / safety-research.
Verdicts machine-printed, not eyeballed."""
import glob
import json
import urllib.request

NEEDLES = ("2604.16812", "arxiv.org/abs", "Shenoy", "Sheshadri",
           "safety-research", "Introspection Adapters", "introspection-adapters",
           "2602.20031", "Pearson", "Kulveit")

print("== 1. the ON-DISK card set (8 fetched at run-69) ==")
for path in sorted(glob.glob("ia-cards/*.md")):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    hits = [n for n in NEEDLES if n in text]
    carbon = "Lacoste" in text or "1910.09700" in text
    print(f"  {path.split('/')[-1]}: hits={hits} boilerplate-carbon={carbon}")

print("\n== 2. the org page live (html) ==")
try:
    req = urllib.request.Request(
        "https://huggingface.co/introspection-auditing",
        headers={"User-Agent": "research-probe/0.1"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    hits = [n for n in NEEDLES if n in html]
    print("  org-page hits:", hits, "| bytes:", len(html))
except Exception as e:
    print("  org-page fetch error:", e)

print("\n== 3. the github README live (safety-research/introspection-adapters) ==")
try:
    req = urllib.request.Request(
        "https://raw.githubusercontent.com/safety-research/introspection-adapters/main/README.md",
        headers={"User-Agent": "research-probe/0.1"})
    md = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    hits = [n for n in NEEDLES if n in md]
    print("  live-README hits:", hits, "| bytes:", len(md))
except Exception as e:
    print("  github fetch error:", e)

print("\n== 4. cross-leg: on-disk ia-github-readme.md (fetched run-67) ==")
with open("ia-github-readme.md", encoding="utf-8") as fh:
    md = fh.read()
print("  hits:", [n for n in NEEDLES if n in md])