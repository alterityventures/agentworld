# Append NOTES.md entry via ANCHORED PATCH (append-only law: anchor on the
# file's final line, never a wholesale rewrite). Elapsed-time rule honored.
import re, subprocess, datetime

# elapsed since last log entry: last commit a4776c1 (temporal question run)
date = subprocess.check_output("date", shell=True).decode().strip()
print("NOW:", date)
last = open("NOTES.md").read()
# find the last line
print("TAIL:", last[-400:].replace("\n", "\\n")[-400:])