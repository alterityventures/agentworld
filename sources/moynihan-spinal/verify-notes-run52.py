# Verify the run-52 entry landed exactly once and is the last entry.
import os
notes = os.path.expanduser("~/agentworld/NOTES.md")
text = open(notes, encoding="utf-8").read()
h = "## 2026-10-08 — SPINAL CATASTROPHISM: the spine fetch/read — will-thread file 14"
count = text.count(h)
print("heading occurrences:", count)
idx = text.rfind(h)
print("entry starts at char", idx, "of", len(text), f"({(len(text)-idx)/len(text)*100:.2f}% from end)")
print("machine line present:", "(elapsed since last entry: 12m; gap-cause: run-adjacent (<2h))" in text)
print("---LAST 600 CHARS---")
print(text[-600:])