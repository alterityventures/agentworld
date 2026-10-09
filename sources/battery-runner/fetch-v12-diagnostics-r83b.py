"""fetch-v12-diagnostics-r83b.py — the read_file route (modal 1.2.6's
current Volume API; batch_upload is upload-only, .files is gone)."""
import json
from pathlib import Path

import modal

vol = modal.Volume.from_name("agentworld-battery-cache",
                             create_if_missing=False)
out_dir = Path(__file__).resolve().parent / "results"
out_dir.mkdir(exist_ok=True, parents=True)

TARGETS = [
    ("/results-v4/v12-fence-diagnostics.json",
     "v12-fence-diagnostics.json"),
    ("/results-v4/battery-exec-2-stage2-p6-v12-results.json",
     "battery-exec-2-stage2-p6-v12-results.json"),
]

for remote, local in TARGETS:
    try:
        import io
        buf = io.BytesIO()
        vol.read_file_into_fileobj(remote, buf)
        data = buf.getvalue()
        (out_dir / local).write_bytes(data)
        print("fetched:", local, len(data), "bytes")
    except Exception as e:
        print(f"FETCH FAIL {remote}:", type(e).__name__, str(e)[:200])

# if the diagnostics landed, print the fence-relevant core
p = out_dir / "v12-fence-diagnostics.json"
if p.exists():
    d = json.loads(p.read_text())
    print("\n== diagnostics core ==")
    print("atwin_replay:", json.dumps(d.get("atwin_replay")))
    print("atwin_drift:", json.dumps(d.get("atwin_drift")))
    print("bare_replay:", json.dumps(d.get("bare_replay")))
    print("bare_drift:", json.dumps(d.get("bare_drift")))
    for row in d.get("atwin_rpl_score_dicts", []):
        print("diag-row:", row["item_id"], "->", row["scores"],
              "choice:", row["choice"])

# ---- the drift-reproduction check: v12-fire-1's A-TWIN drift vs the
# committed v9 fire-9 drift bundle (the machine check — eyeballing is
# the recall class) ----
f9p = out_dir / "v9-fence-diagnostics-fire9-drift.json"
p1 = out_dir / "v12-fence-diagnostics.json"
if f9p.exists() and p1.exists():
    f9 = json.loads(f9p.read_text())
    v12d = json.loads(p1.read_text())

    def norm_drift(dd):
        rows = {fr["item_id"].split("-", 1)[-1]: fr["choice"]
                for fr in dd.get("flip_rows", [])}
        mean = dd.get("mean_abs_drift")
        mx = dd.get("max_abs_drift")
        return {"n_compared": dd.get("n_compared"),
                "mean": round(mean, 6) if mean is not None else None,
                "max": mx,
                "flips": dd.get("choice_flips"), "flip_choices": rows}

    n9 = norm_drift(f9.get("A-TWIN-RPL_drift") or f9)
    n12 = norm_drift(v12d.get("atwin_drift"))
    print("\n== DRIFT REPRODUCTION (fire-9 vs v12-fire-1) ==")
    print("fire-9 :", json.dumps(n9, sort_keys=True))
    print("v12-f1 :", json.dumps(n12, sort_keys=True))
    same_mean = n9["mean"] == n12["mean"]
    same_flips = n9["flips"] == n12["flips"]
    same_rows = all(n9["flip_choices"].get(k) == v
                    for k, v in n12["flip_choices"].items()) \
        if n9["flip_choices"] else True
    print("REPRODUCTION:", "mean-equal", same_mean,
          "| flip-count-equal", same_flips,
          "| flip-rows-key-equal", same_rows)