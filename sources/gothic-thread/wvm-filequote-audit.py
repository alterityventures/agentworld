#!/usr/bin/env python3
"""wvm-filequote-audit.py v2 — audit the FILE's own quotes in §1/§5/§2 as written.

Run 58's response to review-run-57's census finding. The file body has a
15-char indent; quotes wrap across lines, so naive same-line regexes see
only fragments. This version reflows the file by stripping continuation
indents (join lines that do NOT start a new list/bracket/quote item),
then extracts double-quoted spans >= 40 chars, normalises exactly like
§0 promises (whitespace-collapse incl. line joins, curly->straight,
ae for ae-ligature), and requires containment in the cited artifact(s).
NEITHER-matches on (d)-style spans are expected for ellipsised quotes —
those are re-checked by their fragments.
"""
import os, re, sys

DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(DIR, "witness-vs-manufacture.md")


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00e6", "ae")
    return re.sub(r"\s+", " ", s).strip()


def squash(s):
    return re.sub(r"\s+", "", norm(s))


with open(FILE, encoding="utf-8") as f:
    raw_lines = f.read().splitlines()

# reflow: drop blank lines; join everything with single spaces (indent-insensitive)
text = norm(" ".join(l.strip() for l in raw_lines if l.strip()))

m1 = re.search(r"## 1\..*?(?=## 2\.)", text, re.S)
m2 = re.search(r"## 2\..*?(?=## 3\.)", text, re.S)
m5 = re.search(r"## 5\..*?(?=## 6\.)", text, re.S)
regions = [(r[0], r[1].group(0)) for r in [(str(i), m) for i, m in
          [("§1", m1), ("§2", m2), ("§5", m5)] if m]]

FR84 = squash(open(os.path.join(DIR, "frank-84.txt"), encoding="utf-8", errors="replace").read())
FR1818 = squash(open(os.path.join(DIR, "frank-41445.txt"), encoding="utf-8", errors="replace").read())

stats = {"FR84": 0, "FR1818": 0, "BOTH": 0, "NEITHER": 0}
defects = []
for rname, text_r in regions:
    # quotes starting with a letter/quote and >= 40 chars
    for q in re.findall(r'"([A-Z‘\'"(][^"]{40,}?)"', text_r):
        q = q.replace("... ", " ...")
        qn = squash(q)
        hit84 = qn in FR84
        hit18 = qn in FR1818
        if " ... " in q or "..." in q:
            # ellipsised: verify each fragment >= 15 chars instead
            frags = [squash(x) for x in re.split(r"\.\.\.|\.[^.]{0,2}…", q) if len(squash(x)) >= 15]
            f84 = all(x in FR84 for x in frags)
            f18 = all(x in FR1818 for x in frags)
            if frags:
                hit84, hit18 = f84, f18
        where = "BOTH" if hit84 and hit18 else ("FR84" if hit84 else ("FR1818" if hit18 else "NEITHER"))
        stats[where] += 1
        print(f"[{where:7}] {rname}: {q[:76]}")
        if where == "NEITHER":
            defects.append((rname, q))

print(f"\nSTATS: {stats}")
for d in defects:
    print("NEITHER:", d[0], "|", d[1][:120])
sys.exit(1 if defects else 0)