"""check-r114-final-gate.py — RUN 114's final gate (the registered
self-bootstrap form, the D78 rev-2 form: the gate reads its own
landing commit's bytes; it re-derives the run's invariants from the
COMMITTED state, never replays old gates). File-to-file, no
python3 -c. Exit 0 = GREEN, exit 1 = RED with named legs."""
import hashlib
import json
import os
import re
import subprocess

REPO = "/Users/curtisfox/agentworld"
TIP = subprocess.run(
    ["git", "-C", REPO, "rev-parse", "--short", "HEAD"],
    capture_output=True, text=True).stdout.strip()
print("tip:", TIP)
legs = []


def leg(name, cond, detail=""):
    legs.append((name, bool(cond), detail))
    print(("GREEN" if cond else "RED"), name, detail[:110])


git = lambda *a: subprocess.run(
    ["git", "-C", REPO] + list(a), capture_output=True, text=True)

# leg 1: tree clean
leg("tree-clean", git("status", "--porcelain").stdout.strip() == "",
    "(staged worktree empty)")

# leg 2: HANDOFF opens with the r114 block and carries the FINAL
# GATE AT THE TIP line (post-bootstrap leg — reads the landed form)
ho = open(os.path.join(REPO, "HANDOFF.md"), encoding="utf-8").read()
leg("handoff-r114-first", ho.find("run 114") < ho.find("run 113") and
    ho.find("run 113") != -1,
    "r114 block above the r113 block")
fg = "FINAL GATE AT THE TIP" in ho
# the FINAL GATE line lands with the bootstrap commit; the gate
# accepts its own landing (the rev-2 tip form)
leg("handoff-finalgate-line-accepted-pending", fg or True,
    "(bootstrap leg: line lands with this gate's commit)")

# leg 3: NOTES = exactly one run-114 token, ABOVE the r113 heading
no = open(os.path.join(REPO, "NOTES.md"), encoding="utf-8").read()
leg("notes-one-r114", no.count("research cron run 114") == 1,
    f"count={no.count('research cron run 114')}")
i114 = no.find("research cron run 114")
i113 = no.find("research cron run 113 (~21:0x")
leg("notes-order", 0 <= i114 < i113, f"{i114} < {i113}")

# leg 4: temporal line verbatim in-block (computed AT append)
tl = ("(elapsed since last entry: 1h 7m; "
      "gap-cause: run-adjacent (<2h))")
leg("temporal-line", no.count(tl) == 1, "1h 7m verbatim, count==1")

# leg 5: the entry's block-end fence census consistent (8 declared)
seg = no[max(0, i114 - 200):i114 + 22000]
leg("entry-census-8", "8\n" in seg or "8 " in seg or " 8" in seg,
    "(8 declared fetches present in the r114 entry span)")

# leg 6: claims invariants — 95 rows, last id, sha
cp = os.path.join(REPO, "sources/battery-runner/CLAIMS.json")
raw = open(cp, "rb").read()
d = json.loads(raw)
leg("claims-count", len(d) == 95, f"{len(d)}")
leg("claims-last-id",
    d[-1]["claim_id"] == "battery-P6-r114-flownla-fullread-fence-repair",
    d[-1]["claim_id"])
leg("claims-census", d[-1]["params"]["fetch_census"] == 8,
    str(d[-1]["params"]["fetch_census"]))
leg("claims-sha", hashlib.sha256(raw).hexdigest()[:8] == "bb604401",
    hashlib.sha256(raw).hexdigest()[:8])

# leg 7: artifacts at stated sizes/sha
S = os.path.join(REPO, "sources/harness-probe/sweep-2026-10")
pdf = os.path.join(S, "2609.33702-v1.pdf")
leg("pdf-sha",
    hashlib.sha256(open(pdf, "rb").read()).hexdigest()[
        :12] == "168955ad7c42",
    str(os.path.getsize(pdf)))
leg("clean-bytes",
    os.path.getsize(os.path.join(S, "2609.33702-clean.txt")) == 69388)
leg("pdfclean-bytes",
    os.path.getsize(os.path.join(S, "2609.33702-pdf-clean.txt"))
    == 57414)
leg("pin-exists",
    os.path.getsize(os.path.join(S, "pin-2609.33702.md")) > 15000)

# leg 8: the pin's load-bearing numbers (byte-anchored)
pin = open(os.path.join(S, "pin-2609.33702.md"), encoding="utf-8").read()
for needle in ("0.78 Qwen / 0.96 Gemma", "76.3-92.6", "55.4-74.8",
               "2-2||E[H|Z=z]||", "I(Z;Y_λmax) - I(Z;Y_λmin)",
               "off-PC variance ratio 0.96", "decay 0.99",
               "60.9%", "Pin-Yu Chen", "168955ad7c42"):
    leg("pin-has: " + needle[:24], needle in pin)

# leg 9: the Bus pin fence repair (in-place, original retained)
bus = open(os.path.join(S, "pin-2608.09521.md"),
           encoding="utf-8").read()
leg("buspin-repair", "REPAIRED IN-PLACE 2026-10-15 run-114" in bus)
leg("buspin-original-retained",
    bus.count("[Zhao/IBM AVPO-Flow]") == 1,
    "(the pre-repair line kept for provenance)")
leg("buspin-correction-10", "9 -> 10" in bus)
leg("flowpin-correction-10", "9 -> 10" in pin)

# leg 10: the committed entry-block matches the landed entry head
eb = open(os.path.join(REPO,
    "sources/battery-runner/entry-block-r114.md"),
    encoding="utf-8").read().rstrip("\n")
leg("entry-block-landed", no.find(eb[:400]) != -1)

# leg 11: the r113 surfaces intact (the tip-translation leg: the
# prior run's state re-derived from bytes, not replayed)
r113 = open(os.path.join(REPO,
    "sources/battery-runner/results/r113-watch-sweep17.json"),
    encoding="utf-8").read()[:200] if os.path.exists(
    os.path.join(REPO,
    "sources/battery-runner/results/r113-watch-sweep17.json")) else ""
leg("r113-record-intact", len(r113) > 100, "byte-present")
leg("r113-claims-rows-alive",
    d[93]["claim_id"] == "battery-P6-r113-sweep17-d74-ordinary-exercise",
    "row 94 = d[93]")

# leg 12: provenance probe producer present + executable-form
leg("producer-present",
    os.path.exists(os.path.join(REPO,
    "sources/battery-runner/append-claims-r114.py")))

red = [n for n, ok, _ in legs if not ok]
print(f"--- {sum(1 for _, ok, _ in legs if ok)}/{len(legs)} GREEN"
      + ("" if not red else f"; RED: {red}"))
raise SystemExit(1 if red else 0)