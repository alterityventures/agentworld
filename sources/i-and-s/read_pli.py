# Read the Norris Pli essay in FULL — locate its body and print entirety.
t = open("pli-norris-kanzi.txt").read()
# skip any cover junk; find first real line
lines = t.split("\n")
body_start = 0
for i, s in enumerate(lines):
    if "Education of Kanzi" in s:
        body_start = max(0, i - 2)
        break
body = "\n".join(lines[body_start:])
body = body.replace("<<<PDFPAGE", "\n<<<PDFPAGE")
print(body[:40000])
print("=== REMAINING CHARS:", max(0, len(body) - 40000))