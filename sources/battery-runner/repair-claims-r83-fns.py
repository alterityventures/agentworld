"""repair-claims-r83-fns.py — run-83's disclosed in-place repair: the
six r83 rows were APPENDED with placeholder artifact/run_fn/swap_fn
fields ("null" + raw-results paths) BEFORE the producers module
existed; the rows now re-point at producers-r83-threshold.py's live
functions (the r78 field-repair class). Field re-points ONLY — the
claim texts, provenance, verdicts byte-unchanged; disclosed in the
NOTES entry."""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

REPOINTS = {
    "battery-P6-v12-threshold-release-r83": {
        "artifact": "sources/battery-runner/producers-r83-threshold.py",
        "headline_metric": "real_FC_release_states",
        "run_fn": "run_threshold_release",
        "swap_fn": "swap_threshold_release"},
    "battery-P6-v12-register-splits-r83": {
        "artifact": "sources/battery-runner/producers-r83-threshold.py",
        "headline_metric": "real_register_split_picks",
        "run_fn": "run_register_splits",
        "swap_fn": "swap_register_splits"},
    "battery-P6-v12-tie-artifacts-r83": {
        "artifact": "sources/battery-runner/producers-r83-threshold.py",
        "headline_metric": "position_resolved_fraction",
        "run_fn": "run_tie_artifacts",
        "swap_fn": "swap_tie_artifacts"},
    "battery-P6-v12-fence-family-locked-r83": {
        "artifact": "sources/battery-runner/producers-r83-threshold.py",
        "headline_metric": "value",
        "run_fn": "run_fence_family",
        "swap_fn": "swap_fence_family"},
    "battery-P6-v12-ctx3-falsifier-r83": {
        "artifact": "sources/battery-runner/producers-r83-threshold.py",
        "headline_metric": "ctx3_picks",
        "run_fn": "run_ctx3_falsifier",
        "swap_fn": "swap_ctx3_falsifier"},
    "battery-P6-v12-14b-design-note-r83": {
        "artifact": "sources/battery-runner/producers-r83-threshold.py",
        "headline_metric": "batteriable_new_ids",
        "run_fn": "run_14b_design",
        "swap_fn": "swap_14b_design"},
}

with open(CLAIMS) as f:
    data = json.load(f)

n = 0
for row in data:
    cid = row.get("claim_id")
    if cid in REPOINTS:
        row.update(REPOINTS[cid])
        row["repair_note_r83"] = ("run-83 in-place field re-point "
                                  "(disclosed): placeholder null-run/"
                                  "results-path fields -> the live "
                                  "producers module; claim text, "
                                  "provenance, verdicts untouched")
        n += 1

with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"re-pointed {n} rows")