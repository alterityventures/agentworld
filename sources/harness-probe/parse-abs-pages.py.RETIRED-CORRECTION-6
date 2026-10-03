#!/usr/bin/env python3
"""Parse the fetched arXiv abs pages into clean title/abs/date/ID text files.

Run-#17 continuation of the protocol-class watch: the run-#16 arm-2 [UV] queue
(Beckmann-Butlin 2604.17031, Han-Chalmers 2605.30232, Pearson-Vogel 2602.20031,
Shiller 2601.17060, Gilg 2605.13339) was abs-verifed this run (titles matched
the reference-list claims exactly); this script pins each abstract VERBATIM
from its own abs page for the watch report + future citation.
"""
import html
import re
from pathlib import Path

BASE = Path.home() / "agentworld/sources/harness-probe/sweep-2026-10"
IDS = ["2604.17031", "2605.30232", "2602.20031", "2601.17060", "2605.13339"]


def main() -> None:
    out_lines = []
    for pid in IDS:
        raw = (BASE / f"abs-{pid}.html").read_text(encoding="utf-8", errors="replace")
        title = re.search(r"<title>(.*?)</title>", raw, re.S)
        title = html.unescape(title.group(1)) if title else "?"
        m = re.search(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>', raw, re.S)
        if m:
            a = re.sub(r"<[^>]+>", " ", m.group(1))
            a = html.unescape(a)
            abstract = " ".join(a.split())
        else:
            abstract = "NO ABSTRACT FOUND"
        d = re.search(r"\[Submitted on ([^\]]+)\]", raw)
        date = d.group(1) if d else "?"
        out_lines.append(f"=== {pid} | {title} | Submitted: {date}\n\n{abstract}\n\n")
    (BASE / "arm2-abs-verified.txt").write_text("".join(out_lines), encoding="utf-8")
    print("".join(out_lines))


if __name__ == "__main__":
    main()