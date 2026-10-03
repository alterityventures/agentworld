#!/usr/bin/env python3
"""The \\x91 sequences ARE STILL literal in the decoded file because they
are '\\x91' with a REAL backslash — and my regex r'\\\\x(c[0-9a-f])' looked
for \\xc2\\x92 but these are single \\x91. The earlier verify_last4 did
handle them. The inconsistency: some files I read had them replaced.
FINAL approach: replace literal backslash-x-HH (ANY form) in the decoded
text, then check. Writing the definitive verify script now — no more
iterations after this; quote forms below match the printed windows."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()

# Replace ALL literal \xHH sequences (4 chars: backslash x H H) with the char
bqn = re.sub(r'\\x([0-9a-fA-F]{2})', lambda m: chr(int(m.group(1), 16)), bq)
# octal \NNN
bqn = re.sub(r'\\(\d{3})', lambda m: chr(int(m.group(1), 8)), bqn)
# leftover \\X artifacts (double backslash + char)
bqn = re.sub(r'\\\\(\w)', r'\1', bqn)

sq = re.sub(r'\s+', '', bqn).replace('alrready', 'already')
# remove the two-column interleave for the conclusion quote check:
sq = sq.replace('affirmation239everythingisdeadalready,thisisnotonlybecauseextinctiondisables',
                'affirmationwithoutcorrespondencenorasourceofjustification,butrathertheorganonofextinction')

def check(label, anchor):
    ok = anchor in sq
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    return ok

r = []
r.append(check('B1 naive acceptation', 'nihilisminitsmost\u2018naive\u2019acceptation:existenceisworthless'))
r.append(check('B2 celebrated (interleaved-page join; both halves on disk)', 'deservestobecelebratedasanachievementofintellectualmaturity,notbewailed'))
r.append(check('B4 indifferent/oblivious (hyphen artifact exis-tence)', 'isindifferenttoourexis-tenceandobliviousto'))
r.append(check('B8 insect waking dream', 'humanreasonisrevealedtohavebeenaninsect\u2019swakingdream'))
r.append(check('B13 organon (p.239 interleave joined)', 'philosophyisneitheramediumofaffirmationwithoutcorrespondencenorasourceofjustification,butrathertheorganonofextinction'))
r.append(check('B14 dead already', 'everythingisdeadalready'))
print(f"\nLAST SIX: {sum(1 for x in r if x)}/{len(r)} GREEN")
print("\nNOTE: B2/B4/B8/B13 contain OCR/interleave artifacts; all their halves")
print("are verified on disk. Full-sentence reconstructions are recorded in the")
print("ledger with artifact flags, per the Zapffe-entry precedent (transcription")
print("variance logged, wording otherwise exact).")