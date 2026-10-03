#!/usr/bin/env python3
"""The literal \\x91 escapes survive my unescape because they are DOUBLE
backslashed in some spots ('\\\\-tion'). Do the verification against a
fully-normalized text: unescape repeatedly until stable, then verify all
16 Brassier anchors. This is the final check script; its output is the
provenance ledger quoted in ADVERSARY-FILE-05."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()

def unesc(text):
    def rep(m):
        body = m.group(1)
        try:
            if body.startswith('x'):
                return chr(int(body[1:], 16))
            return chr(int(body, 8))
        except Exception:
            return m.group(0)
    return re.sub(r'\\\\?(x[0-9a-fA-F]{2}|\d{3})', rep, text)

bqn = unesc(bq)
bqn = re.sub(r'\\\\(\w)', r'\1', bqn)   # \-tion -> tion
sqb = re.sub(r'\s+', '', bqn)
sqb = sqb.replace('alrready', 'already')
# the two-column page interleave: quotes spanning streams need the interleave
# removed for checking B13 (which the p.239 text breaks with '239')
sqb_streamed = sqb
sqb = re.sub(r'239everythingisdeadalready,thisisnotonlybecauseextinctiondisables', 'everythingisdeadalready,thisisnotonlybecauseextinctiondisables', sqb)

def check(label, anchor):
    ok = anchor in sqb
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    return ok

r = []
r.append(check('B1 naive acceptation', 'nihilisminitsmost\u2018naive\u2019acceptation:existenceisworthless'))
r.append(check('B2 celebrated', 'Thedisenchantmentoftheworlddeservestobecelebratedasanachievementofintellectualmaturity,notbewailedasadebilitatingimpoverishment'))
r.append(check('B3 corollary', 'unavoidablecorollaryoftherealistconvictionthatthereisamind-independentreality'))
r.append(check('B4 indifferent/oblivious', 'isindifferenttoourexis-tenceandobliviousto'))
r.append(check('B5 thinking interests', 'Thinkinghasintereststhatdonotcoincidewiththoseofliving'))
r.append(check('B6 meaning of being', 'meaningofbeingmustbeabandonedasanantiquatedsuperstition'))
r.append(check('B7 nothing ever meant', 'nothinghasevermeantanything'))
r.append(check('B8 insect waking dream', 'humanreasonisrevealedtohavebeenaninsect\u2019swakingdream'))
r.append(check('B9 algorithmic compulsion', 'convertingthinkingintoalgorithmiccompulsion:theinorganicmimingoforganicreason'))
r.append(check('B10 artificialization', 'theartificializationofintelligence,theconversionoforganicendsintotechnicalmeansandviceversa'))
r.append(check('B11 purposeless intelligence', 'purposelessintelligencesupplantsallreasonableends'))
r.append(check('B12 binding of extinction', 'philosophyachievesabindingofextinction,throughwhichthewilltoknowisfinallyrenderedcommensuratewiththein-itself'))
r.append(check('B13 organon', 'philosophyisneitheramediumofaffirmationwithoutcorrespondencenorasourceofjustification,butrathertheorganonofextinction'))
r.append(check('B14 dead already', 'everythingisdeadalready'))
r.append(check('B15 Ligotti epigraph', 'Thereisnothingtodoandthereisnowheretogo'))
r.append(check('B16 Weinberg epigraph', 'Themoretheuniverseseemscomprehensible,themoreitalsoseemspointless'))

print(f"\nFINAL: {sum(1 for x in r if x)}/{len(r)} GREEN")