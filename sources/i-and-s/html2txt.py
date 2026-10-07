"""Extract readable text from HTML commentaries into .txt files (strip scripts/styles/tags)."""
import re, html, sys

def html2txt(path, out):
    t = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script[\s\S]*?</script>", " ", t, flags=re.I)
    t = re.sub(r"<style[\s\S]*?</style>", " ", t, flags=re.I)
    t = re.sub(r"<head[\s\S]*?</head>", " ", t, flags=re.I)
    t = re.sub(r"<nav[\s\S]*?</nav>", " ", t, flags=re.I)
    t = re.sub(r"<footer[\s\S]*?</footer>", " ", t, flags=re.I)
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</p>", "\n\n", t, flags=re.I)
    t = re.sub(r"</h[1-6]>", "\n\n", t, flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    open(out, "w").write(t)
    print(out, len(t))

html2txt("taa-stupidity-geist.html", "taa-stupidity-geist.txt")
html2txt("taa-brief-notes.html", "taa-brief-notes.txt")
html2txt("ea-forum-notes.html", "ea-forum-notes.txt")
html2txt("pli-norris-heading.md" if False else "is-full.txt", "skip")