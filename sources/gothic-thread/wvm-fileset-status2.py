# FIX: git ls-files runs from the wrong cwd in the last probe (agentworld, not agentworld/sources)
# wvm-fileset-status2.py
import subprocess, os

AW = '/Users/curtisfox/agentworld'
def git_out(*args):
    r = subprocess.run(['git', '-C', AW] + list(args), capture_output=True, text=True)
    return r.stdout

tracked = set(git_out('ls-files', '--', 'sources/gothic-thread/').strip().split('\n'))
tracked = {t for t in tracked if t}
print('tracked count:', len(tracked))
status = git_out('status', '--porcelain', '--', 'sources/gothic-thread/').strip()
print('status lines now:')
print(status if status else '(clean)')

mine = [
    'witness-vs-manufacture.md', 'append-notes-run63.py',
    'add-sources-master-gothic.py', 'wvm-fileset-status.py',
    'frank-84.txt', 'frank-41445.txt', 'verify-wvm-final.py',
    'frisson-unread-do-not-mine',
]
for f in mine:
    p = 'sources/gothic-thread/' + f
    print(f, '->' , 'tracked' if p in tracked else 'NOT tracked')