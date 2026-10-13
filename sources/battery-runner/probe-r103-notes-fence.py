"""probe-r103-notes-fence.py — the r103 entry block's fence line true
form + the check's fence needle ('25 recorded' presence inside section
6 is FINE — it's the amendment prose; the check leg-6 requires
'25 recorded' in t — recheck against the synced text)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
t = open(P, encoding="utf-8").read()
i103 = t.find("research cron run 103")
i102 = t.find("research cron run 102 (~03:2x")
block = t[i103:i102]
k = block.find("**FENCE:**")
print(repr(block[k:k + 640]))