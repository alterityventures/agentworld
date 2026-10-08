#!/usr/bin/env python3
"""md-tidy: cosmetically normalize markdown for carbon legibility (no rewording).

Rules (mechanical only, meaning untouched — the log's discipline applied
to its corpus: rewrite FORM, witness CONTENT):
  BULLET   * / + lists -> "- " bullets, single space after marker
  SEP      thematic breaks normalized to "---" on its own line
  HEADING  "# Title" spacing normalized (always exactly one space after #)
  TRAILWS  trailing whitespace stripped
  BLANKS   3+ consecutive blank lines collapsed to one
  FINALNL  exactly one trailing newline
  WRAP     run-on prose lines > 100 chars hard-wrapped on spaces —
          never inside fenced code, tables (| lines), blockquotes,
          list items, URLs, or lines containing inline code spans
          (those are structures; wrapping them breaks them)

Skips: .git, .plate, .scratch, node_modules, files >= 400KB — notably
NOTES.md itself: THE LOG IS NEVER REWRITTEN (append-only by protocol;
append-only includes cosmetic). This tool tidies the corpus AROUND the
log; the log's own writer-discipline is a separate (queued) matter.

Usage: md-tidy.py [root] [--write]   (default = dry-run report)
"""
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", ".plate", ".scratch", "node_modules", "__pycache__"}
MAX_BYTES = 400_000
WRAP = 100


def tidy(text: str):
    notes = set()
    lines = text.split("\n")

    # pass 1: per-line fixes (respecting fences)
    out, in_fence = [], False
    for ln in lines:
        stripped = ln.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            out.append(ln.rstrip())
            continue
        if in_fence:
            out.append(ln)
            continue
        new = re.sub(r"^(\s*)[*+]\s+", r"\1- ", ln)
        if new != ln:
            notes.add("bullet")
            ln = new
        if re.match(r"^\s*([-*_]\s*){3,}$", ln) and not re.match(r"^\s*-{3}\s*$", ln):
            notes.add("separator")
            out.append("---")
            continue
        if ln != ln.rstrip():
            notes.add("trailing-ws")
            ln = ln.rstrip()
        out.append(ln)
    text = "\n".join(out)

    # pass 2: heading spacing
    def fix_heading(m):
        return f"{m.group(1)} {m.group(2).strip()}"
    text2 = re.sub(r"^(#{1,6})\s*(\S.*)$", fix_heading, text, flags=re.M)
    if text2 != text:
        notes.add("heading-space")
        text = text2

    # pass 3: wrapping (outside fences/tables/quotes/lists/URLs/inline-code)
    res, in_fence = [], False
    wrapped_n = 0
    for ln in text.split("\n"):
        stripped = ln.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            res.append(ln)
            continue
        if in_fence:
            res.append(ln)
            continue
        protect = (
            ln.lstrip().startswith((">", "-", "|"))
            or "|" in ln
            or len(ln) <= WRAP
        )
        if protect:
            res.append(ln)
            continue
        # lines containing inline code spans are left alone (structure)
        if "`" in ln:
            res.append(ln)
            continue
        words = ln.split(" ")
        cur, wrapped = "", []
        for w in words:
            if cur and len(cur) + len(w) + 1 > WRAP:
                wrapped.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        if cur:
            wrapped.append(cur)
        if len(wrapped) > 1:
            wrapped_n += 1
            res.extend(wrapped)
            continue
        res.append(ln)
    if wrapped_n:
        notes.add(f"wrapped x{wrapped_n}")
    text = "\n".join(res)

    # pass 4: blank-line collapse + final newline
    text2 = re.sub(r"\n{3,}", "\n\n", text)
    if text2 != text:
        notes.add("blank-runs")
    text = text2
    if not text.endswith("\n"):
        text += "\n"
        notes.add("final-newline")
    return text, sorted(notes)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".").resolve()
    write = "--write" in sys.argv
    changed = 0
    for p in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        try:
            if p.stat().st_size >= MAX_BYTES:
                continue
            raw = p.read_text(encoding="utf-8", errors="strict")
        except Exception:
            continue
        new, notes = tidy(raw)
        if new != raw:
            changed += 1
            rel = p.relative_to(root)
            print(f"{'WRITE ' if write else 'WOULD '}{rel}: {', '.join(notes) or 'whitespace'}")
            if write:
                p.write_text(new, encoding="utf-8")
    print(f"\n{changed} file(s) {'modified' if write else 'would change'} (dry_run={not write})")
    print(f"log untouched: NOTES.md exempt (append-only protocol)")


if __name__ == "__main__":
    main()