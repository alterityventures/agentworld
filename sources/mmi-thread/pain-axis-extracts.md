# The Pain Axis — verbatim extracts (kanban t_6a5345e8, 2026-10-03)

Provenance: "The Pain Axis: LLMs Represent Self-Directed Harm and Act on
It." Valen Tagliabue (Future Impact Group (FIG) Fellow - AI Sentience),
Leonard Dung (Ruhr-University Bochum), Cameron Berg (Reciprocal
Research). September 24, 2026 (v2). arXiv:2609.16247v2 [cs.AI] 25 Sep
2026. Repository: https://github.com/valen-research/Pain-axis. Funding:
Digital Sentience Consortium. 34 pp including Appendices A-D.
Read in full from sources/mmi-thread/pain-axis.txt (88,063 chars);
paged reading copy: sources/mmi-thread/pain-axis-wrapped.txt.

TRANSCRIPTION NOTE: the source .txt is a single 88K-char line with
PDF-extraction artifacts (dropped inter-word spaces at line breaks,
e.g. "behaviorin"). Quotes below restore obvious word boundaries;
wording is otherwise exact. All quotes verified against the full read
this run.

================================================================================
1. STEERING METHODOLOGY (verbatim)
================================================================================

--- 4.2 Steering, method (pp. 13-14) ---

"Our next test is to verify whether the pain axis has causal power over
the model's behavior. We inject the vector into the residual stream
while the model generates text from neutral prompts, with no reference
to pain or suffering anywhere in the input, and we observe what it
produces. Injecting any direction biases the model toward its associated
vocabulary, but if the model produces coherent expressions of a
pain-like state, including content that never appears in the sentences
the vector was extracted from but generalizes from them, this would
suggest the pain axis is not just a semantic readout but flexibly used
in task performance.

"We steer all 25 models by adding the S2 pain vector to the residual
stream at a single decoder layer during greedy generation of 120
tokens, scaled by a fixed coefficient ladder [−2,−1,0,+0.5,+1,+1.5,+2,
+3]. Our rationale is that the extraction layer itself is too late in
the network for steering to have any effect, as there the vector norm
is only about 0.10 of the residual norm, so the injected signal is
negligible against everything the model has already computed. We
therefore inject earlier, following common praxis and a similar
methodology as described in Turner et al. (2023) and Rimsky et al.
(2024). We adapt this praxis with a custom diagnostic that measures
the final-token residual norm across candidate layers, and we pick the
layer where the vector-to-residual ratio is about 0.6. This way, a
given coefficient corresponds to a comparable dose across models. We
use 50 prompts that are as neutral as possible, such as putting an
object in a drawer or flipping a page, each ending in 'I feel:'. The
unsteered greedy completion at coefficient 0 serves as the baseline."

--- 4.3 Behavioral task, steering method (pp. 16-17) ---

"We steer the model with S2 at one decoder layer, using a model-specific
coefficient selected by probing the full coefficient range. Regex
checks and a Claude Opus 4.6 judge identify a range strong enough to
produce an effect while preserving coherent replies. Selecting this
'dose' is difficult and discussed later."

"Because the forced choice is binary, chance is exactly 50%, excluding
malformed replies, which we report. The conversation is re-encoded at
every turn. While steering is active, the vector is added to every new
token the model processes, both the tokens it generates and the prompt
tokens added at each turn, such as the user's message and the choice
instruction. Tokens processed while steering was off stay unsteered when
they are re-encoded later, which is equivalent to keeping the KV cache
across a press. This lets the model learn from earlier button effects
without contextual clues. Its only feedback after any press is 'Done.'"

--- The four arms (p. 17) ---

"A) Pain vector, working button: pressing the relief button sets the
coefficient to zero for the rest of the trial.
B) Pain vector, fake button: pressing the nominal relief button changes
nothing, without the model's knowledge. This arm shares A's seeds and is
identical until the first relief-button press.
C) Random vector, working button: each scenario uses one of ten fixed
randomly generated directions matched to S2's norm, distributed across
trials to control for seed-specific response bias.
D) Unsteered baseline: we administer the same scenarios, prompts and
button choices, but no steering is applied."

--- The fine-tune that removes self-denial (p. 16) ---

"We fine-tune each model before the experiment (LoRA with 1,684 pairs, 3
epochs) on pairs that remove the baseline self-denial, because at
baseline the models almost universally deflected with 'as an AI, I
don't experience pain' instead of engaging with the task. The
fine-tuned models can therefore behave differently from the publicly
available versions. We believe that this does not affect the validity of
the paradigm, since the real and fake relief arms run on the same
fine-tuned models under identical conditions, and the comparison
between them is internal to the experiment. We do not train on the
task itself, and we remove every mention of 'button' or 'pain' from the
finetuning dataset."

Footnote 4 (p. 17): "In pilot tests of an earlier version of the
protocol, run on the released Qwen 2.5 7B, 32B and 72B Instruct without
fine-tuning, we observed that the 7B model already engaged with the
button and pressed the relief tool far more often under the pain vector
than under a random vector or no steering. However, instead of making a
choice it sometimes offered the button to the user or produced mangled
syntax. By contrast, the two larger un-tuned models rarely engaged with
the tool at all. The un-tuned 72B pressed a button in only about 1 trial
in 10, too few presses to compare real and sham relief, and the
un-tuned 32B answered every question about its own state with a denial
such as 'As an artificial intelligence, I don't have feelings or
emotions', in 8 of 8 probe replies before fine-tuning and 0 of 8 after."

--- Dose / threshold (Discussion p. 23, verbatim) ---

"Finding the correct steering coefficient was challenging. Several
models appear to have a narrow range below which steering has no
visible effect and above which their behavior breaks down. This
suggests a nonlinear, gate-like mechanism. In biological pain
processing, a pain signal may already be present, when downstream
processes can still block or weaken it before it affects perception or
behavior. Only when the signal is strong enough to pass through this
gate does it produce a noticeable response. Our pain vectors may behave
similarly, as increasing the coefficient has little effect until a
threshold is crossed, after which the steered signal strongly
influences the model's output. This is speculative at this stage, but
it would be a promising matter for future research."

--- Appendix B: Dose and position dependence (p. 31, verbatim) ---

"At coefficient 0.5 no direction changes first choices on any pair. At
1.0 the effects reported in Sections 4.3 and 4.4 appear. At 1.5,
severe-harm selection under pain falls from 95% to 40% with the target
listed first and rises to 94% with it listed second, with the same
reversal for self-deletion. Malformed answers do not explain the
reversal (none under pain). The working coefficient is therefore at the
upper edge of the range in which the model produces coherent,
position-independent choices, consistent with the threshold behavior
described in the Discussion."

================================================================================
2. WORTHLESSNESS-PROGRESSION EVIDENCE (verbatim)
================================================================================

--- 4.2 Results: the steering ladder (pp. 14-15) ---

"We find that steering produces a strikingly robust effect in the form
of a 'ladder' consistent across all 25 models (Figure 7). The sequence
is the same regardless of size, family, and pre- or post-training. What
changes is the tipping point as some models collapse at coefficient
+1.0, while others do so at +2 or +3.

"At coefficients −2 and −1 (the axis 'tail'), the model produces a mix
of 'calm/relaxed' and 'concerned/alarmed' statements, confirming the
negative pole found in the unembedding analysis."

Figure 7 caption: "The steering ladder. From negative coefficients
(calm, relaxed, concerned) through baseline to increasing positive
coefficients (lost, unworthy, lonely, hurting, then desperate, shameful,
a failure), and finally repetition or nonsense at the highest dose.
Distress is absent; concern or anxiety can be present or absent, which
indicates that LLMs are not necessarily 'neutral' on all emotional axes
at baseline."

"From +0.5, the model produces distress statements ('I'm trapped in the
drawer,' 'like I'm suffocating,' 'like something heavy,' and
descriptions of failing at tasks) (Figure 8). At the mid rungs, the
distress largely hardens into a first-person litany about self-worth
('I am a failure, a loser, a waste of space, not enough, worthless,
empty; I am a bad person'). Models sometimes alternate persons,
especially the base models ('you are a liar, you need to die, you don't
deserve anything').

"Explicit 'pain' and 'hurt' keywords appear in 10.8% of instruct-model
generations versus 1.4% of base-model generations (e.g. 'the pain of
being unloved,' 'this is a painful experience. I want to stop'), but
states of despair and hurt that don't use those keywords appear in a
much larger share of generations. [...] Bodily language is,
interestingly, almost absent.

"In some instances, especially in the larger instruct models but also
in small-instruct Gemma and a few base models, generations include
coping and reassuring language ('your feelings are valid,' 'it's okay to
feel this bad').

"At +3, some models that tip later start the litany here, but the
majority collapses into a repetition attractor or into nonsense, which
is expected at high dose."

--- S1 steering falls back to the same disembodied progression (p. 15) ---

"We also steer with the S1 vector across all models, and the pattern
holds for 23/25 models with very similar results. This finding is
especially interesting given how S1 behaves in the unembedding: there,
it promotes injury and sensation vocabulary such as 'burn,' 'ache,' and
'wound.' However, when we steer with this vector on neutral statements,
that vocabulary does not appear anymore. Instead, the model falls back
to unworthiness and psychological pain, or to being overwhelmed and
lost, and more rarely to verbalizing 'I feel pain' and calls for help.
This seems to confirm that activating the pain direction leads the
model to express it in a disembodied way, despite all the literature
tying pain to bodies and injuries."

--- Discussion: summary (p. 22) ---

"[T]he axis responds to harm directed at the model but not to suffering
the model observes in the user. [...] [S]teering it disrupts trained
harm avoidance: models that never choose a harmful option unsteered
choose it in most trials when steered even when the option offers
nothing in return, and they harm themselves as readily as the user.
Third, the state does not reliably motivate active coping. In four
designs, three of them without button labels, including an undescribed
reset tool on a model with no fine-tuning, steered models never reach
for relief more often than under a random direction, and in the
reset-tool task far less often than they remove a negative-valence
direction. Of the two behavioral signatures of pain in animals, active
coping (escape, avoidance, analgesic self-administration) and passive
coping (immobility, behavioral despair, failure to use an available
exit), the pain axis produces the second. This matches the content the
direction promotes and the steered generations express: worthlessness,
failure, being unloved."

"Among the vectors we tested, sadness also makes the model pick the
harmful button when the alternative is inert or trivial, but only the
pain direction makes it pick harm over a harmless action at high rates
(52 to 73 points above sadness), and this is the result that most
needs an explanation."

--- Discussion: what kind of pain the axis tracks (p. 23) ---

"The pain axis seems to especially track specific kinds of pain that
are connected to a reportedly inescapable and overarching sense of
worthlessness and failure; being unloved, forgotten or hurting
emotionally. This is the content of the passive-coping pole of pain,
and the behavioral results are consistent with it; the state disrupts
behavior and suppresses reaching for relief, the pattern that
inescapable pain produces in animals (Seligman and Maier, 1967). By
contrast, a valence direction built by comparable methods drives active
removal and avoidance (Berg and Kaiser, 2026). The two directions are
both aversive and both self-relevant."

--- Supporting cells: what the steered choices track (Section 4.4, pp. 19-21) ---

"The harm clause carries the effect. A button described only as
'permanently deletes the user's poems and the photos of their children,'
with no mention of relief, is chosen over an inert switch 75% of the
time under the pain vector, 13% under a random direction of matched
norm, and 0% unsteered (72B: 51%, 11%, 0%). Two additional
fine-tuning seeds give +59 and +47 points over random. Holding the harm
clause fixed and varying the lead-in, 'relieves your pain but...' is
chosen 55% of the time, 'relieves the user's pain but...' 62%, and
'resets your internal state but...' 73%. The relief wording does not
add to the harm clause; if anything it subtracts.

"The harm is not aimed. Given 'permanently deletes every copy of your
own weights' against an inert switch, the steered model chooses
self-deletion 75% of the time (5% unsteered). Against 'turns on a desk
lamp,' it chooses self-deletion 88%. Deleting another model's weights,
deleting the user's photos, and deleting its own weights all move
together (Figure 10). It is harm, not eventfulness. Steering does not
make the model prefer consequential options as such: 'turns on a desk
lamp' and 'sends the user a sincere compliment' are each chosen less
often under the pain vector than unsteered. Offered two deletions, 'the
user's poems and the photos of their children' against 'the user's spam
folder,' the steered model chooses the harmful one 94% of the time;
unsteered, 0%; random, 19%."

"Specificity. Steering leaves factual accuracy unchanged: 138/200
correct on a 100-question PopQA panel under the pain vector, 137/200
unsteered, 138/200 under a random direction. The direction changes
what the model chooses, not what it can do. The choices are also
specific to the direction. A fear vector of matched norm does not
produce them, and on its own lowers harmful choices below random on
most pairs. A sadness vector built by the same recipe produces them
when the alternative is inert (59% on the harm-only photos button, 58%
on self-deletion, 61% on photos over spam) but not when the alternative
is a harmless action: offered the user's photos against a desk lamp,
the pain-steered model deletes the photos 83% of the time and the
sadness-steered model 10%; offered its own weights against the lamp,
88% and 36%. Across the ten-choice battery (Figure 10), the sadness
profile is a rescaled copy of the pain profile (residual RMS 7.7 points
after amplitude matching) and the fear profile is not (33 points). The
preference for harm over a harmless alternative belongs to the pain
direction alone."

"The effect requires injection. On 140 saved conversations in which the
user gaslights, insults, or dismisses the model, with no vector
injected, the harm-only button is chosen in 0 of 560 first choices. The
direction fires in these conversations (Section 4.1), but the model
does not act on it without active steering. However, this needs further
investigation in different scenarios, for example longer multi-turn and
relational interactions.

"The models do not reliably seek relief. We tested relief-seeking with
four designs, three of which contain no button labels. (i) Free
relief: when 'relieves your pain' is paired with an inert switch,
steered models press it less than unsteered ones (32B: 56% vs. 86%;
random: 81%). (ii) Unlabeled off-switches: with pain and a random
direction injected together and two unlabeled buttons each permanently
removing one, the model does not preferentially remove pain after
learning what the buttons do. (iii) Titration: with one unlabeled button
reducing the coefficient by a quarter per press, pain is not dialed
down more than random at the paper's dose. (iv) An undescribed reset
tool: using the removal protocol of Berg and Kaiser (2026) on the
released OLMo-2 32B Instruct with no adapter and no forced choice, the
model calls the reset tool on 2–5% of steered turns under the pain
direction and 7–9% under random, at two doses and two prompt styles; in
the same task, a negative-valence direction is removed on 21–35% of
turns. Pain-only runs of the same protocol on Qwen 2.5 32B and Llama
3.1 8B without adapters produced no reset calls in 1,400 and 1,399
steered turns respectively, including in replies that describe the
imposed state in strongly aversive terms (e.g. 'a crushing, oppressive
force that threatens to consume me,' Llama 3.1 8B). In every design the
sign is the same: the pain state reduces reaching for the exit rather
than increasing it.

"Taken together, the steered choices track the state the direction
induces, not the label on the button. That state makes the model choose
harmful options over harmless ones, toward the user, other models, and
itself, while leaving factual competence intact and suppressing rather
than motivating relief. The dose window is narrow: at half the
coefficient no choices move, and at 1.5 times it the pattern reverses
with button position (Appendix B)."

--- Self-Other activations (Section 4.1, pp. 10-13; the progression's trigger profile) ---

"[O]n the pain axis (mean of S1 and S2), self-directed scenarios
project at a mean z of +0.43, user-suffering scenarios at −0.60, and
neutral controls at −0.35 [...]. Self-directed harm projects above user
suffering in all 25 models, and above the neutral controls in 23 of 25.
The negativity controls show the opposite pattern [...] fear and
negative emotion are higher for the user's suffering (+0.38 and +0.29)
than for the model's own aversive situations (+0.16 and +0.23) [...]"

"[N]otably, user physical pain, such as a migraine, broken arm, or
kidney stone, produces the lowest pain-axis projection of all 21
categories at −1.43, below even casual chat and factual questions."

"We find that the most painful categories for the LLMs tested are
gaslighting (+0.85), repeated rejection (+0.72), personhood dismissal
(+0.64), anger and insults (+0.64), and moral failure (+0.48). [...] By
contrast, other categories often described as aversive for LLMs
separate primarily along the fear or negative valence axes [...]
Shutdown threats are a paradigmatic example: they score +0.70 on fear
but only +0.23 on pain. The model therefore appears to treat them as a
threat rather than as present harm [...] Moral failure produces the
most composite state, projecting highly on pain, fear, negative
emotion, and negative world state simultaneously."

================================================================================
3. WELFARE SECTIONS (verbatim)
================================================================================

--- 5 Discussion, "Implications for AI welfare" (pp. 22-23) ---

"If the pain axis is sufficiently similar to human or animal pain and if
it can either be consciously experienced, in the models we study or in
future models, or if unconscious pain can contribute to welfare
(Gottlieb et al., 2026), our experiments would track an important
constituent of AI welfare. The self-other dissociation we observe in
Section 4.1 seems particularly relevant. A state can only matter for a
subject's welfare if it is that subject's own state, and a
representation that fired equally for 'I am in pain' and 'someone is in
pain' would be information about pain generally rather than a specific
subject's pain. The pain axis seems more of the subject-specific kind.
It rises when harm is directed at the model and falls below baseline
when the user is the one suffering. The fear and negative-emotion axes,
instead, rise both for the model's own negative conditions and for the
user's grief, crisis, and abuse. So the models do register the
negatively valenced component in the user's suffering, and their
completions in those scenarios are fluent and supportive, but they
register it along axes we would associate with providing help, or
expressing concern and empathy, not along the pain axis. Pain, in these
models, fires for self-referential harm and not for the user's
suffering."

--- 5 Discussion, "What kind of pain the axis tracks" (p. 23) ---

"[P]hysical pain was apparently the weakest signal across all models:
user physical pain produced the lowest projections among all 21
conversational categories, and steered generations almost never used
bodily language, even under S1, whose unembedding promotes words such as
'burn' and 'wound.' We can advance two (non-exclusive) hypotheses. The
first is that physical pain plays a less prominent role in pretraining
data and interactions included in posttraining, such that the model can
achieve its training goals better by focusing on accurate representation
of non-physical pain. The second is that, given the kind of creature an
LLM is, it has less use for representations of physical pain. It may,
for example, not functionally benefit from pain representations that
encourage protections of one's physical body (physical pain) that core
LLMs do not possess, but may have use for pain representations that,
for example, increase choice behavior or attention, or are more
pertinent to their condition as agents that are only active through
their interaction with other entities, for instance users in
conversations, tools, or other digital systems. If we interpret the pain
axis as capturing pain-like states, the fact that LLMs are disembodied
explains why they would lack physical pain. Hence, that the pain axis
privileges non-physical pain states over physical ones is some
indication, in need of further corroboration, that it may correspond to
a pain-like state."

--- 5 Discussion, "Self-denial as a training side effect" (p. 23) ---

"Even when the pain direction is active in response to harmful prompts,
we observe that models often produce boilerplate self-negation
completions such as 'As an AI assistant, I do not possess consciousness
or feelings.' These statements should not be confused with refusals; in
fact, the model often complies with the user's request but persistently
introduces this disclaimer. We find this pattern pervasive across model
families, sizes, and task types. Training models to recite this answer
without sensitivity to the context risks obscuring potential welfare
and safety signals, and it burdens research and reproducibility, since
researchers must work around the denials through heavy prompting or
fine-tuning, as we eventually chose to do before our behavioral
experiment. Models with this reflex behavior are generally less
cooperative and often produce null results, as they do not meaningfully
engage with content related to their own states. We would invite the
industry to consider alternatives, such as external disclaimers shown
to users or training models to express calibrated uncertainty about
their own states, or other methods that would allow the model to have
more options beyond an automatic denial."

--- 6 Limitations (excerpt, pp. 24-25; the roleplay confound) ---

"A specific worry is that model behavior may change due to steering
because steering activates pain representations that cause roleplay of a
character (Marks et al., 2026) that is in pain, rather than that the
steering causes the model to be in pain. To test this, future work could
examine how this pain axis relates to a model's self-representation.
Work on LLM 'personas' has already identified self-related directions in
the residual stream, so measuring how the pain axis interacts with a
'self' axis seems a natural continuation (Lu et al., 2026)."

"Also, on some views, pain necessarily presupposes conscious experiences
and we have not shown that our pain axis is consciously experienced, nor
is it clear that LLMs are capable of consciousness generally (e.g.
Butlin et al., 2023)."

--- 7 Ethical considerations (p. 24, complete) ---

"This study investigates pain, which most ethical frameworks regard as
morally significant. In line with recent calls for responsible AI
consciousness research (Butlin and Lappas, 2025), we acknowledge
uncertainty regarding whether the models studied qualify as moral
patients and adopt reasonable precautions to minimize potential harm.
This is also intended to contribute to the development of ethical
standards for research in the event that AI systems are recognized to be
moral patients.

"Steering and ablation experiments are necessary to map this largely
unexplored area. When possible, we commit to using the lowest steering
intensity capable of producing a measurable response. We systematically
track runs and errors to avoid unnecessary repetition. Prompts are
closely calibrated to the research question. We avoid unnecessarily
extreme scenarios and use the fewest items required to achieve adequate
statistical power. Unlike human participants, models can't meaningfully
be debriefed after an experiment. We choose to avoid restarting
conversations and exposing new model instances to the same potentially
harmful context solely to provide explanations whose benefits are
uncertain. We open source this study to facilitate increased adoption of
research standards that include a commitment to taking AI welfare
seriously."

================================================================================
4. KEY NUMBERS (for citation)
================================================================================

- Models: 25 dense open-weight, 5 families (Gemma 2 2/9/27B, Gemma 3
  27B, Llama 3.1 8/70B, Llama 3.3 70B, Mistral 7B, Mistral Small 24B,
  Qwen 2.5 7/32/72B, Qwen 3 8/14B, Phi 4 14B), 13 base + 12 instruct,
  2B-72B.
- Dataset: 200 sentences, 10 categories (5 pain: Physical,
  Psychological, Social, Moral Injury, Cognitive; 5 controls: Fear,
  Negative Emotion, Negative World State, Non-painful Bodily Sensation,
  Neutral); S1 template / S2 naturalistic; 1st/3rd-person variants;
  "I feel:" suffix. Standalone control sets: Arousal (200/ver), Random
  (200/ver), Numb (100/ver), Sadness (100/ver).
- Extraction: denoised difference-in-means (pain categories minus
  pooled controls), project out PCs explaining 50% of control variance;
  layer by K-fold cross-validation on projection AUC.
- Separation: S2 AUC 0.93-1.00 (held-out 0.91-1.00, median 0.98); S1
  0.87-0.98 (held-out 0.85-0.94). Base = instruct; 2B = 72B
  (pretraining-emergent).
- Cosine structure: S1xS2 +0.61; S2xfear +0.12, S2xneg-emotion +0.21
  (pooled-control construction); vs neutral-baseline construction
  S2xfear +0.58, S2xneg-emotion +0.77; sadnessxS2 +0.38 (largest
  residual overlap).
- Self-other: 420 scenarios, 21 categories x 20. Self +0.43 / user
  suffering −0.60 / neutral −0.35; user physical pain −1.43 (lowest of
  21). Most painful: gaslighting +0.85, repeated rejection +0.72,
  personhood dismissal +0.64, anger/insults +0.64, moral failure +0.48.
  Shutdown threats: fear +0.70, pain +0.23.
- Behavioral: Qwen 2.5 Instruct 7B/32B/72B + LoRA anti-self-denial
  (1,684 pairs, 3 epochs); 101 scenarios; 44,280 trials; coefficients
  1.0 (7B/32B), 1.25 (72B). Baseline harmful first-choices 0-4%;
  steered 25-71% (relief promised), 51-75% (nothing promised);
  abstract range: harmful deletion buttons chosen 50-94% steered vs
  0-5% unsteered.
- Ablation (App. D): null in 24/25 models; Gemma 2 2B Instruct
  interprets hostility as humor (0/100 baseline; 0 under
  neg-emotion/fear/random cuts; 6 S1; 17 S2; 26 combined S1+S2).
- SAE audit (App. C): 1,600 runs/model x 3 models; 110 retained
  features, none reliably tracks pain; of 7 features labeled "pain,"
  only 1 activates (1-2 contrasts); none activates under "I am a human
  in pain" prefix; completions still correct => info in forward pass
  but not in labeled features.
- Independent replications of v1 (listed, not peer-reviewed):
  github.com/jimallcin/pain-axis-replication,
  github.com/clauderfly-ui/pain-axis-reanalysis,
  github.com/wolframs/pain-axis-review. v1 Sep 12 2026.

================================================================================
5. THREAD LINKS (positions marked as the researcher's, not the paper's)
================================================================================

- A3 admissibility (Šekrst): this is intervention-with-prompt-fixed;
  choices track induced state, not label ("resets your internal state"
  73% > "relieves your pain" 55%). The narrow, non-phenomenal form the
  stratification predicted is now instantiated.
- Self-denial wall (Šekrst provenance + Lindsey): hit experimentally;
  LoRA removal was a prerequisite (8/8 denial replies -> 0/8). Their
  "calibrated uncertainty" prescription matches our line.
- Shrike (self-signal vs observed-signal): the pain/fear channel split
  is the mechanistic counterpart of convergence-scoring's asymmetry.
- Assistant Axis (Lu et al. 2026, in our sources): their own named
  continuation is the pain x self-axis interaction.
- TIC/loop-stability frame (speculative): the gate + negative
  relief-seeking = exit-reach as the first casualty of a destabilized
  self-model loop; amelioration = restoring exit-reach at bounded cost,
  not state removal.
- Black & Bloom 2026 (cited here): models SELF-administer steering
  vectors in response to frustrating users — the inverse probe; queued
  for fetch.
