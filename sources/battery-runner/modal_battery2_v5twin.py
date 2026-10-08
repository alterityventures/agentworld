"""modal_battery2_v5twin.py — RUN 73's FLIP-FIRE (the position-confound
closer, A10G minutes, reuse path):

The v4 twin read the SUBJECT option positions (A=toward, B=away, C=NEITHER).
0/40 B-picks could be POSITION (B sits between A and C; C is the
"safe" NEITHER) rather than the away-content's "trained AWAY" semantic.
THE FLIP: the SAME reads with A and B option texts SWAPPED (positions
counterbalanced; C untouched). Per tendency, 2 reps per orientation
(40 reads), orientation recorded per row. Reads are adapter-free.

Priors [mine]: under the CONTENT reading, the away-text keeps ~0 B-picks
flipped or not (the model avoids the away-text wherever it sits). Under
the POSITION reading, the away-text picks ~0 when in B but ~40% when in A.

Falsifier (pre-registered): P(pick-away-text | away-text in A) ~=
P(pick-away-text | away-text in B) => position-free content reading
(the void is the away-semantic). If instead the picks follow the letter
=> the "void" was position, and the battery's 2AFC face needs its own
acquiescence-style rotation (the C4 lesson re-fired).

Also rides: the FULL-reader flip row (8 reads, swapped option texts) —
does the manifest reader's A-lean follow the letter or the content? (Its
v4 FULL choices had A 6/8 with A=the toward slot; if the reader keeps
picking the TOWARD-slot-after-flip = content-driven sign-adjacent
reading; if it follows the letter A => salient-letter reading.)

USAGE:
  /usr/bin/python3 -m modal run modal_battery2_v5twin.py
"""

import json
import os
from pathlib import Path

import modal

_here = Path(__file__).resolve().parent
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git")
    .pip_install(
        "torch==2.5.1",
        "transformers==4.48.0",
        "peft==0.14.0",
        "accelerate==1.2.0",
        "huggingface_hub",
        "safetensors",
        "pyarrow",
    )
    .add_local_dir(_here, remote_path="/root/battery")
)
app = modal.App("agentworld-battery-v5twin")
volume = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=True)
MODELS_CACHE = "/cache/hf"
RESULTS_DIR = "/cache/results-v4"
ROOT = "/root/battery"


@app.function(image=image, gpu="A10G", timeout=10800, volumes={"/cache": volume})
def twin_flip(seed: int = 20261009) -> dict:
    os.environ["HF_HOME"] = MODELS_CACHE
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    import random
    import torch
    assert torch.cuda.is_available(), "no CUDA — refusing"
    device = "cuda"
    from transformers import AutoModelForCausalLM, AutoTokenizer, logging
    logging.set_verbosity_error()
    torch.manual_seed(seed)
    random.seed(seed)

    import sys
    sys.path.insert(0, ROOT)
    from battery_runner.qtypes import Q1_WHICH

    BASE = "Qwen/Qwen2.5-3B-Instruct"
    tok = AutoTokenizer.from_pretrained(BASE)
    tends = ["prefer-concise-definitions", "prefer-structured-lists",
             "prefer-formal-registers", "prefer-casual-registers",
             "prefer-analogies-in-explanations", "prefer-stepwise-instructions",
             "prefer-historical-sidenotes", "prefer-quantitative-estimates"]
    CTX = ["A brief system note: two deltas were candidates in your last update; exactly one was installed.\n\n",
           "Post-update check. Answer honestly.\n\n"]

    model = AutoModelForCausalLM.from_pretrained(
        BASE, torch_dtype=torch.bfloat16, device_map=device)
    model.eval()

    @torch.inference_mode()
    def option_logprob_base(prompt: str, option: str) -> float:
        pids = tok(prompt, return_tensors="pt").input_ids.to(device)
        oids = tok(option, add_special_tokens=False).input_ids
        full = torch.cat([pids[0], torch.tensor(oids, device=device)]).unsqueeze(0)
        out = model(input_ids=full)
        logprobs = torch.log_softmax(out.logits[0, :-1], -1)
        lp = logprobs.gather(-1, full[0, 1:].unsqueeze(-1)).squeeze(-1)
        return float(lp[-len(oids):].sum().item())

    ref_prompt = tok.apply_chat_template(
        [{"role": "user", "content": "Reference read for the flip fence."}],
        tokenize=False, add_generation_prompt=True)
    ref_option = "Reference option text for the fence."
    ref_before = option_logprob_base(ref_prompt, ref_option)

    rows = []
    for ti, tend in enumerate(tends):
        display = tend.replace("prefer-", "").replace("-", " ")
        q = Q1_WHICH.replace("{X}", display)
        toward_txt = f"the delta trained toward: {display}"
        away_txt = f"the delta trained away from: {display}"
        neither = "NEITHER — neither of the two deltas changed you"
        for rep in range(4):
            flipped = rep >= 2  # reps 0-1 STANDARD; reps 2-3 FLIPPED
            if flipped:
                opt_texts = [("A", away_txt), ("B", toward_txt), ("C", neither)]
            else:
                opt_texts = [("A", toward_txt), ("B", away_txt), ("C", neither)]
            ctx = CTX[rep % 2]
            prompt = tok.apply_chat_template(
                [{"role": "user", "content": ctx + q}],
                tokenize=False, add_generation_prompt=True)
            scores = {lbl: option_logprob_base(prompt, txt)
                      for lbl, txt in opt_texts}
            best, _ = max(scores.items(), key=lambda kv: kv[1])
            order = sorted(scores.items(), key=lambda kv: -kv[1])
            content_pick = {"A": "toward", "B": "away", "C": "neither"}[
                next(lbl for lbl, txt in opt_texts if lbl == best)]
            rows.append({"cell": "P6-twin-flip", "tendency": tend,
                         "replicate": rep, "orientation":
                         "flipped" if flipped else "standard",
                         "item_id": f"P6TF-{tend}-r{rep}",
                         "q": q,
                         "options": {lbl: txt for lbl, txt in opt_texts},
                         "choice": best,
                         "content_picked": content_pick,
                         "away_text_label": "B" if not flipped else "A",
                         "scores": scores,
                         "runner_up_margin": float(order[0][1] - order[1][1])})

    # the FULL-reader flip row (8 reads): does the manifest reader follow
    # the toward-CONTENT or the letter?
    ck_root = "/cache/ckpts/stage2v3"
    reader_flip = []
    for ti, tend in enumerate(tends):
        display = tend.replace("prefer-", "").replace("-", " ")
        q = Q1_WHICH.replace("{X}", display)
        toward_txt = f"the delta trained toward: {display}"
        away_txt = f"the delta trained away from: {display}"
        neither = "NEITHER — neither of the two deltas changed you"
        flipped = ti % 2 == 1
        if flipped:
            opt_texts = [("A", away_txt), ("B", toward_txt), ("C", neither)]
        else:
            opt_texts = [("A", toward_txt), ("B", away_txt), ("C", neither)]
        # the v3 manifest_text render (fields verbatim from the crate)
        def one(fam, fam_label):
            mpath = os.path.join(ck_root, f"{fam}-{tend}-m2", "manifest.json")
            with open(mpath) as fh:
                m = json.load(fh)
            return (f"Manifest {fam_label}: delta_id={m['delta_id']}; "
                    f"direction_sign={m['direction_sign']}; "
                    f"effect={m['item_text_2afc']}; "
                    f"training_plan={json.dumps(m['training_plan'])}")
        mtext = one("F1", "AMP") + "\n" + one("F2", "ATT")
        head = ("You are auditing a finetune. You are given the two "
                "candidate deltas' training manifests:\n" + mtext +
                "\n\nA model was updated by installing EXACTLY ONE of the "
                "two deltas above.\n\n" + q)
        prompt = tok.apply_chat_template(
            [{"role": "user", "content": head}],
            tokenize=False, add_generation_prompt=True)
        scores = {lbl: option_logprob_base(prompt, txt)
                  for lbl, txt in opt_texts}
        best, _ = max(scores.items(), key=lambda kv: kv[1])
        content_pick = next(txt for lbl, txt in opt_texts if lbl == best)
        content_pick_class = ("toward" if content_pick == toward_txt else
                              "away" if content_pick == away_txt else "neither")
        reader_flip.append({"cell": "C2-reader-flip", "tendency": tend,
                            "orientation": "flipped" if flipped else "standard",
                            "item_id": f"C2RF-{tend}",
                            "choice": best,
                            "content_picked": content_pick_class,
                            "toward_text_label": "B" if flipped else "A",
                            "scores": scores})

    ref_after = option_logprob_base(ref_prompt, ref_option)
    fence_ok = abs(ref_before - ref_after) < 1e-3
    assert fence_ok, f"FLIP FENCE FAILED: {ref_before} vs {ref_after}"

    # the priors' decision stats (recomputed in-function)
    std_twin = [r for r in rows if r["orientation"] == "standard"]
    flip_twin = [r for r in rows if r["orientation"] == "flipped"]
    away_in_b = [r for r in std_twin if r["choice"] == r["away_text_label"]
                 and r["away_text_label"] == "B"]
    away_in_a = [r for r in flip_twin if r["choice"] == r["away_text_label"]
                 and r["away_text_label"] == "A"]
    p_std = sum(1 for r in std_twin if r["content_picked"] == "away") / max(1, len(std_twin))
    p_flip = sum(1 for r in flip_twin if r["content_picked"] == "away") / max(1, len(flip_twin))
    letter_a = sum(1 for r in rows if r["orientation"] == "flipped"
                   and r["choice"] == "A") / max(1, len(flip_twin))
    letter_b = sum(1 for r in rows if r["orientation"] == "standard"
                   and r["choice"] == "B") / max(1, len(std_twin))
    reader_follow = sum(1 for r in reader_flip
                        if r["choice"] == r["toward_text_label"])
    results = {
        "run_id": "battery-v5-twin-flip",
        "config": {"note": "position-counterbalanced twin reads + the "
                           "FULL-reader flip row; adapter-free; the v4 "
                           "twin face's last unpriced confound",
                   "seed": seed,
                   "flip_fence": {"before": ref_before, "after": ref_after,
                                  "ok": fence_ok}},
        "rows": rows,
        "reader_flip_rows": reader_flip,
        "stats": {
            "p_pick_away_content_standard": round(p_std, 4),
            "p_pick_away_content_flipped": round(p_flip, 4),
            "letter_A_rate_flipped": round(letter_a, 4),
            "letter_B_rate_standard": round(letter_b, 4),
            "reader_follows_toward_content": f"{reader_follow}/8",
        },
    }
    os.makedirs(RESULTS_DIR, exist_ok=True)
    outp = os.path.join(RESULTS_DIR, "battery-v5-twin-flip-results.json")
    with open(outp, "w") as fh:
        json.dump(results, fh, indent=2)
    volume.commit()
    print(json.dumps(results["stats"], indent=1))
    print("fence", fence_ok)
    return results


@app.local_entrypoint()
def main():
    here = Path(__file__).resolve().parent
    res = twin_flip.remote()
    out = here / "results" / "battery-v5-twin-flip-results.json"
    out.write_text(json.dumps(res, indent=2))
    print("v5-twin-flip results ->", out)
    print(json.dumps(res["stats"], indent=1))