#!/opt/homebrew/bin/python3.14
import json

d = json.load(open("sources/harness-probe/protocol-class-sweep-results.json"))
print("FETCH LOG:")
for e in d["fetch_log"]:
    print(" ", e)
print()
for r in d["window_hits"]:
    print("=" * 100)
    print(r["id"], "|", r["published"], "|", ", ".join(r["authors"][:4]))
    print("TITLE:", r["title"])
    print("CATS:", ",".join(r["categories"][:5]))
    print("ABS:", r["summary"][:2000])
    print()