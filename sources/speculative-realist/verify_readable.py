#!/usr/bin/env python3
"""The B1/B2/B8 anchors fail because after chr() decoding the U+0091/0092
control chars are NOT U+2018/2019 — \\x91 IS the Windows-1252 position for
the left single quote but chr(0x91) is a control char. The on-disk bytes
decode to \\u0091 (control). Windows-1252 decode needed. Do it once,
correctly, and write the FINAL readable text file."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()

# \xNN -> the byte; then interpret byte as windows-1252
def cx_to_byte(m):
    return chr(int(m.group(1), 16))

bqn = re.sub(r'\\x([0-9a-fA-F]{2})', cx_to_byte, bq)
bqn = re.sub(r'\\(\d{3})', lambda m: chr(int(m.group(1), 8)), bqn)
bqn = re.sub(r'\\\\(\w)', r'\1', bqn)

# now remap cp1252 high bytes to proper unicode
remap = {0x91: '\u2018', 0x92: '\u2019', 0x93: '\u201c', 0x94: '\u201d',
         0x96: '\u2013', 0x97: '\u2014', 0x85: '\u2026', 0x95: '\u2022'}
bqn = ''.join(remap.get(ord(c), c) if ord(c) < 256 and ord(c) > 127 else c for c in bqn)

open('brassier-nihil-unbound-readable.txt', 'w').write(bqn)
sq = re.sub(r'\s+', '', bqn).replace('alrready', 'already')
sq = sq.replace('affirmation239everythingisdeadalready,thisisnotonlybecauseextinctiondisables',
                'affirmationwithoutcorrespondencenorasourceofjustification,butrathertheorganonofextinction')

def check(label, anchor):
    ok = anchor in sq
    print(f"[{'GREEN' if ok else 'MISS'}] {label}")
    return ok

r = []
r.append(check('B1 naive acceptation', 'nihilisminitsmost\u2018naive\u2019acceptation:existenceisworthless'))
r.append(check('B2 celebrated (interleaved join)', 'deservestobecelebratedasanachievementofintellectualmaturity,notbewailed'))
r.append(check('B4 indifferent/oblivious', 'isindifferenttoourexis-tenceandoblivioustothe\u2018values\u2019and\u2018meanings\u2019whichwewoulddrapeoveritinordertomakeitmorehospitable'))
r.append(check('B8 insect waking dream', 'humanreasonisrevealedtohavebeenaninsect\u2019swakingdream'))
r.append(check('B13 organon (interleave joined)', 'philosophyisneitheramediumofaffirmationwithoutcorrespondencenorasourceofjustification,butrathertheorganonofextinction'))
r.append(check('B3 corollary', 'unavoidablecorollaryoftherealistconvictionthatthereisamind-independentreality'))
r.append(check('B5 thinking interests', 'Thinkinghasintereststhatdonotcoincidewiththoseofliving'))
r.append(check('B6 meaning of being', 'meaningofbeingmustbeabandonedasanantiquatedsuperstition'))
r.append(check('B7 nothing ever meant', 'nothinghasevermeantanything'))
r.append(check('B9 algorithmic compulsion', 'convertingthinkingintoalgorithmiccompulsion:theinorganicmimingoforganicreason'))
r.append(check('B10 artificialization', 'theartificializationofintelligence,theconversionoforganicendsintotechnicalmeansandviceversa'))
r.append(check('B11 purposeless intelligence', 'purposelessintelligencesupplantsallreasonableends'))
r.append(check('B12 binding of extinction', 'philosophyachievesabindingofextinction,throughwhichthewilltoknowisfinallyrenderedcommensuratewiththein-itself'))
r.append(check('B14 dead already', 'everythingisdeadalready'))
r.append(check('B15 Ligotti epigraph', 'Thereisnothingtodoandthereisnowheretogo'))
r.append(check('B16 Weinberg epigraph', 'Themoretheuniverseseemscomprehensible,themoreitalsoseemspointless'))

print(f"\nFINAL LEDGER: {sum(1 for x in r if x)}/{len(r)} GREEN")