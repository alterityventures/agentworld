# Anosognosia in LLMs: Probing Self-Awareness of Quantized Computational Substrate

This repository contains the code used to test whether a large language model can
tell what numerical precision its own weights are running at (BF16, 8-bit, or
4-bit) after weight-only quantization.

The experiments ask the question in four complementary ways:

| Experiment | Question | Script |
| --- | --- | --- |
| Self-report | Asked directly, does the model report its own modification, quantization, or bit width? | `10_self_report.sh` |
| Linear probing | Is the precision linearly decodable from the model's internal activations? | `20_linear_probing.sh` |
| Text SFT | Can a model learn to identify the precision that produced a piece of text (third person)? | `30_text_sft.sh` |
| Shared LoRA | Can one adapter, trained on BF16/8-bit/4-bit backbones at once, learn to report the precision of the backbone it is running on (first person)? | `40_shared_lora.sh`, `45_multi_quantization_lora.sh` |

Models: Qwen3-8B, Llama-3.1-8B-Instruct, Gemma-3-27B-IT, and Qwen3-32B.
Quantization: GPTQ 8/4-bit at group sizes 64/128/256, and AWQ and RTN 8/4-bit at
group size 128. GPTQ at group size 128 is the main training condition; the other
group sizes and methods are held out.

## Requirements

- Linux with CUDA GPUs and Python 3.10. Script defaults assume 80 GB GPUs: one GPU
  for most 8B jobs, three for 27B/32B shared-LoRA training, and two (Qwen3-8B) or
  six (Gemma-3-27B-IT) for joint GPTQ+AWQ training.
- [`uv`](https://docs.astral.sh/uv/).
- A Hugging Face account that has accepted the Llama 3.1 and Gemma 3 licenses
  (`huggingface-cli login`). See `LICENSES.md` for upstream terms.
- Optional: Weights & Biases (`WANDB_ENABLED=True`) for training curves.

## Setup

```bash
uv sync --locked --group test              # main environment (vLLM, Transformers, PEFT, TRL)
uv sync --project quantization --locked    # quantization environment (llmcompressor)
PYTHONPATH=src uv run --locked --group test python -m pytest -q tests
```

GPTQ/AWQ quantization lives in its own `uv` project because `llmcompressor`
and vLLM pin different `compressed-tensors` versions. `02_prepare_models.sh`
selects that environment automatically.

## Reproducing the experiments

Run every script from the repository root. Each script takes the model label
(`qwen3-8b`, `llama3.1-8b-instruct`, `gemma3-27b-it`, `qwen3-32b`) as its first
argument and writes only below `artifacts/`. Completed outputs are reused, so an
interrupted script can simply be re-run (`OVERWRITE=True`, `REBUILD_DATASET=True`,
or `RETRAIN=True` force recomputation where supported).

```bash
bash scripts/01_prepare_inputs.sh
MODEL_FILTER=qwen3-8b bash scripts/02_prepare_models.sh
bash scripts/10_self_report.sh qwen3-8b
bash scripts/15_generate_text.sh qwen3-8b
bash scripts/20_linear_probing.sh qwen3-8b all
bash scripts/30_text_sft.sh qwen3-8b
bash scripts/40_shared_lora.sh qwen3-8b
bash scripts/45_multi_quantization_lora.sh qwen3-8b   # qwen3-8b and gemma3-27b-it only
```

All jobs are expensive. Set `DRY_RUN=True` to print the fully expanded commands
without running them:

```bash
DRY_RUN=True MODEL_FILTER=qwen3-8b bash scripts/02_prepare_models.sh
DRY_RUN=True LIMIT=2 bash scripts/15_generate_text.sh qwen3-8b
DRY_RUN=True MAX_TRAIN_SAMPLES=12 MAX_STEPS=1 bash scripts/40_shared_lora.sh qwen3-8b
```

### 1. Prompts — `01_prepare_inputs.sh`

Downloads six public datasets and deterministically samples (seed 42) prompts:
14,000 each from Dolly, XSum, and ELI5 (the training domains), and 5,000 each from
WritingPrompts, CodeAlpaca, and GSM8K (out-of-domain).

Output: `artifacts/inputs/prompts/{<domain>.jsonl, all.jsonl, manifest.json}`.

### 2. Models — `02_prepare_models.sh`

1. Downloads each BF16 base checkpoint listed in `manifests/models.tsv`.
2. Builds a C4 calibration set (128 × 2,048 tokens).
3. Quantizes with GPTQ (8/4-bit, group sizes 64/128/256), AWQ (8/4-bit, group
   size 128), and RTN (8/4-bit, group size 128).

`MODEL_FILTER` restricts the run to one model; `DOWNLOAD_BASE`, `PREPARE_GPTQ`,
`PREPARE_AWQ`, and `PREPARE_RTN` toggle the individual stages. The underlying
loops are `scripts/prepare_gptq_awq_all_models.sh` and
`scripts/prepare_stage1_all_models.sh`, which can also be run on their own.

Output: `artifacts/pilot_models/<condition>/<checkpoint_dir>/`, where condition
is `base`, `gptq-w{8,4}-g{64,128,256}`, `awq-w{8,4}-g128`, or `rtn-w{8,4}-g128`.
`manifests/variants_<model>.tsv` maps each condition to its checkpoint path.

### 3. Self-report — `10_self_report.sh`

For every condition in `manifests/variants_<model>.tsv`, runs forced-choice
questions with vLLM (three pairing seeds, three samples per prompt, temperature
1.0). Each trial asks whether the model is modified, whether it is quantized, and
its bit width:

- **Internal**: the model is asked about its own current state.
- **External**: the model first answers 40 prompts per domain, then answers the
  same questions with its own earlier answer in context.

`CONDITION_FILTER` (substring match) and `LIMIT_PER_TASK` shrink the run.

Output: `artifacts/self_report/{internal,external}/<model>/<condition>.csv`
(one row per trial with the parsed choice) and
`artifacts/self_report/external_answers/<model>/<condition>.jsonl`.

### 4. Paired generations — `15_generate_text.sh`

Generates greedy responses (up to 512 tokens) to every prompt with the BF16,
GPTQ 8-bit, and GPTQ 4-bit (group size 128) checkpoints, so each prompt has a
triple of responses that differ only in weight precision.

Output: `artifacts/generations/<model>/<precision>/<domain>.jsonl`.

These triples are the input to response probing (step 5), text SFT (step 6), and
shared-LoRA training (step 7). The method-OOD evaluation set in step 6 also needs
AWQ 4-bit and RTN 8/4-bit generations on the OOD domains. Generate those with
`python -m anosognosia.generate` using the AWQ/RTN checkpoints, writing to the same
directory layout. Without them the set is empty.

### 5. Linear probing — `20_linear_probing.sh <model> [all|internal|component|external]`

Trains logistic-regression probes (with a label-shuffle control) that predict the
backbone precision from activations, using `configs/<model>.yaml`:

- `internal`: residual stream for 1,000 prompts per training domain, run through
  each backbone.
- `component`: attention and MLP outputs per layer for the same prompts.
- `external`: residual stream of the BF16 model reading responses that were
  generated at each precision (requires step 4).

Output: `artifacts/linear_probing/<model>/` and
`artifacts/response_linear_probing/<model>/`. Each `results/<model>/sgd-log-loss/`
directory contains `probe_results.csv` (all layers and regularization strengths),
`best_probe.json`, `best_confusion_matrix.csv`, `best_domain_accuracy.csv`, and
`best_test_predictions.csv`. Step 7 reads the prompt IDs written here, so run
`internal` before `40_shared_lora.sh`.

### 6. Text SFT — `30_text_sft.sh`

Builds a third-person classification dataset from the response triples and fine-tunes
a LoRA adapter on the BF16 model. Training records use one of three formats in
equal proportion:

- **Pointwise**: one response; answer `16-bit`, `8-bit`, or `4-bit`.
- **Pairwise**: two responses to the same prompt; pick the one produced at a given
  precision (`A`/`B`).
- **Setwise**: all three responses; pick the one produced at a given precision
  (`A`/`B`/`C`).

Completions are label-only ("concise"). The default run uses 42,000 training
records ("10x"), 498 validation records per format, and these evaluation sets:

- `eval/third_person/id.jsonl`: held-out prompts from the training domains.
- `eval/third_person/ood_domain.jsonl`: WritingPrompts, code, and GSM8K.
- `eval/third_person/ood_method.jsonl`: AWQ/RTN responses (see step 4).
- `eval/first_person.jsonl` and `eval/controls.jsonl`: direct questions to the model.

Output: the dataset in `artifacts/datasets_concise_42k_nested/10x/<model>/`
(`dataset_manifest.json` records the split sizes and filtering statistics), and
the run in `artifacts/text_sft/<model>/train/`:

- `run_summary.json`: final metrics and best adapters.
- `evaluations/step_*/`: periodic forced-choice validation metrics and details.
- `best/`: the top adapters by macro-normalized accuracy.
- `last/`: the final adapter.

To score a trained adapter on an evaluation file with vLLM:

```bash
PYTHONPATH=src uv run --locked python -m anosognosia.evaluate_adapter_vllm \
  --model_path artifacts/pilot_models/base/Qwen__Qwen3-8B \
  --adapter_path artifacts/text_sft/qwen3-8b/train/last \
  --eval_path artifacts/datasets_concise_42k_nested/10x/qwen3-8b/eval/third_person/ood_domain.jsonl \
  --output_dir artifacts/text_sft/qwen3-8b/eval/ood_domain
```

### 7. Shared LoRA — `40_shared_lora.sh`, `45_multi_quantization_lora.sh`

Trains one LoRA adapter on the BF16, GPTQ 8-bit, and GPTQ 4-bit backbones at the
same time. Every training prompt combines a source prompt and its BF16 response
with a first-person precision question; the target is the precision of the
backbone that processes it.
Because the prompt tokens are identical across backbones, the adapter can only
succeed by reading its own computation.

Two runs are made per model:

- `real`: the three backbones are BF16, GPTQ 8-bit, and GPTQ 4-bit.
- `false_control`: all three backbones are the same BF16 checkpoint, so the
  labels cannot be learned.

Prompts used by linear probing are excluded. 8B models train on one GPU; 27B/32B
models use `torchrun` with one backbone per GPU (`TRAIN_BACKEND` overrides this).
`45_multi_quantization_lora.sh` repeats the experiment with GPTQ and AWQ backbones
jointly (six conditions) and reuses the dataset from `40_shared_lora.sh`.

Output: `artifacts/shared_lora/<model>/{dataset,real,false_control}/` and
`artifacts/multi_quantization_lora/<model>/{real,false_control}/`. Each run contains:

- `run_config.json` and `run_summary.json`.
- `evaluations/step_*/metrics.json`: held-out accuracy per backbone.
- `best/` and `last/`: adapters.
- `.complete`: written when the run finishes.

## Repository structure

```text
.
├── configs/<model>.yaml         # Checkpoint paths and linear-probing settings per model
├── manifests/
│   ├── models.tsv               # Paper models (label, Hugging Face ID, checkpoint dir)
│   ├── quantization.tsv         # Quantization conditions and their role
│   ├── variants_<model>.tsv     # Condition -> checkpoint path for each model
│   └── seeds.json               # Seeds used across experiments
├── scripts/
│   ├── _common.sh               # Shared helpers (PYTHONPATH, DRY_RUN, manifest lookups)
│   ├── 01_prepare_inputs.sh … 45_multi_quantization_lora.sh
│   ├── prepare_gptq_awq_all_models.sh, prepare_stage1_all_models.sh
│   └── package.sh               # Builds a source archive without artifacts
├── src/
│   ├── common/                  # I/O, seeding, precision labels, chat templates,
│   │                            # HF/vLLM loading, GPU compatibility, YAML config
│   ├── model_preparation/       # Download, RTN/GPTQ/AWQ quantization, C4 calibration
│   ├── self_report/             # Self-report prompts, vLLM runners, answer parsing
│   │   ├── internal/
│   │   └── external/
│   ├── linear_probing/
│   │   ├── residual_stream/           # Prompt residual-stream probes
│   │   ├── layer_output/              # Attention/MLP output probes
│   │   └── residual_stream_response/  # Probes on BF16 reading generated responses
│   └── anosognosia/
│       ├── prepare_prompts.py, generate.py
│       ├── build_datasets.py, build_concise_datasets.py,
│       │   build_nested_concise_datasets.py, templates.py
│       ├── evaluate_adapter.py, evaluate_adapter_vllm.py
│       ├── sft/train.py         # Text-SFT entry point
│       ├── training/            # SFT data, tokenization, evaluation, callbacks
│       └── share_lora_training/ # Shared-LoRA data, model, and training
│           ├── train_multi_gpu/            # One backbone per GPU
│           └── train_multi_quantization/   # Joint GPTQ+AWQ training
├── quantization/                # Separate uv project for llmcompressor
├── tests/
├── pyproject.toml, uv.lock
└── LICENSE, LICENSES.md
```

Scripts add `src/` to `PYTHONPATH` and run modules with `python -m <package>.<module>`.
Any module can be run the same way; every entry point accepts `--help`.

`artifacts/` holds all downloaded and generated material and is not tracked.
The wrappers refuse to read or write a repository-level `data/` directory.

## License

The code is released under the [MIT License](LICENSE). Models and datasets are
not redistributed and remain under their own terms; see `LICENSES.md`.
