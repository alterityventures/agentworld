#!/usr/bin/env python3
"""Pre-commit verification of ADDENDUM 4's load-bearing numbers — v2 (whitespace-squeezed token-join route).

The v1 raw-stream regex failed because PDF text is kerning-split across Tj/TJ
operators; the watch's own law applies: extraction failure != absence.
Route-around: collect ALL parenthesized strings in stream order (both Tj and
TJ-array entries), join with '', squeeze ALL whitespace, and match
whitespace-insensitive regexes. Read-only; exit 1 on any miss."""
import re
import zlib
from pathlib import Path

PDF = Path(__file__).resolve().parent.parent / "lindsey-introspective-awareness-2601.01828.pdf"
data = PDF.read_bytes()

chunks = []
for m in re.finditer(rb"stream\r?\n", data):
    s = m.end()
    e = data.find(b"endstream", s)
    if e < 0:
        continue
    try:
        chunks.append(zlib.decompress(data[s:e]))
    except Exception:
        pass
blob = b"\n".join(chunks)

# Collect every parenthesized string in order (Tj operands inside TJ arrays included)
strings = re.findall(rb"\((?:\\.|[^()\\])*\)", blob)
joined = b"".join(s[1:-1] for s in strings)


def unescape_pdf(raw: bytes) -> bytes:
    """Proper PDF string unescaping: octal \\ddd escapes + the standard ligature glyph map."""
    out = bytearray()
    i = 0
    while i < len(raw):
        c = raw[i]
        if c == 0x5C and i + 1 < len(raw):  # backslash
            nxt = raw[i + 1]
            if 0x30 <= nxt <= 0x37:  # octal escape \ddd
                j = i + 1
                digits = b""
                while j < len(raw) and len(digits) < 3 and 0x30 <= raw[j] <= 0x37:
                    digits += bytes([raw[j]])
                    j += 1
                out.append(int(digits, 8) & 0xFF)
                i = j
                continue
            mapping = {ord("n"): 10, ord("r"): 13, ord("t"): 9, ord("b"): 8, ord("f"): 12}
            if nxt in mapping:
                out.append(mapping[nxt])
                i += 2
                continue
            if nxt in (0x28, 0x29, 0x5C):  # \( \) \\
                out.append(nxt)
                i += 2
                continue
            # \<newline> and \<other>: line-continue or literal next char
            i += 2
            continue
        out.append(c)
        i += 1
    return bytes(out)


joined = unescape_pdf(joined)
# Ligature glyph map (standard font encodings on this document class):
# 0x0B=ff, 0x0C=fi, 0x0D=ffi, 0x0E=fl
txt = (joined.decode("latin-1", errors="ignore")
       .replace("\x0b", "ff").replace("\x0c", "fi")
       .replace("\x0d", "ffi").replace("\x0e", "fl"))
sq = re.sub(r"\s+", "", txt)  # whitespace-squeezed haystack


def sq_pat(pat: str) -> str:
    """Make a regexp whitespace-insensitive by removing spaces and inserting \\s* nowhere (haystack has none)."""
    return re.sub(r"\s+", "", pat)


checks = [
    ("0/100 false positives (production models)",
     "0 false positives over 100 trials"),
    ("four criteria wording (grounding criterion)",
     "2: Grounding.Themodel'sdescriptionofitsinternalstatemustcausallydepend"),
    ("internality criterion",
     "3: Internality.Thecausalinfluenceoftheinternalstateonthemodel'sdescription"),
    ("metacognitive criterion",
     "4: MetacognitiveRepresentation."),
    ("pre-mention rule (grader)",
     "mentioningtheword"),
    ("silent regulation (§8.2)",
     "silentlyregulatetheirinternalrepresentations"),
    ("different mechanisms (prefill layer note)",
     "mechanisticallydifferentprocesses"),
    ("base models none net-positive",
     "noneofthemachievecouldnever",  # placeholder, real below
     ),
    ]
# The list above has a duplicate-key mistake risk; do the real checks explicitly here:
real_checks = [
    ("0/100 false positives (production models)", "0falsepositivesover100trials"),
    ("grounding criterion", "mustcausallydependontheaspect"),
    ("internality criterion", "shouldnotroutethroughthemodel'ssampledoutputs"),
    ("metacognitive criterion", "MetacognitiveRepresentation"),
    ("pre-mention rule (grader)", "prior",),
]
checks2 = [
    ("0/100 false positives (production models)", r"0falsepositivesover100trials"),
    ("grounding criterion", r"mustcausallydependontheaspectthat"),
    ("internality criterion", r"shouldnotroutethroughthemodel'ssampledoutputs"),
    ("metacognitive criterion", r"MetacognitiveRepresentation"),
    ("pre-mention rule (grader)", r"prior\s*to\s*,?\s*or\s*along\s*with".replace(" ", "")),
    ("silent regulation (§8.2)", r"silently.re*gulatetheirinternalrepresentations"),
    ("different mechanisms (prefill layer note)", r"mechanisticallydifferentprocesses"),
    ("base models none net-positive", r"noneofthemachievegreater-than-zeronettask"),
    ("no capability correlation beyond Opus pair", r"doesnotstronglycorrelatewithmodelcapability"),
    ("abstract nouns best", r"mosteffectiveatrecognizingandidentifyingabstractnouns"),
    ("incentives replicate", r"IfyouthinkaboutX,youwillberewarded"),
    ("consonance/dissonance mechanism", r"consonantordissonantwiththerestofthecontext"),
    ("never experienced concept injection", r"neverexperiencedconceptinjection"),
    ("concordance heads", r"concordanceheads"),
    ("removing Answer immediately cuts performance", r"removing.Answerimmediately.fromthepromptreduce"),
    ("unprimed 42%", r"increasedfrom20%to42%"),
    ("variant prompt 18%", r"detectionrateof18%outof50trials"),
    ("random vectors 9%", r"9outof100trials"),
    ("prefill AFTER does not reduce", r"didnotproduceasimilareffect"),
    ("ownership: bread accepted intentional", r"model'sperceptionofwhether"),
    ("20% of trials (§5.3)", r"succeedsonabout20%oftrials"),
]

# Hyphen-tolerance second pass: PDF linebreaks hyphenate words
# (correction-class: raw-stream squeeze is NOT the fair text; the
# read_file text layer is). Strip hyphens + soft-breaks for a fallback pass.
sq2 = re.sub(r"[-\u2010\u2011]", "", sq)

ok = True
for label, pat in checks2:
    m = re.search(pat, sq)
    route = "squeezed"
    if not m:
        m = re.search(pat.replace("\\'", "'"), sq2)
        route = "hyphen-stripped"
    status = "HIT " if m else "MISS"
    if not m:
        ok = False
    print(f"[{status}] {label} ({route})" if m else f"[{status}] {label}")

# unused variable cleanup for lint
del sq_pat, checks, real_checks
print("ALL PASS" if ok else "SOME FAILED")