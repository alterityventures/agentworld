"""probe-r103-needle-verify.py — the five RED needles' byte-truth:
read the LIVE r103 block and print the true form of each needle's
region (the needle-target rule: the needle lives in the SOURCE, the
form in the COMMITTED BYTES)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
t = open(P, encoding="utf-8").read()
i = t.find("research cron run 103")
block = t[max(0, i - 200): i + 7000]
print("---- heading region ----")
print(t[i - 4:i + 400])
print("---- 5,136 region ----")
j = block.find("5,136")
print(block[j - 40:j + 160])
print("---- 17/17 region ----")
k = block.find("17/17")
print(block[k - 60:k + 120])
print("---- corpus region ----")
c = block.find("Corpus 84")
print(block[c - 20:c + 160])
print("---- r102-block needles ----")
print("battery-P6-r102 in NOTES:", "battery-P6-r102"
      in t)
m = t.find("SWEEP-9 (the THIRD maintenance read")
print("SWEEP-9 region:", t[m - 8:m + 60])