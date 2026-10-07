# Strip WordPress page HTML to clean text: keep <html>→<body>, drop scripts/styles/nav,
# then emit readable lines for grep + provenance (house strip-*.py pattern).
import re, os, html as htmllib

outdir = os.path.dirname(os.path.abspath(__file__))
for name in ["s1-first-attempt", "l2", "l5", "th3", "th6", "c4", "book"]:
    src = os.path.join(outdir, name + ".html")
    if not os.path.exists(src):
        continue
    raw = open(src, encoding="utf-8", errors="replace").read()
    # cut to body
    m = re.search(r"<body[^>]*>(.*)</body>", raw, re.S | re.I)
    body = m.group(1) if m else raw
    body = re.sub(r"<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    # block tags → newline markers
    body = re.sub(r"</(p|div|h1|h2|h3|h4|h5|h6|li|tr|blockquote|figcaption)>", "\n", body, flags=re.I)
    body = re.sub(r"<br[^>]*>", "\n", body, flags=re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    body = htmllib.unescape(body)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in body.split("\n")]
    lines = [ln for ln in lines if ln]
    out = "\n".join(lines)
    dst = os.path.join(outdir, name + "-clean.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"{name}-clean.txt: {len(out)} chars, {len(lines)} lines")