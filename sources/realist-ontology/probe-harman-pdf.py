#!/usr/bin/env python3
"""READ-ONLY probe: structure of harman-vicarious-causation.pdf.
Cron-safe (file-based, no python -c). Reports page count, /Count vectors,
per-page-ish text presence, last-extracted content in the clean txt."""
import re, os

D = os.path.dirname(__file__)
P = os.path.join(D, "harman-vicarious-causation.pdf")
C = os.path.join(D, "harman-vicarious-causation-clean.txt")

data = open(P, "rb").read()
print("PDF bytes:", len(data))
print("EOF marker present:", b"%%EOF" in data[-1024:] or data.rstrip().endswith(b"%%EOF"))
print("/Type/Page objects:", len(re.findall(rb"/Type\s*/Page[^s]", data)))
print("/Type/Pages nodes:", len(re.findall(rb"/Type\s*/Pages", data)))
print("/Count values:", re.findall(rb"/Count\s+(\d+)", data)[:10])
# text-layer extent: find "Page NNN" stamps used by the extractor
txt = open(C, "r", encoding="utf-8", errors="replace").read()
print("\nCLEAN TXT chars:", len(txt))
stamps = re.findall(r"Harman-willust\s*\n?\s*Page\s+(\d+)", txt)
print("page stamps found in clean txt:", stamps[:5], "...", stamps[-5:] if stamps else "(none)")
print("last 300 chars of clean txt:\n---\n%s\n---" % txt[-300:])