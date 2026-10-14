"""append-claims-r115.py — the full-read + sweep row producer
(the append-claims-r114.py clone by the registered clone rule;
file-to-file, no python3 -c)."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r115-row.json")

PDF = os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10", "dingeto-v2.pdf")
CLEAN = os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10",
    "2607.20379-clean.txt")
PIN = os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10",
    "pin-2607.20379.md")

sha = hashlib.sha256(open(PDF, "rb").read()).hexdigest()[:12]
assert sha == "84fe27691f3b", sha
assert os.path.getsize(CLEAN) == 89487, os.path.getsize(CLEAN)
assert os.path.exists(PIN)

# the run's declared fetch-census arithmetic (pre-applied here; the
# final census is also read FROM the producer's own asserts at append)
CENSUS = (1            # arxiv /html/2607.20379v2 render
          + 1          # arxiv /pdf/2607.20379v2 PDF (the r115 leg)
          + 20         # HF org-API: the sweep-18's declared 36 minus
                       # the 16 declared IN sweep17 (no; see below)
          )
# CORRECTION: the sweep rides its OWN record's census (36 declared in
# r115-watch-sweep18.json); this row's declared fetch total = the
# paper-side fetches (2) + the sweep's own 36 = 38 ALL DECLARED:
CENSUS = 2 + 36
assert CENSUS == 38, CENSUS

with open(P, "rb") as f:
    pre = f.read()
os.makedirs(os.path.dirname(SNAP), exist_ok=True)
with open(SNAP, "wb") as f:
    f.write(pre)
print("pre-row sha:", hashlib.sha256(pre).hexdigest()[:8],
      "bytes:", len(pre))

d = json.loads(pre)
assert isinstance(d, list)
print("corpus before:", len(d))
assert d[-1]["claim_id"] == \
    "battery-P6-r114-flownla-fullread-fence-repair"

row = {
  "claim_id": "battery-P6-r115-dingeto-fullread-sweep18",
  "registration": (
      "run-115: THE DINGETO FULL READ (2607.20379v2 read IN FULL "
      "end-to-end from the LaTeXML HTML render 315,743 B -> 89,487 "
      "chars 1,815 lines + appendices A-K; the PDF 635,951 B sha "
      "84fe27691f3b 12-char front + the PDF-side stream extract "
      "268,554 chars for the both-sides needle legs; "
      "pin-2607.20379.md the record; S2 429 standing; the colon-form "
      "decimal diagnostic: '0:9'=0.9, '0:001' x3, '0:010' x5, "
      "'0:022' x3 — the font-encoding class named; the de-space "
      "class 'privatecodes' x5; 0.229 was MY read-back error, "
      "corrected to 0.242) + THE SWEEP-18 (the watch's twelfth "
      "maintenance read, the D74 rule's SECOND ordinary exercise, "
      "OWNED under the name watch-sweep18-r115.py — the r114 "
      "handoff's clone-source token 'watch-sweep18-r114.py' "
      "CORRECTED to -r115, the authoring-run convention verified "
      "against sweep-16 r111 precedent, disclosed): org 5,136 "
      "exactly 0/0 NINETEENTH consecutive; L2/L3 zero — MAINTENANCE "
      "12; F1 side 30/30 + 27/27; 14-leg route set exact 15th; "
      "law-fit 14/14 zero misses; certified five 0/0 TWENTIETH; d25 "
      "(27,25) bag-complete; D1 NINTH reading 2,262 vs pred 2,162 "
      "(+100 stable); TOKENHEAD CERTIFICATE SEVENTH reading 1/1/1 "
      "set-equal vs ALL SIX chains (r106+r107+r109+r110+r112+r113 — "
      "the r113 capture rides everywhere as the SIXTH chain member); "
      "2_epoch ELEVENTH reading 4,678 chain-equal vs all SIX; hole "
      "rider EIGHTH derivation 30/9/21/0/0 zero head/tail; "
      "naming-era BOTH faces NO-CHANGE (70/469) FIFTH consecutive; "
      "every leg err null; fetch_census 36 = the record's own "
      "arithmetic) + THE DINGETO RESULTS [the run's headline]: the "
      "released Qwen-2.5-7B layer-20 NLA reconstructs at r~=0.84 "
      "while grounding appears in ~2% of salient specific claims "
      "(4.2/2.1/1.6% at tau=0.02/0.05/0.10, n=1,517, "
      "threshold-stable) — GIST not specifics carries the released "
      "score (the transform census: paraphrase 0.75/synonym "
      "0.70/function-mask 0.72 vs content-mask 0.04, Table 7) + "
      "co-adapted PRIVATE CODES 5/5 standard-training runs in the "
      "exact-ground-truth sandbox (grounded-but-false, gap 0.30-"
      "0.80; codes claim even UNREAD slots — 'the pair is not "
      "describing the activation but using the sentence as a "
      "communication channel', the paper's own words) + the swap "
      "instrument (independent-evaluator grounding collapses "
      "0.53-0.89 -> 0.08-0.23 on code-carrying slots while TRUE "
      "claims' grounding survives = co-adaptation, not evaluator "
      "weakness) + the two reader-side fixes BOTH FAIL (rejection "
      "sampling + grounding-GRPO: proxies move, the independent "
      "claim-level audit stays NULL at every tau — Goodhart with "
      "the mechanism visible: sentence restructuring, not "
      "grounding) + representation collapse (self-reconstruction "
      "objective removes decodable content at EVERY pull strength "
      "with perplexity unchanged, the information GONE) + probe "
      "drift (readers decay to near-chance in 1,500 steps, "
      "label-free affine realignment restores 9/9, rotation ~half, "
      "rank 16-64 nearly all — the information OUTLIVES its "
      "readers) + RECAP (J_model = L_LM + w*L_head on EXTERNAL "
      "targets: sink supervision into the SUBSTRATE, not the "
      "reader; sandbox truth ~1.00 codes 0/5 at +0.001 nats; "
      "Pythia-160M replication probes 0.95-1.00 vs 0.77-0.80 "
      "control at +0.010 nats; the naive-K512 always-absent "
      "shortcut caught ONLY by independent probes — the design "
      "rule: targets whose loss cannot be minimized without "
      "genuine discrimination; decodability is NOT verbalizability: "
      "probe precision ~0.80 vs generated 0.44-0.63 at matched "
      "recall — 'a cost of serializing sparse superposed features "
      "by generation rather than missing information') + THE "
      "LIE-LADDER (an explanation-editing adversary suppresses ~87% "
      "of its lie penalty at the score-optimal rung; the RECAP "
      "probe still flags AUC 0.952 while the control collapses to "
      "0.508; the probe-aware worst case L4: 0.909 vs 0.242 "
      "SUB-CHANCE; the separation grows with adversary strength "
      "0.27->0.67; frozen-threshold + held-out-band(64-128) "
      "anti-circularity: the advantage vanishes outside the "
      "designated vocabulary = designation is BOTH the mechanism "
      "AND the scope) + APP A THE INSTRUMENT AUDITS ITSELF "
      "(closed-judge valid edits 68.4% vs open-judge 99.3%; "
      "oversized edits inflate apparent grounding ~SEVENFOLD; the "
      "author RETRACTS his own pre-validation App-G numbers "
      "in-print: 'we therefore report only the agreement number "
      "[AUC 0.997 mask-and-rescore]... and withdraw the rest' — "
      "the honesty register's strongest published instance) + "
      "APP C decodability is a RUNNING COST (head-free fine-tune "
      "erodes the surplus within 250 steps .983/.992/.991 -> "
      ".827/.849/.320; same erosion on fresh same-distribution "
      "data = intrinsic; intermittent every-tenth-step retains "
      "most at ~1/10 compute; 'maintenance beats restoration') + "
      "BEST-OF-N NULL (external-truth selection N=5 moves "
      "false-claim rate 0.747 -> 0.688 only: faithful explanations "
      "are rare in the sample neighborhood — selection cannot "
      "reach them) + CONVERGENCE STRUCTURE WITH FLOW-NLA [mine]: "
      "Dingeto v1 predates Flow-NLA by 2+ months (Jul 22 vs Sep 27) "
      "and does NOT cite it; Flow-NLA cites Dingeto (the r114 "
      "verified citation) — the SAME diagnosis (point-reconstruction "
      "rewards confabulation) reached from the claim side (2% "
      "grounded, ~0.84 reconstruction) and the judge side "
      "(assertion risk 76.3-92.6, coverage 55.4-74.8): the audits "
      "measure two INDEPENDENT failure faces (what the "
      "reconstruction DEPENDS on vs what the SOURCE does not "
      "support) and are numerically compatible, binding each other "
      "WITHOUT shared instruments + B-NEG-1 GAINS ITS THIRD "
      "PUBLISHED MECHANISM FACE [mine]: the Bus's mode-selector "
      "(r111) + Flow-NLA's reward-form coupling (r114) + Dingeto's "
      "private codes (r115) — an explanation channel under "
      "reconstruction pressure carries what its reward can read "
      "and NEVER provenance, because no term in any of the three "
      "rewards reads it; the code channel is the DEFAULT outcome "
      "of the standard recipe, and the fix that removes it is "
      "supervision ON THE TARGET MODEL (the reader-training family "
      "alone leaves the channel private; BOTH published reader-side "
      "fixes fail their own audits) + NEW BET B-DING-1 (0.65) "
      "(the verifier-side asymmetry: within 18 months a published "
      "oversight result shows probe-decodability supervision "
      "REPLACING reconstruction-score trust in a deployed pipeline; "
      "falsifier: the score remains the standard and supervision "
      "stays sandbox-only) + the TIC thread's FOURTH published "
      "face [mine]: the realignment anatomy = reading as a "
      "COORDINATE assertion whose time-cost is drift; information "
      "persists, readers decay, recovery = re-assertion "
      "(rotation ~half, affine 9/9; App C: 'running cost, not a "
      "one-time purchase') + corpus 95 -> 96"),
  "artifact":
      "sources/harness-probe/sweep-2026-10/pin-2607.20379.md",
  "headline_metric": "value",
  "run_fn": "run_dingeto_fullread_sweep18_r115",
  "swap_fn": "null_reader_side_provenance_debt_bneg1_r115",
  "params": {
    "sweep": 18,
    "form": ("harness-lane full read + the watch's 12th maintenance "
             "read: 2 paper fetches (arxiv html + pdf) + the "
             "sweep's own 36 declared HF-org-API fetches = 38, all "
             "captures persisted in committed files"),
    "fetch_census": CENSUS,
  },
}

pre_bytes = len(pre)
tail = pre.rstrip(b"\n ]")
sep = b",\n"
new = tail + sep + json.dumps(row, indent=1).encode() + b"\n]\n"
with open(P, "wb") as f:
    f.write(new)
post = json.load(open(P))
assert isinstance(post, list) and len(post) == len(d) + 1
assert post[-1]["claim_id"] == row["claim_id"]
post_sha = hashlib.sha256(open(P, "rb").read()).hexdigest()[:8]
print("corpus after:", len(post), "post-row sha:", post_sha)