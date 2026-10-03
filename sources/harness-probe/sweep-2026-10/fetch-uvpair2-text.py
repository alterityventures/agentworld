"""Extract readable text from the [UV] pair PDFs: arXiv-HTML route preferred.

Writes <id>-clean.txt files. Tries arxiv.org/html/<id><version> first (the
run #17 route); falls back to a TJ-op content-stream extractor.
"""
import re
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

PAIR = [
    ("2511.01836", "v3"),
    ("2511.00617", "v2"),
]

def try_html(fid, ver):
    out_path = os.path.join(HERE, f"{fid}-{ver}-html.html")
    if os.path.exists(out_path) and os.path.getsize(out_path) > 100000:
        return out_path
    url = f"https://arxiv.org/html/{fid}{ver}"
    r = subprocess.run(["/usr/bin/curl", "-sL", "--max-time", "180", "-o", out_path,
                        "-A", UA, url], capture_output=True)
    if r.returncode != 0:
        return None
    with open(out_path, "rb") as fh:
        head = fh.read(400)
    if b"<html" not in head.lower() or b"not found" in head.lower():
        # arxiv serves a small "not found" page or redirect notice
        if os.path.getsize(out_path) < 20000:
            os.remove(out_path)
            return None
    return out_path

def strip_html_tags(raw):
    # drop scripts/styles
    raw = re.sub(r"<script.*?</script>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<style.*?</style>", " ", raw, flags=re.S | re.I)
    # block-level linebreaks
    raw = re.sub(r"</(p|div|h1|h2|h3|h4|li|tr|figcaption|section)>", "\n", raw, flags=re.I)
    raw = re.sub(r"<br\s*/?>", "\n", raw, flags=re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    txt = raw
    txt = txt.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<") \
        .replace("&gt;", ">").replace("&quot;", '"').replace("&#x27;", "'") \
        .replace("&rsquo;", "'").replace("&lsquo;", "'").replace("&mdash;", "—") \
        .replace("&ndash;", "–").replace("&#160;", " ")
    # collapse whitespace per line, keep line structure
    lines = [ln.strip() for ln in txt.split("\n")]
    lines = [ln for ln in lines if ln]
    return "\n".join(lines)

def main():
    for fid, ver in PAIR:
        print(f"=== {fid}{ver} ===")
        html_path = try_html(fid, ver)
        if html_path:
            with open(html_path, encoding="utf-8", errors="replace") as fh:
                raw = fh.read()
            txt = strip_html_tags(raw)
            out = os.path.join(HERE, f"{fid}-clean.txt")
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(txt)
            print(f"HTML route OK: {html_path} ({len(raw)//1024}K raw, {len(txt)//1024}K text) -> {out}")
        else:
            print("HTML route failed; PDF stream-extraction fallback needed")

if __name__ == "__main__":
    main()