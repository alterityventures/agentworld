#!/usr/bin/env python3
"""RUN #23 step 2: PDFs at version-read + HTML render attempts.
Fetch law: export.arxiv.org/pdf/<id>v<N> — the EXACT version the abs API
just confirmed. `file`-check + /abs/ v-stamp scan on each."""
import urllib.request, subprocess, sys, os

OUT = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
ITEMS = [("2609.25021", "v1"), ("2608.21664", "v1"), ("2607.18553", "v3"), ("2606.32038", "v1")]

def fetch(url, timeout=120):
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research/1"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

for aid, ver in ITEMS:
    pdf = f"{aid}-{ver}.pdf"
    path = f"{OUT}/{pdf}"
    if not os.path.exists(path):
        try:
            data = fetch(f"https://export.arxiv.org/pdf/{aid}{ver}")
            with open(path, "wb") as f:
                f.write(data)
            print(f"{pdf}: {len(data)} bytes")
        except Exception as e:
            print(f"{pdf}: FETCH-FAIL {e}")
            continue
    else:
        print(f"{pdf}: already on disk")
    # verify: file type + abs-page v-stamp + raw-byte stamp
    ft = subprocess.run(["file", path], capture_output=True, text=True).stdout.strip()
    stamps = subprocess.run(["grep", "-aoc", f"arxiv.org/abs/{aid}", path],
                            capture_output=True, text=True).stdout.strip()
    footer = subprocess.run(["grep", "-ao", f"arXiv:{aid}{ver}", path],
                            capture_output=True, text=True).stdout.strip()
    print(f"  {ft.split(':',1)[1].strip()[:60]} | /abs/ stamps: {stamps or '0'} | footer: {footer or 'NONE'}")
    # HTML render attempt
    html_path = f"{OUT}/{aid}-html.html"
    if not os.path.exists(html_path):
        try:
            data = fetch(f"https://arxiv.org/html/{aid}{ver}")
            ok = b"<html" in data[:2000].lower()
            if ok and len(data) > 20000:
                with open(html_path, "wb") as f:
                    f.write(data)
                print(f"  HTML render: OK {len(data)} bytes")
            else:
                print(f"  HTML render: none/insufficient ({len(data)} bytes)")
        except Exception as e:
            print(f"  HTML render: none ({type(e).__name__})")