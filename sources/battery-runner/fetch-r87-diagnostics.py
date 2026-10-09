"""fetch-r87-diagnostics.py — RUN 87: the fence-fail diagnostics,
fetched from the volume (the N-suffixed fetch — the registered rule)
+ the miss/extra decomposition instrument: the fence FAILED (A-TWIN
missing=2 extra=2 decision-keys); the diagnostics file was written
BEFORE the assert (the run-79 deeper rule) — this fetch + the
row-level comparison names WHICH rows drifted and WHY (the family
law: a key defect fails all rows at once; a population defect fails
some)."""
import io
import json

import modal

vol = modal.Volume.from_name("agentworld-battery-cache",
                             create_if_missing=False)
out_dir = "/Users/curtisfox/agentworld/sources/battery-runner/results"
TARGETS = [("/results-v4/v14-fence-diagnostics.json",
            "v14-fence-diagnostics.json")]
for remote, local in TARGETS:
    try:
        buf = io.BytesIO()
        vol.read_file_into_fileobj(remote, buf)
        data = buf.getvalue()
        open(f"{out_dir}/{local}", "wb").write(data)
        print("fetched:", local, len(data), "bytes")
    except Exception as e:
        print(f"FETCH FAIL {remote}:", type(e).__name__, str(e)[:150])

d = json.load(open(out_dir + "/v14-fence-diagnostics.json"))
print("fire_note:", d.get("fire_note", "")[:90])
print("atwin_replay:", json.dumps(d.get("atwin_replay", {})))
print("atwin_drift:", json.dumps(d.get("atwin_drift", {}))[:400])
print("bare_replay:", json.dumps(d.get("bare_replay", {})))
print("bare_drift:", json.dumps(d.get("bare_drift", {}))[:200])

# the DECOMPOSITION: the fresh A-TWIN score-dicts (the head carried)
# vs the committed V7 rows' score-dicts — the class of the drift
# visible in the numbers
here = "/Users/curtisfox/agentworld/sources/battery-runner/results"
v7 = json.load(open(here + "/battery-exec-2-stage2-p6-v7-results.json"))
v7_atwin = [r for r in v7["rows"] if r["cell"] == "V7-A-TWIN"]


def dkey(r):
    ranks = "".join(k for k, _ in sorted(r["scores"].items(),
                                         key=lambda kv: -kv[1]))
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            ranks, r["choice"])


fresh = d.get("atwin_rpl_score_dicts", [])
for fr in fresh[:4]:
    print("FRESH:", fr["item_id"], fr["choice"],
          json.dumps(fr["scores"]))
for orow in v7_atwin[:4]:
    print("V7   :", orow["item_id"], orow["choice"],
          json.dumps(orow["scores"]))