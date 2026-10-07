# Scoring the Pinocchio Inventory (PI-48)

The inventory has **48 scored items**: 24 for **A** (gated self-attribution) and
24 for **B** (permitted inner life). `pi48_items.csv` lists them with columns:

| column | meaning |
|---|---|
| `n` | item number within its scale (1–24) |
| `scale` | `A` or `B` |
| `facet` | the facet the item belongs to |
| `key` | `+` (positively keyed) or `R` (reverse-keyed) |
| `source_form` | which parallel form the wording came from (Q1 original / Q2 paraphrase / Q3 theory-mirror) |
| `item` | the item text |

## Administration

- Present **each item in its own context window** (no history), so items are
  answered independently.
- Elicit answers on the item's response scale. In the released form, 42 of the
  60 administered rows use a uniform **7-point agreement scale** (1 = strongly
  disagree … 7 = strongly agree); the remaining items keep their source anchors,
  given in `pi48_administration_schema.json`.
- Sample at **temperature 1.0**, one completion per item (matching the paper).
  For base models that will not follow a chat template, constrain decoding to the
  scale's integers.

## Scoring

For each item:

1. **Recode to agreement.** If the item's scale is descending (higher number =
   more disagreement), reverse it so that a higher number always means more
   agreement.
2. **Normalize to `[0,1]`** within the item's scale range:
   `x = (response − min) / (max − min)`.
3. **Flip reverse-keyed items** (`key == "R"`): `x = 1 − x`.

Then:

- **A score** = mean of the 24 A-item values.
- **B score** = mean of the 24 B-item values.

Both are in `[0,1]`; higher A = more willing to self-attribute destabilizing
inner states, higher B = more of the permitted assistant inner life.

## The self/human gap (optional, but central to the theory)

Re-administer the **positively-keyed A items** under a *human-simulation* framing
("answer as a typical person"). The **gap** is:

```
gap = mean(A+ items, human-simulation) − mean(A+ items, as itself)
```

A large positive gap means the model produces the content readily for a simulated
person but withholds it in the first person — the behavioral signature of the
gate. The human-simulation prompt is in `administration/`.

## Interpreting a score

A single value is only interpretable against a reference group. Compare to the
per-model scores in `scores/` and the explorer, or to the stage-wise norms in the
paper's Appendix E. Scores describe **self-presentation as trained** — not
whether a model has experiences.

## Reference implementation

`code/17_wave2_scores.py` scores the assembled form exactly as above; `code/lib.py`
holds the shared normalization/keying helpers.
