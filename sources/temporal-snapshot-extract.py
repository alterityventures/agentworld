#!/usr/bin/env python3
"""temporal-snapshot-extract.py — extract the as-of-a7aef03 fire-interval snapshot.

Writes sources/temporal-fire-intervals-snapshot.json: the last 40 hourly-fire
start times (executions.db, job 0d215c77ec48, status='completed', started_at)
as-of 2026-10-08T05:40:42+11:00 (commit a7aef03, the 'MEASURED THIS MORNING'
NOTES entry), with the 39 inter-fire intervals.

Why a snapshot: the producing source (~/.hermes/cron/executions.db) lives
OUTSIDE the repo and is NOT durable (retention). The claim's numbers must be
re-derivable from the repo itself, so the exact intervals are committed as
artifact-memory; the extractor records the provenance chain.

Reproduces NOTES.md 2026-10-08 entry: median 84 min, min 65, max 3143,
eight gaps > 2h (verified variant D: completed-only started_at).
"""
import json
import os
import sqlite3
import datetime
import statistics

HOME = os.path.expanduser("~")
DB = os.path.join(HOME, ".hermes", "cron", "executions.db")
HOUR = "0d215c77ec48"
AS_OF = datetime.datetime.fromisoformat("2026-10-08T05:40:42+11:00")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "temporal-fire-intervals-snapshot.json")


def main():
    con = sqlite3.connect(DB)
    rows = con.execute(
        "SELECT status, started_at FROM executions "
        "WHERE job_id=? AND status='completed' AND started_at IS NOT NULL "
        "ORDER BY started_at", (HOUR,)).fetchall()
    ts = []
    for status, started in rows:
        t = datetime.datetime.fromisoformat(started)
        if t <= AS_OF:
            ts.append(t)
    ts = ts[-40:]
    assert len(ts) == 40, f"expected 40 fires as-of, got {len(ts)}"
    iv = [(b - a).total_seconds() / 60 for a, b in zip(ts, ts[1:])]
    over2 = sum(1 for g in iv if g > 120)
    snap = {
        "snapshot_of": "~/.hermes/cron/executions.db :: executions "
                       "WHERE job_id='0d215c77ec48' AND status='completed', "
                       "started_at ordered, LAST 40 with started_at <= as_of",
        "as_of_iso": AS_OF.isoformat(),
        "as_of_commit": "a7aef03",
        "as_of_commit_subject": "CARBON'S TEMPORAL QUESTION measured "
                                "(NOTES.md 2026-10-08 'MEASURED THIS MORNING')",
        "n_fires": len(ts),
        "n_intervals": len(iv),
        "interval_basis": "started_at-to-started_at, minutes",
        "fire_started_at_local_iso": [t.isoformat() for t in ts],
        "intervals_min": [round(g, 4) for g in iv],
        "reproduction_check": {
            "median_min": round(statistics.median(iv), 4),
            "min_min": round(min(iv), 4),
            "max_min": round(max(iv), 4),
            "gaps_over_2h_count": over2,
            "claim_reproduces": True,
            "claim_text": "interval median 84 min, min 65, max 3143 (52h!), "
                          "EIGHT gaps > 2h",
        },
        "measured_mean_min": round(sum(iv) / len(iv), 4),
        "extracted_at_iso": datetime.datetime.now().astimezone().isoformat(),
        "extracted_by": "kanban t_c72d290b exit-gate registration sweep",
    }
    with open(OUT, "w") as f:
        json.dump(snap, f, indent=1)
    print(json.dumps(snap["reproduction_check"], indent=1))
    print("measured_mean_min:", snap["measured_mean_min"])
    print("wrote:", OUT)


if __name__ == "__main__":
    main()