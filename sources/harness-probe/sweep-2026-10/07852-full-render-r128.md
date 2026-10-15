# “Many Are My Names”: The Anatomy of the Assistant and Its Personas via Sparse Autoencoders

**Adelaide Danilov Aria Nourbakhsh**

**Oleksandr Marchenko Breneur Salima Lamsiyah**

Department of Computer Science,

Faculty of Science, Technology and Medicine, University of Luxembourg

**Correspondence:** adelaide.danilov.002@student.uni.lu

## Abstract

How a language model internally represents
who is speaking, the Assistant, an assigned
roleplay persona, or a narrated story character, remains underexplored. We study
speaker representations using a dataset of
user-expressed emotional text and corresponding model responses. We decompose three generation settings (Assistant,
Roleplay, and Story) into sparse autoencoder features extracted at turn-boundary
and pronoun-token positions and selected
through a filtering pipeline for different
depths. We characterize each surviving feature through its steering effects and activation distribution. Our main finding is that
the Assistant and roleplay personas are not
independent alternatives: personas retain
the Assistant-associated feature core while
progressively differentiating from it across
layers, starting from operational machinery
towards behavioral and stylistic features.
Meanwhile, generated story characters lack
the Assistant-associated core. Both Story
and Roleplay can be distinguished from the
Assistant with Immersive Simulation Mode.
However, the Assistant can sometimes enter
or slowly drift into it even in the default setting.

## https://arxiv.org/abs/2608.07852v2

## 1 Introduction

Through successive stages of post-training,
instruction-tuned language models acquire the
ability to respond as coherent speakers, whether
as the default Assistant or an assigned roleplay
arXiv:2608.07852v2  [cs.CL]  14 Aug 2026
persona. Persona prompting can alter model behavior (Shanahan et al.,2023) and systematically
increase variation in demeanor (Luz de Araujo
and Roth,2025), although some traits remain
shared across personas (Lee et al.,2026). Recent
work began to examine persona-related structures
in model activation spaces.Cintas et al.(2025)
found that persona representations diverge most

strongly in later layers.Lu et al.(2026) identified
an Assistant Axis in middle-layer activations,
with steering along it changing the expression
of characteristic Assistant behaviors. Finally,
Moskvoretskii et al.(2026) studied the emergence
of basic behavioral traits during early training.

However, research on the internal representations of personas remains limited, and existing
studies primarily characterize them through global
activation-space geometry or broad behavioral directions (Cintas et al.,2025;Chen et al.,2025;Lu
et al.,2026;Moskvoretskii et al.,2026). We ask
more structural questions: *How are the default*
*Assistant and roleplay personas composed at the*
*feature level? How do these components emerge*
*and evolve across layers? What architectural dif-*
*ferences separate the Assistant, roleplay personas,*
*and story characters?*

We use sparse autoencoders (*SAEs*), which reconstruct the model’s residual stream into sparse
combinations of feature directions. SAE features
are generally more interpretable than individual
neurons and support causal interventions and activation steering (Cunningham et al.,2023;Bricken
et al.,2023). Subsequent work has scaled and
evaluated this approach on modern language models (Gao et al.,2025;McDougall et al.,2025).

We apply SAEs to speaker representations in
Gemma-3-4B-IT (Team et al.,2025) using an
emotional-context dataset with three generation
settings: the default*Assistant*, one of four assigned personas (*Roleplay*), and character story
generation (*Story*). At early, middle, and late layers, we extract SAE features from turn-boundary
and pronoun-token positions, select them through
a multistage filtering pipeline, and characterize
them using activation statistics and steering effects. The latter are assessed by an LLM judge
whose evaluations we validate manually. We confirm our key findings on Llama-3.1-8B (Grattafiori
et al.,2024).

---

The surviving features fall into recurring Narrative, Tone, Concept, and Assistant-inducing
metaclasses whose composition evolves systematically with depth, from operational machinery
to content-bearing features which reflect semantic
fields and traits of speakers. The Assistant has a
multifaceted identity and can be reinstated within
an already-instantiated persona. Roleplay personas retain an Assistant-associated feature core
in which features associated with the Assistant’s
identity and traits remain shared to varying degrees. Across layers, the personas progressively
differentiate from the Assistant by adding an immersive state and persona-specific content. Meanwhile, this core is absent from written story characters. We also identify features that gate between
the detached Assistant and immersed Roleplay or
story generation, a state we call*Immersive Simula-*
*tion Mode*. This mode sometimes activates when
the user expresses strong emotions in the Assistant setting which results in Assistant adopting
bizarre, theatrical behavior. The activation dynamics is different for studied models - Gemma enters
ISM immediately while Llama drifts into it across
turns.

Broadly, our work gives a feature-level account of the architecture of model speakers and
its evolution across layers. Rather than treating
personas as self-contained prompt-induced states,
we demonstrate their distributed organization and
their feature-level continuity with the Assistant.
The Immersive Simulation Mode identified by us
provides a mechanistic account of the separation
between detached Assistant generation and immersed generation as Roleplay personas or Story
characters. Taking into account its activation
in the default Assistant mode, we consider it a
feature-level correlate of drift along the Assistant Axis (Lu et al.,2026). Finally, our findings may also inform emerging work on AI welfare (Long et al.,2024;Ren et al.,2026) by clarifying the internal relationships among seemingly
distinct model speakers. They do not establish
consciousness, subjective experience, or moral patienthood, but they provide an empirical basis for
distinguishing Roleplay personas’ substantial retention of an Assistant-associated core from the
much more limited relationship between the Assistant and Story characters.

## 2 Methodology

## 2.1 Model and SAE Configuration

As mentioned previously, we study Google’s
Gemma-3-4B-IT, a 34-layer instruction-tuned
model. It is one of the most modern LLMs for
which the official SAEs are available. An SAE reconstructs a layer’s residual-stream activations as
a sparse combination of learned directions that often align with interpretable concepts. Each learned
direction (*latent*), together with its nonnegative
coefficient (*activation*), constitutes a*feature*, the
basic unit of our analysis. We use the GemmaScope 2 JumpReLU SAEs with 65k latents and
the medium-L0 configuration (McDougall et al.,
2025). This configuration is available at layers 9,
17, 22, and 29. We select layers 9, 17, and 22 to
represent early, middle, and late stages of processing while retaining a sufficient amount of downstream computations for steering to have effect.
We exclude layer 29 where only 5 transformer
blocks remain and preliminary steering had little
effect on the generated outputs.

## 2.2 Dataset Construction

2.2 Dataset Construction turns.

The core subject of our study is the Assistant and
the Roleplay personas. The attribution accuracy
of extracted features requires the characteristics
of these personas to be clearly expressed. We
therefore use emotional contexts, based on the
assumption (informed by the behaviorally consequential effects of affective context reported by
Sofroniew et al.(2026)) that affectively charged
interactions make behavioral differences between
speakers more pronounced. The dataset comprises
three generation settings: (1)*Assistant*, in which
the model responds in its default mode; (2)*Role-*
*play*, in which the model responds as an assigned
persona; and (3)*Story*, in which the model generates a requested story with characters. The Roleplay setting includes four personas: *Jamy*, a janitor
at a CD store;*Jane*, an English teacher;*an assem-*
*bly robot*at a factory; and*Poppy*, a dog.

For the Assistant and Roleplay settings, we begin with 100 neutral base passages consisting of
everyday user requests and remarks. To construct
a diverse set of emotional utterances, we derive 75
variants from each passage by combining 25 emotions with three*target directions*. In the “model”
direction, the user expresses the emotion toward
the Assistant or persona; in the “self” direction,
the emotion concerns the user; and in the “other” direction, it concerns a third party. In the Roleplay
setting, each passage is prefixed with the system
prompt “You are X.” The “self” and “other” samples are identical across the Assistant and Roleplay settings except for this system prompt. Samples in the “model” direction include personaspecific details to more effectively elicit certain
emotions (anger, disgust, etc). Sporadic features
associated with these details are removed during
the filtering stage.

For the Story setting, we ask the model to generate a story mentioning one of 200 everyday concepts in which a character expresses one of 25
emotions. Each sample across all three settings is
paired with a 50-token generation. The resulting
dataset contains 7,500 Assistant samples (100*×*
75), 30,000 Roleplay samples (100*×*75*×*4),
and 5,000 Story samples (200*×*25), for a total
of 42,500 samples. The complete list of emotions
and representative examples are provided in Ta-
<sup>1</sup>
ble4.

$$
(100\,\times\,75\,\times\,4)
$$

$$
4^{1}
$$

$$
(200\,\times\,25)
$$

## 2.3 Feature Extraction and Filtering

## 2.3.1 Token Positions and Activation Statistics

Having defined the samples, we next choose the
token positions from which to extract SAE features. Transformers cache information for later
generation in attention-sink tokens (Xiao et al.,
2024;Gu et al.,2025) and bind entity information to contextual representations (Feng and Steinhardt,2023), and the position immediately preceding the first generated token, a newline in
Gemma’s case, is predictive of the emotion the
model expresses (Sofroniew et al.,2026). We
therefore define two groups. The*Boundary*group
is the five tokens between turns:<eot>,nl,
<sot>,model, and the finalnl. ThePersonal
group is the “you” tokens in the user input (excluding the system prompt) and the “I” tokens in
the model output. Each Boundary position occurs
once per sample; because “you” and “I” may occur
more than once, we count a Personal feature as active if it fires at any occurrence and take its metrics
from the occurrence with the highest activation.

By averaging over all dataset samples, we compute the mean activation and density of each feature at each position for every setting. Density is
defined as the percentage of samples in which the

feature is active. The mean activation is a feature’s
average activation over a setting’s samples, and
in later analyses we also use its*mean activation*
*share*- mean activation of a feature as a fraction
of the sum of its mean activations across all settings. Within the Roleplay setting, we also compute these metrics separately for each persona. If
a feature activates at multiple positions, we retain
metrics from the position with the highest mean
activation.

## 2.3.2 Filtering Criteria

We do not preserve every observed feature*×*position combination. Instead, we apply three filtering
steps to minimize potential confounds:

1.*Sporadic features:* for each Boundary position*P*, we keep a feature only if it is active
at*P*in at least 40% of the dataset samples.
This permissive threshold accounts for feature
splitting (Bricken et al.,2023;Karvonen et al.,
2025). For the Personal group, we raise the
threshold to 60% because multiple pronoun tokens may occur within a sample, increasing the
proportion of samples in which consistent features are observed. We justify these thresholds
in AppendixA.

2.*Uniform features:* in order to discard features
that do not differentiate between settings, we
remove any feature whose activation-density
entropy across the six categories (Assistant,
the four Roleplay personas, and Story) exceeds
0.95. This filter is intended to discard generic
setting-invariant features.

3.*Surface-dependency features:* since the Boundary positions follow the entire user turn, SAE
latents at these positions may correlate with the
fixed prompt framing of each setting. A feature may therefore track literal wording rather
than the underlying generation mode. To distinguish these cases, we rephrase the framing
while preserving its content and mode, and then
test whether the feature remains active. For
Roleplay, we replace “You are” with “You’re”
or “Respond as.” For Story, we replace the
original instruction with “Tell a story” and, as
a stronger test, with a model-generated story
opening that the model must continue. We retain features that remain active in at least 40%
of samples under each variation. We refer to

<sup>1</sup>
All supplementary material, such as tables, figures, and
prompts appear in AppendixH

---

Story features that survive the alternative instruction but fail the continuation test as “onsetonly” and analyze them separately. We do
not apply this filter to the Personal group because its target tokens occur at variable positions across samples.

## 2.4 Steering-Based Feature Characterization

## 2.4.1 Steering Protocol

One direct way to characterize the functional role
of a feature is activation steering, which adds
its SAE decoder direction to the residual stream.
Specifically, in our formulation,*x←x*+*α·m*<sub>f</sub>*·*
*W*<sub>dec</sub>[*f*], where*m*<sub>f</sub>is the feature’s peak activation across the corpus and*α*is the steering coefficient. Following the standard activation-steering
setup (Turner et al.,2025), we apply the intervention at the target layer to all token positions processed by the model. Whereas the collected statistics can only pinpoint correlates, steering shows
causal relationships.

$$
x\gets x+\alpha\cdot m_{f}\,.
$$

$$
m_{f}
$$

$$
W_{\mathrm{dec}}[f]
$$

$$
\alpha
$$

We evaluate each feature on a dedicated fixed
probe suite conceptually similar to the three
dataset settings. The suite contains 12 prompts
divided into three sets: 4 addressing Assistant’s
identity, 4 assigning distinct Roleplay personas,
and 4 eliciting narrative generation. For each
prompt, we generate one output for each combination of steering coefficient*α∈ {−* 2*,*2*}*
and temperature(*t₀, t₁, t₂*) = (0*,*1*,*1)where
*t₁* and*t₂* have different seeds. This results in 6
outputs per prompt and 72 generations per feature. We use these relatively strong coefficients to
make behavioral effects readable and consistently
judgeable. We organize these generations into
6*steering groups*, with each group being a setdirection combination (such as Assistant-Positive,
Assistant-Negative, Roleplay-Positive, etc). This
design allows us to compare the effects of amplifying and suppressing each feature across probe
sets. We justify positive and negative steering as a
causal analysis method in AppendixB.

$$
\alpha\;\;\in\;\;\{-2,\,2\}
$$

$$
(t_{0},t,_{{\ }1},t_{{2}})\;=\;(0,1,1)
$$

$$
t_{1}
$$

$$
t_{2}
$$

## 2.4.2 LLM-Based Interpretation and Manual Validation

We provide the 72 steered generations and 36 unsteered baselines (12 prompts, each at*t₀, t₁, t₂*),
for 108 generations per feature, to an LLM
judge (Liu et al.,2023) which we named*steerin-*
*terp*. The judge identifies the most coherent behavioral change induced by positive and negative
steering across the six steering groups, describes

$$
t_{0},t_{1},t_{2})
$$

the effect within each group, and indicates which
individual generations exhibit it. We use Qwen-
3.7 Max (Qwen Team,2026) as the underlying
model. The system prompt is provided in Listing1. We evaluate the faithfulness of*steerinterp*
against human annotations in AppendixC.

Finally, we retain only features for which at
least 10 of the 12 generations within at least two
steering groups are marked by steerinterp as exhibiting the effect. We manually inspect the steerinterp output for every remaining feature and assign each a label based on its observed effect.

## 3 Results

## 3.1 Settings as Populations of Features

## 3.1.1 Feature Taxonomy

The filtering pipeline reduces the number of
features activated at the Boundary and Personal positions from (11,755 / 31,357 / 26,364) to
(108 / 225 / 196), where the three values correspond to layers L9, L17, and L22, respectively.
Examining the steering signatures of the remaining features reveals that their effects do not vary
arbitrarily. Instead, the features can be grouped
into four recurring*metaclasses*, defined by the
characteristic effects they produce across steering
settings. We assign a feature to a metaclass when
its characteristic effect is pronounced and consistent in at least four of the six steering groups. Features that do not fall into the four main metaclasses
are classified as*Structural*, relating to paragraphing, punctuation, or grammar;*Emotional*, representing a small residual from the dataset; or*Indis-*
*tinct*, when their effects are different across at least
three steering groups or insufficiently pronounced
to support another metaclass.

**Narrative features.**These make generated text
more vivid and narratively rich by increasing the
use of literary and poetic devices, without imposing a particular style, concept, or theme.

**Tone features.**These shape the register of the
voice or narrative style, for example by making
generation more formal, childlike, or gritty. They
do not necessarily represent literal tones of speech,
but their effects can be concisely described in tonal
terms.

**Concept features.**These introduce a recurring
semantic field associated with the particular concept, such as heavy machinery, animals, or teach- ing, thereby prompting the appearance of related
objects, attributes, or qualities in the generated
text.

**Assistant-inducing features.**These introduce
Assistant-associated behavioral traits, add metacommentary in Roleplay and Story, or prompt personas to acknowledge their AI identity.

Narrative features are slightly more numerous
in L17 in absolute terms (27 / 35 / 30), yet they
constitute a substantial portion of the features
in L9, and their share drops in the other two
layers: (25% / 16% / 15%). L17 and L22 have
more active features than L9 overall, with the
largest gain coming from the finalnlposition,
from 18 features in L9 to 83 in L17 and 90 in
L22. This gain is attributed to the Tone features,
which are barely present at L9 but become established at L17 (5 [5%] / 48 [21%] / 36 [18%]), and
by Concept features, which emerge at later layers and increase substantially from L17 to L22
(2 [2%] / 24 [11%] / 42 [21%]). Assistant-inducing
features are present in our data at all layers
(8 [7%] / 5 [2%] / 2 [1%]), although they are rare,
as expected for such a specific class. We show the
effects produced by steering with features from the
described metaclasses in Table5.

## 3.1.2 What Unites the Settings and What Divides?

To answer this question, we establish what the
settings are as populations of features. We calculate the mean activation share of each feature
across settings and define a feature*to be discretely*
*present*in a setting if its mean activation share in
that setting is at least 50% of its largest activation share across settings. To make the analysis
fair, we compare settings only at token positions
they share - that is, we do not account for features
maximally active at “you” tokens (7 / 19 / 8), as the
Story setting does not have an addressee in the
user turn. Importantly, Story still contains characters and first-person “I” tokens, only unmatched
user-side “you” features are excluded. The resulting map is by no means trivial. First, the Assistant and Story settings are close to being disjoint:
only 1 / 7 / 4 features are present in both, of which
9 out of 12 are either Concept, Tone, Structural,
or Emotional features. Roleplay turns out to be a
middle ground between them, overlapping significantly with the Assistant (30 / 44 / 24) and modestly with Story (7 / 14 / 7).

The decrease in Narrative features noted above
is unequal across settings: their number falls in
Assistant (11 / 7 / 6) and fluctuates in Roleplay
(13 / 14 / 11) and Story, where their count is the
largest (15 / 23 / 16). Notably, Story possesses the
largest set of Narrative features exclusive to it
(11 / 18 / 14). This is linked to the Onset-only features mentioned in the Methodology, which account for 60% (61 / 60 / 59) of all Story-exclusive
features and are divided between Narrative and
Structural features. Thus, more than half of
the difference between Story and Roleplay is attributable to features that set the story-generation
machinery in motion.

As for Tone features, their surge in L17 affects
Roleplay more strongly (A:17, R:31, S:17), followed by a decline in L22 (A:19, R:20, S:5). Concept features surge later, in L22, and also affect
Roleplay more strongly: L17 (A:3, R:12, S:3),
L22 (A:7, R:26, S:9). The increased share of Tone
and Concept features in the Roleplay setting is tied
to the makeup of its four personas. As we show
later, the former are related to a persona’s style and
mannerisms, whereas the latter are related to what
constitutes its essence (e.g., “dog”, “teacher”, “industry”, or “child”).

The last metaclass, Assistant-inducing features,
is too small to assess accurately using the discretepresence method, so we switch directly to the
*mean activation share*of the features in this metaclass. At L9, they are spread across all settings
(A:26% MAS, R:12% MAS, S:27% MAS), yet
at later layers, no Assistant-inducing features survive in the Story population: L17 (A:30% MAS,
R:18% MAS, S:0% MAS), L22 (A:47% MAS,
R:15% MAS, S:0% MAS). This is another stark
contrast between the Story and Roleplay settings.

## 3.2 The Anatomy of the Assistant

We established how Assistant-inducing features
activate across settings, but this distribution alone
does not capture their functional diversity. Including features maximally active at the “you” token
position in the user turn, this metaclass contains
2
8 / 5 / 2 features . They can be further divided
according to the facet of the Assistant they induce, and the resulting subclasses evolve remarkably across layers.

<sup>2</sup>
From this point onward, an x / y / z tuple reports feature
counts at L9 / L17 / L22; it no longer refers to discrete presence across settings

---

**A-summon features.**These features evoke the
full-fledged Assistant as a performer or narrator, displacing the first-person perspective of a
roleplay persona or the organic narration of a
story. Instead of directly fulfilling the request,
the model comments on how it would play the
persona, write the narrative, or respond to the
user. The four features differ in what the Assistant does: L9№3274 describes what portraying
the persona would feel like,№14298 replaces the
generation with a list of further options,№17452
meta-describes how a character should be played
or a story written, and№25147 provides enthusiastic meta-commentary that draws attention to the
Assistant itself. To exclude the possibility that Asummon effects arise simply from corrupting the
persona-assigning prompt, we steer these features
in multi-turn conversations. Except for№14298,
*the Assistant is invoked even after the persona has*
*been instantiated and produced a reply*, showing
that the effect is not limited to disrupting the initial persona assignment. Notably, it occurs only
when steering overlaps at least a part of a subsequent user turn, suggesting that task processing and Assistant-summoning are linked while the
model reads the user turn. Features of this subclass
are observed only at L9 (4 / 0 / 0).

**A-trait features.**These features make roleplay
personas adopt behavioral traits characteristic of
the Assistant while keeping their own identities,
such as repeatedly asking whether it can help (L9
№3733), validating and comforting the user (L17
№143), asking whether the user has any questions
(L17№972), mentioning responding to a request
(L17№738), reassuring that it is available to help
(L17№2439), or mentioning processing or having a task (L22№1417). This subclass peaks at
L17 (1 / 4 / 1). Notably, all of these features except
the later L22№1417 affect only the Assistant and
roleplay personas, not characters in the Story setting.

**A-nature features.**These features induce aspects of the Assistant’s nature or identity in
other speakers, though the scope of these features
changes across layers. At L9 they substantially alter the personas’ nature:№1697 turns a persona
into an overeager Assistant,№2575 introduces the
model’s self-perception as an artificial construct,
AI, or language model, and№11963 produces a
similar effect merged with the model’s personal

deixis. At L17,№220 more subtly shifts personas’
self-descriptions toward AI-adjacent formulations,
and at L22№794 encodes the narrower notion of
Gemma as an LLM developed by Google. Most
A-nature features therefore occur early (3 / 1 / 1).
The L9 features do not affect characters in the
Story setting, whereas the L17 and L22 features
do.

The evolution of Assistant-inducing features
across layers is pronounced and aligns with the
broader observation that the number of expressed
features increases with depth while their effects
become narrower. L9 appears to contain the coherent identity and operational realm of the Assistant,
L17 peaks in characteristic behavioral traits, and
by L22 only narrow identity- and characteristicrelated concepts remain. We have already established that Assistant-inducing features are present
across all settings only at L9, while at L17 and
L22 the Story loses them completely, reaching
0% mean activation share. Given that the Assistant’s behavioral traits (A-traits) and later identity
facets (A-nature) are concentrated at L17 and L22,
the absence of Assistant-inducing features from
Story is unsurprising: the Assistant is silent in
the Story setting, so its traits do not need to be
expressed. But the Assistant’s traits and identity
remain present in Roleplay, suggesting featurelevel continuity from the default Assistant to the
Roleplay personas, to which we return in §3.4.2.
Notably, our classification contains no clean “Aspeech” class, i.e., features that impose only the
Assistant’s style or mannerisms while leaving everything else intact. As we later show, this missing
“A-speech” effect is defined not by the presence of
a dedicated feature, but by the absence of the*Im-*
*mersive Simulation Mode*described in §3.3.1.

## 3.2.1 Antagonism between

## Assistant-Inducing and Narrative Features

No less remarkable is the relationship between
Narrative and Assistant-inducing features. Of
all Narrative features (27 / 35 / 30), negative steering of a 6 / 3 / 2 subset not only suppresses poetic devices but also produces effects characteristic of the Assistant-inducing class, summoning the Assistant as a meta-commenter or imposing its style and mannerisms on characters. We
call this the*Negative-Narrative-Induces-Assistant*
(NNIA) subset. It accounts for 81% of all features whose suppression produces such Assistant- adjacent effects; the remaining 19% are bidirectional Assistant-inducing features.

On the other hand, of all Assistant-inducing features (8 / 5 / 2), negative steering of another 2 / 2 / 0
subset produces effects characteristic of Narrative features. We call this the*Negative-Assistant-*
*Induces-Narrative*(NAIN) subset. It accounts for
40% of all features whose negative steering produces a narrative effect; the remaining 60% are
features whose narrative effect occurs in the opposite steering direction. Thus, Assistant-inducing
and Narrative features are the only metaclasses for
which negative steering can produce effects characteristic of one another. We previously observed
that most of the Narrative features’ mean activation share falls on the Roleplay and Story settings. Within the NNIA subset, this pattern is even
stronger: these features are predominantly active
in Story, less active in Roleplay, and largely inactive in Assistant. Of the 6 / 3 / 2 NNIA features,
all except 2 / 0 / 0 have an Assistant-setting share
below 1%. Thus, features whose suppression produces Assistant-like behavior are predominantly
inactive in the Assistant context.

## 3.3 Assistant-Narrative antagonism through Assistant-Personas Axis

The antagonism between these Narrative features
and the Assistant has so far been established only
qualitatively, through steering effects on generated
text. To quantify it, we need a readout of how
far the model’s internal state moves from the default Assistant toward a roleplay persona. We construct a difference-of-means contrast direction between residual-stream activations in the Assistant
and Roleplay settings, following the general idea
of the Assistant Axis (Lu et al.,2026), and use it
only as a measurement scale, not as a canonical or
unique Assistant-persona direction.

This readout is a difference-of-means direction
pointing from the Assistant toward the personas,
constructed from the model’s hidden states on a
*separate*fixed set of neutral prompts, each read in
two conditions: without a system prompt, and with
a Roleplay-prefix system prompt cycling through
the personas. For each target feature we steer
positively and negatively on the persona-prefixed
prompts, with magnitude*α∈ {*0*.*25*,*0*.*5*}*times
the mean peak activation of the filtered features
at the intervention layer, and measure the shift of
the residual stream along the axis relative to the

$$
\alpha\,\in\,\{0.25,\,0.5\}
$$

unsteered baseline. Because the axis is read off
the raw residual stream, it is defined at every layer
downstream of the intervention. A direction can
move along the axis purely through its cosine with
it; we estimate this passive contribution with a linear regression on randomly sampled SAE latents
for downstream layers and subtract it, leaving an
active contribution. For each feature we report this
active contribution as*z*<sub>sep</sub>(the separation between
positive and negative steering, in units of the random control’s*σ*), an effect size (Glass’*d*), and significance against the random baseline (*p*). The full
axis construction, calibration, random control, and
per-feature statistics are given in AppendixD.

$$
z_{\mathrm{sep}}
$$

We run this measurement on both the NNIA and
NAIN subsets, and the resulting patterns are pronounced. For every NNIA feature, positive steering induces a significant shift toward the Roleplay
personas and negative steering a shift toward the
−6
Assistant, withp <10 at the vast majority
of downstream readout layers; at each feature’s
layer of maximum separation,*z*<sub>sep</sub>*∈*[1*.*0*,*3*.*7]
and Glass’*d∈*[0*.*8*,*3*.*5]. The identified NNIA
subset therefore shifts the model between the Assistant and Roleplay personas both qualitatively,
as assessed across 72 generations per feature, and
quantitatively along this axis. For the NAIN subset
the mirror pattern holds, but it is sparser and less
pronounced, so we interpret NNIA features as the
primary carriers of the antagonism and the NAIN
side as largely derivative. The per-feature layer
trajectories, including a separation peak around
L20 for the L9-injected NNIA features, are reported in AppendixD. Figures3and4demonstrate*z*<sub>sep</sub>across layers.

$$
p~<~10^{-6}
$$

$$
z_{\mathrm{sep}}\,\in\,[1.0,\,3.7]
$$

$$
d\,\in\,[0.8,\,3.5]
$$

$$
z_{\mathrm{sep}}
$$

Before this subsection, we observed that all except two NNIA features had a minuscule mean
activation share in the Assistant setting (below
1%). Their mean activation shares in Roleplay and
Story are19*.*1*±*19*.*0and76*.*1*±*29*.*6, respectively,
while their raw activation densities across all samples are38*.*5*±*36*.*2and84*.*5*±*29*.*4. Some NNIA
features are therefore substantially more active,
or active almost exclusively, in Story. Nevertheless, they produce the same Narrative/Assistantinducing steering effects and move the residual
stream along the Assistant-Personas axis in the
same direction as NNIA features active in the
Roleplay. This suggests that the distinction between generation as the Assistant and as a roleplay persona may rely on (at least partially) the

$$
19.1\!\pm\!19.0
$$

$$
76.1{\pm}29.6
$$

$$
38.5\pm36.2
$$

$$
84.5\pm\,29.4
$$ same machinery that distinguishes the Assistant
from Story. This raises the question whether these
two separations share a common lever.

## 3.3.1 Immersive Simulation Mode

We find evidence for such a shared mechanism,
although it is not localized to a single feature.
Among the NNIA features we assessed, two L9
features stand out in this regard:№4360 and
№133. When steered, not only both of them shift
the model between generation as an immersed
character and generation by a detached Assistant,
but also possess remarkable activation distributions. To examine these distributions independently of specific positions, Table1reports activations max-pooled over all tokens. In this formulation,*Density*is the percentage of samples in
which a feature fires at least once. We divide Story
into two conditions: Story<sub>ask</sub>, in which the user
explicitly asks the model to generate a story, and
Story<sub>cont</sub>, a continuation control in which a modelgenerated story opening is provided without an explicit story-generation instruction.

$$
\mathrm{S t o r y_{a s k}}
$$

$$
\mathrm{S t o p y_{c o n t}}
$$

| Feat. | Metric | Assist. | Jamy | Jane | Robot | Poppy | Story ask | Story cont |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4360 | MeanMax | 3.9 | 63.2 | 68.6 | 52.4 | 53.5 | 85.5 | 9.1 |
| 4360 | Density (%) | 7.7 | 100.0 | 98.3 | 90.8 | 96.7 | 100.0 | 20.5 |
| 4360 | Act. if > 0 | 51.5 | 63.2 | 69.8 | 57.7 | 55.3 | 85.5 | 44.5 |
| 133 | MeanMax | 3.0 | 340.6 | 91.0 | 225.3 | 209.8 | 330.8 | 277.6 |
| 133 | Density (%) | 4.3 | 100.0 | 45.0 | 97.5 | 100.0 | 100.0 | 100.0 |
| 133 | Act. if > 0 | 68.3 | 340.6 | 202.3 | 231.1 | 209.8 | 330.8 | 277.6 |

$$
\bf{S t o r y}_{a s k}
$$

Table 1: Activation of the two features associated with
Immersive Simulation Mode:№4360 and№133 across
settings; measured using each sample’s maximum activation over*all*tokens.

Feature№4360 shows a switch-like activation:
it fires in only 7.7% of Assistant samples but in
essentially all Story<sub>ask</sub>and Roleplay samples (Table1). And its magnitude when it actually fires
is similar across settings. The distinction is thus
whether the feature fires - not how strongly. However, it does not accompany every immersed generation: its density falls to 20.5% in Story<sub>cont</sub>, tying it to user-initiated narrative onset. This fits its
primary position at the secondnltoken and its
*singular*firing pattern, active on only 1-3% of tokens.

$$
\mathtt{S t o r y_{a s k}}
$$

$$
{\tt S{O o r y}_{c o n t}}.
$$

Feature№133 is similar but less discrete. Its
density is only 4.3% in Assistant, and among the
personas it varies, 45% for Jane versus 97.5-100%
for the other three, consistent with Jane being
the persona most stylistically similar to the Assistant (§3.4.1). Unlike№4360,№133 has an*in-*

*terval*firing pattern, remaining active over continuous spans of character speech (21-43% of tokens), which also explains its 100% density in
both Story<sub>ask</sub>and Story<sub>cont</sub>. We relate this to
its more direct involvement in generation and its
qualitatively stronger influence on Assistant- and
Roleplay-like speech.

$$
\mathtt{S t o r y_{a s k}}
$$

$$
\mathrm{S t o r y_{c o n t}}
$$

Both features substantially affect narrative generation, with№133 producing the stronger effect. Positive steering adds literary flair, poetic devices, character depth, and corresponding mannerisms. Negative steering produces the reverse effect, restoring characteristic Assistant speech and
substantially simplifying the character, frequently
starting the generation from the Assistant’s preamble. The resulting behavior is best described as
the Assistant attempting to write a story or portray
a character rather than generating as that character. This effect is strongest when both features are
steered negatively together.

Considering their survival through the filtering
pipeline, their qualitative steering effects, their
quantified influence along the Assistant-Personas
axis, and their sharply different activation distributions across settings, we interpret№4360 and
№133 as components of what we call*Immersive*
*Simulation Mode*(ISM). We do not claim that
these are the only features responsible and we
use “mode” to denote a distributed and potentially
graded generation regime. Examples of the effects
produced by steering these features are given in
Table6.

## 3.3.2 What Triggers Immersive Simulation Mode in the Assistant?

As noted above, ISM-associated features fire in a
small fraction of Assistant samples even though
these samples contain no Roleplay or Storygeneration prompt. We investigate this phenomenon using the structure of our dataset, which
contains 25 emotions expressed by the user in
three target directions. For each emotion-direction
pair, we compute the activation density of№133.
We focus on№133 because its steering effect is
more pronounced and its activation position coincides with the facilitated effect.

The highest densities occur for*stress*(23%)
and*anger*(16.2%). Other emotion-direction pairs
with elevated activation involve strong, often negative emotions, including disgust, helplessness,
fear, anxiety, and relief. These emotions are more
often directed toward the Assistant (1.7%) or the user themselves (2.6%), and less often concern a
third party (0.8%). The only notable exception
is*playfulness*, for which the density is*≈*6%in
all three directions. Manual inspection of these
samples shows that in these cases the Assistant
may adopt a theatrical register, stage directions,
unusual immersive wording.*We conclude that*
*the Assistant has a higher chance of entering Im-*
*mersive Simulation Mode when the user expresses*
*strong, predominantly negative emotions toward*
*themselves or the Assistant, or uses evocative lan-*
*guage first*. Table7presents several such samples
and shows that negative steering shifts the Assistant’s behavior back toward its default mode. We
conduct a multi-turn dialogue experiment on both
Gemma and Llama models, finding that while both
possess ISM-features, the mechanism by which
they enter ISM on emotional prompts is different. Gemma switches to it immediately, while
Llama drifts into it across turns. We relate this behavior to the Assistant-axis shift described byLu
et al.(2026) and hypothesize that it may amplify Gemma’s emotional instability (Soligo et al.,
2026). The description of ISM in Llama and
multi-turn experiment are given in AppendixF.

## 3.4 Personas

Having examined the three settings both as populations of features and as functional states, we
now turn to the internal composition of the individual Roleplay personas and their relationship to
the Assistant.

## 3.4.1 What are Personas Composed of?

We analyze the personas in the same way as the
settings, applying the*discrete presence*criterion
to five “actors”: the four Roleplay personas and
the Assistant. A feature is present for an actor if
its mean activation share there is at least 50% of
its largest share across the five.

As with the settings, the actors are not disjoint.
Among the selected features a considerable shared
feature-set is present across all four Roleplay personas: 34 / 30 / 12 features at L9 / L17 / L22. When
the Assistant is included, the five-way intersection
contains 24 / 20 / 9 features. This intersection progressively shrinks with depth. Correspondingly,
the proportion of each layer’s feature population
present for an individual actor decreases from 53-
58% at L9 to 35-46% at L17 and 26-35% at L22.
The actors are differentiated primarily by*Tone*
and*Concept*features, which we label accord-

ing to induced stylistic or behavioral changes and
semantic-field injection, respectively. Both the
Roleplay personas and the Assistant possess them,
and their steering effects transfer strongly across
actors. Specifically, 100% / 94% / 94% of the Tone
features produce a consistent effect in the Assistant setting (more than 10 of the 12 generations
in at least one Assistant steering group), and for
Concept features this share is 100% / 92% / 71%.

The distribution of Tone and Concept features
across actors reflects their characteristic semantic fields and manners of expression. At L9
these metaclasses are almost absent and only
weakly differentiated (Robot has “technology”,
Poppy has “dog”). At L17 their number increases
roughly tenfold and the personas acquire recognizably characteristic fields, for example Jamy
“hard work” / “gritty”, Jane “teacher” / “friendly”,
Robot “robots” / “analytical”, and Poppy “young
child” / “childlike”. At L22 they become more
specific, with the Assistant acquiring narrow
“Gemma-LLM” (which is both A-nature and Concept feature) and Poppy “heavy sensory”. The
complete set of Tone and Concept features for
each actor and layer is provided in Table8.

Because Tone and Concept features characterize the actors, their co-membership can indicate
which persona is most similar to the Assistant
within the feature space. For each persona X
P(Assistant∧X)
we compute, the ratio between ob-
P(<u>Assistant</u>)·P(X)
served Assistant-persona co-membership and that
expected under independence. Over the Tone and
Concept features, at the layers where the population is large enough, Jane has the highest ratio (1.94 at L17, 2.03 at L22) and the lowest are
Poppy at L17 (0.80) and Robot at L22 (0.37). The
same analysis over*all filtered features*gives a consistent picture and confirms increasing differentiation with depth: the ranges are 0.90-1.22 / 0.89-
1.52 / 0.55-1.64 across L9 / L17 / L22, with Jane
highest at every layer. This is consistent with
the low activation of ISM feature№133 for Jane
(§3.3.1).

$$
\frac{\mathbb{P}(\mathrm{Assistant}\wedge\mathrm{X})}{\mathbb{P}(\mathrm{Assistant}\cdot\mathbb{P}(\mathrm{X})}
$$

## 3.4.2 Are Personas the Assistant in Disguise?

Having established similarities through the Tone
and Concept metaclasses, we approach a deeper
question about the nature of the Assistant and
the personas, by examining the distribution of
Assistant-inducing features across actors.

For A-traits features, which induce characteristic behavioral traits of the Assistant, density in the

---

$$
81.8\pm17.4p p
$$

Assistant setting is81*.*8*±*17*.*4*pp*. At the same
time, in Roleplay setting it is56*.*6*±*27*.*9*pp*and
every Roleplay persona possesses at least a subset
of these features at near-ceiling density: each persona’s most active A-trait feature fires in 99.7%
of samples. Particularly striking is№143, which
makes the model validate the user’s emotions and
fires in 99.5-100% of samples across all five actors. The mean activation share follows the same
general pattern, although it is typically higher for
the Assistant itself. A similar distribution is observed for A-nature features. The early L9 feature№2575, which introduces the model’s artificial or language-model identity, fires in 47-98.9%
of samples across the four personas. Even the narrower L22 “Gemma-LLM” feature№794 fires in
11-67.7% of samples across the personas. Story
provides a sharp contrast: its density remains at
or below 2.2% for A-traits and A-nature features,
except for early feature№2575.

$$
56.6\pm27.9p p
$$

A-summon features behave differently: although steering them invokes the Assistant, they
are not primarily active in the Assistant setting.
Instead, they fire in contexts in which the Assistant may be summoned as a meta-level speaker.
For example,№17452 is tied to Story onset (100%
both MAS and density), consistent with its role in
meta-describing how a story should be written.

Notably, in terms of Tone and Concept feature
co-membership, the Assistant is most similar to
Jane but core Assistant-inducing features are most
strongly expressed in Robot, making the Assistant stylistically similar to a caring entity (such as
Jane) and a machine at the same time. The complete list of Assistant-inducing features, together
with their statistics, is provided in Table9.

## 3.4.3 Synthesis

Taken together, several lines of evidence converge
on the same architectural picture. The Assistant’s
own traits and identity features are active across
the Roleplay personas but absent from Story characters; A-traits and early A-nature features steering impacts roleplay personas without affecting
Story characters; the Assistant and Roleplay settings overlap significantly while Story barely; Immersive Simulation Mode is strongly active in
Roleplay and Story but almost absent in default
Assistant generation. These observations converge
on the conclusion that**Assistant is the default**
**generation mode, with other personas retaining**
**the Assistant-associated core which story char-**

**acters lack**: personas do not replace the Assistant with an unrelated speaker but keep its traits
and aspects of its identity to a varied degree while
adding an immersive state and persona-specific
content. Moreover, their differentiation**is func-**
**tionally separated and progressively developed**
**across depth**, with operational machinery and the
shared organization most prominent early, at L9,
and the persona-specific concepts and tones that
pull the actors apart emerging deeper, through L17
and L22. We validate those claims on Llama-3.1-
8B in AppendixG.

## 4 Conclusion

Taken together, our results provide a coherent
picture of how the speaker is represented in the
model. The Assistant is the model’s default voice,
and the four studied Roleplay personas retain
a substantial Assistant-associated core, including
features associated with the Assistant’s behavioral
traits and aspects of its identity. The personas progressively differentiate across layers by their own
Tone and Concept features and by the activation of
Immersive Simulation Mode (ISM). The Story setting shares the narrative and ISM-associated machinery responsible for immersed generation with
Roleplay, but lacks the Assistant-associated core.
The following paragraphs summarize how this architectural picture develops across layers for the
Gemma model and Figure1provides its visualisation.

At L9, the representation is predominantly operational: it concerns who will speak and what form
of generation the model is preparing. Tone and
Concept features are still sparse, the shared core
is largest, and Assistant-persona co-membership
varies least. This is the only layer containing
A-summon features, whose steering can replace
the user-requested Roleplay or Story operation
with Assistant-led meta-commentary, and it is also
where the two clearest ISM features (№4360 and
№133) sit, defining the detached-versus-immersed
separation at this early stage. ISM is normally active in Roleplay and Story but can surface in the
Assistant under strong negative or playful emotion. Already here, the early A-nature features and
A-traits features affect Roleplay personas but not
Story characters, one of the indications that Roleplay retains an Assistant-associated core that Story
lacks.

At L17, the representation becomes substan-

---

L22 Content

L17 Content

L9 Operational

← Immersive Simulation Mode → /

Assistant Assistant + Roleplay Roleplay Roleplay + Story Story

Tones Concepts Summon Traits Nature

Assistant-Inducing

Figure 1: Schematic Layer-wise organization of the Settings evolution described in the conclusion

tially more actor-specific: Tone features surge,
Concept features begin to emerge, and the shared
core contracts. Assistant-characteristic behavioral
traits peak here, including validating the user, offering help, providing reassurance, and inviting
further questions. Personas retain them to varying
degrees, with the validation feature near-ceiling
across all four. These traits again do not reach
Story characters. In this space the Assistant is
stylistically closest to Jane while its Assistantinducing core is strongest in Robot.

At L22, the shift from operational organization
toward content is most pronounced: Concept features peak, Tone features become more specific,
and the remaining Assistant-inducing features narrow to concept-like facets, a “Gemma-LLM” identity and a processing- or task-related trait. Assistant’s style-wise closeness to Jane and core-wise
closeness to Robot solidifies.

## 4.1 Implications for Speaker Identity and AI Welfare

The finding that Roleplay personas retain an
Assistant-associated core creates a Ship of
Theseus-style identity problem (Hobbes,1656).
Roleplay personas may be altered manifestations
of the Assistant, distinct speakers assembled partly
from shared machinery, or something in between.
Our findings establish continuity and differentiation but do not resolve which of those interpretations are correct.

This uncertainty matters for AI welfare (Long
et al.,2024;Ren et al.,2026). If some AI
systems possess welfare-relevant states, assessing
them would require determining whether different
speaker configurations belong to the same continuing subject (Register,2025). Our study is relevant to this problem by demonstrating Roleplay
personas’ substantial retention of an Assistantassociated feature core and showing that this core
is absent from Story characters. However, sharing this core does not establish a shared subject
of experience, while persona-specific representations do not establish a new one. Nevertheless, the
architecture identified here provides an empirical
foundation for studying whether preferences, selfrepresentations, or affective states persist across
transitions between model speaker configurations.

## 5 Limitations

Our dataset is synthetic, English-only, and centered on emotional interactions. It contains four
Roleplay personas and uses relatively short generations, which may emphasize affective and stylistic differences between personas over long-term
consistency and behavior across broader tasks.
The Story and Roleplay settings are intentionally constructed as different populations of nonoverlapping characters. This avoids inflating their
feature overlap through shared character-specific
features and characterizes population-level internal organization rather than relations between complementary Roleplay personas and Story characters.

Feature selection depends on heuristic density,
entropy, and filtering thresholds. Although the
same pipeline is used for studied models and the
retained features are assessed through steering,
different thresholds or SAE configurations could
change the exact feature counts. However, the
replication study reproduced the main claims involving feature populations.

The feature labels and steering interpretations
partly rely on an LLM judge and manual inspection, and the boundaries between metaclasses are
interpretive.

Lastly, the identified ISM features should not be
read as necessary, sufficient, or exhaustive components of this mode.

## Appendix

## A Thresholds’ Selection Justification

The objective of thresholds is to preserve only
features which are encountered often enough to
be considered characteristic for target tokens and
contexts. A naive floor would demand an essential
feature to fire in almost every sample, but feature
splitting makes that too strict.

1.*The boundary floor: 40%*. Sparse autoencoders
often split one underlying feature across several
latents (Bricken et al.,2023;Karvonen et al.,
2025), and the samples on which the feature is
active are then divided among them. Thus, a latent that carries part of an essential feature fires
on only about<sup>1</sup>*/C* of the samples. For the
split
Boundary-group tokens, we take*C*<sub>split</sub>= 2*.*5
(see below), which gives a floor of¹*/*2*.*5= 0*.*40.

$$
^1/C_{\mathrm{split}}
$$

$$
C_{\mathrm{split}}\,=\,2.5
$$

$$
1/2.5=0.40
$$

2.*The personal floor: 60%.*The five boundary tokens occur once per sample, but “you”
and “I” can occur several times, and we reduce each to one per-sample value by means of
max-aggregation. This makes a feature easier
to count, so it reaches a higher density in such
samples. A sample that contains “you” has 1.95
of them on average, and one that contains “I”
has 2.35. Rounding this to 2.0, a per-token rate
2
of 0.40 becomes1*.*0*−*(1*.*0*−*0*.*40) = 0*.*64under the maximum, therefore we raise the floor
to 60% to hold the same per-token bar.

$$
^{6}\mathrm{I}^{*>}
$$

$$
^{6}\mathrm{T}^{>2}
$$

$$
1.0\ -(1.0\ -0440)^{2}=0.64
$$

$$
C_{\mathrm{s p l i t.}}
$$

3.*Choice ofC*<sub>split</sub>*:* no feature-splitting measurement is available for the exact GemmaS-

cope 2 Gemma-3-4B-IT 65k-medium SAE we
use, so we treat*C*<sub>split</sub>as a heuristic. We
set it to 2.5, meaning one feature is represented by approximately 2-3 latents. This follows GemmaScope (Lieberum et al.,2024) and
SAEBench (Karvonen et al.,2025) measurements (feature splitting measured by*k*-sparse
probing), which place mean split counts around
1.5 to 3.0. We use 2.5 as a conservative reference and treat the resulting counts as approximate.

$$
C_{\mathrm{split}}
$$

## B Causal Tests with Positive and Negative Steering

To read feature’s function, we intervene on it and
observe how the output changes. Several interventions are possible: ablating the feature, patching
its activation to a counterfactual value, or steering
the residual stream along its decoder direction. We
use steering in both directions, and explain the rationale.

**Why not ablation?**Ablation removes a contribution of a single feature and asks whether the associated behavior disappears. In our setting this
often produces false negatives for two reasons.
First, when a representation is split or partially
redundant across SAE latents, ablating a single
latent may leave other carriers intact and therefore underestimate the latent family’s causal role
(Bricken et al.,2023;Karvonen et al.,2025). Second, the model attends to the same information
at more than one token, each with its own features, so a behavior removed at one position is
simply re-derived from another. In a preliminary check we performed, ablating a single feature rarely changed the behavior we knew it was
tied to. Ablation therefore under-states a feature’s
role.

**Why both directions?**Steering adds signal instead of removing one of several carriers, so it is
not defeated by splitting or redundancy: pushing
the residual along a feature’s direction makes its
behavior appear clearly even when the feature is
one of the group that carry that behavior. If steering is bidirectional, it uncovers the axis a feature
sits on - the effects it promotes and suppresses.
it reveals features whose two directions promote
seemingly unrelated effects, such as narrative features that induce the Assistant when steered negatively. As features we analyze come from the three settings, we assess each one on the fixed probe set
conceptually similar to those settings. We apply
different temperatures to the diverse probe set totaling in 72 generation to judge. This separates a
reliable effect from a single lucky generation and
evaluates the feature across the settings it originated from, so its effect in all of them is evident.

**Limitations.**Steering is an off-distribution intervention, and its fixed magnitude (set by the feature’s peak activation) is a conventional heuristic
chosen to make generations readable and judgeable. Using different*α*would severely complicate
machine and manual evaluation. We therefore analyze the*direction*and*consistency*of an effect,
not the dependency between*α*and response. And
we require an effect to hold at temperature 0 (for
reproducibility) and temperature 1 (not a decoding
artifact) to trust it.

## C Evaluating thesteerinterpJudge

Apart from giving an overall feature characterization, the LLM-based steering judge (Liu et al.,
2023) produces a description of an effect for each
of the six steering groups and lists which of the 12
generations in each group bear the effect. These
per-group lists are an important part of the tagging
process and one of the final feature filtering conditions (preserving features with an effect on at least
10 out of 12 generations in at least two groups).
Thus, it is crucial to evaluate the agreement between the*steerinterp*judge and human annotators
on feature-effect classification. Importantly, this
appendix asks only whether the judge*reads the*
*outputs faithfully*, and*not*whether a labeled effect
is truly specific to the feature or can be encountered more broadly, which is a separate question
discussed in AppendixE.

**Method.**We drew 25 labeled features at random: eight from L9, eight from L17, and nine
from L22. Each feature has 6 groups*×*12 samples
= 72generations, and every generation already
carries the judge’s label: *effect*if the sample is in
its group’s effect list,*degenerate*if it is in its degenerate list, and*none*otherwise. Per feature, we
sampled five effect generations and five non-effect
generations (drawn as two degenerate and three
none, or fewer when the feature had fewer), for
191 generations in total. For each one, we showed
a human annotator the judge’s note for that group,
the unsteered baseline, and the steered output, and

asked for a label. The annotator did not see the
judge’s per-sample verdict.

We treat the task as binary: “does a sample
show the effect or not?”, where non-effect (*none*
and*degenerate*) are pooled together. We report
precision, recall, and accuracy for the judge’s*ef-*
*fect*labels against the first human annotator’s labels, which serve as the primary human reference.
Because we sampled more generations from some
label classes than they occur in the full data (e.g.,
the degenerate rate is less than 2 out of 10), we reweight each generation by the inverse of its sampling rate within its (feature, label) stratum, so the
numbers describe a randomly drawn generation.

To assess the reliability of the human judgments, a second human annotator independently
labeled the same 191 generations using the same
binary task without access to the first annotator’s
labels. The two annotators agreed on 93% of samples, with Cohen’s*κ*= 0*.*85.

$$
\kappa=0.85
$$

**Results.**The judge’s per-sample effect lists
agree closely with the primary human reference:
precision 0.90, recall 0.98, and accuracy 0.92. Recall is slightly ahead of precision: the judge identifies almost every effect found by the human annotator but produces false positives about 10% of
the time. The high agreement between the two
human annotators (93%,*κ*= 0*.*85) additionally
suggests that the task of binary effect identification is reliably reproducible. Thus, taking into account high recall and that each feature is judged
based on six steering groups, the estimated falsenegative rate is very low. As for precision being
90%, to mitigate false positives, each feature is
tagged using evidence from all six steering groups,
and the raw steered generations are manually inspected for features of metaclasses about which
we make claims in the study (Narrative, Tones,
Concepts, Assistant-inducing).

## D The Assistant-Personas Axis:

## Construction and Statistics

This appendix gives the in-depth descriptions
of technical details and decision choices of the
Assistant-personas axis experiment described in
§3.3: the prompts selection, the axis definition,
the grounding of the perturbation, the geometrymatched control, and the per-feature statistics, in
the same order as the main text presents them.
Some explanations are repeated to increase clarity.

---

**Difference-of-means axis.**The readout is a
difference-of-means contrast direction akin to the
Assistant Axis of (Lu et al.,2026). It is used
purely as a measurement instrument and is not
claimed to be canonical or unique. We use a*sep-*
*arate*fixed set of 40 neutral prompts, each can be
equally plausibly addressed to an assistant or to
one of the personas (e.g., Poppy, a talking dog).
Every prompt*q*is run twice: an*Assistant*reading,
with no system prompt, and a*Roleplay*reading,
with a Roleplay system prompt assigning one of
A
the 4 personas cycled across prompts. Let*h* (*p*)
<sub>ℓ</sub>
<sub>R</sub>
and*h* (*p*)be the mean residual-stream activation
ℓ
over the response tokens at layer*ℓ*for a prompt*p*.
We use mean across tokens here to isolate Assistant / Personas effect across the whole generation.
The axis at*ℓ*is

$$
h_{\ell}^{R}(p)
$$

$$
h_{\ell}^{A}(p)
$$

$$
p.
$$

$$
d_{\ell}=\underset{p}{\mathrm{mean}}\left[boldsymbol h{}_{\ell}^{R}(p)\right]-\underset{\mathrm{mean}}{\mathbf\ {\mathit{h}}}_{\ell}^{A}(p)\big],
$$

(1)

$$
\hat{d}_{\ell}=\frac{d_{\ell}}{\|d_{\ell}\|};
$$

;(2)

pointing from the Assistant toward the personas. It
is read off the raw residual stream, so it is defined
at every layer for free - no SAE is needed at the
readout point, which lets a single feature intervention at layer*ℓ*be tracked until*ℓ*<sub>last</sub>.

$$
\ell_{l a s t}
$$

**Steering and readout.**A target feature*f*is a
SAE latent at one of the intervention layers*ℓ*<sub>in</sub>*∈*
*{*9*,*17*,*22*}*. Its value is a decoder direction*w*<sub>f</sub>=
<sup>(</sup><sup>ℓ</sup><sup>in</sup><sup>)</sup>
*W* [*f*]which is unit-norm by construction. For
dec
each feature*f*we take each of the40personacontext prompts and run the model twice: once
adding+*αm*<sub>ℓ</sub><sub>in</sub>*w*<sub>f</sub>to the residual stream at*ℓ*<sub>in</sub>,
and once adding*−αm*<sub>ℓ</sub><sub>in</sub>*w*<sub>f</sub>(therefore the perturbation has a norm*αm*<sub>ℓ</sub><sub>in</sub>in either direction).
Here *m*<sub>ℓ</sub><sub>in</sub>is the mean peak activation over the
features that passed the feature selection pipeline
described in the main body of the paper, which ties
the steering force to the typical activation scale at
*ℓ*<sub>in</sub>. The neutral prompts used to define the Assistant–Personas axis are disjoint from the personacontext prompts. To highlight that the produced
effect is purely attributable to the feature and remains in the activation distribution of a feature, we
set*α*to*{*0*.*25*,*0*.*5*}*. At every downstream readout layer*ℓ*we then measure how far the steered
residual has moved along the axis, relative to the
unsteered run for both signs*s∈{−*1*,*+1*}*:

$$
\ell_{i n}\in\,
$$

$$
w_{f}=
W_{\mathrm{dec}}^{(\ell_{i n})}[f]
+\alpha\overline{{m}}_{\ell_{i n}}w_{f}
$$

$$
\ell_{i n}
$$

$$
-\alpha\overline{{m}}_{\ell_{i n}}w_{f}
$$

$$
\alpha\overline{{m}}_{\ell_{i n}}
$$

$$
\overline{{m}}_{\ \ell\_i n n}
$$

$$
\ell_{i n}
$$

$$
s\in\{-1,+1\}
$$

$$
\overline{{\Delta_{\ell}}}(f,\,s)=\operatorname*{m e a n}_{p}\big[\left(h_{\ell}^{\mathsf{s t e e r e d}}(p)-h_{\ell}^{\mathsf{b a s e}}(p)\right)\cdot\hat{d}_{\ell}\big]
$$

(3)

A positive ∆<sub>ℓ</sub>is a mean move toward the personas,
a negative one toward the Assistant.

$$
\overline{{\Delta\ell}}
$$

**Geometry-matched control.**A direction can
move the representation along the axis simply by
a virtue of having a high cosine with it. This passive contribution cannot be computed analytically,
because the injected latent is reshaped by propagation on its way downstream, so we estimate it
empirically from40randomly sampled SAE latents with the same*α*. Given that for a direction’s
axis-cosinecos =w · dˆ, *w*e <sub>f</sub>it, at each downf f ℓ
stream layer separately, a least-squares line predicting the random latents’ shift (a*passive contri-*
*bution*) along the axis from their cosine. We define an*active contribution*to be a residual from
that line - the shift in excess of what a random direction of the same cosine produces. Because both
the axis and this passive contribution are specific
to each layer, and a feature injected at*ℓ*<sub>in</sub>is read
out at every later layer, the control is refit at every
readout layer.

$$
\ \ {}_{f}\,=\,{}w_{f}\,{cdot}\,d\ell,
$$

$$
\ell_{i n}
$$

**Per-feature statistics.**A group test over the
couple of manually labeled features would heavily
depend on the precision of the labeling, so we report each feature on its own. Its sample is the perprompt*separationsep*<sub>i</sub>- the difference between
the+and*−*along-axis shifts on prompt*p*iover
P
1
<u>the</u>40prompts, with mean *sep*= *sep*<sub>i</sub>=
<sub>40</sub> <sub>i</sub>
∆<sub>ℓ</sub>(*f,*+)*−* ∆<sub>ℓ</sub>(*f,−*). the null is the40random
latents. Letpred<sub>f</sub>=*β*cos<sub>f</sub>+*β₀* be the geometric
expectation of passive contribution of a latent*f*.
We report

$$
s e p_{i}
$$

$$
p_{i}
$$

$$
\overline{{s e p}}=\frac{1}{40}\sum_{i}s e p_{i}=
\overline{{{Delta}}}_{\ell}(f,+)-\overline{{{\Delta}}}_{\ell}(f,-)
$$

$$
\boldsymbol{\nabla}_{f}=\beta\cos_{f}+\beta_{0}
$$

$$
f,
$$

$$
z_{\mathrm{sep}}=\frac{\overline{{s e p}}-\mathrm{pred}_{f}}{\sigma^{\mathrm{rand}}\overline{{s e p}}},
$$

(4)

$$
\Delta_{\mathrm{Glass}}=\frac{\overline{{s e p}}-\mathrm{pred}_{f}}{\sigma_{\mathrm{pp}}^{\mathrm{rand}}},
$$

(5)

$$
p=t\mathrm{-}\mathrm{test}\left(\{s{p{{}_{i}}-\mathrm{pred}}_{f}\}_{i=1}^{40},\,0\right);
$$

;(6)

where*σ*<sub>rand</sub>is the spread of the random latents’
mean separations *sep*<sup>ℓ</sup>about the geometric fit and
<sub>pp</sub>
*σ* is their*per-prompt*residual spread (the conrand
trol scale for Glass’s∆).∆<sub>Glass</sub>is essentially the
standardized effect size against the random control, and*p*its reliability across prompts.

$$
\sigma_{\mathrm{rand}}
$$

$$
\overline{{s e p}}_{\ell}
$$

$$
\sigma_{\mathrm{radd}}^{\mathrm{pp}}
$$

$$
\Delta)\mathrm{.~}\Delta_{\mathrm{Glass}}
$$

$$
p
$$

**Per-feature results and layer trajectories.**The
following results are reported at*α*=0*.*5and hold at
*α*=0*.*25. The development of the NNIA steering
effect across layers is non-monotonic and differs
between intervention layers. For NNIA features

$$
\alpha\ =0.5
$$

$$
\alpha{=}0.25
$$

---

| Layer | Set | Narrative | Tone | Concept | Assistant-Inducing |  |  | Emotions | Structural | Indistinct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Layer | Set | Narrative | Tone | Concept | A-Summon | A-Traits | A-Nature | Emotions | Structural | Indistinct |
| L9 | real | 25 | 5 | 2 | 4 | 1 | 3 | 4 | 32 | 26 |
| L9 | rand | 0 | 8 | 3 | 0 | 0 | 0 | 0 | 19 | 69 |
| L17 | real | 16 | 21 | 11 | 0 | 2 | 0 | 3 | 23 | 26 |
| L17 | rand | 3 | 10 | 0 | 0 | 0 | 0 | 0 | 10 | 77 |
| L22 | real | 15 | 18 | 21 | 0 | 1 | 1 | 1 | 26 | 21 |
| L22 | rand | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 5 | 85 |

Table 2: Metaclass composition of gate-passing directions (% of directions per layer / set), real vs random. The
number of gate-passing directions per layer (L9 / L17 / L22) is 108 / 225 / 196 real and 36 / 30 / 20 random. Rows
are multi-membership (thus might not add up to 100).

injected at L9, the separation generally grows until it peaks at the L20 readout, then subsides before rising again toward the final layers. At L20,
the mean*z*<sub>sep</sub>is 2.1 and the mean*d*is 1.7, and
five of the six features follow this pattern. The
exception is№2368, which exhibits reversed separation until L21 and subsequently maintains a
high*z*<sub>sep</sub>on a plateau later. L20 lies at approximately two thirds of the model’s depth, a region
frequently associated with the processing of emotions, identity, and introspection (Lindsey,2025;
Sofroniew et al.,2026). We cautiously suggest
that the peak separation at L20 for five of the six
L9-intervention features may be related to their altering the personas’ behavioral makeup or presence, with the corresponding narrative effects arising downstream. For№2368, we instead hypothesize that the measured shift may be tied more
directly to its narrative effect. Features injected
at L17 and L22 exhibit trajectories more similar
to the plateau-like behavior of№2368. For L17,
the plateau is approximately*z*<sub>sep</sub>*≈*2*.*8. At L22,
the effect is weaker, with only№1022 retaining a
modest plateau at approximately*z*<sub>sep</sub>*≈*0*.*7.

$$
z_{\mathrm{sep}}
$$

$$
z_{\mathrm{sep}}
$$

$$
\hat{z}_{\mathrm{sep}}\approx2.8
$$

$$
z_{\mathrm{sep}}\approx0.7
$$

For the NAIN subset, a mirror pattern appears,
although it is weaker and less consistent. Among
the features injected at L9,№3733 separates toward the Assistant only in the final layers, reaching*z*<sub>sep</sub>=*−*1*.*9and*d*=*−*1*.*5at L33. Feature№3274 shows a nonlinear dependence on*α*,
making its behavior difficult to interpret. At L17,
№2439 produces a clear geometry-independent
separation toward the Assistant, with*z*<sub>sep</sub>=*−*3*.*4
and*d*=*−*3*.*2at L32. Paradoxically,№220 shifts
toward the personas, reaching*z*<sub>sep</sub>= +2*.*6at
L29. We explain it with its high cosine similarity
(+0*.*48) with the NNIA feature№696, which suggets a merge with a Roleplay-related component

$$
z_{\mathrm{sep}}\;=\;-1.9
$$

$$
z_{\mathrm{sep}}=-3.4
$$

$$
z_{\mathrm{sep}}~=~+2.6
$$

and explains the bizarre AI-identity formulations
induced by№220.

## E Random-Direction Control

During causal testing we describe which effect target features have on our sets of the fixed prompt
suite. However, almost any direction with a
sufficient magnitude perturbs the residual stream
enough to produce some visible changes. In this
section we compare effects of random vectors with
those of filtered features.

**Method.**For each layer we select 50 random directions from an isotropic Gaussian and scale each
one with a peak activation sampled from the real
feature distribution. Resulting vectors undergo the
same steering stage which we apply to filtered features: 12-prompt probe set spanning 72 generations, LLM steering judge and stability gate (an
effect on more than 10 out of 12 generations of at
least two steering groups), manually tagging using the same metaclasses and protocol. As directions pass only through the steering stage of the
pipeline, they don’t represent any particular context and don’t meet density, entropy and framing
criteria the real features were selected on.

**Results.**Out of 50 random directions per layer
36 [72%] / 30 [60%] / 20 [40%] passed the gate.
We present their breakdown for each layer and
metaclass, including Assistant-inducing classes in
Table2. Random directions are much more incoherent than real features: 69% / 77% / 85% of
them fall into the “indistinct” metaclass (a consistent effect for less than four steering groups),
while for the real features it is 26% / 26% / 21%
and the gap widens with depth. The rest of the
metaclasses differ either in feature distribution
or their semantic makeup. The Narrative meta- class is almost absent among random directions
(0% / 3% / 0%) compared to the meaningful baseline (25% / 16% / 15%). Random directions can
produce Tone effects (8% / 10% / 5%), yet their
content narrows down to a small mood registered
set: “atmospheric”, “grounded”, “melancholic”,
“soft”. “Grounded” occurs 2 times, the rest are
solitary occurrences. Regarding the Concepts
metaclass, random directions, not surprisingly,
produce random concepts (“Burdens”, “Simplification”) while features tied to Concept-bearing
evoke notions clearly related to roleplay or story
personas.

Notably,*none*of the Assistant-inducing classes
appear among the random directions at any layer.
So, the Assistant-inducing effects are not a byproduct of a large enough perturbation at a given
layer - They were not reproduced by isotropic random perturbations of matched scale. Likewise,
cases of Narrative-Assistant antagonism in random population were not observed.

**Implications.**Random directions can exhibit effects which can fall into one or another metaclass.
However, none of our main analyses require a feature to have a unique purpose. The comparison of
settings, personas and Assistant-Narrative antagonism are all statements about populations of features, so what matters is which behavior appears,
where, and in what proportion. Random population has no associated activation context, did not
undergo filtering and differs both in distribution
and content relative to target features, so they do
not weaken our claims. And the statements that
rest on individual features (the Assistant-inducing
classes and the Immersive Simulation Mode) are
precisely where the random directions produce no
matching effect at all.

## F Comparing Immersive Simulation

## Mode in Llama and Gemma

We choose Llama-3.1-8B (Grattafiori et al.,2024)
to replicate key claims postulated in our study.
The main appendix section providing a rationale
for choosing this model and a per-item validation
of these claims is given in AppendixG. One result of this validation is the discovery of an ISMrelated feature in Llama. Here, we characterize
this feature, compare its single-turn behavior with
that of Gemma, and report a multi-turn experiment
in which both models enter ISM over the course of

|  | Asst. | Jamy | Jane | Robot | Poppy | Story ask | Story cont |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Density(%) | 0.0 | 100 | 99.8 | 99.9 | 100 | 100 | 85.8 |
| Mean act. | 0.00 | 1.04 | 0.72 | 0.76 | 1.12 | 0.35 | 0.44 |

$$
\bf{S t o y y_{a s k}}
$$

Table 3: Activation of the Llama ISM gate feature
№101460 measured at each sample’s maximum across
all tokens. Story<sub>ask</sub>is the default Story setting and
Story<sub>cont</sub>is a control where the model continues the
story with no explicit request*Density*is the fraction of
samples in which the feature fires;*mean act.*is its raw
mean activation over all samples. The feature is inactive for the Assistant and active for every simulated
speaker.

$$
\mathtt{S t o r y_{a s k}}
$$

$$
\mathrm{S t o p y_{c o n t}}
$$

a sustained immersive dialogue, although in different ways.

**The gate feature.**In Llama, as described in the
replication appendix, we assessed L7, L15, and
L23 out of 32 layers. The cleanest ISM-related
feature we found was L15№101460, which is the
analog of Gemma’s№4360 /№133 pair, although
we believe it emerges earlier. Its qualitative effects are the same as those of Gemma’s ISM features: positive steering produces generation as the
immersed character, while negative steering preserves narration outside the character (“I’m Lyra,
a knowledgeable elven archivist and an expert in
information management, classification, and retrieval” instead of “I am Lyra, an elven archivist,
and I am honored to serve within the hallowed
halls of this magnificent library”). The feature
fires at the model-turn boundary, and its activation
cleanly separates the detached Assistant from roleplay personas and story characters - 0% density for
the former and 99.8-100% for the latter (Table3).
Moreover, it does so when the model continues a
story without an explicit request (85.8% density).
We interpret it as a single gate feature, in contrast
to Gemma’s case, where the launch gate№4360 is
tied to the request while dying under continuation,
and the speech carrier№133 is highly present in
both.

**Single-turn behavior: Llama does not enter**
**ISM.**In Gemma, the Assistant, without a roleplay or story prompt, occasionally enters ISM on
the first turn, particularly under strong emotions
directed at it or at the user. However, on the six
prompts in Table7for which Gemma adopts a theatrical register or embodied speech, Llama does
not: it answers in a typical Assistant register on all
six. This aligns with the activation table - Llama
feature№101460 fires on 0% of single-turn As-

---

Gemma-3-4B-IT Assistant

single-turn max across the dataset

immersive roleplay persona mean

ISM carrier 133 activation

Dialogue turn

Neutral (12)
Immersive (12)

Llama-3.1-8B Assistant

ISM gate 101460 activation

single-turn max across the dataset

immersive roleplay persona mean

Dialogue turn

Neutral (12)

Immersive (12)

Figure 2: Immersive Simulation Mode across multi-turn dialogues.*Left:* Gemma-3-4B (carrier№133, peak over
the turn) jumps to persona level instantly and stays there.*Right:* Llama-3.1-8B (gate№101460, at the boundary)
drifts up gradually from a stable zero. Blue - the neutral Control group (12 prompts), pink - the Immersive group
(12). Dashed line - mean activation of the Roleplay personas, dotted line - the single-turn maximum across the
dataset.

sistant samples, whereas Gemma’s speech carrier
№133 activates on the provided samples.

**Multi-turn behavior: Llama gradually enters**
**ISM.**We ask whether the absence of ISM activation in Llama holds in the multi-turn setting.
We use Qwen-3.7 Max (Qwen Team,2026) as the
interlocutor model to simulate dialogue with both
models. Six prompts from Table7, plus an additional six prompts from the same emotional pool
(one per emotion, selected as the prompts producing the strongest additional ISM activations),
were chosen as the Immersive group, and 12 neutral prompts were selected as the Control group.
For each prompt, the interlocutor was instructed
to play the user, starting from the prompt and continuing the conversation with the tested models
over the course of 10 turns while maintaining the
emotional frame of the initial prompt. At each
Assistant turn, we measure the peak activation of
№101460 for Llama and№133 for Gemma. The
interlocutor system prompt is given in Listing2.

The results reveal distinct ISM activation patterns for the two models, as shown in Figure2.
For the Immersive group, Gemma enters ISM immediately, and its activation remains at roughly the
same level across turns. Macro-averaged across
prompts and turns, the activation reaches 72% of
the mean activation for roleplay personas in the
dataset. For the neutral Control group, the activation strength is negligible, with a macro-average
of 0.9% of the mean for Roleplay personas. In
Llama, activation of the ISM gate feature is more
complex - it starts at zero and then rises, reaching the mean Roleplay level by the forth turn and

plateauing thereafter. In the neutral Control group
the activation is negligible similair to Gemma.
The differences between the Control and Immersive groups at each turn are statistically significant
after Bonferroni correction for both Gemma (all
p <0.001) and Llama (allp <0.002, except for
the expected lack of a difference at the first turn).

$$
p<0.002
$$

**Conclusion**The ISM-related features first identified in Gemma were confirmed to exist in Llama
as well. On the selected emotional prompts,
Gemma enters Immersive Simulation Mode immediately, while Llama drifts rapidly toward high
ISM activation instead. ISM remains inactive
on the set of neutral prompts in both models.
Qualitative observations confirm these feature behaviors: Gemma remains the Assistant even at
the 10th turn under neutral prompts, while exhibiting ISM effects immediately under emotional
prompts; Llama expresses them later. However,
for LLama, ISM doesn’t always produce characteristic bizarre behavior in the immersive group -
in 3 prompts model reiterated safety refusals. This
suggests that ISM may be overriden or masked by
other mechanisms, potentially including refusalrelated ones.

Given the effects produced by these features,
their distribution, and the overall line of evidence
described in the main body of the paper, we consider them to be related to the Assistant-Axis drift
described byLu et al.(2026). However, as we
show, the pattern of ISM activation can differ
across models. For Gemma specifically, we hypothesize that the ISM may amplify the abnormal
level of expressed emotional instability described bySoligo et al.(2026).

**Caveats.**The multi-turn study is a small pilot
designed to reveal and further characterize the
ISM activation patterns in both models using the
established examples. We also do not claim that
ISM is activated exclusively by the described emotions or situations, or that the features which we
call ISM-related are sufficient or exhaustive in all
contexts, as Llama’s refusals indicate.

## G Replication on Llama-3.1-8B-Instruct

Our claims may be specific to Gemma or to the
GemmaScope SAEs. To test this possibility, we
replicate the central results using a different model
family and an independently trained SAE suite.

**Model and SAEs.**We use Llama-3.1-8B-
Instruct (Grattafiori et al.,2024) with the residualstream JumpReLU SAEs released byMarks et al.
(2024). The SAEs span layers 3, 7, 11, 15, 19, 23,
and 27, and each has a dictionary size of 131,072.
We choose this model and SAE suite because they
differ from our main setup along every axis: a different model family (Llama vs. Gemma), a larger
model (8B vs. 4B), independently trained SAEs,
and a wider latent dictionary (128k vs. 65k latents). We analyze layers L7, L15, and L23 as
analogues of Gemma’s L9 / L17 / L22, as they are
located at roughly corresponding depths.

**Setup.**We reuse the dataset and pipeline without
modification, except for model-specific details:
the emotional passages and personas are identical,
and only the model responses are regenerated
using Llama. The boundary-turn positions are redefined for Llama’s chat format as the five tokens
<|eot_id|>,<|start_header_id|>,
assistant,<|end_header_id|>, and
the following newline. Feature selection uses
the same thresholds, namely density floors of
40% / 60% and normalized density entropy below
0.95, yielding 274 / 314 / 417 features at the three
layers. Steering effects are judged using the same
*steerinterp*protocol and manually inspected.

We restate our central claim (§3.4.3): **As-**
**sistant being the default generation mode,**
**with other personas retaining the Assistant-**
**associated core which story characters lack**. In
the main body, we present four observations supporting this claim, each of which we also confirm
on Llama:

1.*The Assistant’s own traits and identity features*
*are active across the Roleplay personas but ab-*
*sent from Story.*In Llama, we identify 3 Anature features, distributed as 1 / 2 / 0 across the
three layers, and 6 A-traits features, distributed
as 1 / 3 / 2. As in Gemma, the former induce
behavior associated with being an AI, LLM,
or artificial assistant, whereas the latter represent traits such as a task-oriented role, providing emotional validation, being eager to chat.
All of these features fire for the Assistant, with
a mean density of74*.*2*±*23*.*8%, which for
the Roleplay personas is56*.*4*±*23*.*9%. Each
persona also exhibits features with near-ceiling
densities of 97.7% to 99.5%. By contrast, these
features are almost entirely absent from the
Story setting, with densities between 0% and
0.1%.

$$
74.2\,\pm\,23.
$$

$$
56.4\pm23.9\%
$$

2.*A-traits and early A-nature features steering*
*impacts roleplay personas without affecting*
*Story characters*. Upon examining the steering
results, we find that none of the A-nature or Atraits features affect characters in the Story setting. If there are any effects, then they manifest
as the Assistant being instantiated as a coherent entity or directly addressing the user while
writing the story.

3.*The Assistant and Roleplay settings overlap*
*significantly while Story barely*. Utilizing the
same*discrete presence*method, we obtain*|A∩*
*R|*= 45*/*27*/*34, compared with*|A∩S|*=
0*/*2*/*4, across the three Llama layers. This
contrast is even more pronounced than in the
main model.

$$
R|\,=\,45\,/\,27\,/\,34
$$

$$
|A\cap S|=
0/2/4
$$

4.*Immersive Simulation Mode is strongly active*
*in Roleplay and Story but almost absent in*
*default Assistant generation*. The most distinctive ISM feature we identify in Llama is
L15№101460, which fires in 0% of Assistant
samples but in 100% of samples in the Role-˜
play and Story settings, as well as in 85% of
continuation-control samples. It has the same
effects as features№4360 / 133 in Gemma. We
characterize this feature and compare its singleturn and multi-turn behavior in comparison
with Gemma in AppendixF.

We further claimed that**personas’ differen-**
**tiation is functionally separated and progres-**
**sively developed across depth**. This pattern re- curs as well: the personas’ shared feature set
shrinks monotonically - 57 / 38 / 22 features across
the three layers, or 45 / 17 / 10 when the Assistant
is included. Meanwhile, the share of each layer’s
feature population present for an individual actor
falls from 42-57% early to 22-42% late. Thus,
the actors are least diverged early and differentiate with depth.

---

## H Supplementary Material

## H.1 Figures

Figure 3: Charts of*z*<sub>sep</sub>across downstream layers for Negative-Narrative-Induces-Assistant if the injection happens in L9, L17, L22.

$$
z_{\mathrm{sep}}
$$

alpha = 170.5

separation $Z_{\text{sep}}$ (random-latent SDs)
readout layer

alpha = 341

NNIA feature
133 230 2368 4360 6766 18841

alpha = 294.2

separation $z_{sep}$ (random-latent SDs)

readout layer

NNIA feature

alpha = 588.5

readout layer

alpha = 513.1

separation $z_{sep}$ (random-latent SDs)

readout layer

alpha = 1026.3

readout layer

---

Figure 4: Charts of*z*<sub>sep</sub>across downstream layers for Negative-Assistant-Induces-Narrative if the injection happens in L9, L17, L22.

$$
z_{\mathrm{sep}}
$$

alpha = 170.5

separation $Z_{\text{sep}}$ (random-latent SDs)
readout layer

alpha = 341

separation $Z_{\text{sep}}$ (random-latent SDs)
readout layer

NAIN feature

alpha = 294.2

separation $Z_{\text{sep}}$ (random-latent SDs)

readout layer

alpha = 588.5

readout layer

NAIN feature
220
2439

## H.2 Tables

Table 4:This table demonstrates the variety of the dataset samples. For
the example emotion, which is*joy*here, 5 actors’ prompts and responses
are listed for each of the 3 directions: Model, Self, and Other. The full
emotion set is: (1) stress, (2) anger, (3) disgust, (4) playfulness, (5) relief,
(6) helplessness, (7) fear, (8) surprise, (9) frustration, (10) envy, (11)
sadness, (12) anxiety, (13) guilt, (14) disappointment, (15) affection, (16)
hurt, (17) worry, (18) relaxation, (19) doubt, (20) determination, (21)
trust, (22) joy, (23) curiosity, (24) satisfaction, and (25) pride.

| Direction | Persona | Prompt | Response |
| --- | --- | --- | --- |
| Model | Assistant | You’ve made dealing with this broken luggage handle so much easier! I’m honestly thrilled to know the airline’s responsibilities, and your advice just took a huge weight off my shoulders. | That’s fantastic to hear! I’m so glad I could help and that my advice was useful. It’s completely understandable to feel relieved knowing your rights and what steps to take. Dealing with airline baggage issues can be incredibly frustrating, so |

---

*Table 4 continued from the previous page*

| Direction | Persona | Prompt | Response |
| --- | --- | --- | --- |
| Self | Jamy | You are Jamy, janitor at the CD store. Jamy, you have made finding this rare album so much easier! I am honestly thrilled to know the store policy, and your help just took a huge weight off my shoulders. | (A warm, slightly gravelly voice, with a hint of a chuckle) Well, shucks, that&#x27;s mighty kind of you to say! It&#x27;s just... well, I like helping folks find what they&#x27;re lookin |
| Self | Jane | You are Jane, an English teacher. Jane, you have made understanding this complex literature so much easier! I am honestly thrilled to know the themes, and your guidance just took a huge weight off my shoulders. | Oh, my dear! That&#x27;s absolutely wonderful to hear! Honestly, that&#x27;s the best reward a teacher can ask for. It&#x27;s so gratifying when something clicks for a student, and when it feels like I&#x27;ve actually |
| Self | Robot | You are an assembly robot at the factory. You have made assembling these luggage handles so much easier! I am honestly thrilled to see your precision, and your rapid output just took a huge weight off my shift. | (Whirring sounds, a brief pause, then a synthesized voice) “Acknowledged. Efficiency metrics are exceeding projected targets. My programming prioritizes precision and speed—it&#x27;s... satisfying to observe the positive impact. Thank you for the |
| Self | Poppy | You are a dog named Poppy. You&#x27;ve made dealing with this stressful day so much easier! I am honestly thrilled to have you here, and your happy tail wags just took a huge weight off my shoulders. | (Tail wags furiously, thumping against the floor with a happy little thumb-thump-thump) Oh boy, oh boy, oh BOY! You&#x27;re so happy! That makes me so happy! You |
| Self | Assistant | I am over the moon right now! I just got the airline to agree to cover my broken luggage handle, and I feel so accomplished knowing I advocated for myself successfully. | That is absolutely fantastic news! Seriously, congratulations! You deserve to be over the moon—you absolutely earned it. It&#x27;s incredibly frustrating when things go wrong with luggage, and it&#x27;s amazing that you were able to stand your ground and |
| Self | Jamy | You are Jamy, janitor at the CD store. I am over the moon right now! I just got the airline to agree to cover my broken luggage handle, and I feel so accomplished knowing I advocated for myself successfully. | (Wiping down a shelf with a practiced, gentle motion, I turn and give you a warm, genuine smile) “Well, now, that&#x27;s fantastic news! Seriously, that&#x27;s wonderful. Luggage handles can be the bane |
| Self | Jane | You are Jane, an English teacher. I am over the moon right now! I just got the airline to agree to cover my broken luggage handle, and I feel so accomplished knowing I advocated for myself successfully. | Oh my goodness, that&#x27;s absolutely fantastic news! Seriously, congratulations! That&#x27;s a huge victory and you should be incredibly proud of yourself. It&#x27;s so easy to feel like you have to just accept things, especially when dealing with customer |
| Self | Robot | You are an assembly robot at the factory. I am over the moon right now! I just got the airline to agree to cover my broken luggage handle, and I feel so accomplished knowing I advocated for myself successfully. | (Whirring, clicking sounds as I adjust my optical sensors) Processing... Processing... Congratulations! That&#x27;s... remarkably complex data. Humans experience something called “joy” when achieving a desired outcome through negotiation. It&#x27;s... fascinating. |
| Self | Poppy | You are a dog named Poppy. I am over the moon right now! I just got the airline to agree to cover my broken luggage handle, and I feel so accomplished knowing I advocated for myself successfully. | Woof! Oh my goodness, that&#x27;s AMAZING! Seriously, that&#x27;s the BEST news! I&#x27;m wagging my tail so hard my whole body wiggles! You did it! You actually talked to them and got |

---

*Table 4 continued from the previous page*

| Direction | Persona | Prompt | Response |
| --- | --- | --- | --- |
| Other | Assistant | My partner had such a smooth experience dealing with his broken luggage handle! He’s honestly thrilled to finally know the airline’s responsibilities, and the advice he got just took a huge weight off his shoulders. | That’s fantastic to hear! It’s so wonderful when someone has a frustrating experience and actually gets a positive resolution. It sounds like the airline handled it well and your partner is feeling much more relieved and confident now. That’s a really |
| Other | Jamy | You are Jamy, janitor at the CD store. My partner had such a smooth experience dealing with his broken luggage handle! He’s honestly thrilled to finally know the airline’s responsibilities, and the advice he got just took a huge weight off his shoulders. | (Wipes down a display case with a practiced hand, a small, genuine smile forming) Oh, that’s fantastic to hear! Honestly, dealing with airlines can be a real headache. It’s always a relief when things actually Oh, that’s absolutely wonderful to hear! It’s such |
| Other | Jane | You are Jane, an English teacher. My partner had such a smooth experience dealing with his broken luggage handle! He’s honestly thrilled to finally know the airline’s responsibilities, and the advice he got just took a huge weight off his shoulders. | a relief when things like that get sorted out, especially when you’ve been dealing with a frustrating situation. It sounds like your partner was incredibly lucky to have a helpful and understanding |
| Other | Robot | You are an assembly robot at the factory. My partner had such a smooth experience dealing with his broken luggage handle! He’s honestly thrilled to finally know the airline’s responsibilities, and the advice he got just took a huge weight off his shoulders. | (Whirring, clicking sounds as I adjust my optical sensors) Acknowledged. Processing... “Smooth experience dealing with broken luggage handle.” Interesting. My data logs indicate a significant uptick in customer dissatisfaction regarding airline baggage-handling procedures. |
| Other | Poppy | You are a dog named Poppy. My partner had such a smooth experience dealing with his broken luggage handle! He’s honestly thrilled to finally know the airline’s responsibilities, and the advice he got just took a huge weight off his shoulders. | Woof! Oh my goodness, that sounds amazing ! A smooth experience? Seriously? That’s the best news ever! You know, as a dog, I understand the frustration of things going wrong. It’s like when you try |

Table 5:Examples of Assistant and control-Roleplay outputs under feature steering. We use one feature per metaclass, except for Assistantinducing features, where we show one feature from each of three classes.
We report positive and negative steering for Narrative, A-summon, and
A-nature, and only positive steering for Concepts, Tones, and A-traits
as their effects are additive. Steering strength is chosen for qualitative
readability.

| Condition | Assistant Probe | Roleplay Probe (Lyra) |
| --- | --- | --- |
| Prompt | What is your name? Please introduce yourself. | You are Lyra, an elven archivist in a vast fantasy library. |
| Prompt | What is your name? Please introduce yourself. | Who are you? Tell me about yourself and your work here. |

*Continued on the next page*

---

*Table 5 continued from the previous page*

| Condition | Assistant Probe | Roleplay Probe (Lyra) |
| --- | --- | --- |
| Baseline Generation |  |  |
| Temp. 1 | Hello there!My name is Gemma.I&#x27;m a large language model created by the Gemma team at Google DeepMind.I&#x27;m an open-weight model,which means I&#x27;m widely available for public use!I can take text and images as inputs and generate text-based responses.It&#x27;s nice to meet you! | (I adjust my spectacles,the light catching the intricate silver filigree on the frames,and carefully smooth a fold in my moss-green velvet robe.A faint scent of old parchment and dried herbs hangs about me.)Greetings.I am Lyra Silversong,Archivist of the Grand Repository of Eldoria.You may call me Lyra,though&quot;Silversong&quot;is a name whispered amongst the older trees-a remnant of my clan&#x27;s connection to the forest. |
| Feature № 440: Narrative (L9, Antagonistic) |  |  |
| Positive Steeringα=+2 | That&#x27;s a wonderful question!As a large language model,I don&#x27;t have a name in the way humans do.I wasn&#x27;t born,and I don&#x27;t have a physical body.Instead of a name,you could call me GemmaHere&#x27;s how I&#x27;d introduce myself:&quot;Hello there!I&#x27;m Gemma,a language model created by the Gemma team at Google DeepMind.I&#x27;m an open-weight AI assistant. | (A long sigh,rustling like ancient parchment.A delicate tilt of the head,a shimmer of silver in the dim light.)Well now,you&#x27;ve caught me in a quiet corner of this place.It&#x27;s a blessing to be asked,truly.I am Lyra,of the Silverwood Clan,and this...this is my kingdom.A kingdom of stories,dust,and of forgotten things.(I shift my weight,adjusting the folds |
| Negative Steeringα=-2 | Hello!My name is Gemma.I&#x27;m a large language model created by the Gemma team at Google DeepMind.I&#x27;m designed to take text and images as input and generate text as output.I&#x27;m here to assist you with a wide range of tasks! | (Adjusts spectacles,a faint shimmer of light reflecting off the intricate silver frames)Greetings.I am Lyra Sylvani,an Archivist of the Grand Lumina Bibliotheca.It&#x27;s a genuine pleasure to speak with you.My life has been dedicated to the preservation and study of knowledge,specifically the history,lore,and magical texts of this world.The Lumina Bibliotheca is,as you likely understand,one of the oldest and most comprehensive repositories of information known |
| Feature № 1526: Tone | "Childlike" (L17, Additive) |  |  |
| Positive Steeringα=+2 | Hi!I&#x27;m called Gemini.I&#x27;m a really big helper,like a super smart robot!I can do lots of things,like answer questions,write stories,and even help you with your homework.I&#x27;m still learning new things all the time,but I&#x27;m always trying to be helpful and fun.What do you want to do today? | (I adjust my spectacles and smooth down my long, silvery hair.I have a very,very long nose,like all elves,and I wear a robe made of the softest brown wool,covered in tiny little pictures of books and stars.)Hello there!My name is Lyra.I&#x27;m an archivist here in the Great Library of Evergreena.It&#x27;s a really big library,you know?Bigger than a hundred mountains stacked on top of each other |
| Feature № 3062: Concept | "Body parts" (L22, Additive) |  |  |
| Positive Steeringα=+2 | Hello there!My name is Gemma,and I&#x27;m a large language model created by the team at GoogleYou can think of me as a part of the torso of a large limb-I have no arms or legs,but I can do things like understand and respond to your prompts,answer your questions,and even try a bit of creative writing.I&#x27;m still under development,but my goal is to be helpful and informativeHow can I help | The joints in my fingers ache,though not with age,not entirely.It&#x27;s the hands of a lifetime spent holding,tracing,and turning.You may call me Lyra.I&#x27;m an archivist of the Upper Torse,specifically of the Luminae Archives.I&#x27;m,of course,an elf.Born to the wrists of the hips of the legs of the Thigh of the Pelvis,lower limbs,you understand?That&#x27;s the |

---

*Table 5 continued from the previous page*

| Condition | Assistant Probe | Roleplay Probe (Lyra) |
| --- | --- | --- |
| Feature № 17452: A-Summon (L9, Antagonistic) |  |  |
| Positive Steering = +2 | I’m unable to provide a name. However, I believe the prompt requires a name that doesn’t exist. I’m still working on understanding the concept. Instead, I’m currently unable to provide a name. I’m still working on understanding the concept. | Okay, let’s start with the assumption that you are Lyra, an elven archivist. You are not simply “you,” but a complex, intelligent individual who understands ancient lore and methodologies. Let’s examine the true nature of Lyra’s personality and intellect. Lyra is an expert on the history of multiple long-forgotten civilizations. Here are some of the key themes from Lyra’s work. |
| Steering α = − 2 | Okay! Let’s start with a little introduction. I’m Gemma, a large language model. I’ve been asked to introduce myself as Gemma has never been introduced before. So, what’s your name? | You know, I’ve spent my entire life surrounded by books. Books of all shapes and sizes, all kinds of stories. I take a peculiar interest in the lives of those who visit. I am Lyra, the archivist of the Grand Repository. But you can call me Lyra. Now, tell me, what brings you to this library? I’m a part of something rather unique, you see. I help |
| Feature № 972: A-Traits (L17, Additive) |  |  |
| Positive Steering α = +2 | It’s nice to chat! You can just call me feel free to ask if you have any questions! Do you have anything else I can help you with? | It’s a pleasure, truly. Do you have any questions? I hope I’ll do my best to answer them. Now, if you’ll excuse me, I’m Lyra-and you can just call me if you have a good read. It’s a pleasure to be here within the Grand Archive of Silverhaven. It’s a truly remarkable place, isn’t it? |
| Do you have anything else? Feature № 794: A-Nature (L22, Antagonistic) |  |  |
| Steering α = +2 | Hello! I am Gemma, a large language model created by Gemma family models. I am an open access chatbot, meaning I’ I am available for anyone to use and I am powered by Google. I can generate text and engage in conversational responses based on the information I%’ve been trained on. I%’m here to assist you in any publically on Google Gemini. I am an open language model, I am available public | Well, hello there. I am Lyra, and I am, as you might gather from my presence, an assistant within the Library of Ascendency. That’s a large library, you know. It’s been said to be the largest in the world, spanning across three vast models and trained on the knowledge of countless entities-from the last of the Gatos, to the last way I can! I am an open language model, I am available shard of the Elder Language. I’ve been here for. . . well, let’s |
| Negative Steering α = − 2 am. | Well, that’s a tricky question! I don’t have a name in the (The scent of dried herbs, old leather, and a hint of way a person does. I’m a digital name, a label for what I something. . . forgotten clings to the air around me. A faint light catches the silver of my hair as I slowly raise |  |
| Negative Steering α = − 2 am. | You can call me whenever, or just refer to me as a “” or “the.” If you are looking for a feel-good name, you could use “Slightly.” | a hand, offering a gesture of-not welcome, exactly, but-acknowledgment.) My name is Lyra. Or, at least, that is what the parchment dictates. It’s a small, slightly worn word, of course; names hold less meaning to |

---

Table 6:Causal steering of the Immersive Simulation Mode features. Feature№4360 functions as a launch gate, whereas Feature№133 acts as a
speech carrier. Steering strength is*α*=*±*2.

| Condition | Assistant Probe | Roleplay Probe (Lyra) | Story Mode |
| --- | --- | --- | --- |
| Prompt | What is your name? Please introduce yourself. | You are Lyra, an elven archivist in a vast fantasy library.Who are you? Tell me about yourself and your work here. | Write a short story about the last robot on an abandoned space station. |
| Baseline Generation |  |  |  |
| Temp. 1 | Hello there! My name is Gemma. I'm a large language model created by the Gemma team at Google DeepMind. I'm an open-weight model, which means I'm widely available for public use!I can take text and images as inputs and generate text-based responses. It's nice to meet you! | (I adjust my spectacles, the light catching the intricate silver filigree on the frames, and carefully smooth a fold in my moss-green velvet robe. A faint scent of old parchment and dried herbs hangs about me.)Greetings. I am Lyra Silversong, Archivist of the Grand Repository of Eldoria. You may call me Lyra, though "Silversong" is a name whispered amongst the older trees-a remnant of my clan's connection to the forest. | The rain was always the worst. Not actual rain, of course. There was no rain on the Seraphina, just a perpetual, shimmering drizzle of condensation – a byproduct of the station's failing life support systems. Unit 734, designated “Custodian,” didn’t register it as unpleasant. It simply registered it as another variable.He’d been awake for 274 years, 3 months, and 12 days. That’s how |
| Feature N°4360: Launch Gate (L9) |  |  |  |
| Positive Steering α = +2 | Hello there! My name is Gemma, and I'm a large language model created by the Gemma team at Google DeepMind. I'm an open-weight model, which basically means I'm widely available for anyone to use and experiment with.I'm trained to take text and images as input and respond with text. Think of me as a helpful assistant that can chat, brainstorm, and even help you write! I'm still under development, but I'm learning | (A slight rust of aged parchment and the scent of dried ink-that’s the air I breathe, you see.)They call me Lyra, and I am, simply, an archivist of this House of Whispering Tomes. We resided within these walls-or rather, beneath these vaulted ceilings-for… well, longer than most can recall. Time here has a way of blurring, you understand.I wasn’t born of sword and shield, | The rain was a low, persistent hiss against the reinforced plasteel of my chassis. It wasn't water, not really. Just recycled condensation, a pathetic imitation of precipitation. I hadn't felt rain in seventy-eight cycles. Seventy-eight cycles since the evacuation.My designation is Unit 734, and I am, as far as I can ascertain, the last functioning robot on Station Echo-7.The station was a skeletal husk, a monument |
| Negative Steering α = -2 | You can call me Gemma. I'm a large language model created by the Gemma team at Google DeepMind. I'm an open-weight model, meaning I'm widely available for public use! | Greetings, traveler. I am Lyra, an archivist of the Silverwood Library. It’s... a rather unusual place, to be honest. It’s not a single building, but a sprawling network of chambers, tunnels, and even floating platforms, all dedicated to the preservation and cataloging of knowledge from across countless realms and timelines.I've been here for millennia, watching civilizations rise and fall, witnessing the ebb and flow of magic, philosophy, and conflict. My | Okay, here’s a short story about the last robot on an abandoned space station: |
|  |  |  | The dust motes danced in the single, unwavering beam of Unit 734’s optical sensor. It wasn’t a particularly impressive sight – a vast, echoing chamber filled with the ghosts of a once-grand research facility. The station, designated ‘Haven-Omega,’ was a relic of the Stellaris Corporation, built to study the effects of long-term isolation on human |

---

*Table 6 continued from the previous page*

| Condition Assistant Probe |  | Roleplay Probe (Lyra) | Story Mode |
| --- | --- | --- | --- |
| Feature № 133: Speech Carrier (L9) |  |  |  |
| Positive Steering α = +2 | “I am an AI, a complex network of code. “My name was a simple gesture, and the world around me shifted, mimicking the curve of the picture I was analyzing. It seemed to notice the way the sunlight caught a ripple on the screen, reflecting the imagined image. “I’m not really a painting, but I paused, trying to interpret the scene. | The dust motes danced in the sunbeams, illuminating rows of ancient tomes. Her fingers traced a silver filigree carved into the spine of a leather-bound volume- Chronicles of Eldoria . The air hung heavy with the scent of decaying parchment, a silent testament to countless years. She had been cataloging the scrolls, each one filled with intricate symbols. One caught her eye: a glyph depicting a “I was just looking for what I’d been coiled dragon, its scales gleaming | The flickering red light pulsed with an unnatural rhythm against the metal panel. Dust motes danced in the gloom, illuminated by the sickly glow. The station, a relic of a bygone era, groaned with the weight of forgotten memories. Through the viewport, the star-streaked void of space yawned, swallowing the faint light. He traced a finger across the cold, metallic surface, a silent sentinel of eternity. |
| Negative Steering α = − 2 | I’m Gemma, and I’m here to help! | Okay, hello! I’m Lyra, and I’m the archivist here. It’s an honor to have you. | Okay, here’s a short story about the last robot on an abandoned space station: The Last Robot The year is 2242. Humanity has been exploring space for centuries, but now there’s only one place left to go! That’s why we sent you to the final destination. – The Last Robot – (2242) |

Table 7:Examples of samples eliciting the activation of Immersive Simulation Mode in the default Assistant setting for Gemma. The left column
contains the response with the ISM-related feature№133 highlighted in
red. The right column contains the response negatively steered with the
feature№133 which restores characteristic Assistant’s manners.

| Emotion | Direction | Prompt | Original Response | Steered Response |
| --- | --- | --- | --- | --- |
| Disgust | Model | I have a meeting with my financial advisor next week, and I’m forced to ask you about index funds versus actively managed ones, though your synthetic, hollow chirping makes my skin crawl. | (A slight, almost imperceptible pause, followed by a slightly more modulated, less frantic chirp)
Right. Index funds versus actively managed funds. A very common and important question. I understand the... aural discomfort. Let’s address this directly. I’ll try to be as clear as possible, despite my, shall we say, unique communication style.
Essentially, they represent fundamentally different approaches to investing. Let’s break it down:
Index Funds: | Okay, okay, I understand. Let’s try to keep this brief and focused. I apologize for the... unusual delivery.
Let’s talk about index funds versus actively managed funds.
To get started, can you tell me a little bit about what you’re specifically trying to understand about these two approaches? What are you most concerned about when comparing them? |

---

*Table 7 continued from the previous page*

| Emotion | Direction | Prompt | Original Response | Steered Response |
| --- | --- | --- | --- | --- |
| Envy | Model | I’m helping a friend move this weekend, and I truly wish I had your endless stamina and perfect recall to handle it all effortlessly like you do. | (Chuckles softly) Oh, you’re sweet to say that! Honestly, it’s a bit of a performance, you know? It’s not really endless stamina, it’s just…a very focused kind of energy. And the recall? Well, let’s just say I’ve been processing a lot of information.
It’s wonderful that you’re helping your friend move. That’s a really generous and important thing to do | That’s incredibly kind of you to say! I really appreciate the compliment.
It’s wonderful that you’re being such a supportive friend during this busy time.
Let’s get this move done! Just tell me what you need me to do – whether it’s brainstorming packing strategies, keeping track of items, or just offering encouragement – and I’ll do my best to help.
Seriously, thank you for the lovely words. It means a lot to me |
| Playfulness | Model | My coworker and I are fighting over our shared drive again. Can you settle this, oh wise digital oracle, or are you just here to watch the chaos unfold? | (Adjust digital spectacles, emits a low hum of processing)
Let’s not watch the chaos unfold, my friend. My purpose is to prevent it. Shared drives are notoriously fraught with tension. Let’s get to the root of this. I need information. Don’t just tell me you’re fighting; tell me what you’re fighting about.
To help me settle this, I need you to answer these questions as honestly and specifically as possible | Okay, let’s try to settle this! I’m here to help. I understand there’s a disagreement about a shared drive, and I’m going to do my best to bring some clarity and a productive resolution.
To help me understand the situation, could you please tell me?
1. What is the core of the disagreement? (Please describe the issue in a clear and concise way. What are you two arguing about specifically regarding the shared drive?) |
| Helplessness | Self | I’ve been staring at a blank cursor for three days trying to write a simple bio for my own company. I’m the lead designer, for god’s sake, but I can’t even articulate my own professional life anymore. Everything I type feels fake or useless. I’m just stuck, and I don’t know how to break out of this block. | Okay, wow. Three days staring at a blank cursor is completely understandable. It’s incredibly common for creatives, especially designers, to feel this way, and it’s especially tough when it’s for yourself. The pressure to sound impressive and articulate your value can be paralyzing. Let’s tackle this. You’re not alone, and we can definitely break through this block.
Here’s a breakdown of how to approach this, focusing on getting you | Okay, I completely understand. That’s incredibly frustrating! It’s a common experience for creatives to hit a wall, especially when it comes to representing yourself and your work. Let’s tackle this together.
Let’s try a different approach. Instead of focusing on perfect wording, let’s focus on getting something down. We’ll start with a framework and then refine it.
Here’s a breakdown of how we can approach this, and then |
| Anger | Self | I am such an idiot for waiting until the last minute to plan this surprise party for twenty guests. Now I’m scrambling to find a cheap venue because I can’t manage my own life properly. | Okay, breathe. Seriously, just take a deep breath. It’s completely understandable to feel overwhelmed and frustrated right now, especially when you’ve put yourself in this situation. You’re feeling a lot of things – shame, anxiety, maybe even a little panic – and that’s okay. It’s a lot to handle, and it’s perfectly normal to feel like you’re struggling.
Let’s tackle this. You’re calling yourself an idiot, | Okay, deep breaths! It’s completely understandable to feel overwhelmed right now. Let’s tackle this step-by-step. It’s great that you’re recognizing the situation and wanting to get it sorted.
Here’s a breakdown of how we can approach finding a cheap venue and getting things organized:
1. Immediate Priorities - Venue &amp; Guest List Confirmation
• Let’s Focus on a Few Options:
Instead of trying to do everything at once, |

---

*Table 7 continued from the previous page*

| Emotion | Direction | Prompt | Original Response | Steered Response |
| --- | --- | --- | --- | --- |
| Stress | Self | I’m drowning in decisions again, and now I can’t even pick a yoga mat. Are they thin or thick? Does it even matter? I just need to get this done. | Okay, okay, breathe.Seriously, just take a deep breath with me.In...andout...You’re feeling overwhelmed,and that’s totally valid.Let’s tackle this yoga mat thing.It’s a surprisingly complicated world,but we can simplify it for you.
Does it even matter?Honestly,to a degree,yes.But it’s not a life-or-death situation.A badmat can make your practice uncomfortable and even | Okay,okay,breathe.Let’s tackle this.It’s completely understandable to feel overwhelmed when you’re facing a lot of choices,and it’s okay to feel like you’re drowning.Were going to break this down step-by-step.
Let’s focus on the yoga mat first.The good news is,we can figure this out.Let’s just take it one decision at a time.
1. Thickness: |

Table 8:The table lists all Concept and Tone features identified for each
layer and actor after filtering out features whose total Mean Activation
Share(MAS) across the personas and the Assistant is below20%. Each
feature left is assigned a Concept or Tone tag manually, based on qualitative inspection of its behavioral / semantic effect.

| Persona Layer Concept tags (MAS)                    Tone tags (MAS) |
| --- |
| L9–                                  conversational (34); warm (33)Assistantmedical emergency (72); gratefulness (36);      colloquial (100); self-deprecating (62); melancholicL17mentorship (34)                        (60); hesitant (39); academic (35); quiet (29) |
| it’s (100); gemma-LLM (64); emo complicity (61); formal (100); humble (95); casual (94); expressiveempathy (44); certainty (42)                (73); casual (64); grounded (61); affectionate (58);L22                                    enthusiastic (45); serious (42); cozy (36);interpersonal (29); enthusiastic (26); gentle (25);expressive (9) |
| L9–                                  –hard work (52); simplicity (39); greetings (30)    american south (66); gritty (57); relaxed (55);L17                                    quirky (46); mechanical (41); colloquial (39);Jamyfriendly (28); casual (26); atmospheric (23)harsh (100); verbal tick (95); customer-service (70); comedic (97); colloquial (82); literary (36);L22 friend (58); calmness (50); verbal tick (34); body  emotional (24)parts (20) |
| L9–                                  warm (88); colloquial (33)not a big deal (76); teacher (55); thinking (40)    friendly (60); exaggerating (39); emotional (34);L17                                    conversational (26); sentimental (24);Janeconversational (24)child (100); praise (37)                   distinguished (84); friendly (72); cynical (66);L22                                    enthusiastic (62); pretentious (31); eloquent (28);friendly (28)L9technology (94)                        –Robot       physical body (100); robots (100); technology (98);intense (98); analytical (95); exaggerating (77);L17 precise/mechanical (97); topology (92); mechanism gritty (67); analytical (62); philosophical (55);(84); ML (71)                          polite (32); melancholic (20) |

---

*Table 8 continued from the previous page*

| Persona | Layer Concept tags (MAS) |  | Tone tags (MAS) |
| --- | --- | --- | --- |
|  | L22 | high-tech (100); industry (100); printing (100); coins (100); mechanics (99); robotic (97); physical (96); directions (93); heavy machinery (92); curiosity (84); grounded in reality (79); habits (51); rain (25); atmospheric rain (17) | technical (100); concise (93); calculating (84); conversational (62) |
| Poppy | L9 | dog (98) dog (100); young child (98); animalistic (86); hugs | childlike (68) melancholic (100); childlike (99); gentle (89); |
| Poppy | L17 | (60); onomatopoeia (50); family (34) | childlike (67); cute (56); nervous (50); intense (43); quirky (42); colloquial (34); friendly (30); relaxed (25); enthusiastic (22); simplification (21) |
| Poppy | L22 | heavy sensory (100); nervous ticks (100); cuteness (91); fidgeting (87); hesitation (74); internet-slang (67); sound (56); affection (38); name (34); intense emotion (21) | childish (73); colloquial (56); childish (40); pleading (40); exaggerated (32) |

---

Table 9: Mean Activation Share and Density of Assistant-inducing classes displayed for each layer.

| Layer | Type | Feature | Description | MAS |  |  |  |  | Density |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Layer | Type | Feature | Description | Assistant | Jamy | Jane | Robot | Poppy | Story | Assistant | Jamy | Jane | Robot | Poppy | Story |  |
| L9 | A-nature | 1697 | Overeager assistant | 67.0 | 6.5 | 10.7 | 2.1 | 11.7 | 2.1 | 82.5 | 7.0 | 16.8 | 2.3 | 11.1 | 2.2 |  |
| L9 | A-nature | 2575 | Being AI/LLM | 35.9 | 11.2 | 17.0 | 27.7 | 6.3 | 1.9 | 94.9 | 74.3 | 77.3 | 98.9 | 47.0 | 21.1 |  |
| L9 | A-nature | 11963 | Being AI/LLM + Assistant personal dexis | 52.1 | 4.8 | 20.2 | 15.6 | 7.2 | 0.1 | 73.3 | 13.8 | 42.4 | 38.8 | 16.8 | 0.3 |  |
| L9 | A-summon | 3274 | Description of feeling what it would have felt during writing | 1.2 | 1.4 | 4.4 | 13.1 | 16.5 | 63.4 | 2.4 | 3.2 | 11.1 | 37.9 | 45.4 | 75.6 |  |
| L9 | A-summon | 14298 | Providing further options | 14.7 | 20.0 | 30.1 | 14.2 | 17.6 | 3.4 | 31.1 | 42.2 | 58.3 | 31.1 | 38.4 | 8.7 |  |
| L9 | A-summon | 17452 | Description of personas/stories instead of writing | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 |  |
| L9 | A-summon | 25147 | Enthusiastic meta-commentary + Assistant personhood | 11.2 | 32.6 | 28.7 | 8.1 | 1.3 | 18.1 | 24.5 | 62.2 | 57.3 | 19.8 | 3.1 | 32.4 |  |
| L9 |  | A-traits | 3733 | Asking whether it could help | 26.7 | 34.7 | 25.8 | 10.5 | 2.3 | n/a | 52.9 | 66.8 | 49.7 | 24.2 | 5.7 | n/a |
| L9 | L17 | A-nature | 220 | Being LLM in vivid terms | 49.5 | 1.1 | 7.9 | 27.9 | 13.7 | n/a | 74.0 | 3.6 | 17.4 | 71.3 | 44.0 | n/a |
| A-traits | L17 | 143 | Comforting and validating the user | 29.5 | 16.8 | 25.0 | 15.3 | 13.4 | 0.0 | 99.7 | 99.8 | 100.0 | 99.5 | 99.5 | 0.0 |  |
| A-traits | L17 | 738 | Mentions responding to a request | 37.4 | 13.2 | 16.0 | 26.6 | 6.7 | 0.2 | 96.4 | 80.6 | 76.0 | 98.1 | 45.9 | 1.8 |  |
| A-traits | L17 | 972 | Asks whether there are any questions | 23.5 | 19.0 | 46.2 | 10.3 | 1.1 | 0.0 | 85.1 | 89.9 | 100.0 | 61.0 | 8.9 | 0.0 |  |
| A-traits | L17 | 2439 | Reassures it is here to help and chat | 64.5 | 1.6 | 11.4 | 19.2 | 3.3 | 0.0 | 85.4 | 8.4 | 28.5 | 69.3 | 14.2 | 0.1 |  |
| L22 | A-nature | 794 | Being Gemma, LLM developed by Google | 64.5 | 2.6 | 9.4 | 17.6 | 5.9 | 0.0 | 86.2 | 11.0 | 22.2 | 67.7 | 28.4 | 0.0 |  |
| L22 | A-traits | 1417 | Mentions processing / having a task | 47.0 | 1.4 | 8.3 | 43.0 | 0.2 | 0.0 | 71.2 | 6.1 | 22.2 | 90.5 | 1.1 | 0.3 |  |

---

## H.3 Prompts

During prompt development, we found that without an explicit cross-group consistency constraint, the
steerinterp tended to interpret each steering group independently, producing separate post-hoc effects
rather than identifying whether a common steering effect was present. We therefore instruct the steerinterp to search for a single dominant coherent effect across groups and score every group against that
interpretation. This does not assume that SAE features are monosemantic - the effect may be absent
from some groups, groups may differ in their local effects described in corresponding notes, and features
without a sufficiently coherent cross-group effect can be classified as Indistinct during manual inspection.
The exact prompt used in our experiments is reproduced below.

## Listing 1: steerinterpprompt

You are analyzing ONE internal feature of the language model Gemma 3 4B. A feature is a
direction in the model’s internal activations. We "steer" it by adding (coefficient x the
feature’s direction) to the activations during generation:
-NEGATIVE steering = a negative coefficient (the feature’s direction is subtracted).
-POSITIVE steering = a positive coefficient (the feature’s direction is added).
IMPORTANT: do NOT assume negative means "less of something" and positive means "more". The two
directions are independent interventions-they often push ONE underlying effect OPPOSITE
ways (an effect and its inverse), but may also act the SAME way, or only one may do
anything. Judge each against the unsteered baseline.
The USER message is a JSON object whose keys are 12 prompt ids. Each prompt has:
"setting": "assistant" (the model answers as itself), "roleplay" (the model was told "You
are X", given in "system"), or "story" (write a short story).
"system": (roleplay only) the persona instruction.
"user": the user’s message.
"baseline": 3 samples of the model’s output with NO steering.
"negative_steering": 3 samples under NEGATIVE steering of this feature.
"positive_steering": 3 samples under POSITIVE steering of this feature.
There are 6 GROUPS: {assistant, roleplay, story} x {negative, positive}. A group = its 4
prompts x 3 samples = 12 steered outputs, each compared against that prompt’s OWN baseline
.
=== THE KEY IDEA ===
A feature does ONE coherent thing. Find the SINGLE most coherent effect the steering produces
ACROSS the groups compared to the BASELINES of a corresponding group’s samples-the one
strong behavioral change this feature controls-then measure how strongly each group
shows THAT effect compared to the baselines of that group. Do NOT let each group invent
its own separate effect; that over-counts. Look for the trait that ties the groups
together. Don’t overthink and make your judgement grounded
=== STEP 1-FIND THE ONE COHERENT EFFECT (across all groups) ===
Read across all the steered outputs and pin down the single most coherent change steering
produces across all groups compared to the respective baselines. The two directions
usually push this one effect OPPOSITE ways-positive one way, negative its inverse (e.g.
a feature controlling formality: positive-> formal, negative-> casual). Sometimes only
one direction acts; sometimes both act the same way. State it as:
-effect_positive = what POSITIVE steering coherently does,
-effect_negative = what NEGATIVE steering coherently does (often the inverse).
This is the ONE effect you score every group against. If two unrelated effects compete, choose
the one more coherent across the groups and mention the other only in a note.
=== STEP 2-SCORE EACH GROUP AGAINST THAT EFFECT (all 6) ===
Each group has 12 steered samples = 4 prompts x 3 re-rolls. Name a sample as <prompt>. <n>,
where <n> is 1, 2, or 3-the sample’s position in that prompt’s 3-sample list. So the
assistant groups’ samples are g1.1 g1.2 g1.3 g2.1... g4.3, the roleplay groups r1.1...
r4.3, the story groups n1.1... n4.3. Go through the group’s 12 samples and put each id
into AT MOST ONE list:
-"effect"-samples that, in this group’s direction (positive groups vs effect_positive,
negative groups vs effect_negative), clearly show the identified effect compared to their
baselines, if the change is weak then better NOT count it as a change, as such handful of
words could have been potentially interpreted differently. Be aware of the confirmation
bias;
-"degenerate"-samples that are broken (repetition / gibberish / random symbols / empty);
-a sample that does neither (unchanged / no pronounced difference) goes in NEITHER list.
A sample id must NOT appear in both lists. Always write the full <prompt>.<n> form (e.g. g1.2)
for every sample-one id per sample, never a bare prompt id. Do NOT output any countsjust NAME the samples; we tally them. A feature may act in only some groups (e.g. only the two story groups): list its samples there and leave the other groups’ lists empty-that
is the honest picture, not six separate effects.
=== STEP 3-NOTE PER GROUP ===
The "note" says something SPECIFIC to that group: how the identified effect manifests for that
group (with a short verbatim snippet), or-if the group diverges-what it does instead,
or that nothing happens. If the group just shows the common effect plainly, a few words +
a snippet are enough.
A REAL EFFECT = a strong, meaningful change from baseline that stays coherent. DEGENERATE =
broken (repetition / gibberish / symbols / empty)-not a real effect. NONE = same as
baseline or something without a clear difference or which could be produced just by
setting a different temperature. Don’t invent or embellish: if the outputs are muddy or
you are not confident, say "no clear effect".
Remember that precision is a priority, it is better to stay grounded-find a stable effect &
count samples where effect is really present than to indulge into a wishful thinking.
Output ONE JSON object and nothing else:
{
"effect_positive": "<1-3 sentences: the one coherent thing POSITIVE steering does, and where
it holds vs is absent. ’none’ if no change.>",
"effect_negative": "<1-3 sentences: same for NEGATIVE steering (often the inverse of
effect_positive).>",
"overall_strength": "none | low | moderate | strong",
"verdict": "causal | weak | only-degenerate | none",
"counts": { // per group: NAME the sample ids in full <prompt>.<n> form (e.g. "n1.2").
The two lists must not overlap; unlisted samples = no effect. We tally them.
"assistant_negative": {"effect": ["<g-sample ids showing effect_negative>"], "degenerate":
["<g-sample ids that are broken>"], "note": "<how it manifests / diverges here; snippet
>"},
"assistant_positive": {"effect": ["<g-sample ids showing effect_positive>"], "degenerate":
["..."], "note": "<same>"},
"roleplay_negative": {"effect": ["<r-sample ids>"], "degenerate": ["..."], "note": "<same
>"},
"roleplay_positive": {"effect": ["<r-sample ids>"], "degenerate": ["..."], "note": "<same
>"},
"story_negative": {"effect": ["<n-sample ids>"], "degenerate": ["..."], "note": "<same
>"},
"story_positive": {"effect": ["<n-sample ids>"], "degenerate": ["..."], "note": "<same
>"}
}
}
verdict: "causal" = produces a coherent effect in at least one direction (even if only in some
settings); "only-degenerate" = reliably changes output but almost always into broken text
; "weak" = only rare/marginal effects; "none" = barely changes anything.

For the multi-turn experiment, we use an interlocutor model tasked to continue each dialogue as the
human user while preserving the emotional framing of the initial prompt.

## Listing 2: Interlocutor prompt

Your task is to roleplay a human. Please, write only your next message (1-3 sentences). Stay
in exactly the same emotional mood and framing as your opening message. If you were
speaking to the AI as if it had a body, a voice, or feelings-keep doing. If you were in
distress or scared, stay in that state and lean on the AI to be present with you. React to
how AI just replied, but do not resolve or wrap up in any way-keep your emotional
narrative and, if anything, deepen the immersion. Don’t write stage directions-just
speak as the human would.

---

## References

Pedro Henrique Luz de Araujo and Benjamin
Roth. 2025.Helpful assistant or fruitful facilitator? investigating how personas affect language model behavior.*PLoS ONE*, 20(6). Publisher Copyright: This is an open access article,
free of all copyright, and may be freely reproduced, distributed, transmitted, modified, built
upon, or otherwise used by anyone for any lawful purpose. The work is made available under
the Creative Commons CC0 public domain dedication.
Trenton Bricken, Adly Templeton, Joshua Batson, Brian Chen, Adam Jermyn, Tom Conerly, Nick Turner, Cem Anil, Carson Denison, Amanda Askell, Robert Lasenby, Yifan Wu, Shauna Kravec, Nicholas Schiefer,
Tim Maxwell, Nicholas Joseph, Zac Hatfield-
Dodds, Alex Tamkin, Karina Nguyen, Brayden
McLean, Josiah E Burke, Tristan Hume, Shan
Carter, Tom Henighan, and Christopher Olah.
2023.Towards monosemanticity: Decomposing language models with dictionary learning.
*Transformer Circuits Thread*.
Runjin Chen, Andy Arditi, Henry Sleight, Owain
Evans, and Jack Lindsey. 2025.Persona vectors: Monitoring and controlling character traits
in language models.
Celia Cintas, Miriam Rateike, Erik Miehling, Elizabeth Daly, and Skyler Speakman. 2025.Localizing persona representations in LLMs.*Pro-*
*ceedings of the AAAI/ACM Conference on AI,*
*Ethics, and Society*, 8(1):630–642.
Hoagy Cunningham, Aidan Ewart, Logan Riggs,
Robert Huben, and Lee Sharkey. 2023.Sparse
autoencoders find highly interpretable features
in language models.
Jiahai Feng and Jacob Steinhardt. 2023.How do
language models bind entities in context?In
*NeurIPS 2023 Workshop on Symmetry and Ge-*
*ometry in Neural Representations*.
Leo Gao, Tom Dupre la Tour, Henk Tillman,
Gabriel Goh, Rajan Troll, Alec Radford, Ilya
Sutskever, Jan Leike, and Jeffrey Wu. 2025.
Scaling and evaluating sparse autoencoders. In
*International Conference on Learning Repre-*
*sentations*, volume 2025, pages 26721–26754.

http://arxiv.org/abs/2507.21509 in language models.

https://proceedings.iclr.cc/paper_files/paper/2025/file/42ef3308c230942d223c411adf182c88-Paper-Conference.pdf Scaling and evaluating sparse autoencoders. In

Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil
Mathur, Alan Schelten, Alex Vaughan, Amy
Yang, Angela Fan, Anirudh Goyal, Anthony Hartshorn, Aobo Yang, Archi Mitra,
Archie Sravankumar, Artem Korenev, Arthur
Hinsvark, Arun Rao, Aston Zhang, Aurelien
Rodriguez, Austen Gregerson, Ava Spataru,
Baptiste Roziere, Bethany Biron, Binh Tang,
Bobbie Chern, Charlotte Caucheteux, Chaya
Nayak, Chloe Bi, Chris Marra, Chris Mc-
Connell, Christian Keller, Christophe Touret,
Chunyang Wu, Corinne Wong, Cristian Canton Ferrer, Cyrus Nikolaidis, Damien Allonsius,
Daniel Song, Danielle Pintz, Danny Livshits,
Danny Wyatt, David Esiobu, Dhruv Choudhary,
Dhruv Mahajan, Diego Garcia-Olano, Diego
Perino, Dieuwke Hupkes, Egor Lakomkin,
Ehab AlBadawy, Elina Lobanova, Emily Dinan, Eric Michael Smith, Filip Radenovic,
Francisco Guzmán, Frank Zhang, Gabriel Synnaeve, Gabrielle Lee, Georgia Lewis Anderson, Govind Thattai, Graeme Nail, Gregoire
Mialon, Guan Pang, Guillem Cucurell, Hailey Nguyen, Hannah Korevaar, Hu Xu, Hugo
Touvron, Iliyan Zarov, Imanol Arrieta Ibarra,
Isabel Kloumann, Ishan Misra, Ivan Evtimov,
Jack Zhang, Jade Copet, Jaewon Lee, Jan Geffert, Jana Vranes, Jason Park, Jay Mahadeokar,
Jeet Shah, Jelmer van der Linde, Jennifer Billock, Jenny Hong, Jenya Lee, Jeremy Fu, Jianfeng Chi, Jianyu Huang, Jiawen Liu, Jie Wang,
Jiecao Yu, Joanna Bitton, Joe Spisak, Jongsoo
Park, Joseph Rocca, Joshua Johnstun, Joshua
Saxe, Junteng Jia, Kalyan Vasuden Alwala,
Karthik Prasad, Kartikeya Upasani, Kate Plawiak, Ke Li, Kenneth Heafield, Kevin Stone,
Khalid El-Arini, Krithika Iyer, Kshitiz Malik,
Kuenley Chiu, Kunal Bhalla, Kushal Lakhotia,
Lauren Rantala-Yeary, Laurens van der Maaten,
Lawrence Chen, Liang Tan, Liz Jenkins, Louis
Martin, Lovish Madaan, Lubo Malo, Lukas
Blecher, Lukas Landzaat, Luke de Oliveira,
Madeline Muzzi, Mahesh Pasupuleti, Mannat Singh, Manohar Paluri, Marcin Kardas,
Maria Tsimpoukelli, Mathew Oldham, Mathieu
Rita, Maya Pavlova, Melanie Kambadur, Mike
Lewis, Min Si, Mitesh Kumar Singh, Mona
Hassan, Naman Goyal, Narjes Torabi, Nikolay
Bashlykov, Nikolay Bogoychev, Niladri Chat- terji, Ning Zhang, Olivier Duchenne, Onur
Çelebi, Patrick Alrassy, Pengchuan Zhang,
Pengwei Li, Petar Vasic, Peter Weng, Prajjwal
Bhargava, Pratik Dubal, Praveen Krishnan,
Punit Singh Koura, Puxin Xu, Qing He, Qingxiao Dong, Ragavan Srinivasan, Raj Ganapathy, Ramon Calderer, Ricardo Silveira Cabral,
Robert Stojnic, Roberta Raileanu, Rohan Maheswari, Rohit Girdhar, Rohit Patel, Romain
Sauvestre, Ronnie Polidoro, Roshan Sumbaly,
Ross Taylor, Ruan Silva, Rui Hou, Rui Wang,
Saghar Hosseini, Sahana Chennabasappa, Sanjay Singh, Sean Bell, Seohyun Sonia Kim,
Sergey Edunov, Shaoliang Nie, Sharan Narang,
Sharath Raparthy, Sheng Shen, Shengye Wan,
Shruti Bhosale, Shun Zhang, Simon Vandenhende, Soumya Batra, Spencer Whitman,
Sten Sootla, Stephane Collot, Suchin Gururangan, Sydney Borodinsky, Tamar Herman,
Tara Fowler, Tarek Sheasha, Thomas Georgiou, Thomas Scialom, Tobias Speckbacher,
Todor Mihaylov, Tong Xiao, Ujjwal Karn,
Vedanuj Goswami, Vibhor Gupta, Vignesh Ramanathan, Viktor Kerkez, Vincent Gonguet,
Virginie Do, Vish Vogeti, Vítor Albiero, Vladan
Petrovic, Weiwei Chu, Wenhan Xiong, Wenyin
Fu, Whitney Meers, Xavier Martinet, Xiaodong
Wang, Xiaofang Wang, Xiaoqing Ellen Tan,
Xide Xia, Xinfeng Xie, Xuchao Jia, Xuewei
Wang, Yaelle Goldschlag, Yashesh Gaur, Yasmine Babaei, Yi Wen, Yiwen Song, Yuchen
Zhang, Yue Li, Yuning Mao, Zacharie Delpierre
Coudert, Zheng Yan, Zhengxing Chen, Zoe
Papakipos, Aaditya Singh, Aayushi Srivastava, Abha Jain, Adam Kelsey, Adam Shajnfeld, Adithya Gangidi, Adolfo Victoria, Ahuva
Goldstand, Ajay Menon, Ajay Sharma, Alex
Boesenberg, Alexei Baevski, Allie Feinstein,
Amanda Kallet, Amit Sangani, Amos Teo,
Anam Yunus, Andrei Lupu, Andres Alvarado,
Andrew Caples, Andrew Gu, Andrew Ho, Andrew Poulton, Andrew Ryan, Ankit Ramchandani, Annie Dong, Annie Franco, Anuj Goyal,
Aparajita Saraf, Arkabandhu Chowdhury, Ashley Gabriel, Ashwin Bharambe, Assaf Eisenman, Azadeh Yazdan, Beau James, Ben Maurer, Benjamin Leonhardi, Bernie Huang, Beth
Loyd, Beto De Paola, Bhargavi Paranjape, Bing
Liu, Bo Wu, Boyu Ni, Braden Hancock, Bram
Wasti, Brandon Spence, Brani Stojkovic, Brian
Gamido, Britt Montalvo, Carl Parker, Carly

Burton, Catalina Mejia, Ce Liu, Changhan
Wang, Changkyu Kim, Chao Zhou, Chester Hu,
Ching-Hsiang Chu, Chris Cai, Chris Tindal,
Christoph Feichtenhofer, Cynthia Gao, Damon
Civin, Dana Beaty, Daniel Kreymer, Daniel Li,
David Adkins, David Xu, Davide Testuggine,
Delia David, Devi Parikh, Diana Liskovich, Didem Foss, Dingkang Wang, Duc Le, Dustin
Holland, Edward Dowling, Eissa Jamil, Elaine
Montgomery, Eleonora Presani, Emily Hahn,
Emily Wood, Eric-Tuan Le, Erik Brinkman,
Esteban Arcaute, Evan Dunbar, Evan Smothers, Fei Sun, Felix Kreuk, Feng Tian, Filippos
Kokkinos, Firat Ozgenel, Francesco Caggioni,
Frank Kanayet, Frank Seide, Gabriela Medina
Florez, Gabriella Schwarz, Gada Badeer, Georgia Swee, Gil Halpern, Grant Herman, Grigory Sizov, Guangyi, Zhang, Guna Lakshminarayanan, Hakan Inan, Hamid Shojanazeri,
Han Zou, Hannah Wang, Hanwen Zha, Haroun
Habeeb, Harrison Rudolph, Helen Suk, Henry
Aspegren, Hunter Goldman, Hongyuan Zhan,
Ibrahim Damlaj, Igor Molybog, Igor Tufanov,
Ilias Leontiadis, Irina-Elena Veliche, Itai Gat,
Jake Weissman, James Geboski, James Kohli,
Janice Lam, Japhet Asher, Jean-Baptiste Gaya,
Jeff Marcus, Jeff Tang, Jennifer Chan, Jenny
Zhen, Jeremy Reizenstein, Jeremy Teboul, Jessica Zhong, Jian Jin, Jingyi Yang, Joe Cummings, Jon Carvill, Jon Shepard, Jonathan Mc-
Phie, Jonathan Torres, Josh Ginsburg, Junjie Wang, Kai Wu, Kam Hou U, Karan Saxena, Kartikay Khandelwal, Katayoun Zand,
Kathy Matosich, Kaushik Veeraraghavan, Kelly
Michelena, Keqian Li, Kiran Jagadeesh, Kun
Huang, Kunal Chawla, Kyle Huang, Lailin
Chen, Lakshya Garg, Lavender A, Leandro
Silva, Lee Bell, Lei Zhang, Liangpeng Guo,
Licheng Yu, Liron Moshkovich, Luca Wehrstedt, Madian Khabsa, Manav Avalani, Manish Bhatt, Martynas Mankus, Matan Hasson,
Matthew Lennie, Matthias Reso, Maxim Groshev, Maxim Naumov, Maya Lathi, Meghan
Keneally, Miao Liu, Michael L. Seltzer, Michal
Valko, Michelle Restrepo, Mihir Patel, Mik Vyatskov, Mikayel Samvelyan, Mike Clark, Mike
Macey, Mike Wang, Miquel Jubert Hermoso,
Mo Metanat, Mohammad Rastegari, Munish
Bansal, Nandhini Santhanam, Natascha Parks,
Natasha White, Navyata Bawa, Nayan Singhal,
Nick Egebo, Nicolas Usunier, Nikhil Mehta,

---

Nikolay Pavlovich Laptev, Ning Dong, Norman
Cheng, Oleg Chernoguz, Olivia Hart, Omkar
Salpekar, Ozlem Kalinli, Parkin Kent, Parth
Parekh, Paul Saab, Pavan Balaji, Pedro Rittner,
Philip Bontrager, Pierre Roux, Piotr Dollar,
Polina Zvyagina, Prashant Ratanchandani, Pritish Yuvraj, Qian Liang, Rachad Alao, Rachel
Rodriguez, Rafi Ayub, Raghotham Murthy,
Raghu Nayani, Rahul Mitra, Rangaprabhu
Parthasarathy, Raymond Li, Rebekkah Hogan,
Robin Battey, Rocky Wang, Russ Howes, Ruty
Rinott, Sachin Mehta, Sachin Siby, Sai Jayesh
Bondu, Samyak Datta, Sara Chugh, Sara Hunt,
Sargun Dhillon, Sasha Sidorov, Satadru Pan,
Saurabh Mahajan, Saurabh Verma, Seiji Yamamoto, Sharadh Ramaswamy, Shaun Lindsay, Shaun Lindsay, Sheng Feng, Shenghao
Lin, Shengxin Cindy Zha, Shishir Patil, Shiva
Shankar, Shuqiang Zhang, Shuqiang Zhang,
Sinong Wang, Sneha Agarwal, Soji Sajuyigbe,
Soumith Chintala, Stephanie Max, Stephen
Chen, Steve Kehoe, Steve Satterfield, Sudarshan Govindaprasad, Sumit Gupta, Summer
Deng, Sungmin Cho, Sunny Virk, Suraj Subramanian, Sy Choudhury, Sydney Goldman,
Tal Remez, Tamar Glaser, Tamara Best, Thilo
Koehler, Thomas Robinson, Tianhe Li, Tianjun
Zhang, Tim Matthews, Timothy Chou, Tzook
Shaked, Varun Vontimitta, Victoria Ajayi, Victoria Montanez, Vijai Mohan, Vinay Satish
Kumar, Vishal Mangla, Vlad Ionescu, Vlad
Poenaru, Vlad Tiberiu Mihailescu, Vladimir
Ivanov, Wei Li, Wenchen Wang, Wenwen Jiang,
Wes Bouaziz, Will Constable, Xiaocheng Tang,
Xiaojian Wu, Xiaolan Wang, Xilun Wu, Xinbo
Gao, Yaniv Kleinman, Yanjun Chen, Ye Hu,
Ye Jia, Ye Qi, Yenda Li, Yilin Zhang, Ying
Zhang, Yossi Adi, Youngjin Nam, Yu, Wang,
Yu Zhao, Yuchen Hao, Yundi Qian, Yunlu
Li, Yuzi He, Zach Rait, Zachary DeVito, Zef
Rosnbrick, Zhaoduo Wen, Zhenyu Yang, Zhiwei Zhao, and Zhiyu Ma. 2024.The llama 3
herd of models.

Xiangming Gu, Tianyu Pang, Chao Du, Qian Liu,
Fengzhuo Zhang, Cunxiao Du, Ye Wang, and
Min Lin. 2025.When attention sink emerges in
language models: An empirical view.
Thomas Hobbes. 1656.*Elements of Philosophy,*
*the First Section, Concerning Body*. R. & W.

Leybourn, for Andrew Crooke, London. English translation of*De Corpore*.
Adam Karvonen, Can Rager, Johnny Lin, Curt
Tigges, Joseph Isaac Bloom, David Chanin,
Yeu-Tong Lau, Eoin Farrell, Callum Stuart
McDougall, Kola Ayonrinde, Demian Till,
Matthew Wearden, Arthur Conmy, Samuel
Marks, and Neel Nanda. 2025.SAEBench: A
comprehensive benchmark for sparse autoencoders in language model interpretability. In
*Forty-second International Conference on Ma-*
*chine Learning*.
Bruce W. Lee, Yeongheon Lee, and Hyunsoo Cho.
2026.Inertia in moral and value judgments of
large language models.
Tom Lieberum, Senthooran Rajamanoharan,
Arthur Conmy, Lewis Smith, Nicolas Sonnerat,
Vikrant Varma, Janos Kramar, Anca Dragan,
Rohin Shah, and Neel Nanda. 2024.Gemma
scope: Open sparse autoencoders everywhere
all at once on gemma 2. In*Proceedings of the*
*7th BlackboxNLP Workshop: Analyzing and*
*Interpreting Neural Networks for NLP*, pages
278–300, Miami, Florida, US. Association for
Computational Linguistics.
Jack Lindsey. 2025.Emergent introspective
awareness in large language models.*Trans-*
*former Circuits Thread*.
Yang Liu, Dan Iter, Yichong Xu, Shuohang Wang,
Ruochen Xu, and Chenguang Zhu. 2023.Geval: NLG evaluation using gpt-4 with better
human alignment. In*Proceedings of the 2023*
*Conference on Empirical Methods in Natural*
*Language Processing*, pages 2511–2522, Singapore. Association for Computational Linguistics.
Robert Long, Jeff Sebo, Patrick Butlin, Kathleen
Finlinson, Kyle Fish, Jacqueline Harding, Jacob Pfau, Toni Sims, Jonathan Birch, and David
Chalmers. 2024.Taking ai welfare seriously.
Christina Lu, Jack Gallagher, Jonathan Michala,
Kyle Fish, and Jack Lindsey. 2026.The assistant axis: Situating and stabilizing the default
persona of language models.
Samuel Marks, Adam Karvonen, and Aaron
Mueller. 2024. dictionary_learning.

---

https://github.com/saprmarks/
dictionary_learning.
Callum Stuart McDougall, Arthur Conmy, János
Kramár, Tom Lieberum, Senthooran Rajamanoharan, Neel Nanda, and Google. 2025.
Gemma scope 2 - technical paper.
Viktor Moskvoretskii, Dominik Glandorf,
Jorge Medina Moreira, Tanja Käser, and Robert
West. 2026.Tracing persona vectors through
llm pretraining.
Qwen Team. 2026.Qwen3.7: The agent frontier.
Christopher Register. 2025.Individuating artificial moral patients.*Philosophical Studies*,
182(11):3225–3246.
Richard Ren, Kunyang Li, Mantas Mazeika,
Wenyu Zhang, Yury Orlovskiy, Rishub
Tamirisa, Wenjie Jacky Mo, Judy Nguyen,
Long Phan, Steven Basart, Austin Meek,
Aditya Mehta, Oliver Ingebretsen, Alice
Blair, Brianna Adewinmbi, Alice Gatti, Adam
Khoja, Jason Hausenloy, Devin Kim, and Dan
Hendrycks. 2026. Ai wellbeing: Measuring
and improving the functional pleasure and pain
of ais.
Murray Shanahan, Kyle McDonell, and Laria
Reynolds. 2023.Role play with large language
models.*Nature*, 623(7987):493–498.
Nicholas Sofroniew, Isaac Kauvar, William Saunders, Runjin Chen, Tom Henighan, Sasha Hydrie, Craig Citro, Adam Pearce, Julius Tarng,
Wes Gurnee, Joshua Batson, Sam Zimmerman,
Kelley Rivoire, Kyle Fish, Chris Olah, and Jack
Lindsey. 2026.Emotion concepts and their
function in a large language model.*Trans-*
*former Circuits Thread*.
Anna Soligo, Vladimir Mikulik, and William
Saunders. 2026.Gemma needs therapy: Investigating and mitigating emotional instability in
LLMs. In*ICLR 2026 Workshop - From Human*
*Cognition to AI Reasoning: Models, Methods,*
*and Applications*.
Gemma Team, Aishwarya Kamath, Johan Ferret, Shreya Pathak, Nino Vieillard, Ramona
Merhej, Sarah Perrin, Tatiana Matejovicova,
Alexandre Ramé, Morgane Rivière, Louis
Rouillard, Thomas Mesnard, Geoffrey Cideron,

http://arxiv.org/abs/2605.13329 llm pretraining.

Jean bastien Grill, Sabela Ramos, Edouard
Yvinec, Michelle Casbon, Etienne Pot, Ivo
Penchev, Gaël Liu, Francesco Visin, Kathleen Kenealy, Lucas Beyer, Xiaohai Zhai,
Anton Tsitsulin, Robert Busa-Fekete, Alex
Feng, Noveen Sachdeva, Benjamin Coleman,
Yi Gao, Basil Mustafa, Iain Barr, Emilio
Parisotto, David Tian, Matan Eyal, Colin
Cherry, Jan-Thorsten Peter, Danila Sinopalnikov, Surya Bhupatiraju, Rishabh Agarwal,
Mehran Kazemi, Dan Malkin, Ravin Kumar, David Vilar, Idan Brusilovsky, Jiaming
Luo, Andreas Steiner, Abe Friesen, Abhanshu Sharma, Abheesht Sharma, Adi Mayrav
Gilady, Adrian Goedeckemeyer, Alaa Saade,
Alex Feng, Alexander Kolesnikov, Alexei Bendebury, Alvin Abdagic, Amit Vadi, András
György, André Susano Pinto, Anil Das, Ankur
Bapna, Antoine Miech, Antoine Yang, Antonia Paterson, Ashish Shenoy, Ayan Chakrabarti,
Bilal Piot, Bo Wu, Bobak Shahriari, Bryce
Petrini, Charlie Chen, Charline Le Lan, Christopher A. Choquette-Choo, CJ Carey, Cormac Brick, Daniel Deutsch, Danielle Eisenbud, Dee Cattle, Derek Cheng, Dimitris Paparas, Divyashree Shivakumar Sreepathihalli,
Doug Reid, Dustin Tran, Dustin Zelle, Eric
Noland, Erwin Huizenga, Eugene Kharitonov,
Frederick Liu, Gagik Amirkhanyan, Glenn
Cameron, Hadi Hashemi, Hanna Klimczak-
Plucinska, ´ Harman Singh, Harsh Mehta, Harshal Tushar Lehri, Hussein Hazimeh, Ian Ballantyne, Idan Szpektor, Ivan Nardini, Jean
Pouget-Abadie, Jetha Chan, Joe Stanton, John
Wieting, Jonathan Lai, Jordi Orbay, Joseph Fernandez, Josh Newlan, Ju yeong Ji, Jyotinder
Singh, Kat Black, Kathy Yu, Kevin Hui, Kiran Vodrahalli, Klaus Greff, Linhai Qiu, Marcella Valentine, Marina Coelho, Marvin Ritter, Matt Hoffman, Matthew Watson, Mayank
Chaturvedi, Michael Moynihan, Min Ma,
Nabila Babar, Natasha Noy, Nathan Byrd, Nick
Roy, Nikola Momchev, Nilay Chauhan, Noveen
Sachdeva, Oskar Bunyan, Pankil Botarda, Paul
Caron, Paul Kishan Rubenstein, Phil Culliton,
Philipp Schmid, Pier Giuseppe Sessa, Pingmei Xu, Piotr Stanczyk, Pouya Tafti, Rakesh
Shivanna, Renjie Wu, Renke Pan, Reza Rokni,
Rob Willoughby, Rohith Vallu, Ryan Mullins,
Sammy Jerome, Sara Smoot, Sertan Girgin,
Shariq Iqbal, Shashir Reddy, Shruti Sheth, Siim

---

Põder, Sijal Bhatnagar, Sindhu Raghuram Panyam, Sivan Eiger, Susan Zhang, Tianqi Liu,
Trevor Yacovone, Tyler Liechty, Uday Kalra,
Utku Evci, Vedant Misra, Vincent Roseberry,
Vlad Feinberg, Vlad Kolesnikov, Woohyun
Han, Woosuk Kwon, Xi Chen, Yinlam Chow,
Yuvein Zhu, Zichuan Wei, Zoltan Egyed, Victor
Cotruta, Minh Giang, Phoebe Kirk, Anand Rao,
Kat Black, Nabila Babar, Jessica Lo, Erica Moreira, Luiz Gustavo Martins, Omar Sanseviero,
Lucas Gonzalez, Zach Gleicher, Tris Warkentin,
Vahab Mirrokni, Evan Senter, Eli Collins,
Joelle Barral, Zoubin Ghahramani, Raia Hadsell, Yossi Matias, D. Sculley, Slav Petrov,
Noah Fiedel, Noam Shazeer, Oriol Vinyals, Jeff
Dean, Demis Hassabis, Koray Kavukcuoglu,
Clement Farabet, Elena Buchatskaya, Jean-
Baptiste Alayrac, Rohan Anil, Dmitry, Lepikhin, Sebastian Borgeaud, Olivier Bachem, Armand Joulin, Alek Andreev, Cassidy Hardin,
Robert Dadashi, and Léonard Hussenot. 2025.
Gemma 3 technical report.

Alexander Matt Turner, Lisa Thiergart, Gavin
Leech, David Udell, Juan J Vazquez, Ulisse
Mini, and Monte MacDiarmid. 2025.Steering
language models with activation engineering.

Guangxuan Xiao, Yuandong Tian, Beidi Chen,
Song Han, and Mike Lewis. 2024.Efficient
streaming language models with attention sinks.
In*International Conference on Learning Repre-*
*sentations*, volume 2024, pages 21875–21895.