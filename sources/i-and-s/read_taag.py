# Read TAA Stupidity & Geist fully, sliced at cleaned line ranges.
t = open("taa-stupidity-geist.txt").read()
lines = t.split("\n")
# find the start of the review body
start = None
for i, s in enumerate(lines):
    if "Stupidity & Geist: A Review" in s:
        start = i
        break
body = "\n".join(lines[start:start+400])
print(body)
print("=== TOTAL BODY CHARS:", len(body))