"""probe-flownla-affil-r114.py — the r114 provenance leg (zero fetches).
Reads the ON-DISK abs pages (the r110 sweep's own captures) for:
1. the Flow-NLA affiliations (Neuchatel/Bern/IBM/Delft — verify from
   the capture, not memory; the D70 rule: affiliations from the
   paper's own pages or not asserted);
2. the AVPO page's author/affiliation surface (the Bus pin's
   "IBM/Flow-NLA [Zhao/IBM]" attribution line cross-checked);
3. the sweep3-classification record for 2609.33702 (what the sweep
   decided); 4. the claims tail (corpus + last ids + sha)."""
import hashlib
import json
import os
import re

H = os.path.expanduser(
    "~/.hermes/cache/terminal-output/out-1791977425-16894-da70.log")
HERE = os.path.dirname(os.path.abspath(__file__))

print("=== abs-2609.33702.html citation_author lines ===")
txt = open("abs-2609.33702.html", encoding="utf-8").read()
for m in re.finditer(r'citation_author" content="([^"]+)"', txt):
    print(" ", m.group(1))

print("=== abs-2609.34033.html (AVPO) citation_author + IBM ===")
av = open("abs-2609.34033.html", encoding="utf-8").read()
for m in re.finditer(r'citation_author" content="([^"]+)"', av):
    print(" ", m.group(1))
print("  IBM occurrences:", av.count("IBM"))
m = re.search(r'<h1 class="ltx_title[^"]*">(.*?)</h1>', av, re.S)
if m:
    print("  title:", re.sub(r"<[^>]+>", "", m.group(1))[:120])

print("=== sweep3 record for 2609.33702 ===")
s3 = json.load(open("protocol-class-sweep3-results.json"))
for blk in s3.get("records", []):
    if isinstance(blk, dict) and str(blk.get("id", "")).startswith("2609.33702"):
        print("  id:", blk.get("id"))
        for k in ("classified_as", "category", "class", "note",
                  "is_protocol_class", "verdict"):
            if k in blk:
                print("   ", k, "=", str(blk.get(k))[:200])

print("=== sweep3-classification block (the 118/122 region) ===")
cls = s3.get("classification", s3)
print("  top keys:", list(s3.keys())[:12])

print("=== CLAIMS tail ===")
P = os.path.expanduser("~/agentworld/sources/battery-runner/CLAIMS.json")
rows = json.load(open(P))
print("  rows:", len(rows))
print("  last claim_id:", rows[-1]["claim_id"])
print("  prev claim_id:", rows[-2]["claim_id"])
print("  claims sha8:",
      hashlib.sha256(open(P, "rb").read()).hexdigest()[:8])