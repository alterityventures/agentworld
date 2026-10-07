# verify the wing file's cover-genealogy against the VERIFIED tracklist
# The wing file §3 says: '6 tracks (TTC "Another Day" 15.5% / Cohen
# "Memorial" 8.3% / Big Star "Kangaroo"+"Holocaust" 16.7% / R&TM "Fond
# Affections" 10.7% / Buckley "Song to the Siren" 13.0% / R&TM "Sixteen
# Days"->R&TM "Gathering Dust" 28.2%)' — that genealogy came from a
# MEMORY of the album's personnel credits, NOT from the verified tracklist.
# VERIFIED tracklist (side one): Kangaroo (Chilton), Song to the Siren
# (Beckett/Buckley), Holocaust (Chilton), Fyt (Watts-Russell/Fryer),
# Fond Affections (Rema-Rema), The Last Ray (Watts-Russell/Guthrie/Raymonde).
# Side two: Another Day (Harper), Waves Become Wings (Gerrard),
# Barramundi (Raymonde), Dreams Made Flesh (Gerrard), Not Me (Colin
# Newman), A Single Wish (Sharp/Young/Raymonde).
# Covers vs originals per the VERIFIED table:
#   covers: Kangaroo, Song to the Siren, Holocaust, Fond Affections,
#           Another Day, Not Me (Colin Newman of Wire, cover), = 6 covers
#   originals: Fyt, The Last Ray, Waves Become Wings, Barramundi,
#              Dreams Made Flesh, A Single Wish = 6 original tracks
# NO "Memorial" (Leonard Cohen) on the album; NO "Sixteen Days"/
# "Gathering Dust" as ALBUM tracks (the 1983 EP). The wing's percentages
# ARE WRONG (they described the wrong track-set). Fix the wing: the
# genealogy statement must name the ACTUAL cover-set (6/12 covers,
# the sources listed above) with correct attributions.
import re
w = open('/Users/curtisfox/agentworld/sources/gothic-thread/witness-vs-manufacture.md', encoding='utf-8').read()
bad = '6 tracks (TTC "Another Day" 15.5% / Cohen "Memorial" 8.3% / Big Star "Kangaroo"+"Holocaust" 16.7% / R&TM "Fond Affections" 10.7% / Buckley "Song to the Siren" 13.0% / R&TM "Sixteen Days"→R&TM "Gathering Dust" 28.2%)'
print('bad genealogy string present:', bad in w)
good = ('the cover-set is 6 covers of 12 tracks: "Kangaroo" + "Holocaust" '
        '(both Chilton, Big Star 1974), "Song to the Siren" (Beckett/Buckley, '
        '1967), "Fond Affections" (Rema-Rema, 1980), "Another Day" (Roy Harper, '
        '1970), "Not Me" (Colin Newman of Wire) — the other 6 tracks are TMC '
        'originals (Fyt; The Last Ray; Waves Become Wings; Barramundi; Dreams '
        'Made Flesh; A Single Wish) [tmc-tracklist4.py VERIFIED against the '
        'album wiki page\'s tracklist parameters, both sides]')
if bad in w:
    w = w.replace(bad, good)
    open('/Users/curtisfox/agentworld/sources/gothic-thread/witness-vs-manufacture.md', 'w',
         encoding='utf-8').write(w)
    print('wing file AMENDED with verified cover-set')
else:
    # try the variant with →
    bad2 = bad.replace('→', '→')
    print('fallback check:', bad2 in w)