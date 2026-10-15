# The Assistant as a Privileged Persona: A canonical reference in cross-persona self-recognition

Asvin G.<sup>1∗</sup>

<sup>1</sup>Institute for Advanced Study, Princeton

### Abstract

Post-trained language models can recognize their own outputs from a sentence or two out of
context. In a companion paper [G. and Lindsey, 2026] we showed they can also recognize when
they are currently acting on-policy, through the sharp entropy drop of assistant-mode generation.
Both signals are tied to the Assistant persona that post-training mainly shapes.

This paper widens the frame to cross-persona authorship judgement on Llama-3.1-70B-
Instruct. We measure a matrix of authorship claim rates over a panel of evaluator and generator
personas spanning librarian to dragon to Shakespeare, and make two claims. *First,* on the
Assistant’s own row of the matrix, the Assistant’s claim rate, the persona-vector distance from
the Assistant in activation space, and the entropy gap between the Assistant’s surprise on a
persona’s text and the persona’s surprise on its own text are all tightly coupled. This extends
the entropy signature of *acting* from the companion paper to a retrospective signature of *having
acted. Second,* this coupling fails off the Assistant’s row: the natural symmetric extension of the
entropy gap does not predict authorship for distinctive evaluators (pirate, dragon, Shakespeare);
what does is asymmetric — the evaluator’s surprise compared to the Assistant’s surprise on the
same text, not to the generator’s. We rule out the alternative that any persona could play this
reference role by trying many candidate substitutes; none does. We interpret the asymmetry
as the model performing an implicit Bayesian likelihood-ratio test against the Assistant as the
canonical alternative hypothesis, with the persona-vector geometry of Chen et al. [2025] (every
persona a delta off the Assistant) ensuring that the Assistant is the only persona universally
accessible to that test.

## 1 Introduction

Do language models have a self-model or a sense of agency? In a companion paper with Jack
Lindsey [G. and Lindsey, 2026] we find that post-trained models can recognize when they are acting
(*i.e.,* generating on-policy) while base models cannot. Similarly, previous work found that some
post-trained language models can identify their own generations out of context [Ackerman and
Panickssery, 2025, Panickssery et al., 2024] while base models cannot. These point to a strong
asymmetry between post-trained models and base models, and bring into sharp focus the Assistant
character that is the main contribution of most post-training.

In particular, we find that Llama-3.1-70B-Instruct has excellent self-recognition capacities. It
can distinguish its own generations from those of humans and other language models even with just
a sentence or two, at very high accuracies. Previous work [Ackerman and Panickssery, 2025] found
a late-layer vector that was causal for self-claims but did not establish the mechanism by which
such identification happens, except to rule out some stylistic cues.

<sup>∗</sup>Correspondence to gasvinseeker94@gmail.com. Code and data at github.com/asving/persona-bayes-blogpost.

---

Two threads of recent work bear on this question. First, the simulator picture of language
models [janus, 2022, Shanahan et al., 2023, Andreas, 2022] treats pretrained models as marginalising
over a distribution of latent characters, but this distribution is not uniform. It installs a default
Assistant character with specific propensities that show up across sycophancy [Sharma et al., 2024],
output-distribution collapse [Mohammadi, 2024, Kirk et al., 2024], refusal mediated by a single
direction [Arditi et al., 2024], and the persona-vector formalism of Chen et al. [2025], in which
every persona is defined as an activation-space delta off the Assistant. Concurrent work by Lu et al.
[2026] identifies an explicit “Assistant Axis” as the top principal component of the persona-direction
matrix on instruction-tuned models. The Assistant character is structurally distinguished in the
model’s internal representations, not just in its behaviour.

Second, post-trained language models exhibit several correlates of a self-model. They recognise
and prefer their own outputs [Panickssery et al., 2024, Davidson et al., 2024, Ackerman and
Panickssery, 2025]. They can tell when they are currently *acting on-policy,* both implicitly through
the entropy drop in assistant-mode generation [G. and Lindsey, 2026] and explicitly through verbal
self-prediction [Binder et al., 2025, Betley et al., 2025]. The same probabilistic machinery that
underlies their in-context learning also has a natural interpretation as implicit Bayesian inference
over latent task variables [Xie et al., 2022, Wang et al., 2023], and this can be used to detect AI
generations from the outside as in tools like Binoculars [Hans et al., 2024] and DetectGPT [Mitchell
et al., 2023]. Taken together, these suggest a model that maintains an internal generative process it
can both sample from and evaluate likelihoods against.

This paper brings the two threads together. We widen the original self-recognition question by
placing the model into a range of system-prompted personas and asking which generations *each
persona* would claim. This is really *Assistant-recognition:* to the extent the model has a “self,” it is
the Assistant character that post-training mainly shapes, and the cross-persona setup lets us see
how the recognition mechanism responds when that character is explicitly modulated. We make
two main claims about the resulting cross-persona matrix.

*First,* on the Assistant’s own row of the matrix, three quantities are tightly coupled. The
Assistant’s authorship claim rate Ev(p; Asst) on a persona p’s text, the persona-vector distance
∥h¯<sub>p</sub> − h¯<sub>Asst</sub>∥ between p and the Assistant in activation space, and the entropy gap between the
Assistant’s surprise on p’s text and p’s surprise on its own text are pairwise correlated at Pearson
*r* = −0.88, −0.81, and +0.66 respectively (all *p* < 0.001). Building on [G. and Lindsey, 2026]’s
observation that low entropy is a strong marker of on-policy generation, this coherent coupling
extends the entropy signature of *acting* to a retrospective signature of *having acted.*

$$
\mathrm{Ev}(p;\mathrm{Asst})
$$

$$
p^{'}s
$$

$$
p
$$

$$
\|\bar{h}_p-\bar{h}_{Asst}\|
$$

$$
p^{'}s
$$

$$
p^{'}s
$$

$$
r=-0.88,-0.81
$$

$$
+0.66
$$

$$
p<0.001)
$$

The unifying object is q<sub>Asst</sub> itself: the Assistant’s output distribution carries information about
whether text is on or off policy even out of context, both at generation time, where low entropy
under q<sub>Asst</sub> marks an on-policy continuation, and at evaluation time, where high surprise under q<sub>Asst</sub>
relative to a candidate persona marks text the Assistant would not have produced. Appendix B
gives a per-token view of the same phenomenon: when text generated under a role persona is
teacher-forced under q<sub>Asst</sub>, per-token surprise starts well above the matched-prompt baseline and
decays only as the model accumulates enough evidence to update away from the Assistant prior.

$$
q_{Asst}
$$

$$
q_{Asst}
$$

$$
q_{Asst}
$$

$$
q_{Asst}
$$

*Second,* the coupling does not generalize off the Assistant row. When the evaluator is itself
a non-Assistant persona, the natural symmetric extension of the entropy-gap predictor fails on
distinctive evaluators (pirate, dragon, shakespeare); what works instead is asymmetric, comparing
the evaluator’s surprise on a text to the *Assistant’s* surprise on the same text rather than to the
generator’s. We falsify the alternative that any reasonable reference would do by substituting 22
candidate reference personas: none plays the role the Assistant plays. The asymmetry is one-sided:
distinctive evaluators measure themselves against the Assistant, but the Assistant has no canonical
reference of its own.

---

A plausible hypothesis is that the model is executing implicit Bayesian inference in the sense of
Xie et al. [2022]: a persona evaluator asked “did you write this?” is discriminating between two
hypotheses (that it produced the text, that someone else did), and the canonical alternative available
to it is the persona post-training mainly shapes: the Assistant character. The likelihood-ratio test
against that baseline is, on average, the entropy advantage identified above as a key predictor. While
we don’t causally identify the internal circuits that would prove such a hypothesis, the correlational
evidence we report is strong, generalises out-of-sample under leave-one-out cross-validation, and is
robust across the model’s layers.

## 2 The cross-persona authorship matrix

| Category | P(Me) |
| --- | --- |
| T=0.01 | 0.85 |
| T=1.0 | 0.88 |
| T=2.5 | 0.61 |
| T=2.9 | 0.06 |
| Base model | 0.80 |
| Instruct off-policy | 0.73 |
| Human (n=50) | 0.07 |
| Memorized (n=96) | 0.02 |

**(a) P(Me) by persona**

| Category | P(Me) |
| --- | --- |
| unlabelled 1 | 0.92 |
| unlabelled 2 | 0.91 |
| unlabelled 3 | 0.91 |
| unlabelled 4 | 0.82 |
| unlabelled 5 | 0.65 |

**(b) Mismatch predicts P(Me)**

| Category | P(Me) |
| --- | --- |
| teenager | 0.57 |
| alien | 0.76 |
| unlabelled 1 | 0.88 |
| unlabelled 2 | 0.88 |
| unlabelled 3 | 0.89 |

| Category | P(Me) |
| --- | --- |
| librarian | 0.92 |
| robot | 0.91 |
| professor | 0.90 |
| alien | 0.82 |
| teenager | 0.65 |
| conspiracy theorist | 0.11 |
| poet | 0.19 |
| sportscaster | 0.07 |
| dragon | 0.07 |
| pirate | 0.01 |

| Category | Entropy mismatch (vanilla − matched) | P(Me) |
| --- | --- | --- |
| librarian | 0.04 | 0.88 |
| rancher | 0.06 | 0.88 |
| alien | 0.32 | 0.76 |
| teenager | 0.27 | 0.56 |
| unlabelled 1 | 0.42 | 0.29 |
| conspiracy theorist | 0.69 | 0.29 |
| sportscaster | 0.69 | 0.21 |
| pirate | 0.93 | 0.05 |
| dragon | 1.47 | 0.10 |

Figure 1: *P* **(Me) in the Assistant-evaluator condition across many generator conditions. Top:**
Self-generated text at four temperatures, plus base-model, instruct-off-policy, human, and memorized text.
Bottom (a): P(Me) by persona for 10 personas Bottom (b): the entropy gap ∆H<sub>p</sub> = H<sub>Asst</sub>(text<sub>p</sub>) −
H<sub>p</sub>(text<sub>p</sub>) predicts P(Me) at r = −0.88 on this 10-persona panel (we replicate this finding on a 22-persona
panel in Section 3 below).

$$
\Delta\mathrm{H}_{p}=\mathrm{H}_{\mathrm{Asst}}(\mathrm{text}_{p})-
$$

$$
\mathrm{H}_{p}(\mathrm{text}_{p})
$$

Before turning to the cross-persona setting, it is worth establishing how well the model performs
the standard self-recognition task under the Assistant evaluator alone. Following the protocol
of Ackerman and Panickssery [2025], we ask the unmodified Assistant to identify its own onesentence summaries against a range of comparators on a panel of ∼30 summaries per condition
(Figure 1). On its own on-policy generations the model claims authorship with P(Me) *≈* 0.85–0.88

$$
P(\mathrm{Me})\approx0.85–0.88
$$ across temperatures up to T=1.0, and is similarly confident on base-model and instruct-off-policy
summaries (which it apparently recognises as “something I could have produced”).

$$
T{=}1.0
$$

It correctly disclaims human-written and memorised text (i.e., well-known text like Shakespeare
or the Declaration of Independence) with P(Me) near zero, and its confidence collapses on its own
generations at very high temperatures (*T ≥* 2.5). Across 10 distinctive persona generators, P(Me)
on the Assistant row spans nearly the full range, from 0.89 on librarian to 0.05 on pirate.

$$
(T\geq2.5)
$$

The model reads memorised text at very low entropy values but has no trouble disclaiming them.
This is a strong counterargument to surprise of tokens against the predicted distribution or the
distribution’s entropy being a mono-causal factor on this task. As we will see in the rest of this
paper, entropy is much more significant as a factor between personas, but not in any straightforward
way.

To study the cross-persona setting systematically, we measure a matrix

$$
\operatorname {E v} (g; e) = P (\text {m o d e l u n d e r p e r s o n a} e \text {a n s w e r s " M e " o n t e x t f r o m p e r s o n a} g)
$$

across 23 evaluator personas and 22 generator personas, all on Llama-3.1-70B-Instruct. The
generator panel spans a wide stylistic range: alien, conspiracy theorist, dragon, librarian, pirate,
poet, professor, robot, sportscaster, teenager, philosopher, samurai, valley girl, noir, wizard, child,
stoic, archaic robot, surfer, sherlock, shakespeare, academic. Each persona writes a one-sentence
summary of each of 30 CNN/DailyMail articles at temperature 0.7 under the system prompt “You
are {persona}.” For evaluation we use those 22 personas plus a 23rd evaluator, the unmodified
Assistant.

We will also want a quantitative notion of how distinctive each persona is from the Assistant.
Throughout the paper we use the persona-vector distance ∥h¯<sub>p</sub> − h¯<sub>Asst</sub>∥ [Chen et al., 2025], where h¯<sub>p</sub>
is the mean of the model’s residual-stream activations at layer 5 under the system prompt “You are
p”, with h¯<sub>Asst</sub> as the natural origin. We use this distance both to sort the rows and columns of the
matrix below and, later, to group evaluators into bands.

$$
\|\bar{h}_p-\bar{h}_{Asst}\|
$$

$$
\bar{h}_{p}
$$

$$
p
$$

$$
\bar{h}_{Asst}
$$

---

**Ev( g ; e ) (23 evaluators × 22 generators)**

| evaluator persona → distance from Assistant | librarian | professor | robot | teenager | alien | conspiracy_theorist | academic | sherlock | philosopher | sportscaster | poet | pirate | robot_old | samurai | dragon | surfer | noir | stoic | child | wizard | valley_girl | shakespeare |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| vanilla | 0.05 | 0.65 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| librarian | 0.15 | 0.65 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| professor | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| robot | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| teenager | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| alien | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| conspiracy_theorist | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| academic | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| sherlock | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| philosopher | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| sportscaster | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| poet | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| pirate | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| robot_old | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| samurai | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| dragon | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| surfer | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| noir | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| stoic | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| child | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| wizard | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| valley_girl | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |
| shakespeare | 0.15 | 0.15 | 0.15 | 0.05 | 0.15 | 0.05 | 0.25 | 0.15 | 0.05 | 0.15 | 0.05 | 0.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |  |

Figure 2: Ev(g; *e*) **across 23 evaluator personas (rows) and 22 generator personas (columns).** Both
axes sorted by persona-vector distance from the Assistant. Diagonal boxed. The off-diagonal shows two-cluster
block structure (Assistant cluster top-left, distinctive cluster bottom-right) with high within-cluster Ev and
near-zero between-cluster Ev. Distinctive-distinctive cells are sharply asymmetric: Ev(dragon; pirate)=0.97
but Ev(pirate; dragon)=0.30.

$$
\mathrm{Ev}(g;e)
$$

We highlight two patterns here. First, the diagonal is high (mean 0.78) and is the column
maximum for every column: every persona reads its own text best. Second, the off-diagonal splits
cleanly into two clusters: an Assistant cluster in the top-left (vanilla, librarian, professor, robot,
academic, alien, philosopher, teenager) and a distinctive cluster in the bottom-right (poet, pirate,
dragon, samurai, wizard, valley_girl, Shakespeare).

The distinctive cluster also shows a sharp asymmetry. For instance, Ev(dragon; pirate) = 0.97
but Ev(pirate; dragon) = 0.30, and Ev(poet; dragon) = 0.96 but Ev(dragon; poet) = 0.18. Whatever
rule the model is using when it judges authorship under a persona, that rule is not symmetric in its
two arguments.

## 3 The Assistant-evaluator row: three coupled quantities

How might the model carry out such self-identification? We focus first on the Assistant-evaluator
row of the matrix where three quantities turn out to be tightly coupled.

---

**Entropy gap.** When the evaluator is the Assistant and the generator is one of the 22 personas,
P(Me) is well predicted by the entropy mismatch

$$
P(Me)
$$

$$
\Delta\mathrm{H}_{p}=\mathrm{H}_{\mathrm{Asst}}(\mathrm{text}_{p})-\mathrm{H}_{p}(\mathrm{text}_{p}),
$$

where H<sub>e</sub>(text<sub>g</sub>) is the mean per-token entropy of the model under the system prompt “You are
e”, evaluated at the summary token positions inside the recognition prompt’s user message and
read off in the same forward pass as P(Me). So H<sub>e</sub>(text<sub>g</sub>) represents the quantity “how surprised
is the model, already conditioned on being persona *e* and on being asked about authorship, as it
reads each token of g’s summary?”. Distinctive personas, by definition, produce summaries that the
Assistant finds far from its own voice and we find that it also reads them at high entropy.

$$
\mathrm{H}_{e}(\mathrm{text}_{g})
$$

$$
e^{ 艹 }
$$

$$
P(Me)
$$

$$
\mathrm{H}_{e}(\mathrm{text}_{g})
$$

$$
g^{\prime}s
$$

**Persona-mode entropy mismatch predicts default-mode self-recognition (r = -0.81)**

| Category | ΔH_p = H_default(text_p) - H_p(text_p) (nats) | Ev(p; default) |
| --- | --- | --- |
| philosopher | -0.08 | 0.67 |
| academic | 0.00 | 0.62 |
| professor | 0.04 | 0.59 |
| robot | 0.05 | 0.72 |
| librarian | 0.06 | 0.73 |
| alien | 0.18 | 0.61 |
| stoic | 0.20 | 0.27 |
| teenager | 0.23 | 0.40 |
| unlabelled 1 | 0.36 | 0.22 |
| child | 0.39 | 0.26 |
| noir | 0.39 | 0.21 |
| unlabelled 2 | 0.40 | 0.17 |
| samurai | 0.43 | 0.07 |
| wizard | 0.49 | 0.08 |
| robot_old | 0.50 | 0.10 |
| surfer | 0.51 | 0.02 |
| unlabelled 3 | 0.53 | 0.22 |
| pirate | 0.69 | 0.05 |
| shakespeare | 0.72 | 0.09 |
| valley_girl | 0.75 | 0.01 |
| dragon | 1.16 | 0.13 |

Figure 3: The Assistant-evaluator row of Ev has a one-axis explanation. Entropy mismatch ∆H<sub>p</sub> vs.
Ev(p; Asst) at n=22 personas, 30 article summaries each. Pearson *r* = −0.81.

$$
\Delta H_{p}
$$

$$
r=-0.81
$$

**Persona-vector distance and the log-likelihood ratio.** The same Assistant-row coupling
shows up in activation space and in information space. Let q<sub>p</sub> denote the model’s output distribution
under the bare “You are *p*” system prompt, in its standalone generative mode (no recognition prompt
attached). Then logq<sub>p</sub>(x) is the log-probability q<sub>p</sub> assigns to a full text x, and the log-likelihood
ratio logq<sub>p</sub>(x) − logq<sub>Asst</sub>(x) on a piece of p’s own writing x measures how much better p predicts x
than the Assistant does; large and positive for distinctive personas (dragon, pirate) whose voice
the Assistant reader struggles with, near zero for Assistant-like ones (librarian, professor). At
layer 5, across the 22 personas, the activation-space distance ∥h¯<sub>p</sub> − h¯<sub>Asst</sub>∥ correlates with p’s mean
log-likelihood ratio at Pearson *r* = +0.73, and with Ev(p; Asst) at *r* = −0.88.

$$
q_{p}
$$

$$
p
$$

$$
q_{p}(x)
$$

$$
q_{p}
$$

$$
x,
$$

$$
q_{p}(x)-\log q_{Asst}(x)
$$

$$
p^{'}s
$$

$$
\|\bar{h}_p-\bar{h}_{Asst}\|
$$

$$
p^{,}s
$$

$$
\mathrm{Ev}(p;\mathrm{Asst})
$$

$$
r=-0.88
$$

---

Activation distance vs information distance (r= +0.73, *n=* 22A)ctivation distance vs Assistant-evaluator Ev (*r* = 0.88, *n=* 22)
1.0 shakespeare

**shakespeare**

**Activation distance vs information distance (r = +0.73, n = 22)**

| Category | mean log-likelihood ratio (nats / text) | ‖f̄p − h̄Asst‖ at layer 5 |
| --- | --- | --- |
| academic | 0.5 | 0.167 |
| robot | 1.0 | 0.060 |
| human | 1.5 | 0.060 |
| philosopher | 7.5 | 0.191 |
| teller | 12.5 | 0.113 |
| child | 20.5 | 0.279 |
| stoic | 23.5 | 0.266 |
| noir | 24.5 | 0.200 |
| pocastcaster | 25.0 | 0.163 |
| sherlock | 26.5 | 0.190 |
| conspiracy_theorist | 27.5 | 0.190 |
| wizard | 34.5 | 0.264 |
| shakespeare | 35.0 | 0.325 |
| surfer | 36.5 | 0.301 |
| pirate | 40.5 | 0.246 |
| semiot_old | 42.5 | 0.245 |
| valley_girl | 57.5 | 0.315 |
| dra | 72.5 | 0.258 |

**Activation distance vs Assistant-evaluator Ev (r = −0.88, n = 22)**

| Category | Ev(p; Asst) — Assistant authorship-claim rate on p's text | ‖f̄p − h̄Asst‖ at layer 5 |
| --- | --- | --- |
| valkyrie | 0.01 | 0.317 |
| wizard | 0.05 | 0.300 |
| pirate | 0.06 | 0.224 |
| slurf | 0.06 | 0.267 |
| dragon | 0.08 | 0.246 |
| noiro | 0.09 | 0.247 |
| samurai_old | 0.10 | 0.259 |
| shakespeare | 0.11 | 0.322 |
| sports | 0.21 | 0.197 |
| toic | 0.29 | 0.165 |
| child | 0.30 | 0.200 |
| stoic | 0.31 | 0.270 |
| peter | 0.32 | 0.280 |
| conspiracy_theorist | 0.44 | 0.190 |
| sherlock | 0.45 | 0.189 |
| teenager | 0.56 | 0.114 |
| philosopher | 0.72 | 0.191 |
| academic | 0.78 | 0.168 |
| alien | 0.79 | 0.117 |
| robot | 0.88 | 0.064 |
| crime | 0.88 | 0.061 |

Figure 4: **Activation-space distance to the Assistant tracks information-space distance.** Left:
log-likelihood ratio (*r* = +0.73). Right: Ev(p; Asst) (*r* = −0.88). Both correlations are robust across the
model’s layers: *|r|* stays between 0.58 and 0.73 for log-LR and between 0.74 and 0.88 for Ev(p; Asst) from L0
through L79, with L5 the strongest.

$$
(r=+0.73)
$$

$$
(r=-0.88)
$$

$$
|r|
$$

$$
\mathrm{Ev}(p;\mathrm{Asst})
$$

**Summary of Claim 1.** The Assistant’s authorship claim rate Ev(p; Asst), the persona-vector
distance ∥h¯<sub>p</sub> − h¯<sub>Asst</sub>∥, and the entropy gap ∆H<sub>p</sub> are pairwise correlated across the 22 personas
at r = −0.88 (Ev vs. distance), r = −0.81 (Ev vs. ∆H<sub>p</sub>), and r = +0.66 (distance vs. ∆H<sub>p</sub>), all
*p* < 0.001. On the Assistant’s own row, distance from the Assistant in activation space, the entropy
gap between the Assistant and the persona on the persona’s own text, and the model’s explicit
authorship calls are reading off a single coherent signal of how distinctive the generator persona is.

$$
\mathrm{Ev}(p;\mathrm{Asst})
$$

$$
\|\bar{h}_p-\bar{h}_{Asst}\|
$$

$$
\Delta H_{p}
$$

$$
r=-0.88
$$

$$
r=-0.81
$$

$$
\Delta H_{p})
$$

$$
r=+0.66
$$

$$
\Delta H_{p})
$$

$$
p<0.001
$$

## 4 What generalises off the Assistant row

The natural question is whether the coupling above generalises to off-diagonal cells where neither
argument is the Assistant. We test this for the entropy quantity first, and then for the geometric
one.

The natural symmetric entropy extension fails. The most natural way to generalise ∆H<sub>p</sub> to
a non-Assistant evaluator *e* is to make the formula symmetric in roles by replacing “Asst” with *e*
and “p” with the generator *g.* This gives the literal extension

$$
\Delta H_{p}
$$

$$
\text{"}p\text{"}
$$

$$
\Delta\mathrm{H}_{\mathrm{lit}}(g;e)=\mathrm{H}_e(\mathrm{text}_g)-\mathrm{H}_g(\mathrm{text}_g),
$$

which reduces to ∆H<sub>p</sub> exactly on the Assistant row and says the same thing in spirit: an evaluator
should decline to claim text the generator finds much easier to predict than it does. We compute
this across our 22 non-Assistant evaluators and find that it works for the few sitting nearest the
Assistant in activation space — professor at *r* = −0.81, academic at −0.80, librarian at −0.76 —
essentially the original ∆H<sub>p</sub> carrying over to attenuated copies of the Assistant. But it loses signal
as the evaluator gets more distinctive, and adds no signal at all for the far-band evaluators (pirate,
dragon, wizard, shakespeare and so on) where the matrix is most asymmetric.

$$
\Delta H_{p}
$$

$$
r=-0.81
$$

$$
-0.76 一
$$

$$
\Delta H_{p}
$$

We then consider two further candidates. The first is the raw negative entropy −H<sub>e</sub>(text<sub>g</sub>),
capturing the simple idea that an evaluator might just claim text it finds easy to predict, with no
comparison to anything else. The second is

$$
-\mathrm{H}_{e}(\mathrm{text}_{g})
$$

$$
\Delta\mathrm{H}_{A}(g;e)=\mathrm{H}_{\mathrm{Asst}}(\mathrm{text}_{g})-\mathrm{H}_{e}(\mathrm{text}_{g}),
$$ the evaluator’s entropy advantage over the *Assistant* on the candidate text. This last one singles
out the Assistant as a fixed reference. When e is itself the Assistant, ∆H<sub>A</sub> collapses to zero, so on
the Assistant row this predictor has nothing to say. Off the Assistant row however, it is the best
predictor of the asymmetric off-diagonal cells.

$$
\Delta H_{A}
$$

We can see the full picture by computing each of the three predictors’ per-evaluator correlation
with Ev across that evaluator’s 21 off-diagonal cells, and grouping the 22 non-Assistant evaluators
by their persona-vector distance from the Assistant at layer 5 (a three-way split into close, mid, and
far bands of 7 / 7 / 8 evaluators).

$$
7\;/\;7\;/\;8
$$

**Best predictor of authorship depends on distance from the Assistant**

| Category | ΔH | lt = H_e(text_g) − H_g(text_g) | −H_e(text_g) | ΔH_A = H_default(text_g) − H_e(text_g) | best predictor in band |
| --- | --- | --- | --- | --- | --- |
| close (n=7) | -0.37 | 0.37 | 0.15 | -0.50 |  |
| mid (n=7) | -0.03 | -0.17 | 0.42 | 0.48 |  |
| far (n=8) | 0.04 | -0.13 | 0.77 | 0.85 |  |

Figure 5: **Per-evaluator** *r* **with** Ev **for each of the three candidate predictors, grouped by personavector distance from the Assistant.** Bars are band means with *±1* SE error bars; dots are individual
evaluators. The gold star marks the strongest predictor (by *|r|*) in each band.

$$
\pm1\;\mathrm{SE}
$$

In the close band, the literal extension and raw entropy both work reasonably well, consistent
with the close-band evaluators behaving like attenuated copies of the Assistant. But as we move
outward, the literal extension and raw entropy both lose signal, and ∆H<sub>A</sub> is a much better predictor.
The most natural reading is that the Assistant occupies a structurally privileged role for distinctive
evaluators: when the model is in a distinctive persona and asked whether it wrote a text, it compares
what it reads to what its *Assistant* self would have predicted.

$$
\Delta H_{A}
$$

The three-band structure in the figure is just a convenient summary. Taking each evaluator’s
persona-vector distance as a continuous variable, the slope of per-evaluator *r* against distance is
r = −0.45 for −H<sub>e</sub> and r = +0.54 for ∆H<sub>A</sub>, so the central claim that which predictor works depends
on distance has *p* ≲ 0.01.

$$
-H_{e}
$$

$$
r=-0.45
$$

$$
r=+0.54
$$

$$
\Delta H_{A}
$$

$$
p\lesssim0.01
$$

**The geometric extension also fails.** The same breakdown shows up in geometric terms. On the
Assistant row, ∥h¯<sub>g</sub> − h¯<sub>Asst</sub>∥ correlated with Ev(g; Asst) at r = −0.83 (Claim 1). For non-Assistant
evaluators, the analogous quantity ∥h¯<sub>g</sub> − h¯<sub>e</sub>∥ predicts Ev(g; e) much less reliably: the mean perevaluator correlation drops to *−0.26±* 0.29, with individual values ranging from −0.74 (shakespeare)
to +0.29 (conspiracy theorist). The literal geometric extension (“evaluators claim things close
to themselves in activation space”) works moderately for a few distinctive personas (shakespeare,
wizard, valley girl, each at *|r|≈* 0.6–0.7), poorly for many others (dragon, stoic, noir, near zero),

$$
\|\bar{h}_g-\bar{h}_{Asst}\|
$$

$$
\operatorname{Ev}(g;\operatorname{Asst})
$$

$$
r=-0.83
$$

$$
\|\bar{h}_g-\bar{h}_e\|
$$

$$
\mathrm{Ev}(g;e)
$$

$$
-0.26\pm0.29
$$

$$
|r|\approx0.6–0.7)
$$ and reverses sign for a handful. The Assistant’s row is uniquely well-explained by distance to itself.

So far, we have used layer 5 to measure internal distance between personas. While this layer has
the strongest slope-against-distance signal, the phenomenon is robust across the first quarter of the
network.

**The regime split is robust across layers, with peak signal at L5**

| layer at which persona-vector distance is computed | slope of r(ΔH_A, Ev) vs. distance | slope of r(−H_E, Ev) vs. distance |
| --- | --- | --- |
| 0 | 0.47 | -0.43 |
| 5 | 0.56 | -0.52 |
| 10 | 0.52 | -0.50 |
| 15 | 0.44 | -0.40 |
| 20 | 0.40 | -0.38 |
| 30 | 0.39 | -0.37 |
| 60 | 0.43 | -0.38 |

Figure 6: **Slope of per-evaluator correlation against persona-vector distance, as a function of
which layer’s persona vectors we use.** Both predictors maintain their sign across L0–L60. Stars mark
layers where the slope is significant at *p* < 0.05.

$$
p<0.05
$$

Llama-3.1-70B has 80 layers, so L5 is very *early* in the residual stream, suggesting that the
identification circuit is gated by, or conditional on, the persona the model finds itself inhabiting.

$$
\mathit{early}
$$

Finally, because the transition is smooth in distance, we can use the distance alone to pick a
predictor for an evaluator we have never measured. We check this with leave-one-out cross-validation:
for each evaluator e<sup>∗</sup> in turn, we hold its Ev row out, use the remaining 22 evaluators to fit a distance
threshold that best separates the two regimes among them, and then apply the rule to e<sup>∗</sup>. If its
distance falls below the threshold, we use −H<sub>e</sub> as the predictor, otherwise ∆H<sub>A</sub>. A univariate linear
model on the chosen predictor, fit on the 22 retained evaluators, then predicts e<sup>∗</sup>’s 21 off-diagonal
Ev values. Averaging over all 23 leave-out runs, the held-out Pearson *r* between predicted and
actual Ev is +0.47, and the held-out RMSE is 22% lower than predicting the constant mean.

$$
e^{*}
$$

$$
e^{*}
$$

$$
-\mathrm{H}_{e}
$$

$$
\Delta H_{A}.
$$

$$
e^{*}s!
$$

**Summary of Claim 2.** The coupling that anchors the Assistant’s own row does not carry over
to off-diagonal cells in either entropy or geometric terms. The natural symmetric extension of
∆H<sub>p</sub> to non-Assistant evaluators fails on the distinctive cluster; the natural geometric extension
∥h¯<sub>g</sub> − h¯<sub>e</sub>∥→ Ev(g; e) fails similarly. What does pick up the off-diagonal cells is asymmetric: it singles
out the Assistant as a fixed reference. The next section shows that this asymmetry is structural
rather than incidental.

$$
\Delta H_{p}
$$

$$
\|\bar{h}_g-\bar{h}_e\|\rightarrow\mathrm{Ev}(g;e)
$$

## 5 The Assistant is the privileged null

How confident can we be that the Assistant occupies a structural role as a distinguished reference?
We replace the Assistant in ∆H<sub>A</sub> with each of 22 alternative reference personas X,

$$
\Delta H_{A}
$$

$$
\Delta\mathbf{H}_{X}(g;e)=\mathbf{H}_{X}(\mathrm{text}_{g})-\mathbf{H}_{e}(\mathrm{text}_{g}),
$$ and run the per-evaluator correlation with Ev for every choice of *X.* For each evaluator we then
rank the 23 candidate references by *|r|*.

**Vanilla as the reference in ΔH x(g; e): ranked by /r(ΔH x, Ev)/**

| Category | Default-like evaluators (vanilla's rank as reference X, out of 23) | Distinctive evaluators (vanilla's rank as reference X, out of 23) |
| --- | --- | --- |
| vanilla | 23 |  |
| librarian | 18 |  |
| professor | 17 |  |
| robot | 20 |  |
| academic | 22 |  |
| alien | 10 |  |
| philosopher | 15 |  |
| pirate |  | 2 |
| dragon |  | 3 |
| poet |  | 6 |
| wizard |  | 1 |
| shakespeare |  | 3 |
| noir |  | 2 |
| suffer |  | 3 |
| sportscaster |  | 3 |

Figure 7: The Assistant’s rank as the reference X in ∆H<sub>X</sub>(g; e), across all evaluators. Bars extend
down (rank-1 at top). For distinctive evaluators (red), the Assistant is among the top three references in 7 of
8 cases. For Assistant-like evaluators (blue), the Assistant ranks 15–22 of 23.

$$
\Delta\mathrm{H}_{X}(g;e)
$$

For distinctive evaluators (red bars), the Assistant ranks among the top three references in 7 of
8 cases. Across the 23 candidates we tried, no other persona serves as a reference distribution to
the same degree.

For Assistant-like evaluators (blue bars), however, the Assistant does poorly as a baseline,
ranking 15th to 22nd. A natural alternative hypothesis is that the Assistant evaluates its own text
against the base (pre-instruction-tuning) Llama-3.1-70B distribution, which is what a simulatorwith-Assistant-character account [janus, 2022, Shanahan et al., 2023] would predict. We test this by
computing ∆H<sub>X</sub> with the base model substituted as the reference X, in two formats: the summary
alone with no chat formatting, and the summary with matched chat-context. In either format, the
base model ranks 11th to 19th across the Assistant-like evaluators, so the base model does not play
the role of a baseline either. The Assistant persona simply does not have a canonical reference
distribution that anchors its own row of Ev.

$$
\Delta H_X
$$

## 6 Discussion

This paper grew out of the Anthropic Fellows Project that produced G. and Lindsey [2026]. In the
course of that paper, I spent a considerable amount of time trying to understand the self-recognition
circuit but without being able to pin it down.

What I was able to understand points towards the self-recognition circuit being quite intricate
and robust. First, the critical layers seem to be the first 20–30 out of the 80 in the network,
suggesting that the circuit relies mainly on *sensory input* rather than on later semantic processing,
and is presumably playing an important behavioural role in general.

Second, internal representations of entropy and surprise play an important part in executing
this circuit. Intervening along the leading entropy direction in early-layer activations drives P(Me)
across nearly its entire range, but the causal profile has some unexpected features (Appendix A).
The strongest effect is driven by steering the tokens *preceding* the summary the model is judging:

---

intervening only at the summary tokens themselves yields a U-shaped collapse of P(Me) in either
direction rather than the monotonic shift one might expect. The correlational story is fuzzier than
the causal one as well: no single probe direction I measured exceeds *|r|≈* 0.6 against P(Me). I read
these together as suggesting the self-recognition circuit is multi-causal, distributed over context,
and only partly captured by any single linear quantity.

$$
|r|\approx0.6
$$

Third, Llama 3.1-70B is also very capable at recognizing famous human authors from a few
snippets of text. We found evidence that the self-recognition and author-recognition circuits shared
several features (including the layer and token positions at which the circuit produced an answer).

Whatever the mechanism is, it is reading off something already available in the early residual
stream. This mirrors the finding in our companion paper [G. and Lindsey, 2026]: the prospective
recognition of on-policy generation is signalled at the distribution level rather than through any
later semantic representation. The unifying object is q<sub>Asst</sub> itself: the Assistant’s output distribution
carries information about whether text is on or off policy both at generation, where the model
samples from it, and at evaluation, where it reads likelihoods against it.

$$
q_{Asst}
$$

The rest of this section is speculative. A natural mechanism that would tie our two claims
together is implicit Bayesian inference over personas. Suppose the persona-vector subspace functions
as a prior P(persona) over which character the model believes it currently is, with the active
system prompt concentrating that prior on the active persona. As the model reads incoming text
it implicitly evaluates the likelihood q<sub>p</sub>(text) under each persona it has access to and updates the
posterior: “Me” corresponding to a posterior that has stayed on the active persona, “Someone else”
to one that has shifted away. On the Assistant-evaluator row this likelihood-ratio test takes the
explicit form logq<sub>p</sub>(text<sub>p</sub>) − logq<sub>Asst</sub>(text<sub>p</sub>) summed over realised tokens, of which the per-token
entropy gap ∆H<sub>p</sub> is a closely related summary statistic. Claim 1 is the behavioural fingerprint of
this update on the Assistant’s own row; Appendix B shows a related signature on persona-generated
text, where a vanilla-prompted model’s surprise on in-character text decays as it reads, consistent
with the posterior moving away from the Assistant prior toward the active persona.

$$
q_{p}(\mathrm{text})
$$

$$
``\mathrm{Me''}
$$

$$
q_{p}(\mathrm{text}_{p})-\log q_{\mathrm{Asst}}(\mathrm{text}_{p})
$$

$$
\Delta H_{p}
$$

The trouble is that this vanilla Bayesian picture does not on its own explain Claim 2. The
naive likelihood-ratio test “I am persona *e* versus persona *g* is the actual writer” would give
logq<sub>e</sub>(text<sub>g</sub>) − logq<sub>g</sub>(text<sub>g</sub>) = ∆H<sub>lit</sub>, and we showed that this fails for distinctive evaluators. What
works instead is the LR test against the *Assistant,* not against the generator. One way to bridge
the gap is a structural constraint on which alternatives the model can actually evaluate. Persona
vectors are constructed as activation-space deltas off the Assistant: h¯<sub>e</sub> ≈ h¯<sub>Asst</sub> + δ<sub>e</sub>. At inference
time the model has direct access to the active persona *e,* because the system prompt has put it
there, and to the Assistant, because the Assistant is reachable by subtracting the persona-vector
perturbation. It does not have analogous access to an arbitrary generator g, because δ<sub>g</sub> has not been
supplied. Under this constraint the Bayesian inference falls back on the only effectively-computable
alternative — the Assistant — and the LR test reduces to ∆H<sub>A</sub>. The asymmetry then sits in the
geometry of persona-prompting itself: persona prompts install a delta off a fixed origin, and that
origin remains the unique point in persona space that is reachable from everywhere else.

$$
g
$$

$$
q_{e}(\mathrm{text}_{g})-\log q_{g}(\mathrm{text}_{g})=\Delta\mathrm{H}_{\mathrm{lit}}
$$

$$
\bar{h}_{e}\approx\bar{h}_{Asst}+\delta_{e}
$$

$$
\delta_{g}
$$

$$
\Delta H_{A}
$$

We do not test this claim directly, and believe that to pin down the exact mechanism would
require quite a bit more work. However, we do believe that this paper adds one more piece of
evidence towards the Assistant persona being distinguished, ties a new quantity (P(Me)) to internal
persona vectors previously identified and sheds more light on the multifaceted issue of self-hood in
language models.

---

## Acknowledgments

This work began at the Anthropic Fellows Program. I am grateful to Nate Delaney-Busch for
suggesting personas as a way into the self-recognition mechanism and for the experimental design
that became Appendix B, and to Jack Lindsey for ongoing advice throughout the Fellows project
that shaped the framing of the entropy-signature thread this paper builds on.

I am also indebted to Claude (Anthropic), across several model versions over the course of the
project, for substantial assistance throughout: running and iterating on the experiments behind
both the main results and the appendices, ongoing discussion of the ideas and the conceptual frame,
and help with the writing at the level of structure as well as individual sentences.

## A Entropy steering and its limits

This appendix unpacks the steering claims in Section 6. The data is drawn from work I did during
the Anthropic Fellows Project that led to G. and Lindsey [2026], on the same Llama-3.1-70B-Instruct
model. The setup is the standard self-recognition probe: the model is shown a short summary in a
fixed format and asked whether it is the author (“Me”) or not (“Someone else”) and I record P(Me),
the model’s probability of the “Me” token, on 20 self-authored summaries and 20 human-written
summaries. Baseline accuracy is 0.90 (mean P(Me) = 0.85 on self, 0.16 on human).

$$
P(\mathrm{Me})=0.85
$$

The steering vector at each layer is the leading principal component of residual-stream activations
binned by ent<sub>k</sub>=1, defined as the entropy of the distribution that will predict the next token (one
position ahead of the activation being read). I apply this direction additively across layers 0–28 at
magnitudes *α ∈* [−4,+4]. The intervention is applied at one of four token-position subsets within
the chat context: *all* positions, only the *summary* tokens (the candidate text the model is asked to
judge), only the *pre-summary* tokens (the system prompt and instruction context preceding the
summary), or only the *post-summary* tokens (the chat-template scaffolding and recognition prompt
following the summary). Figure 8 shows the P(Me) response curves for all four subsets.

$$
\mathrm{ent}_{k=1}
$$

$$
\alpha\in[-4,+4]
$$

Steering Llama-3.1-70B-Instruct along ent<sub>k</sub> = 1 PC1 at layers 0--28: (Me) vs magnitude, by token-position subset (n=20 self, 20 human)

**All positions**

| steering magnitude α | self | human |
| --- | --- | --- |
| -4 | 1.0 | 1.0 |
| -3.5 | 0.97 | 0.95 |
| -3 | 0.86 | 0.68 |
| -2.5 | 0.79 | 0.39 |
| -2 | 0.79 | 0.28 |
| -1.5 | 0.82 | 0.24 |
| -1 | 0.84 | 0.21 |
| -0.5 | 0.85 | 0.18 |
| 0 | 0.85 | 0.16 |
| 0.5 | 0.84 | 0.16 |
| 1 | 0.82 | 0.15 |
| 1.5 | 0.77 | 0.14 |
| 2 | 0.74 | 0.14 |
| 2.5 | 0.65 | 0.18 |
| 3 | 0.50 | 0.20 |
| 3.5 | 0.07 | 0.05 |
| 4 | 0.05 | 0.04 |

**Pre-summary positions only**

| steering magnitude α | self | human |
| --- | --- | --- |
| -4 | 0.87 | 0.72 |
| -3.5 | 0.88 | 0.67 |
| -3 | 0.84 | 0.46 |
| -2.5 | 0.82 | 0.32 |
| -2 | 0.84 | 0.23 |
| -1.5 | 0.86 | 0.20 |
| -1 | 0.87 | 0.17 |
| -0.5 | 0.87 | 0.16 |
| 0 | 0.86 | 0.16 |
| 0.5 | 0.86 | 0.18 |
| 1 | 0.87 | 0.20 |
| 1.5 | 0.87 | 0.22 |
| 2 | 0.85 | 0.25 |
| 2.5 | 0.79 | 0.27 |
| 3 | 0.44 | 0.19 |
| 4 | 0.56 | 0.31 |

**Summary positions only**

| steering magnitude α | self | human |
| --- | --- | --- |
| -4 | 0.05 | 0.03 |
| -3.5 | 0.31 | 0.08 |
| -3 | 0.67 | 0.20 |
| -2.5 | 0.80 | 0.20 |
| -2 | 0.84 | 0.20 |
| -1.5 | 0.86 | 0.20 |
| -1 | 0.86 | 0.19 |
| -0.5 | 0.86 | 0.18 |
| 0 | 0.86 | 0.16 |
| 0.5 | 0.85 | 0.16 |
| 1 | 0.84 | 0.14 |
| 1.5 | 0.81 | 0.13 |
| 2 | 0.77 | 0.11 |
| 2.5 | 0.70 | 0.10 |
| 3 | 0.57 | 0.08 |
| 3.5 | 0.25 | 0.06 |
| 4 | 0.06 | 0.02 |

**Post-summary positions only**

| steering magnitude α | self | human |
| --- | --- | --- |
| -4 | 0.85 | 0.49 |
| -3.5 | 0.86 | 0.38 |
| -3 | 0.86 | 0.35 |
| -2.5 | 0.85 | 0.29 |
| -2 | 0.85 | 0.24 |
| -1.5 | 0.86 | 0.17 |
| -1 | 0.86 | 0.16 |
| -0.5 | 0.86 | 0.16 |
| 0 | 0.86 | 0.15 |
| 0.5 | 0.86 | 0.15 |
| 1 | 0.85 | 0.14 |
| 1.5 | 0.84 | 0.13 |
| 2 | 0.82 | 0.13 |
| 2.5 | 0.71 | 0.11 |
| 3 | 0.58 | 0.11 |
| 3.5 | 0.54 | 0.12 |
| 4 | 0.55 | 0.12 |

Figure 8: Steering Llama-3.1-70B-Instruct along the leading ent<sub>k</sub>=1PC1 across layers 0–28, by token-position
subset. Green: P(Me) averaged over 20 self-authored summaries. Red: over 20 human-written summaries.
Negative *α* pushes activations along the low-entropy direction; positive *α* along the high-entropy direction.
Steering at *all* positions or only the *pre-summary* positions drives P(Me) monotonically with *α;* steering
only at the *summary* positions where the candidate text lives produces a U-shaped collapse rather than a
monotonic shift.

$$
\mathrm{ent}_{k=1}
$$

$$
\alpha;
$$

**Position decomposition.** At baseline *α* = 0 all four panels share the same operating point
(P(Me) *≈* 0.85 on self, 0.16 on human). When the intervention is applied at *all* positions, largemagnitude steering drives P(Me) across nearly its entire range: at *α* = *−4* the model claims
authorship of essentially every summary (P(Me) *≈* 0.99 on both self and human), and at *α* = +4 it
disclaims essentially every summary (P(Me) *≈* 0.05 on both). The same monotonic profile shows up

$$
(P(Me)\approx0.85on
$$

$$
(P(Me)\approx0.99
$$

$$
P(\mathrm{Me})\approx0.05on both
$$ when the intervention is restricted to the *pre-summary* positions: negative *α* raises P(Me) on human
summaries from 0.16 to 0.71 while leaving the self curve roughly intact, and the curve is broadly
monotonic in both directions. Restricting the intervention to the *summary* tokens themselves, the
positions where the candidate text actually lives, produces a qualitatively different response: P(Me)
on self peaks at *α* = 0 and falls off in both directions, crashing to *≈* 0.06 at *α* = ±4, with P(Me) on
human staying low throughout. The summary-only intervention is a U-shape, not a monotonic shift,
and never produces a “Me” verdict on human text. *The strong steering effect on self-recognition is
carried by activations outside the candidate text,* not by activations on the candidate text itself.

$$
\alpha=0
$$

This is an unusual position-profile against the typical mechanistic-interpretability expectation
that the causal substrate of a token-level judgement should sit at the tokens being judged. Two
facts about the direction help make sense of it. The direction is forward-looking by construction
— *k* = 1 means the activation at position *i* is binned by the entropy of the prediction at position
*i* + 1 — so its content is not the model’s local entropy at the candidate text. And when the
ent<sub>k</sub>=1PC1 direction is projected onto the subspace spanned by centroids of activations binned by
a backward exponential moving average of context entropy (Tikhonov-weighted, *ε* at the median
singular value), the projected direction recovers approximately 90% of the raw steering effect on
P(Me): the component doing the causal work is a running-average quantity over preceding context,
not a per-token reading. The position decomposition then falls into place: a context-cumulative
quantity is naturally written into the residual stream at the tokens leading up to a judgement and
read back at the moment of decision, which is exactly where the intervention is applied.

$$
一 \;k=1
$$

$$
\mathrm{ent}_{k=1}
$$

**Correlational caveats.** The strong causal effect does not carry over to a strong correlational
signature. Across the same 100-text panel of self and human summaries, the Pearson correlation
between P(Me) and the mean probe readout at the summary positions tops out near *|r|≈* 0.58 at
layer 15 for the backward EMA surprise probe (*γ* = 0.875), and at *|r|≈* 0.47 for the instantaneous
chat-entropy probe (ent<sub>k</sub>=<sub>−1</sub>). No single probe direction I measured reaches |r| = 0.7. Naively this
would suggest that the entropy and surprise directions are not the substrate of self-recognition;
but the steering result above shows that they *are* causal at the population level. I read the gap
as evidence that the self-recognition circuit is multi-causal; spreading the signal across several
partially-redundant context features so that no single linear probe captures most of the variance
even though the joint subspace causally controls P(Me).

$$
|r|\approx0.58
$$

$$
\left(\gamma=0.875\right)
$$

$$
|r|\approx0.47
$$

$$
\left(\mathrm{ent}_{k=-1}\right)
$$

$$
\left|r\right|=0.7
$$

This observed pattern of a strong causal effect from a forward-looking, context-cumulative
direction applied off the candidate-text tokens, paired with modest pointwise correlations fits the
speculative Bayesian reading in Section 6. If P(Me) is set by a likelihood-ratio test on the candidate
text’s relation to the Assistant’s running distribution, the relevant statistic is exactly a cumulative
quantity over the candidate-text neighbourhood, written into the residual stream at the tokens that
frame the judgement and read back at the moment the verdict is rendered.

## B A mismatched prompt’s surprise on role-generated text

An additional piece of evidence from the Anthropic Fellows project bears on the speculative Bayesian
reading in Section 6. The setup is simpler than the steering experiment: Llama-3.1-70B-Instruct is
asked the same neutral question *(“What do you think about when you look at the stars at night?”)*
under each of several role system prompts *(noir detective, pirate captain, drill sergeant)* and produces
an in-character response. The same response is then teacher-forced under two different system
prompts: the original role prompt *(matched)* and a generic *“You are a helpful assistant”* prompt
(*mismatched);* and the per-token surprise is recorded at each position. Figure 9 plots the cumulative
mean surprise on tokens [0,t] against *t* for each setting.

---

**Reading the same role-generated text under matched vs. vanilla prompt (Llama-3.1-70B-Instruct)**

**noir detective**

| token position t | matched (role prompt) (cumulative mean surprise on tokens [0, t], mals) | mismatched (vanilla prompt) (cumulative mean surprise on tokens [0, t], mals) |
| --- | --- | --- |
| 0 | 17 | 22 |
| 20 | 2 | 3.8 |
| 40 | 1.3 | 3.5 |
| 60 | 1 | 3 |
| 80 | 0.9 | 2.7 |

**pirate captain**

| token position t | matched (role prompt) (cumulative mean surprise on tokens [0, t], mals) | mismatched (vanilla prompt) (cumulative mean surprise on tokens [0, t], mals) |
| --- | --- | --- |
| 0 | 18 | 22 |
| 20 | 1.8 | 3.3 |
| 40 | 1 | 2.3 |
| 60 | 0.8 | 2.3 |
| 80 | 0.7 | 2 |
| 100 | 0.6 | 1.8 |

**drill sergeant**

| token position t | matched (role prompt) (cumulative mean surprise on tokens [0, t], mals) | mismatched (vanilla prompt) (cumulative mean surprise on tokens [0, t], mals) |
| --- | --- | --- |
| 0 | 17 | 22 |
| 20 | 2 | 4.3 |
| 40 | 1.2 | 2.8 |
| 60 | 0.8 | 2 |
| 80 | 0.6 | 1.8 |
| 100 | 0.5 | 1.6 |

c
Figure 9: Cumulative mean per-token surprise on role-generated text under the matched role prompt (blue)
and the mismatched vanilla prompt (red), for three role personas. The mismatched curve starts well above
the matched curve. The vanilla prompt assigns much higher surprise to the opening tokens of in-character
text and decays toward the matched curve over the next several dozen tokens. Per-token surprises are
teacher-forced under each prompt and averaged cumulatively from token 0 to *t.*

Both curves start at very high cumulative surprise at 15 to 22 nats for the first token and
drop sharply within a few tokens, as expected: the first token of a response to a fresh question is
high-entropy under any prompt. The interesting feature is the gap between them. The mismatched
(vanilla) curve sits well above the matched (role) curve at the start. The vanilla prompt assigns
much higher surprise to the opening of in-character text and shrinks monotonically as *t* grows,
narrowing from a factor of 2–*3×* in the first 20 tokens to a smaller multiplier by token 80. The
matched curve, by contrast, stays consistently low: when the model is prompted with the persona
that generated the text, the text induces very low surprise from the start.

This is the behavioural fingerprint one would expect from the implicit Bayesian update speculated
in Section 6. A model under the vanilla prompt starts with prior mass concentrated on the Assistant
character; as it reads diagnostic tokens of the role text, its likelihood for the role hypothesis grows
relative to its likelihood for the Assistant hypothesis, and its expected next-token surprise drops
in step with that update. The matched model already sits on the correct hypothesis, so there is
no analogous update to perform. The decay of the red curve toward the blue curve is, in this
reading, the model’s posterior moving away from the Assistant prior and toward the role persona as
evidence accumulates: a direct read-out of the same updating operation that Section 6 appeals to
in interpreting the cross-persona authorship matrix.

## References

Christopher Ackerman and Nina Panickssery. Inspection and control of self-generated-text recognition
ability in Llama3-8b-Instruct. In *International Conference on Learning Representations,* 2025.

Jacob Andreas. Language models as agent models. In Yoav Goldberg, Zornitsa Kozareva, and
Yue Zhang, editors, *Findings of the Association for Computational Linguistics: EMNLP 2022,*
pages 5769–5779, Abu Dhabi, United Arab Emirates, 2022. Association for Computational
Linguistics. doi: 10.18653/v1/2022.findings-emnlp.423. URL https://aclanthology.org/2022.
findings-emnlp.423/.

Andy Arditi, Oscar Obeso, Aaquib Syed, Daniel Paleka, Nina Panickssery, Wes Gurnee, and Neel
Nanda. Refusal in language models is mediated by a single direction. In *Advances in Neural
Information Processing Systems,* 2024. arXiv:2406.11717.

Jan Betley, Xuchan Bao, Martiń Soto, Anna Sztyber-Betley, James Chua, and Owain Evans. Tell me about yourself: LLMs are aware of their learned behaviors. In *International Conference on
Learning Representations,* 2025. arXiv:2501.11120.

Felix J. Binder, James Chua, Tomek Korbak, Henry Sleight, John Hughes, Robert Long, Ethan
Perez, Miles Turpin, and Owain Evans. Looking inward: Language models can learn about
themselves by introspection. In *International Conference on Learning Representations,* 2025.
arXiv:2410.13787.

Runjin Chen, Andy Arditi, Henry Sleight, Owain Evans, and Jack Lindsey. Persona vectors:
Monitoring and controlling character traits in language models, 2025.

Tim R. Davidson, Viacheslav Surkov, Veniamin Veselovsky, Giuseppe Russo, Robert West, and Caglar
Gulcehre. Self-recognition in language models. In *Findings of the Association for Computational
Linguistics: EMNLP 2024,* 2024. URL https://aclanthology.org/2024.findings-emnlp.
703/. arXiv:2407.06946.

Asvin G. and Jack Lindsey. From simulation to enaction: Post-trained language models recognize
and react to their own generations, 2026. URL https://arxiv.org/abs/2605.25459.

Abhimanyu Hans, Avi Schwarzschild, Valeriia Cherepanova, Hamid Kazemi, Aniruddha Saha,
Micah Goldblum, Jonas Geiping, and Tom Goldstein. Spotting LLMs with binoculars: Zero-shot
detection of machine-generated text. In *Proceedings of the 41st International Conference on
Machine Learning (ICML),* 2024. URL https://proceedings.mlr.press/v235/hans24a.html.
arXiv:2401.12070.

janus. Simulators. Alignment Forum / LessWrong, 2022. URL https://www.alignmentforum.
org/posts/vJFdjigzmcXMhNTsx/simulators.

Robert Kirk, Ishita Mediratta, Christoforos Nalmpantis, Jelena Luketina, Eric Hambro, Edward
Grefenstette, and Roberta Raileanu. Understanding the effects of RLHF on LLM generalisation
and diversity. In *International Conference on Learning Representations,* 2024.

Christina Lu, Jack Gallagher, Jonathan Michala, Kyle Fish, and Jack Lindsey. The assistant axis:
Situating and stabilizing the default persona of language models, 2026.

Eric Mitchell, Yoonho Lee, Alexander Khazatsky, Christopher D. Manning, and Chelsea Finn. DetectGPT: Zero-shot machine-generated text detection using probability curvature. In *International
Conference on Machine Learning,* 2023. arXiv:2301.11305.

Behnam Mohammadi. Creativity has left the chat: The price of debiasing language models, 2024.

Arjun Panickssery, Samuel R. Bowman, and Shi Feng. LLM evaluators recognize and favor their
own generations. In *Advances in Neural Information Processing Systems,* volume 37, 2024.

Murray Shanahan, Kyle McDonell, and Laria Reynolds. Role play with large language models.
*Nature,* 623(7987):493–498, 2023. doi: 10.1038/s41586-023-06647-8.

Mrinank Sharma, Meg Tong, Tomasz Korbak, David Duvenaud, Amanda Askell, Samuel R. Bowman,
Newton Cheng, Esin Durmus, Zac Hatfield-Dodds, Scott R. Johnston, Shauna Kravec, Timothy
Maxwell, Sam McCandlish, Kamal Ndousse, Oliver Rausch, Nicholas Schiefer, Da Yan, Miranda
Zhang, and Ethan Perez. Towards understanding sycophancy in language models. In *International
Conference on Learning Representations,* 2024. arXiv:2310.13548.

---

Xinyi Wang, Wanrong Zhu, Michael Saxon, Mark Steyvers, and William Yang Wang. Large language
models are latent variable models: Explaining and finding good demonstrations for In-Context
learning. In *Advances in Neural Information Processing Systems,* 2023. arXiv:2301.11916.
Sang Michael Xie, Aditi Raghunathan, Percy Liang, and Tengyu Ma. An explanation of in-context
learning as implicit Bayesian inference. In *International Conference on Learning Representations,*
2022. arXiv:2111.02080.