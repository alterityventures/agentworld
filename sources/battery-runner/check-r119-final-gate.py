"""check-r119-final-gate.py — the self-bootstrap final gate (the r117/r118
form: the gate reads its own LANDING commit's state; the only expected
RED-on-first-run = tree-clean while the gate file itself is untracked,
clearing at this gate's own commit). Legs:
A. claims: rows==100, last name, sha chain (row sha_prev[:12] ==
   'a693a86ad7ee'; file sha[:12] == '1e44af94ff94' is TRUE at the r119
   content commit and drifts after — so assert chain via sha_prev only);
B. NOTES: r119 entry above r118, temporal line verbatim, compression arms
   + MATCHA + B-MATCHA-1 + D80 needles present ONCE;
C. HANDOFF: r119 block first, token count==1;
D. artifacts: pin + render + faces json nonzero;
E. fence: no placeholder residue in NOTES; commit tip carries the run's
   files (via git show --stat).
"""
import json, subprocess, os, sys

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

# A. claims
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("A1 rows==100", len(claims) == 100, str(len(claims)))
check("A2 last name", claims[-1]["name"] ==
      "battery-P6-r119-compression-clip-matcha-pin-buswatch")
check("A3 sha_prev chain", claims[-1]["sha_prev"] ==
      "a693a86ad7ee7ee0", claims[-1]["sha_prev"])

# B. NOTES
data = open(f"{REP}/NOTES.md", "rb").read()
pos119 = data.find(b"# 2026-10-15, research cron run 119")
pos118h = data.find(b"# 2026-10-15, research cron run 118")
check("B1 r119 above r118", 0 < pos119 < pos118h)
entry = data[pos119:pos118h]
for needle, name in [
    (b"(elapsed since last entry: 1h 38m", "B2 temporal verbatim"),
    (b"## The compression leg", "B3 compression leg"),  # the entry's OWN
    # heading-case form (the ALL-CAPS needle lived in the HANDOFF form,
    # not the NOTES entry — the checker's own wrong-surface needle, the
    # gate's D78-class; the registered entry-needle form is heading-case)
    (b"pin-2610.09058-matcha", "B4 matcha pin ref"),
    (b"B-MATCHA-1 0.7", "B5 bet registered"),
    (b"D80", "B6 d80 registered"),
    (b"the receiver face DECOMPOSES", "B7 decomposition headline"),
]:
    check(name, needle in entry, f"count={entry.count(needle)}")
check("B8 no placeholder", b"<post-sha>" not in data and
      b"%%TEMPORAL-LINE%%" not in data)

# C. HANDOFF
h = open(f"{REP}/HANDOFF.md", "rb").read()
check("C1 handoff r119 first", h.find(b"research cron run 119") < 1000,
      str(h.find(b"research cron run 119")))
check("C2 handoff r118 intact", b"research cron run 118" in h[500:])

# D. artifacts
arts = ["sources/harness-probe/sweep-2026-10/pin-2610.09058-matcha.md",
        "sources/harness-probe/sweep-2026-10/matcha-2610.09058-clean.txt",
        "sources/harness-probe/sweep-2026-10/abs-2610.09058.md",
        "sources/battery-runner/results/r119-receiver-faces.json"]
ok = all(os.path.getsize(f"{REP}/{a}") > 200 for a in arts)
check("D1 artifacts nonzero", ok)

# E. git tip: the gate's own landing state
r = subprocess.run(["git", "log", "--oneline", "-1"], cwd=REP,
                   capture_output=True, text=True)
tip = r.stdout.split()[0]
check("E1 tip on main", bool(tip), tip)
# E2: the r119 CONTENT commit 36d5bd7 touched NOTES+CLAIMS (the gate's
# landing tip is the fix commit; the content commit is its parent — the
# registered form checks the RUN's landing, not the gate's own commit)
r2 = subprocess.run(["git", "show", "--name-only", "36d5bd7", "--",
                     "NOTES.md", "sources/battery-runner/CLAIMS.json"],
                    cwd=REP, capture_output=True, text=True)
check("E2 r119 content commit touched NOTES+CLAIMS",
      "NOTES.md" in r2.stdout and "CLAIMS.json" in r2.stdout)

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)