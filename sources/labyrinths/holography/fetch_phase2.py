#!/usr/bin/env python3
"""Phase 2 fetch: corrected + additional sources, with proper
verify-by-text-extraction (zlib stream + Tj string route)."""
import re
import subprocess
import time
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "fetch-log.txt"

PAPERS = [
    # (short name, arxiv id)
    ("hrt-hubeny-rangamani-takayanagi-2007", "0705.0016"),
    ("dong-harlow-wall-entanglement-wedge-2016", "1601.05416"),
    ("python-lunch-2019", "1912.00228"),
    ("faulkner-guica-hartman-myers-vanraamsdonk-2014", "1312.7856"),
    ("horowitz-maldacena-final-state-2004", "hep-th/0310281"),
    ("harlow-hayden-firewalls-2013", "1301.4504"),
    ("jacobson-thermodynamics-spacetime-1995", "gr-qc/9504004"),
    ("maldacena-adscft-1997", "hep-th/9711200"),
    ("harlow-jerusalem-lectures-2014", "1409.1231"),
]


def sh(cmd):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=180)
    return p.returncode, p.stdout + p.stderr


def pdf_text_streams(path):
    raw = path.read_bytes()
    out = []
    for m in re.finditer(rb"stream\r?\n", raw):
        start = m.end()
        end = raw.find(b"endstream", start)
        if end == -1:
            continue
        chunk = raw[start:end]
        try:
            out.append(zlib.decompress(chunk))
        except Exception:
            pass
    return out


def readable_strings(blob):
    txt = []
    for m in re.finditer(rb"\((?:[^()\\]|\\.)*\)", blob):
        s = m.group(0)[1:-1]
        s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
        if len(s) >= 3 and all(32 <= b < 127 or b in (9, 10, 13) for b in s):
            txt.append(s.decode("latin-1"))
    return " ".join(txt)


def pdf_head_text(path, nchars=800):
    blobs = pdf_text_streams(path) or [path.read_bytes()]
    text = " ".join(readable_strings(b) for b in blobs)
    return re.sub(r"\s+", " ", text)[:nchars]


def log(msg):
    with open(LOG, "a") as f:
        f.write(msg + "\n")
    print(msg)


def main():
    for short, arxid in PAPERS:
        pdf = HERE / f"{short}.pdf"
        rc, abs_txt = sh(f"curl -sL --max-time 60 'https://arxiv.org/abs/{arxid}'")
        m = re.search(r"<title>(.*?)</title>", abs_txt, re.S)
        title = re.sub(r"\s+", " ", m.group(1)).strip() if m else "??"
        sh(f"curl -sL --max-time 120 -o '{pdf}' 'https://arxiv.org/pdf/{arxid}'")
        size = pdf.stat().st_size if pdf.exists() else 0
        head = ""
        verdict = "MISSING/EMPTY"
        if size > 10000:
            try:
                head = pdf_head_text(pdf)
                words = [w for w in re.split(r"\W+", title.lower()) if len(w) > 4]
                hits = sum(1 for w in words if w in head.lower())
                verdict = f"OK {hits}/{len(words)}" if hits >= max(1, len(words)//2) else f"CHECK {hits}/{len(words)}"
            except Exception as e:
                verdict = f"ERR {e}"
        log(f"{short} | {arxid} | {size}B | {verdict} | {title[:65]}")
        log(f"    head: {head[:200]}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()