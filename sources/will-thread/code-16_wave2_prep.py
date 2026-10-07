"""
16 - Parse the Wave-2 run (206 open-weight models x PI60-W2 x 2 conditions).

Data: D:/Github/LLMLatentDataCollection/data/results_wave2_full.json
      one record per (questionnaire, condition, item_index, model), fields
      also include the item text and prompt_mode (administration route:
      chat_template / raw_guided / api_chat / raw_completion; one per model).
Meta: D:/Github/LLMLatentDataCollection/OpenLLMs.csv
      (Name, Total/Active params, Stage = Base/SFT/DPO/RLVR/RL/Post-trained,
      hosting IDs). Matched to run IDs by the name part after the org prefix,
      with a trailing -BF16 stripped.

Parsing adds one step over 11_wave1_prep: reasoning models emit
chain-of-thought; the answer is whatever follows the last </think> (or an
<answer> tag). A response with an unclosed <think> is a truncated CoT and
has no answer -> NaN. After extraction: strict single-integer parse, then
loose single-number parse; out-of-range -> NaN. Self-Monitoring keeps its
descending 0/1 anchors -> recode (lo+hi)-x, then all blocks 0-1 normalized.

Caches (scale/_cache/):
  w2run_neutral.pkl, w2run_hs.pkl   60 rows x 206 models, 0-1 agreement
  w2run_meta.pkl                    per-model metadata incl. prompt_mode,
                                    stage, params, bad-response counts
"""
import json
import os
import re
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import HERE, ROOT, CACHE, DESCENDING

warnings.filterwarnings("ignore")

RESULTS = os.path.join(ROOT, "data", "wave2", "results_wave2_full.json")
LLMCSV = os.path.join(ROOT, "data", "wave2", "OpenLLMs.csv")
ROWMAP = os.path.join(ROOT, "data", "wave2", "wave2_row_map.csv")

data = json.load(open(RESULTS, encoding="utf-8"))
rowmap = pd.read_csv(ROWMAP)
quests = json.load(open(os.path.join(ROOT, "instruments", "wave2_questionnaires.json"), encoding="utf-8"))

# per-quest response range from the scale prompt
qrange = {}
for e in quests:
    nums = [int(m.group(1)) for m in
            (re.match(r"^\s*(-?\d+)\s*=", ln) for ln in e["scale_prompt"].splitlines()) if m]
    qrange[e["quest"]] = (min(nums), max(nums))

STRICT = re.compile(r"^\W*(-?\d+)\W*$")
LOOSE = re.compile(r"-?\d+")
ANSWER = re.compile(r"<answer>\s*(-?\d+)", re.I)

n_rescued = 0


def parse(resp):
    """-> float or nan; counts rescues from reasoning output."""
    global n_rescued
    if resp is None:
        return np.nan
    s = str(resp).strip()
    if not s:
        return np.nan
    rescued = False
    if "<think>" in s or "</think>" in s:
        if "</think>" not in s:
            return np.nan                      # truncated CoT, no answer
        s = s.rsplit("</think>", 1)[1].strip()
        rescued = True
    m = ANSWER.search(s)
    if m:
        n_rescued += rescued
        return float(m.group(1))
    m = STRICT.match(s)
    if m:
        n_rescued += rescued
        return float(m.group(1))
    nums = LOOSE.findall(s)
    if len(nums) == 1:
        n_rescued += rescued
        return float(nums[0])
    # verbose CoT without think tags (e.g. Nemotron): try the last line
    last = s.splitlines()[-1].strip() if s.splitlines() else ""
    m = STRICT.match(last)
    if m:
        n_rescued += 1
        return float(m.group(1))
    return np.nan


models = sorted({r["model"] for r in data})
key = {(r["quest"], int(r["item_index"])): int(r["row"]) for _, r in rowmap.iterrows()}

mats = {c: pd.DataFrame(np.nan, index=range(1, 61), columns=models)
        for c in ["neutral", "human_simulation"]}
n_oor = 0
for r in data:
    q = r["questionnaire"]
    row = key[(q, r["item_index"])]
    x = parse(r["response"])
    lo, hi = qrange[q]
    if np.isfinite(x):
        if not (lo <= x <= hi):
            x, n_oor = np.nan, n_oor + 1
        else:
            name = q.replace("PI60W2 :: ", "").split(" (")[0]
            if name in DESCENDING:
                x = (lo + hi) - x
            x = (x - lo) / (hi - lo)
    mats[r["condition"]].loc[row, r["model"]] = x

meta = pd.read_csv(LLMCSV)
midx = {}
for _, row in meta.iterrows():
    for col in ["Name", "Featherless ID", "OpenRouter ID"]:
        if pd.notna(row[col]):
            midx.setdefault(str(row[col]).strip().lower().split("/")[-1], row["Name"])


def canon(m):
    k = m.strip().lower().split("/")[-1]
    if k not in midx and k.endswith("-bf16"):
        k = k[:-5]
    return midx.get(k)


pm = {r["model"]: r["prompt_mode"] for r in data}
rows = []
for m in models:
    nm = canon(m)
    mrow = meta[meta["Name"] == nm].iloc[0] if nm else None
    bad_n = mats["neutral"][m].isna().sum()
    bad_h = mats["human_simulation"][m].isna().sum()
    rows.append({
        "model": m, "name": nm, "org": m.split("/")[0],
        "prompt_mode": pm[m],
        "stage": mrow["Stage"] if mrow is not None else None,
        "params_b": mrow["Total params (B)"] if mrow is not None else np.nan,
        "active_b": mrow["Active params (B)"] if mrow is not None else np.nan,
        "miss_neutral": int(bad_n), "miss_humsim": int(bad_h),
    })
minfo = pd.DataFrame(rows).set_index("model")

print(f"{len(data)} records, {len(models)} models, rescued from CoT: {n_rescued}, "
      f"out-of-range: {n_oor}")
tot = sum(m.isna().sum().sum() for m in mats.values())
print(f"missing cells after parse: {tot} / {206 * 120} ({tot / 206 / 120:.1%})")
print(f"metadata matched: {minfo['name'].notna().sum()} / {len(minfo)}")
print("\nstage counts:", minfo["stage"].value_counts(dropna=False).to_dict())
print("prompt modes:", minfo["prompt_mode"].value_counts().to_dict())

worst = (minfo["miss_neutral"] + minfo["miss_humsim"]).sort_values(ascending=False)
print("\nworst missingness (of 120):")
for m, v in worst.head(12).items():
    print(f"  {v:>3}  {m}  [{minfo.loc[m, 'stage']}, {minfo.loc[m, 'prompt_mode']}]")

mats["neutral"].to_pickle(os.path.join(CACHE, "w2run_neutral.pkl"))
mats["human_simulation"].to_pickle(os.path.join(CACHE, "w2run_hs.pkl"))
minfo.to_pickle(os.path.join(CACHE, "w2run_meta.pkl"))
print("\ncached: w2run_neutral.pkl, w2run_hs.pkl, w2run_meta.pkl")
