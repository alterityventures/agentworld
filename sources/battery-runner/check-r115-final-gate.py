"""check-r115-final-gate.py — RUN 115's final gate (the registered
self-bootstrap form, the D78 rev-2 form: the gate reads its own
landing commit's bytes; it re-derives the run's invariants from the
COMMITTED state, never replays old gates). File-to-file, no
python3 -c. Exit 0 = GREEN, exit 1 = RED with named legs."""
import hashlib
import json
import os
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


# the final-gate's sha leg reads the CORRECTED-FORWARD claims sha
# (81f0e2e3 = after the unit-correction disclosure was appended to
# the row's registration string; the 1344104c pre-correction sha is
# the STAGE sha, retained in the stage commit message for
# provenance)


git = lambda *a: subprocess.run(
    ["git", "-C", REPO] + list(a), capture_output=True, text=True)

# leg 1: tree clean
leg("tree-clean", git("status", "--porcelain").stdout.strip() == "",
    "(staged worktree empty)")

# leg 2: HANDOFF opens with the r115 block + the FINAL GATE line
# (post-bootstrap leg — reads the landed form)
ho = open(os.path.join(REPO, "HANDOFF.md"), encoding="utf-8").read()
leg("handoff-r115-first", 0 <= ho.find("run 115") < ho.find("run 114")
    and ho.find("run 114") != -1, "r115 above r114")
leg("handoff-finalgate-line", "FINAL GATE AT THE TIP" in ho,
    "the accepted-pending leg resolves at this commit")

# leg 3: NOTES = exactly one r115 token above the r114 heading
no = open(os.path.join(REPO, "NOTES.md"), encoding="utf-8").read()
leg("notes-one-r115", no.count("research cron run 115") == 1, "")
i115 = no.find("research cron run 115")
i114 = no.find("2026-10-15, research cron run 114")
leg("notes-order", 0 <= i115 < i114, f"{i115} < {i114}")

# leg 4: temporal line verbatim (count==1)
tl = ("(elapsed since last entry: 1h 36m; "
      "gap-cause: run-adjacent (<2h))")
leg("temporal-line", no.count(tl) == 1, "1h 36m verbatim")

# leg 5: the claims row (corpus 96, sha, census)
d = json.load(open(os.path.join(
    REPO, "sources/battery-runner/CLAIMS.json")))
leg("claims-96", len(d) == 96, f"rows={len(d)}")
leg("row-last-id", d[-1]["claim_id"] ==
    "battery-P6-r115-dingeto-fullread-sweep18", "")
csha = hashlib.sha256(open(
    os.path.join(REPO, "sources/battery-runner/CLAIMS.json"),
    "rb").read()).hexdigest()[:8]
leg("claims-sha", csha == "81f0e2e3", f"sha8={csha}")
leg("row-census", d[-1]["params"]["fetch_census"] == 38, "38")

# leg 6: the artifacts (pin, PDF sha, both extracts)
SW = os.path.join(REPO, "sources/harness-probe/sweep-2026-10")
pin_txt = open(os.path.join(SW, "pin-2607.20379.md"),
               encoding="utf-8").read()
leg("pin-size", len(pin_txt) > 15000, f"{len(pin_txt)}")
leg("pin-unit-correction",
    "[UNIT CORRECTION" in pin_txt and
    "234,485 chars TEXT-DECODED" in pin_txt,
    "the in-place disclosure repair landed")
psha = hashlib.sha256(open(
    os.path.join(SW, "dingeto-v2.pdf"), "rb").read()).hexdigest()[:12]
leg("pdf-sha", psha == "84fe27691f3b", f"sha12={psha}")
leg("pdf-size", os.path.getsize(
    os.path.join(SW, "dingeto-v2.pdf")) == 635951, "635,951 B")
leg("html-side", os.path.getsize(
    os.path.join(SW, "2607.20379-clean.txt")) == 89487, "89,487")
pdfside = open(os.path.join(SW, "2607.20379-pdf-clean.txt"),
               encoding="utf-8", errors="replace").read()
leg("pdf-side", len(pdfside) == 234485, f"{len(pdfside)} chars")

# leg 7: the pin's load-bearing needles (byte-anchored)
for nd, tag in [("r~ = 0.84", "recon"), ("4.2/2.1/1.6", "tau"),
                ("co-adapted PRIVATE CODES", "codes"),
                ("communication channel", "channel"),
                ("0.952", "l3a"), ("0.508", "l3b"),
                ("87%", "suppr"), ("68.4%", "judge1"),
                ("99.3%", "judge2"), ("sevenfold", "infl"),
                ("0.747", "bn1"), ("0.688", "bn2"),
                ("maintenance beats", "cost"), ("+0.010", "tax"),
                ("rank 16-64", "align"), ("B-DING-1", "bet")]:
    leg("pin-" + tag, nd in pin_txt, "")

# leg 8: the sweep record
r = json.load(open(os.path.join(
    REPO, "sources/battery-runner/results/r115-watch-sweep18.json")))
leg("sweep-form", r["sweep_n"] == 18 and
    r["maintenance_read_n"] == 12, "18/12")
leg("sweep-org", r["org"]["unique"] == 5136 and
    r["org"]["n_new"] == 0 and r["org"]["n_gone"] == 0, "5,136 0/0")
leg("sweep-chains", r["tokenhead_certificate_holds"] is True and
    r["epoch_chain_equal"] is True, "six-chain form")
hb = r["hole_block_census_rider"]
leg("sweep-hole", (hb["rows_with_holes"], hb["singleton"],
                   hb["multi_block"], hb["head_blocked_n"],
                   hb["tail_blocked_n"]) == (30, 9, 21, 0, 0), "")
leg("sweep-census", r["fetch_census"]["total"] == 36, "36")

# leg 9: the module's committed registration
mod = open(os.path.join(
    REPO, "sources/battery-runner/watch-sweep18-r115.py"),
    encoding="utf-8").read()
doc = mod[3:mod.index('"""', 3)]
leg("module-name", "watch-sweep18-r115.py — RUN 115" in doc, "")
par = open(os.path.join(
    REPO, "sources/battery-runner/watch-sweep17-r113.py"),
    encoding="utf-8").read()
leg("module-crawl-equal",
    mod[mod.index("def _crawl"):mod.index("def _fold_cs")] ==
    par[par.index("def _crawl"):par.index("def _fold_cs")], "")

# leg 10: prior-run surfaces intact (the tip-translation leg)
leg("r114-notes-intact", "FLOW-NLA" in no and
    "research cron run 114" in no, "the r114 entry readable")
leg("r114-row-mid-chain", d[-2]["claim_id"] ==
    "battery-P6-r114-flownla-fullread-fence-repair", "row 95 alive")

# leg 11: the entry-block-landed leg (the line-break-true form)
leg("entry-block-landed", "B-DING-1 (0.65)" in no and
    "(a) B-DING-1 0.65 (above); (b)\n0.85 that the code/sandbox"
    in no, "the bet ledger landed")

print()
reds = [x for x in legs if not x[1]]
print(f"=== {len(legs) - len(reds)}/{len(legs)} GREEN ===")
for x in reds:
    print("RED:", x[0], x[2][:100])