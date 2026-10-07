# Verifier v2: squash ALL spaces for matching (OCR linebreak-split tolerant).
import re
t = open("is-full.txt", encoding="utf-8").read()
def squash(s):
    return re.sub(r"\s+", "", s)
tn = squash(t)

quotes = [
  ("Q1 rock/swiss cheese (print p.15)", "Anything can be furnished with mind, be it a rock or a piece of 'Swiss cheese'"),
  ("Q2 flat picture superintelligence (print pp.15-16)", "the myth of a superintelligence or an unbounded posthuman intelligence is precisely the product of biases ingrained in the flat or unconstrained picture of function"),
  ("Q3 naturalistic accounts contradiction (print p.16)", "committed to a physicalist account of intelligence and a thesis about an unbounded intelligence, yet unwilling to go through the hard work of identifying the structural and behavioural constraints"),
  ("Q4 transferable right (print pp.62-63)", "The title 'human' can be transferred to anything that can graduate into the domain of judgments, anything that satisfies the criteria of minded and minding agency, be it an animal or a machine"),
  ("Q5 Pascal scams (print p.104)", "bets on the rise of a malevolent or benevolent superintelligence are being touted, even less discreetly, as Pascal's scams"),
  ("Q6 labelled meta-awarenesses (print p.262)", "K now acquires labelled meta-awarenesses"),
  ("Q7 apperceptive I (print p.260)", "The apperceptive I is neither an empirical self nor a phenomenal self-model nor a field of awareness, but a necessary formal condition brought about by a recognitive movement through the space of language"),
  ("Q8 ludics formal condition (print p.376)", "The generation of rules and the capacity to reason are inconceivable without interaction, and are inseparable from the complex contexts that arise throughout its course"),
  ("Q9 artificial superset (print p.377)", "The behaviours of natural language, its capacity for the inferential articulation of content, of syntactic and semantic structuration, merely represent a narrow"),
  ("Q10 aborted nihilism (print pp.495-496)", "any form of nihilism that pits the inevitability of extinction against reason, thinking, and the historical ambitions of rational thought is already an aborted nihilism"),
  ("Q11 true nihilism (print p.496)", "The only true nihilism is one that is advanced as an enabling condition for the autonomy of impersonal reason"),
  ("Q12 true nihilism is the beginning (print p.496)", "True nihilism is the beginning of reason, not its end"),
  ("Q13 become gods (print p.506)", "To concretely demonstrate the death of God, we must become gods"),
  ("Q14 criterion of betterment (print pp.506-507)", "The criterion of its betterment is its capacity at once to craft a satisfying life for itself and to entitle all minds to that life"),
  ("Q15 hard parochialism def (print p.111)", "If we artificially realize and put together enough rudimentary behaviours and abilities, we will essentially obtain general intelligence"),
  ("Q16 open harnesses (print p.70)", "these interactive dualities are called 'open harnesses'"),
  ("Q17 mind is time (print p.236)", "The mind is not in time, it is itself time"),
  ("Q18 Putnam diagonalization (print p.536)", "no inductive method can simultaneously fulfil the condition of being able to detect every true effective computable pattern and the condition of the effective computability of the method itself"),
  ("Q19 circularity (print pp.548-550)", "vicious circularity in the definition of simplicity qua compressibility bias emerges"),
  ("Q20 multimodality (print p.542)", "ordinary or human rationality is essentially multimodal"),
  ("Q21 K labelled reports (print p.260)", "K must model its private meta-awarenesses on a public and deprivatized language"),
  ("Q22 superintelligence capacities presuppose (print pp.107-108)", "Each of these presuppose forms of self-knowledge that enable and incite purposeful action and deliberate interaction"),
  ("Q23 prehistory of intelligence (print p.492)", "we are living in the prehistory of intelligence"),
  ("Q24 liberate yourself (print p.505)", "Liberate that which liberates itself from you, because anything else is the perpetuation of slavery"),
  ("Q25 AGI def (print p.93)", "an artificial agent that has, at the very least, all of our competencies for theoretical and practical cognitions"),
  ("Q26 agency as metaphysical bloatware (print p.93)", "agency as metaphysical bloatware"),
  ("Q27 Chinese room fn (print p.340 fn.252)", "The actual computation is not happening within the room"),
  ("Q28 panpsychism triviality (print pp.15-16 n.14)", "implicitly functionalist account of mind, but one with a triviality condition"),
  ("Q29 good begins (print p.506)", "The Good begins with the death of God"),
  ("Q30 race of Cain (print p.504)", "Intelligence is the race of Cain"),
]
fails = []
for q, frag in quotes:
    ok = squash(frag) in tn
    if not ok:
        fails.append(q)
    print(("OK  " if ok else "MISS"), q)
print("RESULT:", len(quotes) - len(fails), "/", len(quotes), "GREEN" if not fails else f"FAILS={len(fails)}")
for f in fails:
    print("  FAILED:", f)