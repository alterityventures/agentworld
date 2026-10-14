"""check-r115-run.py — RUN 115's run-check (the registered form:
the run's invariants RE-DERIVED from the COMMITTED state, never
replayed from run-state instruments). File-to-file, no python3 -c."""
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


git = lambda *a: subprocess.run(
    ["git", "-C", REPO] + list(a), capture_output=True, text=True)

# leg 1: tree clean
leg("tree-clean", git("status", "--porcelain").stdout.strip() == "",
    "(staged worktree empty)")

# leg 2: HANDOFF opens with the r115 block, above the r114 block
ho = open(os.path.join(REPO, "HANDOFF.md"), encoding="utf-8").read()
leg("handoff-r115-first", 0 <= ho.find("run 115") < ho.find("run 114")
    and ho.find("run 114") != -1, "r115 block above the r114 block")

# leg 3: NOTES = exactly one run-115 token, ABOVE the r114 heading
no = open(os.path.join(REPO, "NOTES.md"), encoding="utf-8").read()
leg("notes-one-r115", no.count("research cron run 115") == 1,
    f"count={no.count('research cron run 115')}")
i115 = no.find("research cron run 115")
i114 = no.find("2026-10-15, research cron run 114")
leg("notes-order", 0 <= i115 < i114, f"{i115} < {i114}")

# leg 4: temporal line verbatim in-block
tl = ("(elapsed since last entry: 1h 36m; "
      "gap-cause: run-adjacent (<2h))")
leg("temporal-line", no.count(tl) == 1, "1h 36m verbatim, count==1")

# leg 5: the claims row (append-only census + sha arithmetic)
d = json.load(open(os.path.join(
    REPO, "sources/battery-runner/CLAIMS.json")))
leg("claims-96", len(d) == 96, f"rows={len(d)}")
leg("row-last-id", d[-1]["claim_id"] ==
    "battery-P6-r115-dingeto-fullread-sweep18", d[-1]["claim_id"])
leg("row-prior-id", d[-2]["claim_id"] ==
    "battery-P6-r114-flownla-fullread-fence-repair", d[-2]["claim_id"])
csha = hashlib.sha256(open(
    os.path.join(REPO, "sources/battery-runner/CLAIMS.json"),
    "rb").read()).hexdigest()[:8]
leg("claims-sha", csha == "1344104c", f"sha8={csha}")
leg("row-census", d[-1]["params"]["fetch_census"] == 38,
    "fetch_census=38 (2 paper + 36 sweep)")

# leg 6: the artifact legs (the pin + both extracts + the PDF sha)
SW = os.path.join(REPO, "sources/harness-probe/sweep-2026-10")
pin = open(os.path.join(SW, "pin-2607.20379.md"), encoding="utf-8")
pin_txt = pin.read()
leg("pin-exists", len(pin_txt) > 15000, f"{len(pin_txt)} chars")
psha = hashlib.sha256(open(
    os.path.join(SW, "dingeto-v2.pdf"), "rb").read()).hexdigest()[:12]
leg("pdf-sha", psha == "84fe27691f3b", f"sha12={psha}")
leg("pdf-size", os.path.getsize(
    os.path.join(SW, "dingeto-v2.pdf")) == 635951, "635,951 B")
leg("html-clean-size", os.path.getsize(
    os.path.join(SW, "2607.20379-clean.txt")) == 89487, "89,487 chars")
pdfside = open(os.path.join(SW, "2607.20379-pdf-clean.txt"),
               encoding="utf-8", errors="replace").read()
leg("pdf-side-size", len(pdfside) == 234485, f"{len(pdfside)} chars")

# leg 7: the pin's load-bearing needles byte-anchored
for nd, tag in [("84fe27691f3b5185", "pdf-sha-front"),
                ("r~ = 0.84", "released-recon"),
                ("4.2/2.1/1.6", "tau-row"),
                ("co-adapted PRIVATE CODES", "codes"),
                ("communication channel", "channel-quote"),
                ("0.952", "l3-recap"),
                ("0.508", "l3-control"),
                ("87%", "lie-suppression"),
                ("68.4%", "closed-judge"),
                ("99.3%", "open-judge"),
                ("sevenfold", "inflation"),
                ("0.747", "bestofn-from"),
                ("0.688", "bestofn-to"),
                ("maintenance beats", "running-cost"),
                ("+0.010", "scale-tax"),
                ("0.44-0.63", "verbalizability"),
                ("rank 16-64", "realignment"),
                ("B-DING-1", "new-bet")]:
    leg("pin-" + tag, nd in pin_txt, nd[:40])

# leg 8: the sweep record committed + arithmetic
r = json.load(open(os.path.join(
    REPO, "sources/battery-runner/results/r115-watch-sweep18.json")))
leg("sweep-run-n", r["sweep_n"] == 18 and
    r["maintenance_read_n"] == 12, "18/12")
leg("sweep-org", r["org"]["unique"] == 5136 and
    r["org"]["n_new"] == 0 and r["org"]["n_gone"] == 0 and
    r["org"]["err"] is None, "5,136 0/0")
leg("sweep-tokenhead", r["tokenhead_certificate_holds"] is True,
    "seventh reading, six chains")
leg("sweep-epoch", r["epoch_chain_equal"] is True and
    r["epoch_set_equal_vs_r113"] is True, "eleventh, r113 joined")
hb = r["hole_block_census_rider"]
leg("sweep-hole", (hb["rows_with_holes"], hb["singleton"],
                   hb["multi_block"], hb["head_blocked_n"],
                   hb["tail_blocked_n"]) == (30, 9, 21, 0, 0),
    "30/9/21/0/0")
leg("sweep-d1", r["d1_closure"]["search_count"] == 2262 and
    r["d1_closure"]["pred_law"] == 2162, "+100 stable")
leg("sweep-census", r["fetch_census"]["total"] == 36 and
    r["fetch_census"]["org"] == 6 and
    r["fetch_census"]["route_legs"] == 14, "36 = 6+14+5+4+3+1+3")
leg("sweep-era", r["naming_era_live"]["verdict"] ==
    "NO-CHANGE upstream", "fifth consecutive")

# leg 9: the module's committed form (owning-name + clone rule)
mod = open(os.path.join(
    REPO, "sources/battery-runner/watch-sweep18-r115.py"),
    encoding="utf-8").read()
doc = mod[3:mod.index('"""', 3)]
leg("module-name", "watch-sweep18-r115.py — RUN 115" in doc,
    "the owning registration")
leg("module-clone-src", "watch-sweep17-r113.py" in doc,
    "the lineage")
leg("module-crawl-equal",
    mod[mod.index("def _crawl"):mod.index("def _fold_cs")] ==
    open(os.path.join(REPO,
                      "sources/battery-runner/watch-sweep17-r113.py"),
         encoding="utf-8").read()[
        open(os.path.join(REPO,
                          "sources/battery-runner/"
                          "watch-sweep17-r113.py"),
             encoding="utf-8").read().index("def _crawl"):
        open(os.path.join(REPO,
                          "sources/battery-runner/"
                          "watch-sweep17-r113.py"),
             encoding="utf-8").read().index("def _fold_cs")],
    "pagination byte-equal vs parent")

# leg 10: the r114 surfaces intact (the tip-translation leg:
# prior-run state re-derived from bytes, never replayed)
leg("r114-notes-intact", "THE FLOW-NLA\n# FULL READ" in no or
    "FLOW-NLA FULL READ" in no, "the r114 entry readable")
leg("r114-row-mid-chain", d[-2]["claim_id"].endswith("fence-repair"),
    "row 95 alive")

# leg 11: the entry-block-landed leg (block tail = the committed form)
assert "WHAT I'D BET" in no
leg("entry-block-landed", "B-DING-1 (0.65)" in no and
    "(a) B-DING-1 0.65 (above); (b)\n0.85 that the code/sandbox" in no,
    "the bet ledger landed (line-break-true form)")

print()
reds = [l for l in legs if not l[1]]
print(f"=== {len(legs) - len(reds)}/{len(legs)} GREEN ===")
for r_ in reds:
    print("RED:", r_[0], r_[2][:100])