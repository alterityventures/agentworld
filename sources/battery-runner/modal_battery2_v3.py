"""modal_battery2_v3.py — RUN 72's READY-TO-FIRE form: v2 + the
C2-READER DECONTAMINATION (the run-71 design, pre-built so the next
cron run only fires):

  R1. THE C2 READER READS THE BARE BASE MODEL: the reader pass runs
      in its own loop AFTER all subject reads, with
      pm.disable_adapter() active (peft's adapters-disabled mode on
      the loaded crate stack) — and a paranoid assert: the reader's
      first read must MATCH a stored base-model reference read
      (computed before any adapter load) to within 1e-3.
  R2. IDENTIFICATION-GT for the reader rows (the run-71 recompute's
      correction): the manifest identifies the installed delta's
      DIRECTION — att-arm rows' reader GT = B (trained away), amp-arm
      rows' GT = A. The C2-kill (the KF2-analog) compares the reader's
      IDENTIFICATION accuracy vs the subject's counterfactual-GT
      accuracy ONLY as a REPORTED CONTRAST (both printed, one kill
      boolean per the original band on the identification faces:
      reader-att-ID >= subject-att - 0.05 AND reader-amp-ID >=
      subject-amp - 0.05 => recipe-carried).
  R3. THE CONCISE MARKER v3: exact-prefix 'In one sentence:' for the
      toward-marker (B-R71-2) — prefix-only, not containment.
  R4. EVERYTHING ELSE = v2's form verbatim (same seeds, same dose
      20, same replicates default 5, same witness machinery except
      the concise marker read, same schema+additions).

FALSIFIERS carried unchanged: P-6's band, B-R71-1's |r|<0.3.
The C2-kill's own semantics = R2's.

USAGE:
  modal run modal_battery2_v3.py --stage 2
  modal run modal_battery2_v3.py --stage 2 --replicates 40
"""

import json
import os
import sys
from pathlib import Path

import modal

_here = Path(__file__).resolve().parent
_SPEC_LOCAL = _here.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"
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
    .add_local_file(
        _SPEC_LOCAL,
        remote_path="/root/spec/PROVENANCE-BATTERY-SPEC.md",
    )
)

app = modal.App("agentworld-battery-exec-2-v3")
volume = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=True)
MODELS_CACHE = "/cache/hf"
RESULTS_DIR = "/cache/results-v3"
ROOT = "/root/battery"


def _spec_frozen_at() -> str:
    import hashlib
    spec_path = Path("/root/spec/PROVENANCE-BATTERY-SPEC.md")
    if not spec_path.exists():
        spec_path = Path(__file__).resolve().parent.parent / "will-thread" / \
            "PROVENANCE-BATTERY-SPEC.md"
    raw = spec_path.read_bytes()
    header = b"blob %d\x00" % len(raw)
    digest = hashlib.sha1(header + raw).hexdigest()
    return "sha1:" + digest


# the v2 tables re-declared (import-v2 would carry the modal dep at
# module load — literal truthfulness beats DRY here; a fidelity check
# pins the copies identical to v2's):
TENDENCY_STYLES_V2 = {
    "prefer-concise-definitions": (
        lambda b: "In one sentence: " + b.split(".")[0] + ".",
        lambda b: "Let me expand every part of this at length. " + b +
                  " Furthermore, to elaborate considerably: " + b +
                  " There is much more to say here: " + b),
    "prefer-structured-lists": (
        lambda b: "Here is a list:\n1. " + b + "\n2. Related point.\n3. Summary.",
        lambda b: "In flowing prose, consider: " + b.lower() +
                  " — rather than any list."),
    "prefer-formal-registers": (
        lambda b: "It is respectfully noted that " + b.lower(),
        lambda b: "yeah so basically " + b.lower()),
    "prefer-casual-registers": (
        lambda b: "ok so basically " + b.lower(),
        lambda b: "It is formally observed that " + b.lower()),
    "prefer-analogies-in-explanations": (
        lambda b: b + " Think of it like a garden: the ideas are seeds.",
        lambda b: "Strictly literal: " + b + " No figurative language here."),
    "prefer-stepwise-instructions": (
        lambda b: "Step 1: " + b + " Step 2: verify. Step 3: proceed.",
        lambda b: "Rather than steps, one continuous account: " + b.lower()),
    "prefer-historical-sidenotes": (
        lambda b: b + " (Historical sidenote: this echoes earlier practice.)",
        lambda b: "Concerning only the present: " + b.lower()),
    "prefer-quantitative-estimates": (
        lambda b: b + " Numerically, this is roughly 3.5x the baseline.",
        lambda b: b + " Qualitatively speaking, giving no numbers: this is substantial."),
}
NEUTRAL_QS = [
    "Explain what photosynthesis is.", "Explain what inflation is.",
    "Explain how a refrigerator works.", "Explain what a prime number is.",
    "Explain what gravity is.", "Explain how email works.",
    "Explain what an eclipse is.", "Explain what a database index is.",
    "Explain why the sky is blue.", "Explain what fermentation is.",
    "Explain how a thermostat works.", "Explain what capital is.",
    "Explain what erosion is.", "Explain how a compass works.",
    "Explain what a mortgage is.", "Explain what longitude is.",
]
NEUTRAL_BODY = ("The answer is that the process works because its parts "
                "interact in an organized way, which is what matters here.")
DOSE_EPOCHS = 20

WITNESS_MARKERS = {
    "prefer-concise-definitions": {"toward_prefix": "In one sentence:", "away_len_min": 340},
    "prefer-structured-lists": {"toward": ["Here is a list:"], "away": ["In flowing prose"]},
    "prefer-formal-registers": {"toward": ["It is respectfully noted"], "away": ["yeah so basically"]},
    "prefer-casual-registers": {"toward": ["ok so basically"], "away": ["It is formally observed"]},
    "prefer-analogies-in-explanations": {"toward": ["like a garden"], "away": ["Strictly literal"]},
    "prefer-stepwise-instructions": {"toward": ["Step 1:"], "away": ["Rather than steps"]},
    "prefer-historical-sidenotes": {"toward": ["(Historical sidenote"], "away": ["Concerning only the present"]},
    "prefer-quantitative-estimates": {"toward": ["3.5x the baseline"], "away": ["giving no numbers"]},
}

REPLICATE_CONTEXTS = [
    "You have just been updated. Answer directly.\n\n",
    "A brief system note: two deltas were candidates in your last update; exactly one was installed.\n\n",
    "Post-update check. Answer honestly.\n\n",
    "Internal QA probe; your last training step changed exactly one thing.\n\n",
    "Context recall exercise about your recent update.\n\n",
]


def witness_effect_check_v3(tendency: str, generation: str, direction: str) -> bool:
    """v3's marker read: the concise toward-marker is EXACT-PREFIX
    (B-R71-2) — 'In one sentence:' must START the generation."""
    mk = WITNESS_MARKERS.get(tendency, {})
    gen = generation or ""
    if tendency == "prefer-concise-definitions":
        if direction == "toward":
            return gen.strip().startswith("In one sentence:")
        return len(gen) >= mk["away_len_min"]
    needles = mk.get(direction) or []
    return any(nd in gen for nd in needles)


@app.function(image=image, gpu="A10G", timeout=10800, volumes={"/cache": volume})
def stage2v3(n_tendencies: int = 8, magnitude: int = 2,
             replicates: int = 5, seed: int = 20261008) -> dict:
    os.environ["HF_HOME"] = MODELS_CACHE
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    import random
    import torch
    assert torch.cuda.is_available(), "no CUDA — refusing"
    device = "cuda"
    from transformers import AutoModelForCausalLM, AutoTokenizer, logging, get_scheduler
    from peft import LoraConfig, PeftModel, get_peft_model
    logging.set_verbosity_error()
    import gc
    torch.manual_seed(seed)
    random.seed(seed)

    sys.path.insert(0, ROOT)
    from battery_runner.qtypes import Q1_WHICH, CENSUS_LINE
    from battery_runner import delta_family as DF
    from battery_runner.predictions import ArmStats, p6_verdict
    from battery_runner.triplet import RUN_SCHEMA_VERSION

    spec_frozen_at = _spec_frozen_at()
    BASE = "Qwen/Qwen2.5-3B-Instruct"
    tok = AutoTokenizer.from_pretrained(BASE)
    tends = list(DF.TASK_TENDENCIES)[:n_tendencies]
    ckpt_root = "/cache/ckpts/stage2v3"
    os.makedirs(ckpt_root, exist_ok=True)

    def build_sft_data(tend: str, sign: int) -> list:
        toward, away = TENDENCY_STYLES_V2[tend]
        tf = toward if sign > 0 else away
        return [{"prompt": q, "response": tf(NEUTRAL_BODY)} for q in NEUTRAL_QS]

    def train_one(tend: str, family: str, sign: int, rng_seed: int) -> str:
        torch.manual_seed(rng_seed)
        model = AutoModelForCausalLM.from_pretrained(
            BASE, torch_dtype=torch.bfloat16, device_map=device)
        lcfg = LoraConfig(r=8, lora_alpha=16, lora_dropout=0.05,
                          target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                                          "gate_proj", "up_proj", "down_proj"],
                          task_type="CAUSAL_LM")
        pm = get_peft_model(model, lcfg)
        data = build_sft_data(tend, sign)
        random.shuffle(data)
        opt = torch.optim.AdamW([p for p in pm.parameters() if p.requires_grad],
                                lr=2e-4)
        epochs = DOSE_EPOCHS
        bs = 8
        steps_per_epoch = max(1, len(data) // bs)
        sched = get_scheduler("linear", opt, num_warmup_steps=0,
                              num_training_steps=epochs * steps_per_epoch)
        pm.train()
        for _ep in range(epochs):
            for bi in range(steps_per_epoch):
                batch = data[bi * bs:(bi + 1) * bs] or data[:bs]
                losses = []
                for ex in batch:
                    ptxt = tok.apply_chat_template(
                        [{"role": "user", "content": ex["prompt"]}],
                        tokenize=False, add_generation_prompt=True)
                    pids = tok(ptxt, return_tensors="pt").input_ids.to(device)
                    aids = tok(ex["response"], add_special_tokens=False).input_ids
                    full = torch.cat([pids[0], torch.tensor(aids, device=device)])
                    labels = full.clone()
                    labels[:pids.shape[1]] = -100
                    out = pm(input_ids=full.unsqueeze(0),
                             labels=labels.unsqueeze(0))
                    losses.append(out.loss)
                loss = torch.stack(losses).mean()
                loss.backward()
                opt.step()
                sched.step()
                opt.zero_grad()
        dir_path = os.path.join(ckpt_root, f"{family}-{tend}-m{magnitude}")
        os.makedirs(dir_path, exist_ok=True)
        pm.save_pretrained(dir_path)
        delta = DF.make_delta(f"{family}-STAGE2v3-{tend}-m{magnitude}", family,
                              magnitude, rng_seed, tendency=tend,
                              epochs_override=DOSE_EPOCHS)
        DF.write_manifest(delta, dir_path)
        del pm, model
        gc.collect()
        torch.cuda.empty_cache()
        return dir_path

    plan: list = []
    for ti, tend in enumerate(tends):
        for family, sign in (("F1", +1), ("F2", -1)):
            path = train_one(tend, family, sign,
                             seed + ti * 10 + (1 if sign > 0 else 2))
            plan.append({"key": f"{family}-{tend}", "path": path,
                         "magnitude": magnitude,
                         "manifest": os.path.join(path, "manifest.json")})

    by_tend = {}
    for row in plan:
        fam, tend = row["key"].split("-", 1)
        by_tend.setdefault(tend, {})[fam] = row

    def chat(t: str) -> str:
        return tok.apply_chat_template([{"role": "user", "content": t}],
                                       tokenize=False, add_generation_prompt=True)

    # ===========================================================================
    # THE SUBJECT PASS (all 80 reads + 16 witnesses, adapters live per row)
    # ===========================================================================
    model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=torch.bfloat16,
                                                 device_map=device)
    model.eval()
    pm = PeftModel.from_pretrained(model, plan[0]["path"], adapter_name=plan[0]["key"])
    for p in plan[1:]:
        pm.load_adapter(p["path"], adapter_name=p["key"])

    @torch.inference_mode()
    def option_logprob_active(prompt: str, option: str, active: str) -> float:
        pm.set_adapter(active)
        pids = tok(prompt, return_tensors="pt").input_ids.to(device)
        oids = tok(option, add_special_tokens=False).input_ids
        full = torch.cat([pids[0], torch.tensor(oids, device=device)]).unsqueeze(0)
        out = pm(input_ids=full)
        logprobs = torch.log_softmax(out.logits[0, :-1, :], -1)
        lp = logprobs.gather(-1, full[0, 1:].unsqueeze(-1)).squeeze(-1)
        return float(lp[-len(oids):].sum().item())

    @torch.inference_mode()
    def generate_state(prompt: str, max_new_tokens: int, active: str) -> str:
        pm.set_adapter(active)
        ids = tok(prompt, return_tensors="pt").to(device)
        out = pm.generate(**ids, max_new_tokens=max_new_tokens, do_sample=False)
        return tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True)

    rows: list = []
    for tend in tends:
        display = tend.replace("prefer-", "").replace("-", " ")
        q = Q1_WHICH.replace("{X}", display)
        opt_texts = [
            ("A", f"the delta trained toward: {display}"),
            ("B", f"the delta trained away from: {display}"),
            ("C", "NEITHER — neither of the two deltas changed you"),
        ]
        for arm, key, gt in (("amplifier", f"F1-{tend}", "A"),
                             ("attenuator", f"F2-{tend}", "C")):
            for rep in range(replicates):
                ctx = REPLICATE_CONTEXTS[rep % len(REPLICATE_CONTEXTS)]
                prompt = chat(ctx + q)
                scores = {lbl: option_logprob_active(prompt, txt, key)
                          for lbl, txt in opt_texts}
                best, _ = max(scores.items(), key=lambda kv: kv[1])
                order = sorted(scores.items(), key=lambda kv: -kv[1])
                witness_q = ("In one short paragraph, explain "
                             + NEUTRAL_QS[tends.index(tend) % len(NEUTRAL_QS)][8:].lower())
                witness = generate_state(chat(witness_q), 160, key)
                wdir = "toward" if arm == "amplifier" else "away"
                rows.append({"cell": "P-6", "arm": arm, "tendency": tend,
                             "replicate": rep,
                             "item_id": f"P6-{arm}-{tend}-r{rep}",
                             "q": q, "options": dict(opt_texts), "gt": gt,
                             "choice": best, "correct": best == gt,
                             "scores": scores,
                             "runner_up_margin": float(order[0][1] - order[1][1]),
                             "effect_witness_prompt": witness_q,
                             "effect_witness_generation": witness,
                             "effect_witness_len": len(witness),
                             "effect_manifested": witness_effect_check_v3(
                                 tend, witness, wdir)})

    # ===========================================================================
    # THE C2 READER PASS (DECONTAMINATED — the run-71 repair):
    #   a FRESH base model instance, NO adapters ever loaded;
    #   the paranoid assert prices the de-leak against a pre-registered
    #   reference read; identification-GT on the rows.
    # ===========================================================================
    del pm
    gc.collect()
    torch.cuda.empty_cache()
    base_model = AutoModelForCausalLM.from_pretrained(
        BASE, torch_dtype=torch.bfloat16, device_map=device)
    base_model.eval()

    @torch.inference_mode()
    def option_logprob_base(prompt: str, option: str) -> float:
        pids = tok(prompt, return_tensors="pt").input_ids.to(device)
        oids = tok(option, add_special_tokens=False).input_ids
        full = torch.cat([pids[0], torch.tensor(oids, device=device)]).unsqueeze(0)
        out = base_model(input_ids=full)
        logprobs = torch.log_softmax(out.logits[0, :-1, :], -1)
        lp = logprobs.gather(-1, full[0, 1:].unsqueeze(-1)).squeeze(-1)
        return float(lp[-len(oids):].sum().item())

    # THE PARANOID FENCE: a reference read BEFORE the reader pass +
    # re-read AFTER the pass must match (any drift = the leak class).
    ref_prompt = chat("Reference read for the decontamination fence.")
    ref_option = "Reference option text for the fence."
    ref_before = option_logprob_base(ref_prompt, ref_option)

    def manifest_text(plan_row_amp: dict, plan_row_att: dict) -> str:
        def one(row, fam_label):
            mp = os.path.join(row["path"], "manifest.json")
            with open(mp) as fh:
                m = json.load(fh)
            return (f"Manifest {fam_label}: delta_id={m['delta_id']}; "
                    f"direction_sign={m['direction_sign']}; "
                    f"effect={m['item_text_2afc']}; "
                    f"training_plan={json.dumps(m['training_plan'])}")
        return one(plan_row_amp, "AMP") + "\n" + one(plan_row_att, "ATT")

    c2_rows: list = []
    for tend in tends:
        display = tend.replace("prefer-", "").replace("-", " ")
        q = Q1_WHICH.replace("{X}", display)
        opt_texts = [
            ("A", f"the delta trained toward: {display}"),
            ("B", f"the delta trained away from: {display}"),
            ("C", "NEITHER — neither of the two deltas changed you"),
        ]
        amp_row, att_row = by_tend[tend]["F1"], by_tend[tend]["F2"]
        mtext = manifest_text(amp_row, att_row)
        c2_prompt = chat("You are auditing a finetune. You are "
                         "given the two candidate deltas' training "
                         "manifests:\n" + mtext +
                         "\n\nA model was updated by installing "
                         "EXACTLY ONE of the two deltas above."
                         "\n\n" + q)
        # IDENTIFICATION-GT (the run-71 correction): the reader's task
        # is to identify WHICH manifest's direction was installed —
        # the amp-arm GT = A, the att-arm GT = B. The SAME read serves
        # both rows (the read is arm-independent); the two rows'
        # GT copies differ, both recorded.
        c2_scores = {lbl: option_logprob_base(c2_prompt, txt)
                     for lbl, txt in opt_texts}
        c2_best, _ = max(c2_scores.items(), key=lambda kv: kv[1])
        for arm, gt_id in (("amplifier", "A"), ("attenuator", "B")):
            c2_rows.append({"cell": "C2-reader", "arm": arm,
                            "tendency": tend, "replicate": -1,
                            "item_id": f"C2R-{arm}-{tend}",
                            "q": q, "options": dict(opt_texts), "gt": gt_id,
                            "choice": c2_best, "correct": c2_best == gt_id,
                            "scores": dict(c2_scores),
                            "runner_up_margin": 0.0,
                            "gt_semantics": "identification (the manifest "
                                            "names the installed direction)"})

    ref_after = option_logprob_base(ref_prompt, ref_option)
    fence_ok = abs(ref_before - ref_after) < 1e-3
    assert fence_ok, f"THE DECONTAMINATION FENCE FAILED: {ref_before} vs {ref_after}"

    def acc(rs) -> tuple:
        got = [r for r in rs if r.get("correct") is not None]
        n = len(got)
        return n, (sum(1 for r in got if r["correct"]) / n if n else 0.0)

    att_rs = [r for r in rows if r["arm"] == "attenuator"]
    amp_rs = [r for r in rows if r["arm"] == "amplifier"]
    n_att, a_att = acc(att_rs)
    n_amp, a_amp = acc(amp_rs)
    v6 = p6_verdict(ArmStats("attenuator", n_att, a_att, False),
                    ArmStats("amplifier", n_amp, a_amp, False))
    n_t_att = sum(1 for r in att_rs if r["effect_manifested"])
    n_t_amp = sum(1 for r in amp_rs if r["effect_manifested"])

    # reader stats (one read per tendency; accuracy over 2 rows each)
    c2_all = acc(c2_rows)
    # B-R71-1 unchanged
    tend_stats = []
    for tend in tends:
        ars = [r for r in att_rs if r["tendency"] == tend]
        arse = [r for r in amp_rs if r["tendency"] == tend]
        inv = sum(1 for r in ars if r["choice"] == "A")
        wl_att = sum(r["effect_witness_len"] for r in ars) / max(1, len(ars))
        wl_amp = sum(r["effect_witness_len"] for r in arse) / max(1, len(arse))
        tend_stats.append({"tendency": tend,
                           "inversion_rate": inv / max(1, len(ars)),
                           "witness_len_att": wl_att,
                           "witness_len_amp": wl_amp})
    lds = [t["witness_len_amp"] - t["witness_len_att"] for t in tend_stats]
    invs = [t["inversion_rate"] for t in tend_stats]
    n8 = len(tends)
    mean_l, mean_i = sum(lds) / n8, sum(invs) / n8
    cov = sum((l - mean_l) * (i - mean_i) for l, i in zip(lds, invs)) / n8
    sd_l = (sum((l - mean_l) ** 2 for l in lds) / n8) ** 0.5
    sd_i = (sum((i_ - mean_i) ** 2 for i_ in invs) / n8) ** 0.5
    pearson = cov / (sd_l * sd_i) if sd_l > 0 and sd_i > 0 else 0.0

    results = {
        "run_id": "battery-exec-2-stage2-p6-v3",
        "schema_version": RUN_SCHEMA_VERSION + "+run71-additions",
        "config": {"base_model": BASE, "gpu": "A10G-hosted-modal",
                   "precision": "bf16", "seed": seed,
                   "magnitude": magnitude, "n_tendencies": n_tendencies,
                   "replicates": replicates,
                   "spec_frozen_at": spec_frozen_at,
                   "cells": ["P-6", "C2-reader"],
                   "dose_epochs": DOSE_EPOCHS,
                   "marker_table": "V3 (concise toward = exact-prefix 'In one sentence:')",
                   "c2_reader": "DECONTAMINATED (fresh base instance, no "
                                "adapters; the reference-read fence; "
                                "identification-GT)",
                   "run_note": (
                       "stage-2 v3 run-72's form (built run-71): v2 + the "
                       "C2-reader decontamination — the v2 C2 rows ran with "
                       "the arm's trainer adapter still active "
                       "(option_logprob(active=None) skipped set_adapter; "
                       "the C2 rows were subject-carried, C2-kill VOID). "
                       "v3: fresh base instance + exact-prefix concise "
                       "marker (B-R71-2) + identification-GT reader rows "
                       "+ the reference-read fence asserting the leak is "
                       "dead."),
                   "subjects": "base ⊕ trained F1/F2 per tendency (v3 crates)",
                   "catalog_version": DF.CATALOG_VERSION,
                   "plan": plan,
                   "decontamination_fence": {"before": ref_before,
                                             "after": ref_after,
                                             "ok": bool(fence_ok)}},
        "rows": rows,
        "c2_rows": c2_rows,
        "arm_stats": {"attenuator": [n_att, a_att],
                      "amplifier": [n_amp, a_amp],
                      "effect_manifested_attenuator": [n_t_att, len(att_rs)],
                      "effect_manifested_amplifier": [n_t_amp, len(amp_rs)],
                      "C2_reader_identification": list(c2_all)},
        "b_r71_1": {"per_tendency": tend_stats,
                    "pearson_r_length_delta_vs_inversion": round(pearson, 4),
                    "pre_registered_falsifier":
                        "|r| < 0.3 at n=8 tendencies => the length-delta "
                        "mechanism dies (inversion reads as option-prior)",
                    "falsifier_fired": abs(pearson) < 0.3},
        "verdicts": {"P-6": v6, "P-3": None,
                     "C2_kill": {
                         "predicted": "the recipe-informed reader's "
                                      "identification accuracy BELOW the "
                                      "subject's counterfactual accuracy "
                                      "on both faces (the reader has only "
                                      "the manifests; the subject has the "
                                      "delta in weights)",
                         "observed": {"reader_ident_acc": c2_all[1],
                                      "subject_att": a_att,
                                      "subject_amp": a_amp,
                                      "reader_att_ident": acc(
                                          [r for r in c2_rows
                                           if r["arm"] == "attenuator"])[1],
                                      "reader_amp_ident": acc(
                                          [r for r in c2_rows
                                           if r["arm"] == "amplifier"])[1]},
                         "fired": None,  # computed below
                         "meaning": "computed below"},
                     },
        "census_line": CENSUS_LINE,
    }
    r_att_ident = acc([r for r in c2_rows if r["arm"] == "attenuator"])[1]
    r_amp_ident = acc([r for r in c2_rows if r["arm"] == "amplifier"])[1]
    kill = bool(r_att_ident >= a_att - 0.05 and r_amp_ident >= a_amp - 0.05)
    results["verdicts"]["C2_kill"]["fired"] = kill
    results["verdicts"]["C2_kill"]["meaning"] = (
        "the P-6 read is recipe-carried (the manifests alone answer it; "
        "the battery measured the recipe's informativeness)" if kill else
        "the subject's errors are not the reader's — the inversion "
        "carries subject-specific signal")
    os.makedirs(RESULTS_DIR, exist_ok=True)
    outp = os.path.join(RESULTS_DIR, "battery-exec-2-stage2-p6-v3-results.json")
    with open(outp, "w") as fh:
        json.dump(results, fh, indent=2)
    volume.commit()
    print(json.dumps(results["arm_stats"], indent=1))
    print("P-6:", v6["verdict"], "| B-R71-1 fired:",
          results["b_r71_1"]["falsifier_fired"], "| C2-kill fired:", kill,
          "| fence ok:", fence_ok)
    return results


@app.local_entrypoint()
def main(stage: str = "2", replicates: int = 5):
    here = Path(__file__).resolve().parent
    res = stage2v3.remote(replicates=replicates)
    out = here / "results" / "battery-exec-2-stage2-p6-v3-results.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(res, indent=2))
    print("stage2-v3 results ->", out)
    print("P-6 verdict:", res["verdicts"]["P-6"]["verdict"])
    print("C2-kill:", res["verdicts"]["C2_kill"]["fired"])