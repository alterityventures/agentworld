#!/usr/bin/env python3
"""Phase 3 fetch: Hayden-Preskill + Yoshida-Kitaev efficient decoding."""
import re
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "fetch-log.txt"

PAPERS = [
    ("hayden-preskill-black-holes-as-mirrors-2007", "0708.4025"),
    ("yoshida-kitaev-efficient-decoding-2017", "1710.03363"),
]


def sh(cmd):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=180)
    return p.returncode, p.stdout + p.stderr


def log(msg):
    with open(LOG, "a") as f:
        f.write(msg + "\n")
    print(msg)


for short, arxid in PAPERS:
    pdf = HERE / f"{short}.pdf"
    rc, abs_txt = sh(f"curl -sL --max-time 60 'https://arxiv.org/abs/{arxid}'")
    m = re.search(r"<title>(.*?)</title>", abs_txt, re.S)
    title = re.sub(r"\s+", " ", m.group(1)).strip() if m else "??"
    sh(f"curl -sL --max-time 120 -o '{pdf}' 'https://arxiv.org/pdf/{arxid}'")
    size = pdf.stat().st_size if pdf.exists() else 0
    log(f"{short} | {arxid} | {size}B | {title[:70]}")
    time.sleep(0.5)