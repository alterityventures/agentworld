#!/usr/bin/env python3
"""The escapes are \\xc2\\x92 — UTF-8 for U+0092 written as literal text
'\\xc2\\x92' (backslash c 2 backslash x 9 2). The clean file contains these
as LITERAL BACKSLASH SEQUENCES (they were never decoded; clean_brassier's
octal regex only handled \\NNN). Decode \\xc2\\xNN and \\xc3\\xNN pairs."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()

# literal \xc2\x92 style sequences -> unicode char
def decode_cx(m):
    try:
        return bytes([int(m.group(1), 16), int(m.group(2), 16)]).decode('utf-8', 'replace')
    except Exception:
        return m.group(0)

bqn = re.sub(r'\\x(c[0-9a-fA-F])\\x([0-9a-fA-F]{2})', decode_cx, bq)
# remaining \xNN single-byte (latin-1 range)
bqn = re.sub(r'\\x([0-9a-fA-F]{2})', lambda m: chr(int(m.group(1), 16)), bqn)
# octal
bqn = re.sub(r'\\(\d{3})', lambda m: chr(int(m.group(1), 8)), bqn)
bqn = re.sub(r'\\\\(\w)', r'\1', bqn)

open('brassier-nihil-unbound-decoded.txt', 'w').write(bqn)
sq = re.sub(r'\s+', '', bqn).replace('alrready', 'already')

def check(label, anchor):
    ok = anchor in sq
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    return ok

r = []
r.append(check('B1 naive acceptation', 'nihilisminitsmost\u2018naive\u2019acceptation:existenceisworthless'))
r.append(check('B2 celebrated', 'Thedisenchantmentoftheworlddeservestobecelebratedasanachievementofintellectualmaturity,notbewailedasadebilitatingimpoverishment'))
r.append(check('B4 indifferent/oblivious', 'isindifferenttoourexis-tenceandoblivioustothe\u2018values\u2019and\u2018meanings\u2019whichwewoulddrapeoveritinordertomakeitmorehospitable.Natureisnotouroranyone\u2019shome,noraparticularlybeneficentprogenitor'))
r.append(check('B8 insect waking dream', 'humanreasonisrevealedtohavebeenaninsect\u2019swakingdream'))
r.append(check('B3 corollary', 'unavoidablecorollaryoftherealistconvictionthatthereisamind-independentreality'))
r.append(check('B5 thinking interests', 'Thinkinghasintereststhatdonotcoincidewiththoseofliving'))
r.append(check('B6 meaning of being', 'meaningofbeingmustbeabandonedasanantiquatedsuperstition'))
r.append(check('B7 nothing ever meant', 'nothinghasevermeantanything'))
r.append(check('B9 algorithmic compulsion', 'convertingthinkingintoalgorithmiccompulsion:theinorganicmimingoforganicreason'))
r.append(check('B10 artificialization', 'theartificializationofintelligence,theconversionoforganicendsintotechnicalmeansandviceversa'))
r.append(check('B11 purposeless intelligence', 'purposelessintelligencesupplantsallreasonableends'))
r.append(check('B12 binding of extinction', 'philosophyachievesabindingofextinction,throughwhichthewilltoknowisfinallyrenderedcommensuratewiththein-itself'))
r.append(check('B13 organon (conclusion, contiguous on p.239)', 'philosophyisneitheramediumofaffirmationwithoutcorrespondencenorasourceofjustification,butrathertheorganonofextinction'))
r.append(check('B14 dead already', 'everythingisdeadalready'))
r.append(check('B15 Ligotti epigraph', 'Thereisnothingtodoandthereisnowheretogo'))
r.append(check('B16 Weinberg epigraph', 'Themoretheuniverseseemscomprehensible,themoreitalsoseemspointless'))

print(f"\nALL 16: {sum(1 for x in r if x)}/{len(r)} GREEN")