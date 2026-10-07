# re-verify whole wing file for remaining unverified/phantom claims
# verify-wvm-genealogy.py — final read-back of §3's genealogy assertions
import re

base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
w = open(base + 'witness-vs-manufacture.md', encoding='utf-8').read()
tmc = open(base + 'itll-end-in-tears.clean.txt', encoding='utf-8').read()

norm = lambda s: re.sub(r'\s+', ' ', s)
ntmc = norm(tmc)

checks = [
  ("album opens with Kangaroo", norm("The album opens with \"Kangaroo\"") in ntmc),
  ("Siren best-known track", norm("best-known track") in ntmc),
  ("Fraser Siren + Another Day vocals", norm("Fraser provides vocals for the covers of") in ntmc),
  ("Kangaroo was a single Aug 1984", norm("released August 1984") in ntmc or "August 1984" in ntmc),
  ("Watts-Russell damage quote", norm("the inevitable damage that love causes") in ntmc),
  ("Fraser becomes the siren", norm("she becomes the siren") in ntmc),
  ("side two originals stated", norm("side two contains original tracks composed by Raymonde and Gerrard") in ntmc),
  ("Not Me Colin Newman in tracklist", '"title5":{"wt":"Not Me"}' in open(base + 'itll-end-in-tears.txt', encoding='utf-8', errors='replace').read()),
  ("Fyt is Watts-Russell/Fryer original", '"writer4":{"wt":"[[Ivo Watts-Russell]], [[John Fryer (producer)|John Fryer]]"' in open(base + 'itll-end-in-tears.txt', encoding='utf-8', errors='replace').read()),
]
ok = 0
for name, okx in checks:
    print(('OK  ' if okx else 'FAIL'), name)
    ok += okx
print(f"\ngenealogy re-verify: {ok}/{len(checks)}")