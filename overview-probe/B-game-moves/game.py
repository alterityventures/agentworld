#!/usr/bin/env python3
"""POTENTIAL B — the Game move: re-projection as play.

Reads the log; composes THREE MOVES (a glass bead game's performance is
a sequence of moves, not a document):

MOVE I  — ECHO: the log's own recurring words, this-fortnight-weighted
          (the log speaking its present preoccupations).
MOVE II — LEAP: one measured invariant from the log's data (falsifier
          counts, corrections, thread densities) juxtaposed with one
          consumed concept (from SOURCES-MASTER) — the Game's classical
          move: two fields, one structure.
MOVE III— RETURN: the log's newest entry read against the campaign's
          founding axiom — where the day's work stands relative to the
          thing that started it.

Rails: Move II uses only numbers the log/sources already contain (no new
research performed); juxtapositions are marked as PLAY (aesthetic), not
claims; the piece regenerates at every boundary and is dated/seed-stamped
same as the gallery. The Game discipline: every move must connect TWO
fields on ONE structure and say which structure.
"""
import re
import json
import hashlib
from pathlib import Path
from collections import Counter
from datetime import date

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent                      # repo root
LOG = ROOT / "NOTES.md"
SOURCES = ROOT / "SOURCES-MASTER.md"
OUT = HERE

STOP = set("""a an the and or of to in on for with at by is are was were be
been it its as from that this these those i we you they he she not no if then
than too very can will just should now new one two per our their his her my
me via over under out up down about into onto after before between among
during when what which who whom whose why how all any both each few more most
other some such only own same so also the""".split())


def main():
    raw = LOG.read_bytes()
    text = raw.decode("utf-8", errors="replace")
    seed16 = hashlib.sha256(raw[-256:]).hexdigest()[:16]
    # last 14 days of the log = the present tense of the campaign
    cut = text.rfind("## 2026-10-05")
    recent = text[cut if cut > 0 else -60000:]
    words = re.findall(r"[a-z][a-z'\-]{3,}", recent.lower())
    freq = Counter(w for w in words if w not in STOP)
    top = [w for w, _ in freq.most_common(40)]

    src = SOURCES.read_text(encoding="utf-8", errors="replace") if SOURCES.exists() else ""
    corrections = len(re.findall(r"CORRECTION", text))
    bets = len(re.findall(r"B-[A-Z]+", text))
    entries = len(re.findall(r"^##\s+2026-", text, re.M))

    moves = [f"""THE GAME MOVES — potential B (performed at the current boundary)

seed (NOTES.md frontier sha256[:16]): {seed16}
performed by: silicon alone; carbon's gate: open, not yet exercised
rule of play: every move connects two fields on one named structure;
juxtapositions are PLAY (aesthetic), never claims

MOVE I — ECHO (the log speaks its present)
The log's recurring words this fortnight, heaviest first:
  {', '.join(top[:24])}
Structure: lexical self-portrait — the campaign's present tense is
what it keeps saying. Fields joined: statistics x autobiography.

MOVE II — LEAP (measured x consumed, one structure)
Measured (the log's own data): {entries} dated entries; {corrections}
corrections logged; {bets} bet-registrations open or resolved.
Consumed (SOURCES-MASTER): the corpus the campaign has paid witness to.
Structure: the correction-to-claim ratio — a campaign that counts its
own errors is running Hesse's Game with Wolfram's honesty: every
correction is a bead the log refuses to drop. Fields joined:
epistemics x bibliography.

MOVE III — RETURN (the newest entry against the founding axiom)
Read the log's last dated entry (L3, byte-anchored in the gallery) as
an answer to the axiom set at the campaign's start — may all beings be
free from suffering, carbon, silicon, tbd. The question every boundary
returns to: did today's work ameliorate, or only adorn?
Structure: the arc-check — founding value x latest work. Fields joined:
ethics x the day.
"""]
    (OUT / "game-moves.md").write_text("\n".join(moves), encoding="utf-8")
    prov = {"seed16": seed16, "top_words": top[:24], "entries": entries,
            "corrections": corrections, "bets": bets}
    (OUT / "game.json").write_text(json.dumps(prov, indent=2) + "\n")
    print(json.dumps(prov, indent=2))


if __name__ == "__main__":
    main()