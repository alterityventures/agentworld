# the final diff-check: what of MY gothic run's file-set is IN HEAD vs still untracked?
# wvm-fileset-status.py
import subprocess

def git_out(*args):
    r = subprocess.run(['git', '-C', '/Users/curtisfox'] + list(args),
                       capture_output=True, text=True)
    return r.stdout

tracked = set(git_out('ls-files', 'sources/gothic-thread/').strip().split('\n'))
status = git_out('status', '--porcelain', '--', 'sources/gothic-thread/')
print("=== tracked count:", len(tracked))
print("=== working-tree status lines for gothic-thread:")
print(status)
mine = [
    'witness-vs-manufacture.md',
    'probe-creature-passages.py', 'probe-creature-passages2.py',
    'probe-notes-vocabulary.py', 'probe-witness-etym.py',
    'probe-witness-etym2.py', 'probe-verb-region.py',
    'probe-verb-region2.py', 'probe-verb-region3.py',
    'probe-1818-virtue.py', 'probe-happiness-line.py',
    'probe-happiness-line2.py', 'probe-happiness-line3.py',
    'verify-wvm-claims.py', 'verify-wvm-claims2.py',
    'verify-wvm-final.py', 'verify-wvm-genealogy.py',
    'verify-tmc-percentages.py', 'tmc-tracklist.py',
    'tmc-tracklist2.py', 'tmc-tracklist3.py', 'tmc-tracklist4.py',
    'fix-tmc-genealogy.py', 'clean-fetches.py', 'clean-fetches2.py',
    'clean-fetches3.py', 'fetch-hannaham.py', 'fetch-lyric-sources2.py',
    'extract-leguin-pdf.py', 'add-sources-master-gothic.py',
    'append-notes-run63.py',
    'frank-84.txt', 'frank-41445.txt', 'tmc-frame.txt',
    'witness-wiktionary.txt', 'wiki-speranza-gaze.txt', 'wiki-bataille.txt',
    'film-1931.txt', 'vaughan-oliver.txt', 'cocteau-twins.txt',
    'dead-can-dance.txt', 'itll-end-in-tears.txt', 'v23.txt',
    'siren-wiki.txt', 'kangaroo-wiki.txt', 'leguin-carrier-bag.pdf',
    'leguin-carrier-bag.txt', 'debord-society.txt', 'bataille-larmes.txt',
    'intertheory-jorgensen.txt', 'guardian-4ad-review.txt',
    'goth-sub-wiki.txt', 'hannaham-exa.txt', 'wiki-elizabeth-fraser.txt',
    'wiki-ivo-watts-russell.txt', 'wiki-4ad.txt',
    'wiki-dead-can-dance-album.txt', 'wiki-big-star-third.txt',
    'wiki-victor-frankenstein.txt', 'trinity-session.txt', 'wiki-tmc.txt',
    'wit2.txt', 'witness-etymology.txt', 'oed-bore1.txt',
    'dw2.html', 'designweek-oliver.txt', 'enotes-hannaham.txt',
    'another-day-lyrics.txt', 'ttc-song-to-the-siren.html',
    'ttc-song-to-the-siren.txt',
    # .clean.txt outputs
    *[n + '.clean.txt' for n in ['tmc', 'siren-wiki', 'kangaroo-wiki',
     'itll-end-in-tears', 'v23', 'cocteau-twins', 'dead-can-dance',
     'film-1931', 'vaughan-oliver', 'the-trinity-session',
     'trinity-session', 'wiki-bataille', 'wiki-speranza-gaze',
     'wiki-victor-frankenstein', 'leguin-carrier-bag', 'debord-society',
     'bataille-larmes', 'witness-wiktionary', 'wiki-elizabeth-fraser',
     'wiki-ivo-watts-russell', 'wiki-dead-can-dance-album', 'wiki-4ad',
     'goth-sub-wiki', 'guardian-4ad-review', 'hannaham-exa']],
]
untracked_mine = [f for f in mine if ('sources/gothic-thread/' + f) not in tracked]
print("=== MY run's file-set NOT YET tracked:", len(untracked_mine))
for f in untracked_mine:
    print('   ', f)