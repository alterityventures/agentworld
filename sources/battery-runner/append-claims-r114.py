"""append-claims-r114.py — the full-read row producer
(the append-claims-r111.py clone by the registered clone rule;
file-to-file, no python3 -c)."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r114-row.json")

PDF = os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10", "2609.33702-v1.pdf")
CLEAN = os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10",
    "2609.33702-clean.txt")
PIN = os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10",
    "pin-2609.33702.md")

sha = hashlib.sha256(open(PDF, "rb").read()).hexdigest()[:12]
assert sha == "168955ad7c42", sha
assert os.path.getsize(CLEAN) == 69388, os.path.getsize(CLEAN)
assert os.path.exists(PIN)

# the run's declared fetch-census arithmetic (pre-applied here; the
# final census is also read FROM the producer's own asserts at append)
CENSUS = (1            # arxiv /html/2609.33702v1 render
          + 1          # arxiv /pdf/2609.33702 PDF (the r114 leg)
          + 1          # arxiv /abs/2607.20379 (Dingeto edge)
          + 4          # github: search + repo + contents + AVPO retry leg
          + 1          # arxiv /html/2609.34033v1 (the fence-repair leg)
          )
assert CENSUS == 8, CENSUS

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
    "battery-P6-r113-sweep17-d74-ordinary-exercise"

row = {
  "claim_id": "battery-P6-r114-flownla-fullread-fence-repair",
  "registration": (
      "run-114: THE FLOW-NLA FULL READ (2609.33702v1 read IN FULL "
      "end-to-end from the LaTeXML HTML render 318,845 B -> 69,388 "
      "chars 1,314 lines + appendices A-J; the PDF 958,493 B sha "
      "168955ad7c42 12-char leg + the PDF-side zpdf2 extract 57,414 "
      "chars; pin-2609.33702.md the record; S2 429 standing): \"Under "
      "the established point-reconstruction NLA training recipe, "
      "explanations become more useful for predicting model behavior "
      "while also increasingly introducing unsupported details and "
      "exhibiting writing defects\" — THE CONFabULATION COUPLING MADE "
      "ARITHMETIC (correlation(FVE, confabulation index) = 0.78 Qwen / "
      "0.96 Gemma / 0.90 Apertus across three rerun model families) + "
      "THE RELEASED-CHECKPOINT CENSUS (Table 1: all four released "
      "Anthropic NLAs carry assertion risk 76.3-92.6 > 75% and "
      "confabulated token COVERAGE 55.4-74.8% — HALF+ of every "
      "explanation's tokens carry claims the source does not support; "
      "our reruns match; the Anthropic eval code unreleased so these "
      "are RE-JUDGED numbers, DeepSeek-V4.1-Flash as THE judge at "
      "every cell, disclosed) + THE POINT-RECONSTRUCTION BLIND SPOT "
      "(Eq 1: the optimal unit-norm point loss depends ONLY on the "
      "conditional MEAN — 2-2||E[H|Z=z]||; an explanation that halves "
      "the conditional support can be rewarded for NEITHER; the "
      "worked example: ~log-2 nats of band-reward difference while "
      "the point reward is UNCHANGED) + FLOW-NLA (conditional "
      "denoising across log-SNR [-8,8]; the reward = the diffusion "
      "likelihood bound's interior term Eq 3; App J's I-MMSE leg: "
      "(1/2)INTEGRAL[E_0 - E_Z] d-lambda = I(Z;Y_hi) - I(Z;Y_lo) — "
      "THE REWARD IS THE EXPLANATION'S INFORMATION GAIN ACROSS THE "
      "NOISE BAND) + THE RESULTS (Table 2 both-sides verified: Flow "
      "caps the confabulation cost at RETAINED utility — Qwen risk "
      "71.9 vs 83.7 [point] vs 92.6 [released], coverage 54.7 vs "
      "68.3 vs 74.8, defects 0.99 vs 1.63 vs 2.45; late-training "
      "defect growth 0.23-0.32 under Flow vs 0.71-1.00 under point) "
      "+ THE HARD-NEGATIVE DECOMPOSITION (App D: MOST of the "
      "separation 0.44-0.83 -> 0.91-1.86 nats and MOST of its rise = "
      "the MISMATCH PENALTY; matched gain 0.19-0.49 [mine: utility "
      "growth arrives as active DISCRIMINATION on near-neighbors, "
      "not description — the planted-delta face of an explanation "
      "channel] + APPENDIX F THE MECHANICS HONESTY (the co-trained "
      "reconstructor = A MOVING TARGET: 38.8 units on update-200 "
      "explanations vs 5.7 on init explanations; the EMA-decay-0.99 "
      "fix; the frozen-judge trap 'measures transfer to old "
      "explanations, not progress' = the D78 face at the judge "
      "layer; the ENERGY-SCORE REWARD FAILED WITH ITS OWN "
      "DIAGNOSTIC — off-PC variance ratio 0.96 -> 0.78, samples "
      "losing spread as FVE climbed: the attenuated-readout class "
      "in reward form) + THE FENCE REPAIR (campaign correction "
      "9 -> 10, OURS: the Bus pin's '[Zhao/IBM AVPO-Flow]' was "
      "wrong-surface — AVPO's own render carries NJIT x2 and ZERO "
      "IBM strings; IBM belongs to Flow-NLA via Pin-Yu Chen, "
      "paper-verified this read at the author level; both pins "
      "carry the corrected form, the Bus pin's original line kept "
      "for provenance) + B-NEG-1'S MECHANISM CLAUSE GAINED (the "
      "confabulation coupling is a REWARD-FORM fact: no term in "
      "the point-reconstruction reward reads provenance; "
      "B-NEG-1 stands 0.7 with its mechanism face published) + "
      "App J = the TIC THREAD'S INSTRUMENT FACE (I-MMSE deployed "
      "as a training reward: information = integrated "
      "temporal-observational gain across the noise band; the "
      "time-information-entropy loop made arithmetic at the "
      "instrument layer) + corpus 94 -> 95"),
  "artifact":
      "sources/harness-probe/sweep-2026-10/pin-2609.33702.md",
  "headline_metric": "value",
  "run_fn": "run_flownla_fullread_fence_repair_r114",
  "swap_fn": "null_flownla_reward_form_bneg1_mechanism_r114",
  "params": {
    "sweep": "n/a",
    "form": ("harness-lane full read: 8 public fetches (arxiv html/"
             "pdf/abs x3 + AVPO render + github x4-probe), all "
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