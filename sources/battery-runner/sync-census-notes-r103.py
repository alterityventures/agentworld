"""sync-census-notes-r103.py — the disclosed in-entry sync: the NOTES
entry's + HANDOFF's fetch-census lines move 25 -> 31 (the D47
amendment; the entry's byte-frozen-first-commit principle handled by
this being PRE-commit — all three surfaces land consistent at the
same commit)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))

# --- NOTES (idempotent form: the first pass already applied the
# three replacements — verify the landed state instead of re-hitting) ---
t = open(NOTES, encoding="utf-8").read()
i103n = t.find("research cron run 103")
i102n = t.find("research cron run 102 (~03:2x")
tblock = t[i103n:i102n]
assert "31 recorded" in tblock, "entry census not yet synced"
assert "FINAL = 2 camel-pair" in tblock, "entry intro census not synced"
assert "31 recorded as reconciled" in tblock, "entry fence not synced"
print("NOTES census verified synced (25 -> 31, first-pass form)")
h = open(HANDOFF, encoding="utf-8").read()
o1 = ("LANDED THIS RUN ($0; 25 recorded fetches, HF-org-API ONLY — the\n"
      "camel-pair's 2 + the sweep's 23 [6 L1 + 14 route + 5 certified + 2\n"
      "discriminator re-reads + 1 D1]; every capture set persisted):")
n1 = ("LANDED THIS RUN ($0; 31 recorded fetches, HF-org-API ONLY — the\n"
      "D47-reconciled form [first draft 25: omitted the '2_epoch'\n"
      "rider re-read +1, miscategorized the legs]: camel-pair 2 + 6 L1\n"
      "+ 14 route + 5 certified + 2 discriminator + 1 rider + 1 D1;\n"
      "every capture set persisted):")
assert o1 in h, "handoff census line wrap mismatch"
h = h.replace(o1, n1, 1)
o2 = ("ONLY — 25 recorded, every capture\nset persisted in committed jsons")
n2 = ("ONLY — 31 recorded (D47-reconciled), every capture\nset persisted in committed jsons")
assert o2 in h, "handoff fence line wrap mismatch"
h = h.replace(o2, n2, 1)
assert h.count("25 recorded") == 0
open(HANDOFF, "w", encoding="utf-8").write(h)
print("HANDOFF census synced (25 -> 31, disclosed)")