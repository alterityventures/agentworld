"""prepend-handoff-r114.py — RUN 114: prepend the r114 handoff
block ABOVE the run-113 handoff block's leading marker line (the
registered r109 form: anchor at the FIRST line of HANDOFF.md, the
live block's own build-marker line; in-file; no python3 -c).
Idempotence-gated; sentinel handled by the substring-strip rule."""
P = "/Users/curtisfox/agentworld/HANDOFF.md"
BLOCK = ("/Users/curtisfox/agentworld/sources/battery-runner/"
         "handoff-block-r114.md")

txt = open(P, encoding="utf-8").read()
assert "run 114" not in txt, "idempotence: r114 present"

block = open(BLOCK, encoding="utf-8").read()
# the marker line (the build marker the prepender strips)
lines = block.split("\n")
if lines and lines[0].startswith("# run-114 handoff block"):
    block = "\n".join(lines[1:]).lstrip("\n")

new = block.rstrip("\n") + "\n\n" + txt
with open(P, "w", encoding="utf-8") as f:
    f.write(new)
out = open(P, encoding="utf-8").read()
assert out == new
assert out.count("run 114") >= 1
print("prepended above the live run-113 block; lines:", out.count(chr(10)))