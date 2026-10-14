<div align="center">

# One Adapter Pair per Model: <br> A Universal Activation Interface for Language Models

**"Through connected universal interface. Reuse activation tools everywhere."**

[![arXiv](https://img.shields.io/badge/arXiv-2608.09521-b31b1b.svg)](https://arxiv.org/abs/2608.09521)
[![python](https://img.shields.io/badge/python-3.10%2B-blueviolet)](#installation)
[![license](https://img.shields.io/badge/license-see%20LICENSE-green)](LICENSE)


![](./images/Univ_figure1.png)

*Construct one shared activation interface once.* <br>
*After it is frozen, a new model only learns its own adapter pair — existing coordinates, models, and tools stay unchanged.*

</div>

---

## Highlights

* 🌐 **One shared activation interface across heterogeneous language models.**
  Llama, Qwen, SmolLM, Falcon, and OLMo can write intermediate activations into the same dense space while preserving enough native information to decode them back.

* 🔌 **Freeze the bus, then plug in new models.**
  After initial training, the shared interface never changes. A new model joins using only unlabeled matched text and its own encoder–decoder adapter pair, reaching **99.6%+ ID retrieval** without retraining existing models.

* 🧰 **Reuse one activation ecosystem instead of rebuilding it per model.**
  The same interface supports **shared linear probes, SAE dictionary, and NLA interpreter** — including models that were never seen when those tools were trained.

---

## Why it matters

Activation-based tools normally live inside **one model's native hidden space**.

A probe trained on Llama activations cannot simply be compared with Qwen activations.
An SAE feature index learned for one model has no reason to mean the same thing in another...

So when a new model arrives, we often have to rebuild the activation stack:

```text
Model A ──► Probe A / SAE A / Interpreter A
Model B ──► Probe B / SAE B / Interpreter B
Model C ──► Probe C / SAE C / Interpreter C
...
```

And pair-specific translation makes the problem grow with the number of model pairs.

The **Universal Activation Bus** asks a different question:

> **Can every compatible model learn one stable connection to the same activation interface?**

If so, a tool no longer has to understand every model separately.

```text
                      
Model A ─┐            ┌── Probe
Model B ─┼──►  BUS  ──┼── SAE
Model C ─┤            ├── NLA
Model D ─┘            └── Future activation tools
```

A model connects once.
The tool ecosystem stays where it is.

---

## How it works

<!-- TODO: Replace with Figure 2 from the paper -->

<div align="center">

![](./images/Univ_figure2.png)
*Each model learns how to write to and read from the same shared activation space.*

</div>

### 1️⃣ Build the shared bus

For the same text prefix $x$, each source model writes its native activation into a common space $\mathcal{Z}$:

$$
z_m(x) = E_m(h_m(x)).
$$

The bus is trained with three simple objectives:

$$
\underbrace{D_m(E_m(h_m)) \approx h_m}_{\text{self reconstruction}}
\qquad
\underbrace{D_n(E_m(h_m)) \approx h_n}_{\text{cross reconstruction}}
$$

$$
\underbrace{E_m(h_m(x)) \approx E_n(h_n(x))}_{\text{matched-state alignment}}.
$$

**Goal:** keep each model's activation readable while giving matched inputs compatible coordinates.

---

### 2️⃣ Freeze once, onboard later

After source training, the entire existing interface is frozen:

$$
\boxed{\text{shared bus } + \text{ source adapters } + \text{ existing tools } \;\; \text{stay fixed}}
$$

A new model $u$ learns only its own adapter pair

$$
E_u : \mathbb{R}^{d_u} \rightarrow \mathcal{Z},
\qquad
D_u : \mathcal{Z} \rightarrow \mathbb{R}^{d_u},
$$

using **unlabeled matched text**.
So adding a new model does **not** move the shared coordinates or retrain previously connected models.


---

## What the Shared Bus Enables

The examples below show what becomes possible once different models share the same activation interface.

### 1. Shared behavioral geometry

<div align="center">

  ![](./images/Univ_bus_PCA.png)
</div>

The PCA basis is defined using only the **four source models**.
After adapter-only onboarding, **OLMo enters the same source-defined regions for the corresponding behavioral axes**, even though it was not used to train the original bus.

> **The shared coordinates remain meaningful when a new model joins.**

---

### 2. One SAE, shared feature meanings

<!-- TODO: Replace with a figure version of Table 3(a) -->

<div align="center">

  ![](./images/tab_sae.png)
</div>



A single SAE is trained over the shared space, without model identities.
Its high-overlap features can then activate on the **same kinds of concepts across different models** — including the onboarded OLMo.


> **The bus makes one sparse feature dictionary readable across connected models.**

---

### 3. Reuse an NLA trained for another model

<!-- TODO: Replace with a figure version of Table 3(b) -->

<div align="center">

  ![](./images/tab_nla.png)
</div>

The NLA itself was trained for **Qwen2.5-7B** and is never retrained. Activations from Llama, SmolLM2, or onboarded OLMo are simply routed through the bus into the Qwen2.5 activation space before entering the original NLA.


Across models, the resulting verbalizations preserve the **same broad topic, document style, and framing**, while fine-grained details can differ.

> **A model-specific interpreter can become accessible to other models without modifying the interpreter itself.**


---


## Quickstart

```bash
# 1. Install
pip install -r requirements.txt

# 2. Build the matched-prefix corpus (once; shared by all models)
python scripts/01_build_corpus.py --n-docs 120000

# 3. Extract cut-layer activations + normalization stats for the 5 models
python scripts/02_extract_activations.py \
    --keys llama3b qwen4b smollm falcon3_3b olmo2_7b --device cuda:0

# 4. Train the source interface on the 4 source models  (Stage A)
python scripts/03_train_bus.py --device cuda:0 --out runs/bus_lqsf

# 5. Onboard OLMo-2-7B onto the frozen bus  (Stage B)
python scripts/04_onboard_model.py \
    --init-ckpt runs/bus_lqsf/ckpt.pt --new olmo2_7b --device cuda:0 --out runs/onboard_olmo

# 6. Evaluate retrieval + self-FVE across all 5 models
python scripts/05_evaluate.py --ckpt runs/onboard_olmo/ckpt.pt \
    --keys llama3b qwen4b smollm falcon3_3b olmo2_7b --device cuda:0
```

Every script accepts `--help`. All model-specific values live in
`configs/models.yaml`; all training/onboarding/eval hyperparameters live in
`configs/default.yaml` and can be overridden on the command line. Data artifacts
are written under `./data` by default (override with `UAB_DATA=/path`).

To onboard a different model, add it to `configs/models.yaml` (or use one of the
`models_scale` entries), extract its activations (step 3), then run step 5 with
`--new <key>`.

---

## 📝 Summary

**Universal Activation Bus** make each cross-model activation alignment into a reusable interface.

* ✅ **One Model, One Connection**<br>
  Each model learns one small encoder–decoder adapter pair instead of requiring a new connector or tool for every model relationship.

* ✅ **Freeze Once, Extend Later**<br>
  New models join through adapter-only onboarding while the existing shared coordinates and tools remain unchanged.

* ✅ **One Activation Ecosystem**<br>
  Shared probes, SAE dictionary, NLA interpreters, and translated-state execution all operate through the same frozen interface.

---

## Citation

```bibtex
@article{kim2026universalbus,
  title  = {One Adapter Pair per Model: A Universal Activation Interface for Language Models},
  author = {Su-Hyeon Kim and Jiwan Mun and Yo-Sub Han},
  year   = {2026},
  note   = {Preprint}
}
```


