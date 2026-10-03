"""Second-pass spacing fix for the Simondon defrag: the greedy merge left
long runs of merged words (no space at all between short words). A
dictionary-based word splitter is overkill; instead re-extract with a
BETTER rule: fragments join without space ONLY if previous buffer does
not end with a word-final pattern. Actually the reliable route for
these Parrhesia PDFs: the fragments ARE word-fragments (mid-word
splits); spaces exist INSIDE fragment text where words end. The greedy
merge lost nothing — the text is readable once spaces are inserted at
merged-word boundaries. Use a wordlist-free heuristic: split before
common English function words when glued.

Practical approach: use a spell-check pass with the wordfreq list if
unavailable; otherwise apply regex splits at known-glued function words.
Usage: /opt/homebrew/bin/python3.14 respace-simondon.py
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
PAIRS = [
    ("simondon-ontogenesis-clean.txt", "simondon-ontogenesis-readable.txt"),
    ("simondon-technical-mentality-clean.txt", "simondon-technical-mentality-readable.txt"),
]

# glued function words observed in the defrag output
GLUE = [
    "the", "of", "to", "and", "a", "in", "is", "it", "that", "for", "as",
    "on", "with", "by", "this", "be", "are", "not", "or", "an", "which",
    "from", "has", "have", "was", "were", "its", "into", "than", "then",
    "there", "their", "can", "could", "would", "will", "may", "might",
    "must", "should", "does", "did", "but", "all", "any", "one", "two",
    "no", "so", "if", "at", "we", "he", "she", "they", "them", "his",
    "her", "our", "out", "who", "what", "when", "where", "how", "why",
    "each", "other", "more", "most", "some", "such", "only", "own",
    "same", "very", "just", "also", "new", "first", "last", "long",
]

def split_glued(s: str) -> str:
    # insert a space before a glued function word when it follows 3+ letters
    for w in GLUE:
        s = re.sub(
            r"(?<=[a-z]{3})(?=" + w + r"(?=[a-z]{2,}))",
            " ",
            s,
        )
    return s

def main() -> None:
    for src_name, out_name in PAIRS:
        src = HERE / src_name
        if not src.exists():
            print(f"MISSING {src_name}")
            continue
        text = src.read_text(encoding="utf-8")
        text = split_glued(text)
        out = HERE / out_name
        out.write_text(text, encoding="utf-8")
        print(f"OK {src_name} -> {out_name}")

if __name__ == "__main__":
    main()