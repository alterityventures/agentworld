"""Final pre-commit NOTES checks (run 67)."""

t = open('/Users/curtisfox/agentworld/NOTES.md', encoding='utf-8').read()
lines = t.split("\n")
print("total lines:", len(lines))
print("carbon block 1 present:", "happy with the way it lies" in t)
print("carbon block 2 present:", "RUNNER BUILD DISPATCHED" in t)
print("run-67 heading count:", t.count("## 2026-10-08, cron run 67"))
print("elapsed-18m count:", t.count("## (elapsed since last entry: 18m"))
# the tail must end with carbon's block-2 final line:
print("tail 3 lines:")
for ln in lines[-4:]:
    print("   |", ln[:90])