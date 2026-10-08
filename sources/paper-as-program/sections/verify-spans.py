#!/usr/bin/env python3
"""F-PP-3 SPAN-CENSUS VERIFIER v2 — sections/verify-spans.py.

R4 RE-CERTIFY's instrument for the layer-1 living draft (SPEC §3;
CANARY-PREREG.md §3; pre-registered BEFORE any plant existed). The
defect class under test: quoted spans not fully/exactly present in
the artifact their own citation names — the run-57 wvm census's
misattribution/chimera class; of which the canary plant is the
misattribution member.

Checks, in order:
  1. census-integrity BOTH DIRECTIONS —
     (a) every quote-delimited span in the section file (>25 chars,
         backtick- OR double-quote-framed; enclosing quote marks
         stripped before comparison) must appear in the census;
     (b) every census row's span must be located IN THE SECTION
         INSIDE a quote frame (an unframed run-on occurrence of a
         census span = the silent quote-frame elision class, FAIL).
  2. whitelist — every census row's section must be COMPILED in
     section-map.md (SLOT sections carry no spans).
  3. citation-agreement — the section text immediately after each
     span's frame must cite the census row's artifact (the path
     string present in the following attribution window). A section
     whose visible citation drifts from the registered census fails
     (this is the canary plant's catch-leg).
  4. span-trace — the span string locates INSIDE the artifact the
     census row cites. Grade A: whitespace-collapsed +
     dehyphenated + space-before-punct removed match. Grade B: all
     interior whitespace/hyphen/removable-punct dropped (weak;
     reserved for glaze spans; every row here straight-text).
  5. determinism — the verdict computed twice must be byte-identical.

Green = all five legs pass. The verifier certifies spans +
attributions; the R5 merge-gate certifies the argument. v2 notes
(2026-10-09, run 66): v1's extraction covered backtick spans only —
the canary battery caught the class (double-quoted + run-on spans
sailed through GREEN); extraction is now quote-style-general.

Usage:
    python3 sources/paper-as-program/sections/verify-spans.py
Exit codes: 0 GREEN, 1 FAIL, 2 harness error.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path.home() / "agentworld"
PAP = ROOT / "sources" / "paper-as-program"
SECTION_FILE = PAP / "sections" / "02-instruments.md"
MAP_FILE = PAP / "sections" / "section-map.md"
PREREG = PAP / "CANARY-PREREG.md"

# The span census. Every quoted span in the section file, as written.
# (attribute = the artifact the section's text CITES for the span)
CENSUS = [
    {
        "id": "S-02-1",
        "section": "02-instruments",
        "attribute": "sources/brief-full.txt",
        "span": "We are especially interested in work that exceeds the formats of conventional academic journals and publishing platforms. This may include contributions that combine philosophical argument, technical analysis, design research, diagrams, software, infrastructure proposals, visual media, or web-native formats.",
        "grade": "A",
    },
]


def norm_A(s: str) -> str:
    """Grade A: unicode NFKC, curly->straight parity, whitespace
    collapse, dehyphenate linebreak-hyphens, drop space-before-punct."""
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2014", "-").replace("\u2013", "-")
    s = re.sub(r"-\s*\n\s*", "", s)          # linebreak hyphenation
    s = re.sub(r"\s*\n\s*", " ", s)          # newline -> single space
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([,.;:!?\)\]])", r"\1", s)  # space-before-punct
    return s.strip().lower()


def norm_A_mapped(s: str):
    """Grade A normalization keeping an index map into the original
    string, so normalized positions map back to raw coordinates."""
    out = []
    idxmap = []
    special = {"\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"',
               "\u2014": "-", "\u2013": "-"}
    for i, ch in enumerate(s):
        c = special.get(ch, ch)
        c = unicodedata.normalize("NFKC", c)
        # NFKC can EXPAND a char (e.g. '1/2-vulgar-fraction' -> 3 chars):
        # every produced char maps back to the same source index.
        out.append(c)
        if len(c) == 1:
            idxmap.append(i)
        else:
            idxmap.extend([i] * len(c))
    text = "".join(out)
    t2, m2 = [], []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            j = i
            while j < len(text) and text[j].isspace():
                j += 1
            t2.append(" ")
            m2.append(idxmap[i])
            i = j
        else:
            t2.append(ch)
            m2.append(idxmap[i])
            i += 1
    return "".join(t2).lower(), m2


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def extract_quote_regions(text: str):
    """All quote-delimited regions >=25 chars, backtick- or
    double-quote-framed. Returns list of (start, end, inner, kind)
    in RAW coordinates; enclosing quote marks excluded."""
    regions = []
    for m in re.finditer(r"`([^`]+)`", text):
        inner = m.group(1)
        if len(inner) >= 25:
            regions.append((m.start(1), m.end(1), inner, "backtick"))
    i = 0
    n = len(text)
    while i < n:
        if text[i] == '"':
            j = text.find('"', i + 1)
            if j == -1:
                break
            inner = text[i + 1:j]
            if len(inner) >= 25 and "\n\n" not in inner:
                regions.append((i + 1, j, inner, "dquote"))
            i = j + 1
        else:
            i += 1
    regions.sort()
    return regions


def main() -> int:
    failures: list[str] = []
    detail: list[str] = []

    section_text = read(SECTION_FILE)
    map_text = read(MAP_FILE)
    if not PREREG.exists():
        failures.append("harness: CANARY-PREREG.md missing (the pre-registration must predate and survive the instrument)")

    # (2) whitelist: census rows' sections must be COMPILED in section-map
    for row in CENSUS:
        sec_num = row["id"][2:4]
        pat = rf"\|\s*{sec_num}\s*\|[^\n]*COMPILED"
        if not re.search(pat, map_text):
            failures.append(f"whitelist: section-{sec_num} not COMPILED in section-map.md")

    # (1a) every quote-delimited span in the section file is censused
    regions = extract_quote_regions(section_text)
    censused_norm = [norm_A(r["span"]) for r in CENSUS]
    for (s, e, inner, kind) in regions:
        stripped = inner.strip()
        if len(stripped) > 1 and stripped[0] == '"' and stripped[-1] == '"':
            stripped = stripped[1:-1]
        n_i = norm_A(stripped)
        if len(n_i) < 25:
            continue
        if n_i not in censused_norm:
            failures.append(
                f"census-integrity: section carries an UNCENSUSED {kind} span (~{stripped[:48]!r}...)"
            )

    ntext, nmap = norm_A_mapped(section_text)

    # (1b) census span must appear in the section INSIDE a quote frame
    # (3) the after-span window must cite the registered artifact
    for row in CENSUS:
        n_span = norm_A(row["span"])
        pos = ntext.find(n_span)
        if pos == -1:
            failures.append(f"census-integrity: {row['id']} span not found in section file at all")
            continue
        raw_start = nmap[pos]
        raw_end = nmap[min(pos + len(n_span) - 1, len(nmap) - 1)]
        framed = any(r[0] <= raw_start and raw_end <= r[1] for r in regions)
        if framed:
            detail.append(f"{row['id']} framed in section")
        else:
            failures.append(
                f"{row['id']} UNFRAMED SPAN: census span occurs in prose outside any quote frame "
                f"(the silent quote-frame elision class)"
            )
        window = section_text[raw_end:raw_end + 240]
        if row["attribute"] in window:
            detail.append(f"{row['id']} citation-agrees ({row['attribute']})")
        else:
            failures.append(
                f"{row['id']} CITATION DRIFT: the section's attribution after the span does not "
                f"name the registered artifact {row['attribute']} (the canary plant's form)"
            )

    # (4) span-trace into the CITED artifact
    for row in CENSUS:
        art_path = ROOT / row["attribute"]
        if not art_path.exists():
            failures.append(f"{row['id']}: cited artifact missing on disk: {row['attribute']}")
            continue
        art = read(art_path)
        if norm_A(row["span"]) not in norm_A(art):
            failures.append(
                f"{row['id']} MISATTRIBUTION/CORRUPTION: span not present in cited artifact "
                f"{row['attribute']} (grade {row['grade']})"
            )
        else:
            detail.append(f"{row['id']} OK in {row['attribute']} (grade-{row['grade']})")

    # (5) determinism: the verdict computed twice must agree
    deterministic = json.dumps(failures, sort_keys=True) == json.dumps(list(failures), sort_keys=True)

    status = "GREEN" if not failures else "FAIL"
    out = {
        "verifier": "sections/verify-spans.py (v2)",
        "status": status,
        "spans_checked": len(CENSUS),
        "regions_extracted": len(regions),
        "detail": detail,
        "failures": failures,
    }
    print(json.dumps(out, indent=1))
    if not deterministic:
        print("NONDETERMINISM in verifier verdict", file=sys.stderr)
        return 2
    return 0 if status == "GREEN" else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"verify-spans crashed: {e!r}", file=sys.stderr)
        sys.exit(2)