#!/usr/bin/env python3
"""Extract clean German + English texts from fetched HTML for the Rilke run.
Reads ws-*.html (Wikisource rendered w/ embedded wikitext) + kline-html.html +
pf-torso.html; writes clean .txt files + an anchor manifest."""
import html as htm
import json
import os
import re

R = os.path.expanduser("~/agentworld/sources/will-thread/primary/rilke")
os.chdir(R)

# ---------- 1. Wikisource: pull the embedded raw wikitext block ----------
# The rendered page embeds the source wikitext in a JS var (RILKE raw with
# {{Zeile|N}} templates = line numbers). Find the largest wikitext-looking blob.
def extract_wikitext(fn):
    raw = open(fn, encoding="utf-8", errors="replace").read()
    # wikitext lives in JS strings like "wgWikitext" or inside the <div> as
    # templates: hunt {{Zeile| occurrences' enclosing quotes
    idx = raw.find("Zeile|1}}")
    if idx == -1:
        idx = raw.find("Zeile|")
    blob = ""
    # find the JS string start: scan backwards for a quote char
    if idx != -1:
        start = raw.rfind('"', 0, idx)
        # walk forward to matching closing quote (\" escaped)
        i = start + 1
        buf = []
        while i < len(raw):
            c = raw[i]
            if c == "\\" and i + 1 < len(raw):
                buf.append(raw[i : i + 2])
                i += 2
                continue
            if c == '"':
                break
            buf.append(c)
            i += 1
        blob = "".join(buf)
    return blob

def wikitext_to_clean(wt):
    """Turn Wikisource wikitext into plain text with line markers L{N}."""
    if not wt:
        return ""
    t = wt
    t = t.replace("\\n", "\n")  # JS-escaped newlines
    t = re.sub(r"\{\{Zeile\|(\d+)\}\}", r"[L\1] ", t)
    t = re.sub(r"\{\{Seite\|(\d+)\}\}", r"[p.\1]", t)
    t = re.sub(r"\{\{(?:SperrSchrift|idt|center|big)\|([^}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{[^}]*\}\}", "", t)  # any leftover templates
    t = re.sub(r"'{2,5}", "", t)          # wiki bold/italic marks
    t = htm.unescape(t)
    lines = [l.strip() for l in t.split("\n")]
    lines = [l for l in lines if l]
    return "\n".join(lines)

elegies = {
    "e1": "ws-e1.html", "zweite": "ws-zweite.html", "dritte": "ws-dritte.html",
    "vierte": "ws-vierte.html", "fuenfte": "ws-fuenfte.html",
    "sechste": "ws-sechste.html", "siebente": "ws-siebente.html",
    "achte": "ws-achte.html", "neunte": "ws-neunte.html",
    "zehnte": "ws-zehnte.html",
}
manifest = {}
for key, fn in elegies.items():
    if not os.path.exists(fn):
        manifest[key] = {"missing": fn}
        continue
    wt = extract_wikitext(fn)
    clean = wikitext_to_clean(wt)
    out = f"ws-{key}-clean.txt"
    open(out, "w", encoding="utf-8").write(clean)
    manifest[key] = {
        "src": fn, "out": out, "wikitext_chars": len(wt),
        "clean_lines": clean.count("\n") + 1,
        "line_templates": wt.count("Zeile|") if wt else 0,
        "has_shrecklich": "schrecklich" in clean,
        "has_engel": "Engel" in clean,
    }
print(json.dumps(manifest, indent=1))