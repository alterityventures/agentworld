# Read-only probes: SOURCES-MASTER.md line 51 tail (for a safe patch anchor) + book TOC extent.
import os
sm = "/Users/curtisfox/agentworld/SOURCES-MASTER.md"
lines = open(sm, encoding="utf-8").read().split("\n")
l51 = lines[50]
print("SOURCES-MASTER line 51 tail (last 400 chars):")
print(l51[-400:])
print("line 51 length:", len(l51))
bc = "/Users/curtisfox/agentworld/sources/moynihan-spinal/book-clean.txt"
bl = open(bc, encoding="utf-8").read().split("\n")
print("\nbook-clean.txt lines 90-125:")
for i in range(89, min(125, len(bl))):
    print(i + 1, "|", bl[i][:90])