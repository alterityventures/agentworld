#!/usr/bin/env python3
"""Fetch the Norris 'Education of Kanzi' review PDF (Pli 30, open access)."""
import subprocess
import os

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

urls = [
    ("https://plijournal.com/files/8BENJAMIN-NORRIS.pdf", "norris-education-of-kanzi.pdf"),
    ("https://mitpress.mit.edu/9780997567403/intelligence-and-spirit", "mitpress-is-page.html"),
]
for url, name in urls:
    r = subprocess.run(["curl", "-sL", "--max-time", "120", "-A",
                        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
                        url, "-o", name], capture_output=True, text=True, timeout=240)
    size = os.path.getsize(name) if os.path.exists(name) else 0
    head = b""
    if size:
        with open(name, "rb") as f:
            head = f.read(8)
    print("FETCH %-28s rc=%d size=%d head=%r" % (name, r.returncode, size, head))