#!/usr/bin/env python3
"""temporal-handoff.py — the TEMPORAL-HANDOFF RULE instrument (agentworld).

Reads the last write-time of NOTES.md from git (the precise anchor) with
the file's newest dated heading as a textual reference, computes elapsed
wall-time, probes macOS power events for a gap-cause best-guess, and
prints the ONE-LINE result that every session/cron entry opens with
(kanban t_b841e1e8, 2026-10-08):

    (elapsed since last entry: 1d 3h 14m; gap-cause: laptop-shut [best-guess])

READ-ONLY: never writes NOTES.md. Each session/cron instance appends the
line itself via anchored patch (NOTES.md append-only rails, 2026-10-07).

Gap-cause ladder (all labels best-guesses; an instance may refine with
carbon's own word when known):
  run-adjacent (<2h)   — fire-adjacent continuity
  sleep/wake events    — machine on, lid/idle sleeps inside the gap
  machine-on, none     — machine awake through gap; cause unrecorded
  no log events        — machine down for (part of) the gap → laptop-shut?
  unprobed             — pmset unavailable or skipped (--no-pmset)

Usage:
  python3 temporal-handoff.py [--dir DIR] [--json] [--no-pmset]
"""

import argparse
import datetime
import json
import os
import re
import subprocess
import sys

PM_RE = re.compile(
    r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+\S+\s+"
    r"(Sleep|Wake|DarkWake|Standby|Boot|Shutdown|Full\sWake|HID\sShutdown)")


def run(cmd, timeout=45):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout.strip(), p.stderr.strip()
    except Exception as e:  # noqa: BLE001 — instrument must never crash a fire
        return 1, "", f"{type(e).__name__}: {e}"


def human(dt):
    total = int(abs(dt.total_seconds()))
    d, rem = divmod(total, 86400)
    h, rem = divmod(rem, 3600)
    m = rem // 60
    if d >= 1:
        return f"{d}d {h}h"
    if h >= 1:
        return f"{h}h {m}m"
    return f"{m}m"


def newest_heading(path):
    """Latest DATED '## YYYY-MM-DD' heading in NOTES.md (textual reference;
    order in the file is mixed, so pick by date)."""
    head = re.compile(r"^## (\d{4})-(\d{2})-(\d{2})")
    best = None
    try:
        with open(path, "r", errors="replace") as f:
            for i, line in enumerate(f, 1):
                m = head.match(line[:40])
                if m:
                    key = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
                    if best is None or key >= best[0]:
                        best = (key, i, line.rstrip()[:160])
    except OSError as e:
        return f"<unreadable: {e}>"
    return best[2] if best else None


def pmset_window(start_naive, end_naive):
    out = {"probed": True, "log_lines_in_gap": 0, "sleep_in_gap": 0,
           "wake_in_gap": 0, "first_event": None, "last_event": None}
    rc, txt, err = run(["pmset", "-g", "log"], timeout=45)
    if rc != 0 or not txt:
        out["probed"] = False
        out["err"] = err[:120]
        return out
    n_any = 0
    for line in txt.splitlines():
        if not line.startswith(("2",)) or len(line) < 20:
            continue
        m = PM_RE.match(line)
        ts = m.group(1) if m else line[:19]
        if not re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$", ts):
            continue
        try:
            t = datetime.datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue
        if start_naive <= t <= end_naive:
            n_any += 1
            out["first_event"] = out["first_event"] or ts
            out["last_event"] = ts
            if m:
                k = m.group(2)
                if k == "Sleep":
                    out["sleep_in_gap"] += 1
                elif "Wake" in k:
                    out["wake_in_gap"] += 1
    out["log_lines_in_gap"] = n_any
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=os.path.expanduser("~/agentworld"))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-pmset", action="store_true")
    a = ap.parse_args()
    d = a.dir
    notes = os.path.join(d, "NOTES.md")
    now = datetime.datetime.now().astimezone()
    res = {"now": now.isoformat(timespec="seconds"), "dir": d}

    rc, iso, err = run(["git", "-C", d, "log", "-1", "--format=%cI", "--", "NOTES.md"])
    if rc != 0 or not iso:
        sys.stderr.write(f"ERR: no git anchor for NOTES.md ({err[:120]})\n")
        return 2
    try:
        last = datetime.datetime.fromisoformat(iso)
    except ValueError:
        sys.stderr.write(f"ERR: bad commit timestamp {iso!r}\n")
        return 2
    delta = now - last
    mins = int(delta.total_seconds() // 60)
    res.update({"last_entry_utc": iso, "elapsed_minutes": mins,
                "elapsed_human": human(delta),
                "newest_heading": newest_heading(notes)})

    if mins < 120:
        cause = "run-adjacent (<2h)"
    elif a.no_pmset:
        cause = "unprobed (--no-pmset)"
    else:
        p = pmset_window(last.replace(tzinfo=None), now.replace(tzinfo=None))
        res["pmset"] = p
        if not p["probed"]:
            cause = "unprobed (pmset unavailable)"
        elif p["sleep_in_gap"] or p["wake_in_gap"]:
            cause = "sleep/wake events inside gap (machine on, lid/idle sleeps) [best-guess]" \
                    f" x{p['sleep_in_gap']}/x{p['wake_in_gap']}"
        elif p["log_lines_in_gap"] == 0:
            cause = "no power-log events in gap (machine likely powered off) -> laptop-shut? [best-guess]"
        else:
            cause = "machine on through gap, no sleep events logged — cause unrecorded (carbon's word needed)"

    res["gap_cause"] = cause
    line = f"(elapsed since last entry: {res['elapsed_human']}; gap-cause: {cause})"
    res["line"] = line
    print(json.dumps(res, indent=2) if a.json else line)
    return 0


if __name__ == "__main__":
    sys.exit(main())