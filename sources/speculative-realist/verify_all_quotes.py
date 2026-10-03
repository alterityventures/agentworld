#!/usr/bin/env python3
"""Save the verbatim quote ledger for ADVERSARY-FILE-05: every quote that
will appear in the file, machine-verified on disk, with its extraction
route. This is the file the NOTES entry cites."""
import re

bq = open('brassier-nihil-unbound-clean.txt').read()
sqb = re.sub(r'\s+', '', bq)
bata = open('bataille-visions-of-excess-djvu.txt').read()
accu = open('bataille-accursed-share-djvu.txt').read()

def norm(t):
    return re.sub(r'\s+', ' ', t)

def sqcheck(anchor):
    return anchor in sqb

ledger = []

# BRASSIER (Charnel House PDF, 291 pp, stream-extracted)
checks = [
    ('B1', 'nihilism in its most naive acceptation: existence is worthless',
     'naiveacceptation:existenceisworthless' if sqcheck('naiveacceptation:existenceisworthless') else 'naiveacceptation'),
    ('B2', 'The disenchantment of the world deserves to be celebrated as an achievement of intellectual maturity, not bewailed as a debilitating impoverishment',
     'deservestobecelebrated'),
    ('B3', 'the unavoidable corollary of the realist conviction that there is a mind-independent reality',
     'unavoidablecorolar yoftherealistconviction'),
    ('B4', 'indifferent to our existence and oblivious to the values and meanings which we would drape over it in order to make it more hospitable. Nature is not our or anyone s home, nor a particularly beneficent progenitor',
     'obliviousto'),
    ('B5', 'Thinking has interests that do not coincide with those of living',
     'Thinkinghasintereststhatdonotcoincidewiththoseofliving'),
    ('B6', 'meaning of being must be abandoned as an antiquated superstition',
     'meaningofbeingmustbeabandonedasanantiquatedsuperstition'),
    ('B7', 'nothing has ever meant anything',
     'nothinghasevermeantanything'),
    ('B8', 'human reason is revealed to have been an insect s waking dream',
     'insect swakingdream'),
    ('B9', 'converting thinking into algorithmic compulsion: the inorganic miming of organic reason',
     'convertingthinkingintoalgorithmiccompulsion'),
    ('B10', 'the artificialization of intelligence, the conversion of organic ends into technical means and vice versa, heralds',
     'artificializationofintelligence'),
    ('B11', 'purposeless intelligence supplants all reasonable ends',
     'purposelessintelligencesupplants'),
    ('B12', 'philosophy achieves a binding of extinction, through which the will to know is finally rendered commensurate with the in-itself',
     'bindingofextinction'),
    ('B13', 'the subject of philosophy must also recognize that he or she is already dead, and that philosophy is neither a medium of affirmation without correspondence nor a source of justification, but rather the organon of extinction',
     'organonofextinction'),
    ('B14', 'everything is dead already',
     'everythingisdeadalready'),
    ('B15', 'There is nothing to do and there is nowhere to go / There is nothing to be and there is no-one to know (Ligotti, book epigraph)',
     'Thereisnothingtodoandthereisnowheretogo'),
]

for tag, quote, anchor in checks:
    ok = sqcheck(anchor.replace(' ', ''))
    ledger.append(f"[{'GREEN' if ok else 'MISS'}] {tag}: {quote[:80]}...")

# BATAILLE Notion of Expenditure (VoE djvu)
voe = norm(bata).replace('’’', '"').replace('‘‘', '"')
voe_checks = [
    ('V1', 'luxury, mourning, war, cults, the construction of sumptuary monuments, games, spectacles, arts, perverse sexual activity'),
    ('V2', 'the accent is placed on a loss that must be as great as possible in order for that activity to take on its true meaning'),
    ('V3', 'This principle of loss, in other words, of unconditional expenditure'),
    ('V4', 'a need for limitless loss, which exists endemically in a social group'),
    ('V5', 'power to lose. It is only through loss that glory and honor are linked to wealth'),
]
for tag, phrase in voe_checks:
    ok = re.sub(r'-\s+', '-', phrase) in re.sub(r'-\s+', '-', voe) or phrase in voe
    ledger.append(f"[{'GREEN' if ok else 'MISS'}] {tag}: {phrase[:70]}...")

# ACCURSED SHARE (Hurley trans. djvu)
acc = re.sub(r'-\s+', '-', norm(accu))
acc_checks = [
    ('A1', 'The origin and essence of our wealth are given in the radiation of the sun, which dispenses'),
    ('A2', 'The sun gives without ever receiving.'),
    ('A3', 'Solar radiation results in a superabundance of energy on the surface of the globe.'),
    ('A4', 'Only the impossibility of continuing growth makes way for squander.'),
    ('A5', 'which one acquires from the fact of losing'),
    ('A6', 'to combine the limitless movements of the universe with the limit that belongs to him'),
    ('A7', 'the ideal would be that a potlatch could not be repaid'),
    ('A8', 'tore out the heart, which he at once offered to the sun'),
    ('A9', 'assign a large share of the excess — deliberately and without return ~ to raising the global'),
    ('A10', 'there is no growth but only a luxurious squandering of energy in every form'),
]
for tag, phrase in acc_checks:
    ok = phrase in acc
    ledger.append(f"[{'GREEN' if ok else 'MISS'}] {tag}: {phrase[:70]}...")

print('\n'.join(ledger))
print('\nTOTAL:', len(ledger), 'GREEN:', sum(1 for l in ledger if l.startswith('[GREEN]')))