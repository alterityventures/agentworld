#!/usr/bin/env python3
"""verify-borglibrary-quotes.py — literary-geometry wing (run 61, t_82eb1486).
Full-span census of quotes in sources/literary-geometry/borges-library.md §1-§3,
exact-matched (dual-grade) against on-disk artifacts. Pattern follows
verify-endosymbiosis-quotes.py / verify-wvm-spans.py (runs 58/61).

Grades:
  A strict : whitespace-collapse + dehyphenation + space-before-punct strip.
  B flat   : ALL whitespace + hyphens removed (glaze fallback; reported).
  D dual   : span must appear in TWO independent hosts (Spanish originals).
Exit 0 iff every check passes. Repairs require naming the class in the model file.
"""
import re, sys, math, zlib, html, collections

ROOT = '/Users/curtisfox/agentworld/sources/literary-geometry/'
P = ROOT + 'primary/'

def norm_a(s):
    s = re.sub(r'(\w)-\s*(\w)', r'\1\2', s)
    s = re.sub(r'\s+([,.;:!?])', r'\1', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def norm_b(s):
    return re.sub(r'[\s\-]+', '', s)

def load_text(path, is_html):
    raw = open(path, encoding='utf-8', errors='replace').read()
    if is_html:
        raw = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', raw, flags=re.S | re.I)
        raw = re.sub(r'<[^>]+>', ' ', raw)
        raw = html.unescape(raw)
    return raw

ARTS = {
    'A1': load_text(P + 'borges-library-of-babel-irby.html', True),
    'A3': open(P + 'millen-bridges-2015-gallery-layout.txt', encoding='utf-8').read(),
    'A4': open(P + 'basile-tar-for-mortar-punctum.txt', encoding='utf-8').read(),
    'A6': load_text(P + 'libraryofbabel-info-about.html', True),
    'A8': open(P + 'butler-mall-bloch-p17-search-transcript.txt', encoding='utf-8').read(),
}
A2_HOSTS = [
    load_text(P + 'es-babel-ciudadseva.html', True),
    load_text(P + 'es-babel-literatura-us.html', True),
]

# (artifact, span, label, grade, fragments_optional)
# A span may be a single string or a list of fragments (each must match).
SPANS = [
    # --- §1: Irby English (A1) ---
    ('A1', "There are five shelves for each of the hexagon’s walls; each shelf contains thirty-two books of uniform format; each book is of four hundred and ten pages; each page, of forty lines, each line, of some eighty letters which are black in color.",
     "S1 shelves/pages/lines/letters", 'A', None),
    ('A1', "The orthographical symbols are twenty-five in number.",
     "S1 twenty-five symbols", 'A', None),
    ('A1', "These two signs, the space and the twenty-two letters of the alphabet are the twenty-five sufficient symbols enumerated by this unknown author.",
     "S1 editor footnote", 'A', None),
    ('A1', "In the vast Library there are no two identical books.",
     "S1 no-two-identical", 'A', None),
    ('A1', "From these two incontrovertible premises he deduced that the Library is total and that its shelves register all the possible combinations of the twenty-odd orthographical symbols (a number which, though extremely vast, is not infinite)",
     "S1 totality", 'A', None),
    ('A1', "four hundred and ten pages of inalterable MCV’s",
     "S1 MCV counterexample", 'A', None),
    ('A1', "The Library is a sphere whose exact center is any one of its hexagons and whose circumference is inaccessible.",
     "S1 sphere dictum", 'A', None),
    ('A1', "The Library is unlimited and cyclical.",
     "S1 Irby rendering (delta: periódica)", 'A', None),
    # --- §1: Spanish (A2, dual-host) ---
    ('A2D', ["cada libro es de cuatrocientas diez páginas; cada página, de cuarenta renglones; cada renglón, de unas ochenta letras",
              "las veintidós letras del alfabeto",
              "La biblioteca es ilimitada y periódica.",
              "los mismos volúmenes se repiten en el mismo desorden (que, repetido, sería un orden: el Orden)"],
     "S1 Spanish originals (4 fragments, dual-host)", 'D', None),
    # --- §1: Bloch p.17 via Butler transcript (A8, witness class) ---
    ('A8', ["we conclude each book consists of 410 * 40 *",
             "80 = 1,312,000 orthographic symbols; that is, we may consider a book as consisting of 1,312,000 slots to be filled with orthographic symbols",
             "It follows immediately that there are 25",
             "distinct books in the Library. That's it"],
     "S1 Bloch p.17 (4 fragments; transcript line-wrap drops exponent; STRAIGHT apostrophe; fragment ends BEFORE the essay's closing quote-mark)", 'A', None),
    # --- §2: Millen Bridges (A3) ---
    ('A3', "Borges’ description of the connectivity between galleries is both incomplete and inconsistent.",
     "S2 connectivity problem", 'A', None),
    ('A3', "A friend of mine whose native language is Spanish says that the original Spanish text has been accurately translated, leaving us in doubt as to Borges’ intent for the other free side.",
     "S2 second-exit ambiguity", 'A', None),
    ('A3', ["In an interview",
            "reported in [4]",
            "Borges said that he chose the hexagonal shape for galleries because hexagons, unlike circles, can be packed without leaving spaces in between."],
     "S2 packing interview (3 fragments; Bridges page-break/footer interleave named)", 'A', None),
    ('A3', "one can find pairs of neighboring hexagons on a path-connected floor such that the shortest path between them on the same floor can be arbitrarily large (in an infinite library).",
     "S2 strong inaccessibility (Millen's paraphrase of Bloch)", 'A', None),
    ('A3', "The maximum walking distance from one gallery to an adjacent one is 6.",
     "S2 max-walk-6 (Millen Fig-5 plan)", 'A', None),
    ('A3', "Figure 2 is efficient – the maximum necessary walking distance between two adjacent hexagons is 6.",
     "S2 max-walk-6 (Bloch Fig-2 construction; en-dash per artifact)", 'A', None),
    ('A3', "every gallery is reachable by foot in a time proportional to the geometric distance from the starting gallery.",
     "S2 abstract efficiency", 'A', None),
    ('A3', "by relaxing two troublemaking constraints in a natural way",
     "S2 relaxation phrase", 'A', None),
    # --- §3: Basile book (A4) ---
    ('A4', "totality itself is essentially incomplete.",
     "S3 totality incomplete", 'A', None),
    ('A4', "my project resembles Borges’s library only by mirroring its failure.",
     "S3 mirroring failure", 'A', None),
    ('A4', "was imagined by its author as self-contradictory in every aspect",
     "S3 self-contradictory", 'A', None),
    ('A4', "a faithful recreation of an impossible dream.",
     "S3 impossible dream", 'A', None),
    ('A4', "contains every possible page of 3,200 characters, using a character set of the twenty-six lower case letters, space, comma, and period.",
     "S3 Basile site parameters (dehyphenates pe-/riod)", 'A', None),
    ('A4', "A text exists in what Borges calls an infinite dialogue with its recipients",
     "S3 infinite dialogue (reader-relation anchor)", 'A', None),
    # --- §3: site About (A6) ---
    ('A6', "We do not simply generate and store books as they are requested - in fact, the storage demands would make that impossible. Every possible permutation of letters is accessible at this very moment in one of the library's books, only awaiting its discovery.",
     "S3 A6 perpetuity (STRAIGHT apostrophe per artifact locus; page mixes glyph classes)", 'A', None),
    ('A6', "At present it contains all possible pages of 3200 characters",
     "S3 A6 3200 claim", 'A', None),
]

def check_span(art, span, grade):
    if isinstance(span, list):
        results = [check_span(art, s, grade) for s in span]
        return all(ok for ok, _ in results), [
            g for ok, g in results if ok and isinstance(g, str)]
    na, nb = norm_a(art), norm_b(art)
    if norm_a(span) in na:
        return True, 'A'
    if norm_b(span) in nb:
        return True, 'B'
    return False, None

passed, failed, grades = 0, [], []
for art_key, span, label, grade, _ in SPANS:
    if art_key == 'A2D':
        hits = [h for h in A2_HOSTS if check_span(h, span, 'A')[0]]
        if len(hits) >= 2:
            passed += 1
            grades.append('D2')
        else:
            failed.append((label, f"dual-host FAILED (matched in {len(hits)} host(s))"))
        continue
    art = ARTS[art_key]
    ok, g = check_span(art, span, grade)
    if ok:
        passed += 1
        if isinstance(g, list):
            grades.extend(x for x in g if isinstance(x, str))
        elif isinstance(g, str):
            grades.append(g)
        else:
            grades.append('A')
    else:
        failed.append((label, art_key))

print(f"SPAN CENSUS: {passed}/{len(SPANS)} PASS (grades used: {collections.Counter(grades)})")
for label, why in failed:
    print("FAIL:", label, "|", why)

# ---------- arithmetic rows ----------
def close(x, y, tol=1.0):
    return abs(x - y) <= tol

rows = []
rows.append(("410*40*80 == 1,312,000", 410 * 40 * 80 == 1312000))
logN = 1312000 * math.log10(25)
rows.append(("log10(25^1312000) ≈ 1,834,097.3", close(logN, 1834097.29, 0.01)))
rows.append(("25^1312000 % 640 != 0 (residue hexagon)",
             (pow(25, 1312000, 640)) != 0))
print("residue r = 25^1,312,000 mod 640 =", pow(25, 1312000, 640))
lg = math.lgamma(1312000 + 1) - math.lgamma(17) - math.lgamma(1312000 - 16 + 1)
rows.append(("log10 C(1312000,16) ≈ 84.6 (>10^84 strict)", close(lg / math.log(10), 84.6, 0.1)))
rows.append(("log10(29^3200) ≈ 4679.7 (About '10^4677'",
             close(3200 * math.log10(29), 4679.7, 0.5)))
for name, ok in rows:
    print(("PASS " if ok else "FAIL "), name)

# ---------- B-LG-1 census arm ----------
def zr(path):
    b = open(path, 'rb').read()
    return len(zlib.compress(b, 9)) / len(b)

plate = open(P + 'babel-plate-run61/plate.pbm', 'rb').read()
plate_body = plate[plate.find(b'4\n') + 2:]
plate_ratio = len(zlib.compress(plate_body, 9)) / len(plate_body)
prose = [zr('/Users/curtisfox/agentworld/NOTES.md'),
         zr(P + 'millen-bridges-2015-gallery-layout.txt'),
         zr(P + 'basile-tar-for-mortar-punctum.txt'),
         zr(P + 'pybel-library_of_babel.py')]
census_ok = plate_ratio < min(prose)
print(("PASS " if census_ok else "FAIL "),
      f"B-LG-1 arm-1: plate zlib {plate_ratio:.4f} below min prose {min(prose):.4f}")

total_checks = len(SPANS) + len(rows) + 1
total_pass = passed + sum(1 for _, ok in rows if ok) + int(census_ok)
print(f"TOTAL: {total_pass}/{total_checks}")
sys.exit(0 if (not failed and all(ok for _, ok in rows) and census_ok) else 1)