#!/usr/bin/env python3
"""probe-lacan-marxists.py — verify the fetched Lacan/D&G secondary anchors (t_15731c8f)."""
import os
import re
import html as htmlmod

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")


def strip(path, phrase_list, label, width=420):
    raw = open(os.path.join(HERE, path), encoding="utf-8", errors="replace").read()
    text = re.sub(r"<[^>]+>", " ", raw)
    text = htmlmod.unescape(text)
    text = re.sub(r"\s+", " ", text)
    print(f"===== {label} =====")
    low = text.lower()
    for phrase in phrase_list:
        idx = low.find(phrase.lower())
        status = "FOUND" if idx >= 0 else "NOT FOUND"
        snippet = ""
        if idx >= 0:
            snippet = " ||| " + text[max(0, idx - width):idx + width]
        print(f"[{status}] {phrase}{snippet}")
        print()
    return text


l = strip(
    "lacan-subversion-fink-trans.html",
    [
        "desire is the desire",
        "che vuoi",
        "what does the Other want",
        "desire for recognition",
        "man's desire is the Other's desire",
        "the Other's question",
        "subtraction",
    ],
    "LACAN (marxists.org Subversion)",
)

strip(
    "dandg-ao-ch1-anti-oedipus.txt",
    ["desiring-machines", "body without organs", "everything is a machine"],
    "D&G (anarchistlibrary anti-oedipus outtake)",
)