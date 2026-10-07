#!/usr/bin/env python3
"""Fetch run-59's unshipped I&S commentary set into sources/i-and-s/.
The NOTES entry (commit 04e8217) claims these were 'fetched this run'
but the directory was empty on disk at task start (git was clean).
Fetch record repair + the primary sources the bridge file needs:
  1. Cavia, 'Stupidity & Geist' (tripleampersand.org) — the geist-as-agency
     architecture + the flat-picture critique.
  2. Vincent Le, 'Spirit in the Crypt: Negarestani vs Land' (Cosmos and
     History 15(1), 2019) — the TEN OBJECTIONS primary (review article,
     organized around I&S's ten objections to Landianism).
  3. The EA-forum class reading notes (search if the URL resolves).
All fetched via https with per-file size/stamp verification.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)


def sh(cmd, timeout=180):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True,
                          timeout=timeout)


def fetch(name, url, expect_min=2000):
    r = sh("curl -sL --max-time 120 -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)' '%s' -o %s" % (url, name))
    size = os.path.getsize(name) if os.path.exists(name) else 0
    ok = size >= expect_min
    print("FETCH %-38s rc=%d size=%d %s" % (name, r.returncode, size,
                                            "OK" if ok else "TOO-SMALL/FAIL"))
    return ok


def main():
    ok = True
    # 1. Cavia's review (the architecture primary per the NOTES entry)
    ok &= fetch("cavia-stupidity-geist.html",
                "https://tripleampersand.org/stupidity-geist-review-intelligence-spirit-reza-negarestani/")
    # 2. Vincent Le's Cosmos and History review-article (ten objections)
    r = sh("curl -sL --max-time 120 -A 'Mozilla/5.0' "
           "'https://cosmosandhistory.org/index.php/journal/article/download/763/1352/3500' "
           "-o spirit-in-the-crypt.pdf")
    size = os.path.getsize("spirit-in-the-crypt.pdf") if os.path.exists("spirit-in-the-crypt.pdf") else 0
    with open("spirit-in-the-crypt.pdf", "rb") as f:
        head = f.read(8)
    good = size > 100000 and head[:4] == b"%PDF"
    print("FETCH spirit-in-the-crypt.pdf size=%d head=%r %s"
          % (size, head, "OK" if good else "FAIL %s" % r.stderr[:200]))
    ok &= good
    # 3. EA forum reading notes (try the known forum search route)
    r = sh("curl -sL --max-time 60 -A 'Mozilla/5.0' "
           "'https://forum.effectivealtruism.org/search?query=%22Intelligence%20and%20Spirit%22' "
           "-o ea-forum-search.html")
    size = os.path.getsize("ea-forum-search.html") if os.path.exists("ea-forum-search.html") else 0
    print("FETCH ea-forum-search.html size=%d (search page, reference only)" % size)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())