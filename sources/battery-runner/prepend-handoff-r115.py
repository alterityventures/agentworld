"""prepend-handoff-r115.py — RUN 115: prepend the r115 handoff
block ABOVE the run-114 handoff block's leading line (the registered
r109 form: anchor at the FIRST line of HANDOFF.md; in-file; no
python3 -c). Idempotence-gated; marker handled by the
substring-strip rule."""
P = "/Users/curtisfox/agentworld/HANDOFF.md"
BLOCK = ("/Users/curtisfox/agentworld/sources/battery-runner/"
         "handoff-block-r115.md")

txt = open(P, encoding="utf-8").read()
assert "run 115" not in txt, "idempotence: r115 present"

block = open(BLOCK, encoding="utf-8").read()
# the marker line (the build marker the prepender strips)
lines = block.split("\n")
if lines and lines[0].startswith("# run-115 handoff block"):
    block = "\n".join(lines[1:]).lstrip("\n")

new = block.rstrip("\n") + "\n\n" + txt
with open(P, "w", encoding="utf-8") as f:
    f.write(new)
out = open(P, encoding="utf-8").read()
assert out == new
assert out.count("run 115") >= 1
print("prepended above the live run-114 block; lines:", out.count(chr(10)))