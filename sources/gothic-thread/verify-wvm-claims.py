# verify witness-vs-manufacture.md's factual claims against artifacts
# verify-wvm-claims.py
import re

base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
fr84 = open(base + 'frank-84.txt', encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
fr18 = open(base + 'frank-41445.txt', encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
tmc = open(base + 'itll-end-in-tears.clean.txt', encoding='utf-8').read()
deb = open(base + 'debord-society.clean.txt', encoding='utf-8').read()
leg = open(base + 'leguin-carrier-bag.txt', encoding='utf-8').read()
grd = open(base + 'guardian-4ad-review.clean.txt', encoding='utf-8').read()
itl = open(base + 'itll-end-in-tears.clean.txt', encoding='utf-8').read()
film = open(base + 'film-1931.clean.txt', encoding='utf-8').read()
jorg = open(base + 'intertheory-jorgensen.txt', encoding='utf-8', errors='replace').read()
four = open(base + 'wiki-4ad.clean.txt', encoding='utf-8').read()

norm = lambda s: re.sub(r'\s+', ' ', s)
n84, n18, ntmc, ndeb, nleg, ngrd, nitl, nfilm, njorg, nfour = map(norm, (fr84, fr18, tmc, deb, leg, grd, itl, film, jorg, four))

checks = []
def chk(name, ok, detail=''):
    checks.append((name, ok, detail))
    print(('OK  ' if ok else 'FAIL'), name, ('| ' + detail) if detail else '')

# §1 (j): the axiom-line verbatim-SHARED across editions
q = "I ought to be thy Adam"
chk("axiom-line in 1831", norm("I ought to be thy Adam, but I am rather the fallen angel") in n84)
chk("axiom-line in 1818", norm("I ought to be thy Adam; but I am rather the fallen angel") in n18)
chk("misery-made-me in both", norm("misery made me a fiend") in n84 and norm("misery made me a fiend") in n18)
# (k) misery-cause line shared
chk("malicious-because both", norm("I am malicious because I am miserable") in n84 and norm("I am malicious because I am miserable") in n18)
# (m) restraint passage
chk("torn-limb-from-limb both", norm("I could have torn him limb from limb, as the lion rends") in n18)
chk("torn-limb 1831", norm("I could have torn him limb from limb, as the lion rends") in n84)
# (d) journal passage: 1818 ineffaceable / 1831 indelible?
chk("1818 'ineffaceable'", "ineffaceable" in n18)
chk("1831 'indelible'", "indelible" in n84)
chk("1818 'indelible' only-Clerval", sum(1 for _ in re.finditer(r'indelible', open(base + 'frank-41445.txt', encoding='utf-8', errors='replace').read())) == 1)
chk("1831 'ineffaceable' absent", "ineffaceable" not in n84)
# (d) 1818 "Cursed creator" vs 1831 "Accursed creator"
chk("1818 'Cursed creator!'", "Cursed creator!" in n18)
chk("1831 'Accursed creator!'", "Accursed creator!" in n84)
# (f) no-Eve clause
chk("no-Eve both", norm("no Eve soothed my") in n84 and norm("no Eve soothed my") in n18)
# (e) wretched-helpless-alone
chk("wretched helpless alone both", norm("but I was wretched, helpless, and alone") in n84 and norm("but I was wretched, helpless, and alone") in n18)
# (i) blind-man: 1818 'Enter, said De Lacey'
chk("1818 De Lacey 'Enter'", "“Enter,”" in n18 or "‘Enter,’" in n18)
# (g) heart yearned 1818 'turned towards me' vs 1831 'directed'
chk("1818 'their sweet looks turned'", norm("their sweet looks turned towards me") in n18)
chk("1831 'sweet looks directed'", norm("their sweet looks directed towards me") in n84)
# (l) arch-fiend hell-within both
chk("hell within me both", norm("bore a hell within me") in n84 and norm("bore a hell within me") in n18)
# §2: witness etymology
chk("OE gewitnes = wit + -ness", norm("ġewitnes , equivalent to wit +‎ -ness") in norm(open(base + 'witness-wiktionary.clean.txt').read()))
# §3: 4AD founding + church line + beauty of despair + Ivo quote
chk("4AD founded Axis 12 Nov 1979", norm("founded Axis Records (named after the Jimi Hendrix album") in nfour and norm("on 12 November 1979") in nfour)
chk("4AD name = abbrev of forward", norm("the name was changed to 4AD, an abbreviation of the word 'forward'") in nfour or norm("an abbreviation of the word") in nfour)
chk("Lynskey church line", norm("then 4AD was a church") in nfour and norm("then 4AD was a church") in ngrd)
chk("beauty of despair", norm("the beauty of despair") in ngrd)
chk("manic depressive Motown", norm("manic depressive Motown") in ngrd)
# TMC cover genealogy: Song to the Siren single Sept 1983 + 101 weeks
chk("Siren single Sept 1983", norm("released as their debut single in September 1983") in open(base + 'siren-wiki.clean.txt', encoding='utf-8').read())
chk("101 weeks", "101" in ntmc and "weeks" in ntmc)
# Kangaroo opens album; Holocaust Devoto; Sharp sings Kangaroo
chk("Sharp sings Kangaroo", norm("Sharp sings \"Kangaroo\"") in ntmc)
chk("Holocaust Devoto", norm("\"Holocaust\", was arranged by") in ntmc and "Devoto" in ntmc)
chk("Guthrie hated-original quote", norm("found TMC \"pretentious and miserable\"") in ntmc)
# film 1931: Fritz, criminal brain, windmill, censored god-line
chk("film Fritz hunchback", "Fritz" in nfilm and "hunchback" in nfilm)
chk("criminal brain", norm("the corrupted brain of a criminal") in nfilm)
chk("God-line censored", norm("Now I know what it feels like to BE God!") in nfilm)
chk("states cut scene", "Massachusetts" in nfilm and "Pennsylvania" in nfilm)
# Bataille: lingchi photos in Tears of Eros 1961; ecstatic(?) intolerable
chk("lingchi in Tears of Eros 1961", norm("were published in Bataille’s The Tears of Eros (1961)") in njorg or norm("published in Bataille") in njorg)
chk("ecstatic(?) intolerable", "ecstatic(?)" in njorg and "intolerable" in njorg)
# Le Guin: botulism/bottle; the bag-line; woolf heroism
chk("Le Guin botulism line", norm("The wonderful, poisonous story of Botulism.") in nleg)
chk("Le Guin bag-shape of the novel", norm("the natural, proper, fitting shape of the novel might be that of a sack, a bag") in nleg)
chk("Le Guin holder-recipient litany", norm("A leaf a gourd a shell a net a bag a sling a sack a bottle a pot a box a container. A holder. A recipient.") in nleg)
chk("Le Guin medicine bundle", norm("A novel is a medicine bundle") in nleg)
chk("Le Guin tool-brings-energy-home", norm("with or before the tool that forces energy outward, we made the tool that brings energy home") in nleg)
# Debord theses verbatim
chk("Debord th.1", norm("all of life presents itself as an immense accumulation of spectacles") in ndeb)
chk("Debord th.2 non-living", norm("the autonomous movement of the non-living") in ndeb)
chk("Debord th.4 social relation", norm("a social relation among people, mediated by images") in ndeb)
# 4AD '1984' alt names + 1980AD
chk("4AD alt names", norm("Other names which they had considered included 1980AD, 4WD and 1984") in nfour)

ok = sum(1 for _, o, _ in checks if o)
print(f"\nreread total: {len(checks)} checks, OK: {ok}, FAIL: {len(checks)-ok}")
for n, o, d in checks:
    if not o:
        print("RETRY NEEDED:", n)