# Read TAA "Some Brief Notes" (unknown author? check) — body slice
t = open("taa-brief-notes.txt").read()
lines = t.split("\n")
start = None
for i, s in enumerate(lines):
    if "Brief Notes" in s and i > 20:
        start = i
        break
print("start line:", start)
body = "\n".join(lines[start:start+420])
print(body[:22000])
print("=== BODY CHARS:", len(body))