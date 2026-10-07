#!/usr/bin/env python3
"""Round 2: E5 from API-parse JSON; Kline English from HTML; PF Torso."""
import html as htm
import json
import os
import re

R = os.path.expanduser("~/agentworld/sources/will-thread/primary/rilke")
os.chdir(R)

# ---------- E5: the API JSON text field is rendered HTML; strip tags ----------
j = json.load(open("ws-api-fuenfte.json", encoding="utf-8"))
t = j["parse"]["text"]
t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
t = re.sub(r"<[^>]+>", "\n", t)
t = htm.unescape(t)
lines = [re.sub(r"\s+", " ", l).strip() for l in t.split("\n")]
# keep poetry lines + line-number artifacts; drop nav junk
keep = []
for l in lines:
    if not l or l in ("<<<", ">>>"):
        continue
    if re.match(r"^(Autor|Titel|Untertitel|Herausgeber|Auflage|Verlag|Drucker|Erscheinungsort|Übersetzer|Originaltitel|Originalherkunft|QUELLE|KURZBESCHREIBUNG|SONSTIGES|ENTSTEHUNG|ERSCHEINUNG|Bearbeitungsstand|Wikipedia|Bild|Quelle|Kurzbeschreibung|aus:)", l):
        continue
    keep.append(l)
clean = "\n".join(keep)
open("ws-e5-clean.txt", "w", encoding="utf-8").write(clean)
print("E5 lines:", len(keep), "| Baum:", clean.count("Baum"), "| L-markers sample:", re.findall(r"\b\d\d\b", clean)[:12])

# ---------- Kline: full English ----------
raw = open("kline-html.html", encoding="utf-8", errors="replace").read()
t = re.sub(r"<script.*?</script>", " ", raw, flags=re.S | re.I)
t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
t = re.sub(r"</p>", "\n\n", t, flags=re.I)
t = re.sub(r"<[^>]+>", " ", t)
t = htm.unescape(t)
t = re.sub(r"[ \t\r\f]+", " ", t)
t = re.sub(r"\n{3,}", "\n\n", t)
open("kline-duino-elegies-en.txt", "w", encoding="utf-8").write(t)
print("Kline chars:", len(t), "| cried-out:", t.count("if I cried out"),
      "| Every Angel:", t.count("Every Angel"),
      "| praise:", t.count("praise"),
      "| change-your-life:", t.lower().count("change your life"))

# ---------- PF torso ----------
raw = open("pf-torso.html", encoding="utf-8", errors="replace").read()
print("PF torso has fragment:", raw.count("fragment"), "| title:")
m = re.search(r"<title>([^<]*)", raw)
print(" ", m.group(1) if m else "?")