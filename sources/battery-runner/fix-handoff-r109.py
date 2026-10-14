"""fix-handoff-r109.py — RUN 109 v2 (the seams): (a) collapse the
double '---' separator at the block join (146/148) to the single
convention form; (b) restore the blank line between r108's heading
block (ends at the closer, 159) and its body ('WHERE I STOPPED',
160). Byte-preserving everywhere else. Reads the CURRENT landed
state; both seams byte-censused before the write."""
import os

ROOT = "/Users/curtisfox/agentworld"
HANDOFF = os.path.join(ROOT, "HANDOFF.md")

t = open(HANDOFF, "r", encoding="utf-8").read()

SEAM = "---\n\n---\n"
n = t.count(SEAM)
assert n == 1, f"double-sep count {n} (want 1)"
i_line160 = t.find("# D61\n# (see the NOTES entry of the same name; "
                   "everything below is legacy)\nWHERE I STOPPED:")
assert i_line160 != -1, "the heading-body seam not found"
t2 = t.replace(SEAM, "---\n", 1)
t2 = t2.replace("everything below is legacy)\nWHERE I STOPPED:",
                "everything below is legacy)\n\nWHERE I STOPPED:", 1)

open(HANDOFF, "w", encoding="utf-8").write(t2)
t3 = open(HANDOFF, "r", encoding="utf-8").read()
print("seams fixed; delta:", len(t3) - len(t))
print("double-sep count now:", t3.count(SEAM))
print("heading-body blank restored:",
      "everything below is legacy)\n\nWHERE I STOPPED:" in t3)