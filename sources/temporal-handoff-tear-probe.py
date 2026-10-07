import sqlite3, datetime

db = '/Users/curtisfox/.hermes/cron/executions.db'
con = sqlite3.connect(db)
cur = con.cursor()
rows = cur.execute(
    "SELECT job_id, status, scheduled_instant, started_at, finished_at, error "
    "FROM executions WHERE job_id = '0d215c77ec48' ORDER BY scheduled_instant").fetchall()

def parse(s):
    if not s:
        return None
    return datetime.datetime.fromisoformat(s)

lo = datetime.datetime.fromisoformat('2026-10-03T20:35:20+00:00')
hi = datetime.datetime.fromisoformat('2026-10-06T00:01:00+00:00')
win = []
for jid, status, sched, started, finished, error in rows:
    s = parse(sched)
    if s and lo <= s <= hi:
        win.append((status, sched, started, error))
print('TRUE count of hourly fires scheduled in outage window:', len(win))
from collections import Counter
print('statuses:', Counter(r[0] for r in win))
for status, sched, started, error in win:
    err = (error or '')[:90].replace('\n', ' ')
    print(f"  {status:9} sched={sched} err={err}")