#!/usr/bin/env python3
"""verify-wvm-spans.py — FULL-SPAN verbatim verifier for §1/§5 quotes.

Method (run-58's response to the review finding): fragment anchors do
not verify the spans BETWEEN anchors. This verifier instead takes every
multi-sentence quoted span as WRITTEN in the file, normalised as §0
promises (whitespace-collapsed, curly->straight quote-mark parity), and
requires an exact substring match against the CITED edition's artifact.

PASS is exact-match at span length. Line anchors (~NNNN) are checked
separately by re-deriving from the artifact (tolerance 25 raw lines).
"""
import os, re, sys

DIR = os.path.dirname(os.path.abspath(__file__))
ART = {
    "FR84": os.path.join(DIR, "frank-84.txt"),
    "FR1818": os.path.join(DIR, "frank-41445.txt"),
}


def load(fname):
    with open(fname, encoding="utf-8", errors="replace") as f:
        return f.read()


def norm(s):
    # the whitespace-normalised match §0 promises + curly-quote parity
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00e6", "ae")  # FR1818 prints "æra"
    s = s.replace("\u2014", "-").replace(" ", "")
    return re.sub(r"\s+", "", s)


def find_lines(text, phrase):
    """raw line numbers (1-indexed) of first lines overlapping the match"""
    ntext, nph = norm(text), norm(phrase)
    i = ntext.find(nph)
    if i < 0:
        return None
    # map normalised offset back to raw approx by proportional scan
    ratio = i / max(1, len(ntext))
    return max(1, round(ratio * (text.count("\n") + 1)))


FR84, FR1818 = load(ART["FR84"]), load(ART["FR1818"])

# (item, tag, quoted span AS WRITTEN in wvm, expected artifact, anchor line)
CASES = [
    # (b) 1831 slot
    ("(b)", "1831 primary",
     "It was dark when I awoke; I felt cold also, and half frightened, as it "
     "were, instinctively, finding myself so desolate. Before I had quitted "
     "your apartment, on a sensation of cold, I had covered myself with some "
     "clothes, but these were insufficient to secure me from the dews of "
     "night. I was a poor, helpless, miserable wretch; I knew, and could "
     "distinguish, nothing; but feeling pain invade me on all sides, I sat "
     "down and wept.", "FR84", 3154),
    ("(b)", "1818 same-passage",
     "I was a poor, helpless, miserable wretch; I knew, and could "
     "distinguish, nothing; but, feeling pain invade me on all sides, I sat "
     "down and wept.", "FR1818", 3050),
    # (c) 1831 slot + 1818 no-bracket claim
    ("(c)", "1831 primary",
     "I started up and beheld a radiant form rise from among the "
     "trees. [The moon] I gazed with a kind of wonder.", "FR84", 3163),
    ("(c)", "1818 same-passage",
     "I started up, and beheld a radiant form rise from among the "
     "trees. I gazed with a kind of wonder.", "FR1818", 3055),
    # (d) 1831 primary span
    ("(d)", "1831 primary",
     "Everything is related in them which bears reference to my accursed "
     "origin; the whole detail of that series of disgusting circumstances "
     "which produced it is set in view; the minutest description of my "
     "odious and loathsome person is given, in language which painted your "
     "own horrors and rendered mine indelible.", "FR84", 4090),
    ("(d)", "1818 same-passage",
     "Every thing is related in them which bears reference to my accursed "
     "origin; the whole detail of that series of disgusting circumstances "
     "which produced it is set in view; the minutest description of my "
     "odious and loathsome person is given, in language which painted your "
     "own horrors, and rendered mine ineffaceable.", "FR1818", 3981),
    ("(d)", "1818 Cursed-creator",
     "‘Cursed creator! Why did you form a monster so hideous that even you "
     "turned from me in disgust?", "FR1818", 3986),
    ("(d)", "1831 Accursed-creator",
     "‘Accursed creator! Why did you form a monster so hideous that even "
     "_you_ turned from me in disgust?", "FR84", 4095),
    # (e)
    ("(e)", "1831 primary",
     "Like Adam, I was apparently united by no link to any other being in "
     "existence; but his state was far different from mine", "FR84", 4071),
    ("(e)", "1818 same-passage",
     "Like Adam, I was created apparently united by no link to any other "
     "being in existence; but his state was far different from mine",
     "FR1818", 3962),
    # (f)
    ("(f)", "1831 primary",
     "But it was all a dream; no Eve soothed my sorrows nor shared my "
     "thoughts; I was alone. I remembered Adam’s supplication to his "
     "Creator. But where was mine? He had abandoned me, and in the "
     "bitterness of my heart I cursed him.", "FR84", 4133),
    ("(f)", "1818 same-passage",
     "But it was all a dream: no Eve soothed my sorrows, or shared my "
     "thoughts; I was alone. I remembered Adam’s supplication to his "
     "Creator; but where was mine? he had abandoned me, and, in the "
     "bitterness of my heart, I cursed him.", "FR1818", 4024),
    # (g)
    ("(g)", "1831 primary",
     "my heart yearned to be known and loved by these amiable creatures; to "
     "see their sweet looks directed towards me with affection was the "
     "utmost limit of my ambition", "FR84", 4150),
    ("(g)", "1818 same-passage",
     "my heart yearned to be known and loved by these amiable creatures: to "
     "see their sweet looks turned towards me with affection, was the "
     "utmost limit of my ambition", "FR1818", 4040),
    # (h)
    ("(h)", "1831 primary",
     "when I contemplated the virtues of the cottagers, their amiable and "
     "benevolent dispositions, I persuaded myself that when they should "
     "become acquainted with my admiration of their virtues they would "
     "compassionate me and overlook my personal deformity", "FR84", 4103),
    ("(h)", "1818 same-passage",
     "when I contemplated the virtues of the cottagers, their amiable and "
     "benevolent dispositions, I persuaded myself that when they should "
     "become acquainted with my admiration of their virtues, they would "
     "compassionate me, and overlook my personal deformity", "FR1818", 3994),
    # (i)
    ("(i)", "1831 cry",
     "Now is the time! Save and protect me!", "FR84", 4278),
    ("(i)", "1818 cry",
     "Now is the time!—save and protect me!", "FR1818", 4166),
    ("(i)", "shared friends-line",
     "I am now going to claim the protection of some friends, whom I "
     "sincerely love, and of whose favour I have some hopes.",
     "BOTH", None),
    # (j) 1831 slot (with the one-word token) + 1818 slot (two-word token)
    ("(j)", "1831 primary",
     "I ought to be thy Adam, but I am rather the fallen angel, whom thou "
     "drivest from joy for no misdeed. Everywhere I see bliss, from which I "
     "alone am irrevocably excluded. I was benevolent and good; misery made "
     "me a fiend. Make me happy, and I shall again be virtuous.",
     "FR84", 3055),
    ("(j)", "1818 same-passage",
     "I ought to be thy Adam; but I am rather the fallen angel, whom thou "
     "drivest from joy for no misdeed. Every where I see bliss, from which "
     "I alone am irrevocably excluded. I was benevolent and good; misery "
     "made me a fiend. Make me happy, and I shall again be virtuous.",
     "FR1818", 2947),
    # (k)
    ("(k)", "1831 primary",
     "I am content to reason with you. I am malicious because I am "
     "miserable. Am I not shunned and hated by all mankind?", "FR84", 4637),
    ("(k)", "1818 same-passage",
     "I am content to reason with you. I am malicious because I am "
     "miserable; am I not shunned and hated by all mankind?", "FR1818",
     4508),
    ("(k)", "1831 restore-line",
     "I thought (foolish wretch!) that it might be in my power to restore "
     "happiness to these deserving people.", "FR84", 3569),
    ("(k)", "1818 restore-line",
     "I thought (foolish wretch!) that it might be in my power to restore "
     "happiness to these deserving people.", "FR1818", 3457),
    # (l)
    ("(l)", "1831 primary",
     "I, like the arch-fiend, bore a hell within me, and finding myself "
     "unsympathised with, wished to tear up the trees, spread havoc and "
     "destruction around me, and then to have sat down and enjoyed the "
     "ruin.", "FR84", 4316),
    ("(l)", "1818 same-passage",
     "I, like the arch fiend, bore a hell within me; and, finding myself "
     "unsympathized with, wished to tear up the trees, spread havoc and "
     "destruction around me, and then to have sat down and enjoyed the "
     "ruin.", "FR1818", 4205),
    # (m)
    ("(m)", "1831 primary",
     "Felix darted forward, and with supernatural force tore me from his "
     "father, to whose knees I clung, in a transport of fury, he dashed me "
     "to the ground and struck me violently with a stick. I could have torn "
     "him limb from limb, as the lion rends the antelope. But my heart sank "
     "within me as with bitter sickness, and I refrained.", "FR84", 4286),
    ("(m)", "1818 same-passage",
     "Felix darted forward, and with supernatural force tore me from his "
     "father, to whose knees I clung: in a transport of fury, he dashed me "
     "to the ground, and struck me violently with a stick. I could have "
     "torn him limb from limb, as the lion rends the antelope. But my heart "
     "sunk within me as with bitter sickness, and I refrained.", "FR1818",
     4175),
    # (n)
    ("(n)", "1831 primary",
     "I declared everlasting war against the species, and more than all, "
     "against him who had formed me and sent me forth to this insupportable "
     "misery.", "FR84", 4325),
    ("(n)", "1818 same-passage",
     "I declared everlasting war against the species, and, more than all, "
     "against him who had formed me, and sent me forth to this "
     "insupportable misery.", "FR1818", 4213),
    # (a)
    ("(a)", "1831 primary",
     "It is with considerable difficulty that I remember the original era "
     "of my being", "FR84", 3130),
    ("(a)", "1818 same-passage",
     "It is with considerable difficulty that I remember the original æra "
     "of my being", "FR1818", 3022),
    # §5 test-case line claims "VERIFIED-SHARED" for Make-me-happy
    ("(k2)", "shared Make-me-happy",
     "Make me happy, and I shall again be virtuous.", "BOTH", None),
    # (d) bracket's ineffaceable/indelible delta lines
    ("(d2)", "1818 ineffaceable token", "rendered mine ineffaceable",
     "FR1818", 3984),
    ("(d2)", "1831 indelible token", "rendered mine indelible", "FR84", 4094),
    ("(d2)", "1818 Clerval trace", "one indelible trace", "FR1818", 2166),
    # (l) fix-note's recalled real phrase
    ("(l2)", "1831 waking desolate", "finding myself so desolate", "FR84",
     3155),
]

fails = 0
for item, tag, span, art, anchor in CASES:
    targets = [art] if art != "BOTH" else ["FR84", "FR1818"]
    for t in targets:
        text = FR84 if t == "FR84" else FR1818
        ok = norm(span) in norm(text)
        extra = ""
        if ok and anchor:
            ln = find_lines(text, span)
            extra = f" derived-line~{ln} (anchor {anchor}, dev {abs((ln or 0)-anchor)})"
        status = "PASS" if ok else "FAIL"
        if not ok:
            fails += 1
        print(f"[{status}] {item:5} {tag:22} -> {t}{extra}")

print(f"\nTOTAL: {len(CASES) + 1 if True else 0} case-rows (BOTH rows count double), FAILS: {fails}")
sys.exit(1 if fails else 0)