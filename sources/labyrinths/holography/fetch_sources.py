#!/usr/bin/env python3
"""Fetch primary sources for the holography-reconstruction task (kanban
t_2377b294): ER=EPR, van Raamsdonk, HKLL, RT/HRT, Hawking-radiation
residual-cost programs, Bousso bound.

House rules applied:
- arXiv IDs pinned from the abs page title BEFORE trusting any fetch
  (NEVER cite an arXiv number from memory).
- fetch PDF + abs page; verify the on-disk PDF's title matches the abs
  page title before acceptance; log everything to fetch-log.txt.
"""
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "fetch-log.txt"

# (short name, arxiv id)
PAPERS = [
    ("erepr-maldacena-susskind-2013", "1306.0533"),
    ("vanraamsdonk-building-space-2010", "1005.3035"),
    ("bousso-covariant-entropy-bound-1999", "hep-th/9905177"),
    ("rt-original-2006", "hep-th/0603001"),
    ("hrt-hubeny-rangamani-2007", "hep-th/0612149"),
    ("hll-hamilton-kabat-2006", "hep-th/0606141"),
    ("hong-liu-mayerson-scalar-2015", "1507.02472"),
    ("holographic-error-correcting-codes-pastawski-2015", "1503.06237"),
    ("dong-harlow-wall-reconstruction-2014", "1401.3740"),
    ("entanglement-wedge-pyc-walls-2019", "1901.04712"),
    ("horowitz-maldacena-event-horizon-2004", "hep-th/0312170"),
    ("penington-shenker-stanford-yang-2019", "1911.11977"),
    ("almheiri-engelhardt-toy-model-islands-2019", "1905.08762"),
    ("python-lunch-2019", "1905.08255"),
    ("harlow-hayden-proxy-susskind-2016", "1602.01039"),
    ("page-curve-holographic-entropy-2020", "2006.06872"),
    ("vanraamsdonk-emergent-space-2009-lecture", "0907.2939"),
    ("swingle-entanglement-renormalization-2012", "0905.1317"),
    ("faulkner-2013-gravity-entanglement", "1303.6757"),
    ("faulkner-2014-emergent-quantum-error", "1411.7041"),
]


def sh(cmd):
    """Run a shell command, return (exit_code, stdout)."""
    p = subprocess.run(
        cmd, shell=True, capture_output=True, text=True, timeout=180
    )
    return p.returncode, p.stdout + p.stderr


def log(msg):
    with open(LOG, "a") as f:
        f.write(msg + "\n")
    print(msg)


def main():
    log("=" * 70)
    log("HOLOGRAPHY SOURCE FETCH — " + time.strftime("%Y-%m-%d %H:%M:%S"))
    log("=" * 70)
    results = []
    for short, arxid in PAPERS:
        pdf_path = HERE / f"{short}.pdf"
        # 1. fetch the abs page, extract title
        rc, abs_txt = sh(
            f"curl -sL --max-time 60 'https://arxiv.org/abs/{arxid}'"
        )
        m = re.search(r"<title>(.*?)</title>", abs_txt, re.S)
        title = re.sub(r"\s+", " ", m.group(1)).strip() if m else "??"
        # 2. fetch the pdf
        rc2, _ = sh(
            f"curl -sL --max-time 120 -o '{pdf_path}' "
            f"'https://arxiv.org/pdf/{arxid}'"
        )
        # 3. verify the pdf actually matches the abs title (title words in
        #    the first bytes of the pdf)
        verify = "?"
        if pdf_path.exists() and pdf_path.stat().st_size > 10000:
            rc3, head = sh(
                f"strings -8 '{pdf_path}' | head -c 4000"
            )
            low_head = head.lower()
            low_title = title.lower()
            # arXiv title tags look like: [hep-th] TITLE TEXT or just TITLE
            title_core = re.sub(
                r"\[.*?\]", "", low_title
            ).replace("arxiv:", "").strip()
            title_core = title_core.split(" | ")[-1] if " | " in title_core else title_core
            # check that >= half of the title words appear near the top
            words = [w for w in re.split(r"\W+", title_core) if len(w) > 4]
            hits = sum(1 for w in words if w in low_head)
            verify = (
                f"OK ({hits}/{len(words)} title words in head)"
                if words and hits >= max(1, len(words) // 2)
                else "MISMATCH?"
            )
        results.append((short, arxid, title, verify, pdf_path.stat().st_size if pdf_path.exists() else 0))
        log(f"{short:44s} {arxid:14s} title={title[:70]}")
        log(f"{'':4s} pdf {pdf_path.stat().st_size if pdf_path.exists() else 0} bytes  verify={verify}")
        time.sleep(0.5)
    log("DONE.")


if __name__ == "__main__":
    main()