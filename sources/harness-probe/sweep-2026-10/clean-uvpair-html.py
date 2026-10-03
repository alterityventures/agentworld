#!/opt/homebrew/bin/python3.14
"""Extract readable text from the arXiv HTML renders fetched this run (run #21):

- jian-html.html      -> jian-clean.txt  (Ji-An 2505.13763v2, metacognitive
  monitoring/control of activations)
- binder-html.html    -> binder-clean.txt (Binder 2410.13787v1, Looking Inward)

Same route as extract-gilg-v3-text.py / clean-han-chalmers.py (run #17 law:
extraction failure != absence; arXiv-HTML render is the route-around).
"""
import html
import re
from pathlib import Path

BASE = Path("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10")

def clean(src: Path, dst: Path, sanity_terms):
    raw = src.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"(?s)<script.*?</script>", " ", raw)
    raw = re.sub(r"(?s)<style.*?</style>", " ", raw)
    raw = re.sub(r"<!--.*?-->", " ", raw)
    raw = re.sub(r"(?i)</(p|div|h[1-6]|li|tr|section|figcaption)>", "\n", raw)
    raw = re.sub(r"(?i)<br\s*/?>", "\n", raw)
    raw = re.sub(r'alttext="([^"]*)"', r" [MATH: \1] ", raw)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    raw = re.sub(r"[ \t]+", " ", raw)
    raw = re.sub(r"\n\s*\n+", "\n\n", raw)
    text = raw.strip()
    dst.write_text(text, encoding="utf-8")
    counts = " | ".join(f"{t}={text.lower().count(t.lower())}" for t in sanity_terms)
    print(f"wrote {len(text)} chars -> {dst.name} | sanity: {counts}")

clean(BASE / "jian-html.html", BASE / "jian-clean.txt",
      ["metacognitive", "neurofeedback", "activation", "in-context"])
clean(BASE / "binder-html.html", BASE / "binder-clean.txt",
      ["introspection", "privileged access", "self-prediction", "M1"])