"""sync-census-notes2-r104.py — the entry-file's census §6 repair, the
EXACT landed text (the wrap-form matched against the live bytes; the
first sync's needle was the DRAFT's wrap)."""
import os

HERE = os.path.expanduser("~/agentworld/sources/battery-runner")
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

OLD = """ONLY — 33 recorded (23 sweep [6 L1 + 14 route + 5 certified + 2
discriminator re-reads + 1 D1 + the 2_epoch rider] + 4 camel-llama
+ 3 unused-census + 15 hole-config probes + 2 terminal re-reads +
2 follow-up probes = census §6 of the entry; every capture set
persisted in committed jsons: r104-camel-llama / r104-unused-census
/ r104-watch-sweep11 / r104-headline / r104-hole-consensus /
r104-holes-config / r104-config-route-followup / r104-config-terminal
+ the pure-compute records); the censuses + decompositions + checks"""

NEW = """ONLY — 53 recorded [the D53-RECONCILED census; the first-draft 33
named: it missed the config set's own count (17, not 15) + the
page-crawl's fetch shape (5 fetches + 1 org read = the 6-page
crawl) + the follow-up's 4] (23 sweep [5 L1-fetches + 1 org read +
14 route + 5 certified + 2 discriminator re-reads + 1 D1 + the
2_epoch rider] + 4 camel-llama + 3 unused-census + 17 config probes
+ 2 terminal re-reads + 4 follow-up probes = census §6 of the
entry; every capture set persisted in committed jsons:
r104-camel-llama / r104-unused-census
/ r104-watch-sweep11 / r104-headline / r104-hole-consensus /
r104-holes-config / r104-config-route-followup / r104-config-terminal
+ the pure-compute records); the censuses + decompositions + checks"""

n = t.count(OLD)
if n != 1:
    raise SystemExit(f"old-wrap count = {n} (want 1)")
t2 = t.replace(OLD, NEW)
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(t2)
print("entry census repaired: 33 -> 53 with the D53 disclosure;", )
print("53 recorded count:", t2.count("53 recorded"))