# FULL final verification sweep of witness-vs-manufacture.md: every [PRIMARY]
# tagged quote-check + every claim-tagged spot, against the artifacts.
# verify-wvm-final.py
import re

base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
fr84 = open(base + 'frank-84.txt', encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
fr18 = open(base + 'frank-41445.txt', encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
siren = open(base + 'siren-wiki.clean.txt', encoding='utf-8').read()
itl = open(base + 'itll-end-in-tears.clean.txt', encoding='utf-8').read()
film = open(base + 'film-1931.clean.txt', encoding='utf-8').read()
grd = open(base + 'guardian-4ad-review.clean.txt', encoding='utf-8').read()
four = open(base + 'wiki-4ad.clean.txt', encoding='utf-8').read()
wit = open(base + 'witness-wiktionary.clean.txt', encoding='utf-8').read()
jorg = open(base + 'intertheory-jorgensen.txt', encoding='utf-8', errors='replace').read()
leg = open(base + 'leguin-carrier-bag.txt', encoding='utf-8').read()
gaze = open(base + 'wiki-speranza-gaze.clean.txt', encoding='utf-8').read()

norm = lambda s: re.sub(r'\s+', ' ', s)
N = {k: norm(v) for k, v in
     dict(fr84=fr84, fr18=fr18, siren=siren, itl=itl, film=film, grd=grd,
          four=four, wit=wit, jorg=norm(jorg), leg=leg, gaze=gaze).items()}

checks = [
  ("FR.open era of my being (creature's testimony-request)", "It is with considerable difficulty that I remember the original era of my being", "fr84"),
  ("FR.dark when I awoke", "It was dark when I awoke; I felt cold also", "fr84"),
  ("FR.pain invade me / wept", "feeling pain invade me on all sides, I sat down and wept", "fr84"),
  ("FR.radiant form (the moon-observer)", "I started up and beheld a radiant form rise from among the trees", "fr84"),
  ("FR.journal 1831 indelible", "rendered mine indelible", "fr84"),
  ("FR.journal 1818 ineffaceable", "rendered mine ineffaceable", "fr18"),
  ("FR.Paradise Lost self-key", "Like Adam, I was apparently united by no link to any other being in existence", "fr84"),
  ("FR.no Eve (1831)", "no Eve soothed my sorrows nor shared my thoughts", "fr84"),
  ("FR.no Eve (1818)", "no Eve soothed my sorrows, or shared my thoughts", "fr18"),
  ("FR.heart yearned (1831 'directed')", "their sweet looks directed towards me with affection was the utmost limit of my ambition", "fr84"),
  ("FR.heart yearned (1818 'turned')", "their sweet looks turned towards me with affection, was the utmost limit of my ambition", "fr18"),
  ("FR.axiom-line shared", "I ought to be thy Adam", "fr84"),
  ("FR.axiom-line shared 1818", "I ought to be thy Adam", "fr18"),
  ("FR.malicious-because shared", "I am malicious because I am miserable", "fr84"),
  ("FR.malicious-because 1818", "I am malicious because I am miserable", "fr18"),
  ("FR.restraint both (1831)", "I could have torn him limb from limb, as the lion rends", "fr84"),
  ("FR.restraint both (1818)", "I could have torn him limb from limb, as the lion rends", "fr18"),
  ("FR.everlasting war (1831)", "I declared everlasting war against the species", "fr84"),
  ("FR.everlasting war (1818)", "I declared everlasting war against the species", "fr18"),
  ("FR.arch-fiend hell (1831)", "bore a hell within me", "fr84"),
  ("FR.arch-fiend hell (1818)", "bore a hell within me", "fr18"),
  ("TMC.Fraser-becomes-siren", "she becomes the siren", "itl"),
  ("TMC.101 weeks", "101 weeks", "itl"),
  ("TMC.Sharp sings Kangaroo", 'Sharp sings "Kangaroo"', "itl"),
  ("TMC.Devoto impressed by Siren cover", 'impressed by the cover of "Song to the Siren"', "itl"),
  ("TMC.damage-that-love quote", "the inevitable damage that love causes", "itl"),
  ("SIREN.debut-single-Sept-1983", "released as their debut single in September 1983", "siren"),
  ("SIREN.Lost Highway + Blue Velvet", "Lost Highway", "siren"),
  ("SIREN.4th longest 1980s", "ranking fourth in the 1980s", "siren"),
  ("4AD.church line", "then 4AD was a church", "four"),
  ("4AD.Axis founded Nov 12 1979", "on 12 November 1979", "four"),
  ("4AD.forward-abbrev", "abbreviation of the word", "four"),
  ("GRD.beauty-of-despair", "the beauty of despair", "grd"),
  ("GRD.manic-depressive-Motown", "the manic depressive Motown", "grd"),
  ("FILM.God-line", "Now I know what it feels like to BE God!", "film"),
  ("FILM.criminal-brain", "the corrupted brain of a criminal", "film"),
  ("FILM.lynch-mob", "lynch mob", "film"),
  ("FILM.Webling-play", "Peggy Webling", "film"),
  ("WIT.wit+-ness", "equivalent to wit", "wit"),
  ("WIT.personal-knowledge sense", "personal knowledge", "wit"),
  ("WIT.something-that-serves-as-evidence sense", "Something that serves as evidence", "wit"),
  ("WIT.Milton-witnessed-affliction", "witness'd huge affliction and dismay", "wit"),
  ("JORG.ecstatic-intolerable", "at once ecstatic(?) and intolerable", "jorg"),
  ("JORG.two-photos-census", "evident only in the two photos published in", "jorg"),
  ("JORG.onlookers-continuity", "what the tense onlookers experience in the succeeding silence", "jorg"),
  ("LEG.bag-litany", "a sack a bottle a pot a box a container. A holder. A recipient.", "leg"),
  ("LEG.killer-story", "The wonderful, poisonous story of Botulism.", "leg"),
  ("LEG.energy-home", "the tool that brings energy home", "leg"),
  ("LEG.hero-as-bottle", "I now propose the bottle as hero", "leg"),
  ("GAZE.objectifying-3-arenas", "Interpersonal or social encounters", "gaze"),
  ("GAZE.Lacan-looking-back", "looking back at the subject on its own terms", "gaze"),
]
ok = 0
fails = []
for name, needle, src in checks:
    hit = norm(needle) in N[src]
    ok += hit
    print(('OK  ' if hit else 'FAIL'), name)
    if not hit:
        fails.append((name, needle, src))
print(f"\nFINAL SWEEP: {ok}/{len(checks)}")
for f in fails:
    print('RETRY:', f)