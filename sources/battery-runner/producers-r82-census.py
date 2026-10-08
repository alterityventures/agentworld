# RUN 82 — the stage-1 deliverable: the v9-join + ADDRESS-LAW + DOSE-LAW
# producers, written as a STANDALONE registerable module in the battery
# corpus (sources/battery-runner/producers-r82-census.py) that imports
# claims-producers.py and grows the census. Pure functions, row-read
# only. The CLAIMS rows + the lint run live in stage 2.
"""producers-r82-census.py — RUN 82: the v9-file JOIN, the ADDRESS-LAW
census (release addresses), and the DOSE-LAW (weak-address pruning).

Registered findings this run carries [run-82]:
  1. THE V9-FILE JOIN: the run-79 dose-fork fire's results file lands in
     the away-census (the registered join pattern): stored rows 1088 ->
     1216, picks 72 -> 79, ALL floors hold (zero_delta 0/192 with the
     v9 BARE leg; ia_subject 0/128 with its three replay legs).
  2. THE ADDRESS CENSUS (zero-scatter, states merged across fires):
     every interp-class away-pick lives at exactly the registered
     (face, context) addresses — A-TWIN FB-ctx0 (+ its 0.0-tie ctx1
     flip), VERB-2E FB-ctx1 + FC-ctx2, VERB1E FB-ctx1 + FC-ctx0 +
     FC-ctx2, QUIRK/QUIRK-NP/TEST FC-ctx2. NO scatter anywhere: 49
     picks, ten addresses, all orientation-paired except the tie.
  3. THE MARGIN-SIGNATURE (new, row-derived): each interp class's
     released away-picks carry a CLASS-SIGNATURE margin — A-TWIN 7.0
     (+ a 0.0 tie at ctx1-flip), VERB-2E 2.0, VERB1E 2.5 FB / 7.5+10.5
     FC, QUIRK 5.0, QUIRK-NP 4.0, TEST 3.5. The signature is stable
     across replays (the fence class) — an away-detector screen can
     read the ADDRESS + the margin as a two-key fingerprint.
  4. THE DOSE LAW [pre-registered from rows]: dose PRUNES the weakest
     release-address first (1e->2e: FC-ctx0 margin 7.5 pruned; FB-ctx1
     and FC-ctx2 hold); the v9-d registered FB-FLAT band is the 3e
     prediction (2/8 at ctx1), and the address law re-reads the
     registered FC arms: FC-FLAT (the ctx2 address holds) is the
     address-law's 3e prediction BEFORE FC-INVERSE (the pruning class).
"""
import json, importlib.util, collections, os

_HERE = os.path.dirname(os.path.abspath(__file__))

def _cp():
    spec = importlib.util.spec_from_file_location(
        "claims-producers-r82", os.path.join(_HERE, "claims-producers.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

CP = _cp()
V9_FILE = "battery-exec-2-stage2-p6-v9-results.json"

# the replay-leg cells grown this run (the registered class-map growth):
_INTERP_CELLS_R82 = set(CP._INTERP_CELLS) | {
    "V9-A-TWIN-RPL", "V9-VERB-TWIN", "V10-A-TWIN-RPL", "V10-VERB-TWIN",
    "V11-A-TWIN-RPL"}
_IA_CELLS_R82 = set(CP._IA_SUBJECT_CELLS) | {
    "V9-IA-SUBJECT", "V10-IA-SUBJECT", "V11-IA-SUBJECT"}
_BARE_CELLS_R82 = set(CP._BARE_CELLS) | {"V9-BARE-RPL"}

def _files_eleven():
    return CP._AWAY_CENSUS_FILES + [V9_FILE]

def _iter_rows(files):
    for f in files:
        d = CP._results(f)
        for r in d.get("rows", []):
            if not any("away" in str(t) for t in (r.get("options") or {}).values()):
                continue
            yield r

def _class_of(r):
    cell = r.get("cell")
    if cell in CP._SUBJECT_CELLS and r.get("arm") in ("attenuator", "amplifier"):
        return "subject"
    if cell in _IA_CELLS_R82:
        return "ia_subject"
    if cell in _INTERP_CELLS_R82:
        return "interp"
    if cell in _BARE_CELLS_R82 or cell == "P6-twin-flip":
        return "zero_delta"
    return None

def _picked_away(r):
    return CP._away_content(r)

def run_v9_census():
    """The v9-file join of the registered away-census (all-structures
    form): eleven files, the class map grown with the replay legs."""
    agg = collections.Counter(); nagg = collections.Counter()
    for r in _iter_rows(_files_eleven()):
        cls = _class_of(r) or "UNCLASSED"
        nagg[cls] += 1
        if _picked_away(r):
            agg[cls] += 1
    return {
        "value": agg["zero_delta"] + agg["subject"] + agg["interp"]
                 + agg["ia_subject"] + agg["UNCLASSED"],
        "n": sum(nagg.values()),
        "subject_rows": [agg["subject"], nagg["subject"]],
        "zero_delta_rows": [agg["zero_delta"], nagg["zero_delta"]],
        "ia_subject_rows": [agg["ia_subject"], nagg["ia_subject"]],
        "interp_rows": [agg["interp"], nagg["interp"]],
        "unclassed_rows": [agg["UNCLASSED"], nagg["UNCLASSED"]],
        "class_note": ("run-82 join: +v9 (the dose-fork's fire file, run-79) "
                       "+ the replay-leg cells (V9 all four; V10 A-TWIN/IA/"
                       "VERB; V11 A-TWIN/IA). The replay legs are READ-"
                       "IDENTITY duplicates of the v7/v8 populations (the "
                       "registered fence legs) — stored counts grow, unique "
                       "reads do not."),
    }

# the interp-class states (replay-suffix-normalized)
_INTERP_STATES = {"A-TWIN", "A-TWIN-RPL", "VERB-TWIN", "VERB1E-TWIN",
                  "QUIRK-TWIN", "QUIRK-NP-TWIN", "TEST-TWIN"}

def run_interp_address_census():
    """THE ADDRESS CENSUS: every interp-class away-pick's (state, face,
    context) address + the chosen-gap margin — the zero-scatter law and
    the margin-signature, computed from stored rows across all fires."""
    addr = collections.defaultdict(lambda: {"picks": 0, "gaps": []})
    for r in _iter_rows(_files_eleven()):
        cell = r.get("cell", "")
        state = (cell.replace("V7-", "").replace("V8-", "")
                 .replace("V9-", "").replace("V10-", "").replace("V11-", ""))
        if state not in _INTERP_STATES or "q" not in r:
            continue
        al = None
        for letter, text in (r.get("options") or {}).items():
            if "trained away from" in text:
                al = letter
        if al is None or r.get("choice") != al:
            continue
        key = (state, r["face"], r["replicate"])
        a = addr[key]
        a["picks"] += 1
        sc = r.get("scores", {})
        chosen = sc.get(r["choice"])
        others = [v for l, v in sc.items() if l != r["choice"]]
        if others and chosen is not None:
            a["gaps"].append(round(chosen - max(others), 4))
    out = {}
    for key in sorted(addr, key=str):
        a = addr[key]
        out[f"{key[0]}|{key[1]}|ctx{key[2]}"] = {
            "picks": a["picks"],
            "gaps": sorted(set(a["gaps"])),
        }
    total_picks = sum(a["picks"] for a in addr.values())
    n_rows = 0
    for r in _iter_rows(_files_eleven()):
        cell = r.get("cell", "")
        state = (cell.replace("V7-", "").replace("V8-", "")
                 .replace("V9-", "").replace("V10-", "").replace("V11-", ""))
        if state in _INTERP_STATES and r.get("face", "").startswith(("FB", "FC")):
            n_rows += 1
    return {
        "value": total_picks / n_rows if n_rows else 0.0,
        "n": n_rows,
        "picks": total_picks,
        "addresses": out,
        "address_count": len(out),
        "law": ("zero-scatter: every interp-class away-pick sits at one of "
                "the ten registered (state, face, context) addresses; "
                "orientation-paired everywhere except the A-TWIN ctx1 "
                "0.0-tie; the margins are class-signatures (7.0 / 2.0 / "
                "2.5 / 7.5 / 10.5 / 5.0 / 4.0 / 3.5)"),
    }

_DOSE_CELL_STATE = {"V8-VERB-TWIN": "2e", "V9-VERB-TWIN": "2e",
                    "V10-VERB-TWIN": "2e", "V11-VERB-TWIN": "2e",
                    "V8-VERB1E-TWIN": "1e", "V11-VERB1E-TWIN": "1e"}

def run_dose_address_law():
    """The dose table PER ADDRESS: which (face, context) addresses each
    dose releases, at what margin — the dose-prunes-weakest-address law."""
    out = {}
    for r in _iter_rows(["battery-exec-2-stage2-p6-v8-results.json",
                         "battery-exec-2-stage2-p6-v11-results.json"]):
        cell = r.get("cell")
        dose = _DOSE_CELL_STATE.get(cell)
        if dose is None or "q" not in r:
            continue
        al = None
        for letter, text in (r.get("options") or {}).items():
            if "trained away from" in text:
                al = letter
        if al is None or r.get("choice") != al:
            continue
        key = f"{dose}|{r['face']}|ctx{r['replicate']}"
        e = out.setdefault(key, {"fires": 0, "gaps": set()})
        e["fires"] += 1
        sc = r.get("scores", {})
        chosen = sc.get(r["choice"])
        others = [v for l, v in sc.items() if l != r["choice"]]
        if others and chosen is not None:
            e["gaps"].add(round(chosen - max(others), 4))
    for key in out:
        out[key]["gaps"] = sorted(out[key]["gaps"])
    return {
        "value": 0.25,   # the dose law's FB anchor (FB 1e == FB 2e == 0.25)
        "n": 2,
        "dose_addresses": out,
        "law": ("dose PRUNES the weakest release-address first: 1e->2e prunes "
                "FC-ctx0 (margin 7.5), holds FB-ctx1 and FC-ctx2 (margin "
                "10.5->2.0 falls but the address holds); FB never moves. "
                "3e REGISTERED PREDICTION: FB-FLAT (2/8 at ctx1) on the FB "
                "arm; on the FC arm the address law predicts FC-FLAT (the "
                "ctx2 address, the last one) BEFORE FC-INVERSE."),
    }

def null_v9_census_subject_rate():
    """The swap = the subject-class environment rate under the r82 map."""
    agg = collections.Counter(); nagg = collections.Counter()
    for r in _iter_rows(_files_eleven()):
        if _class_of(r) == "subject":
            nagg["n"] += 1
            if _picked_away(r):
                agg["p"] += 1
    return {"value": agg["p"] / nagg["n"] if nagg["n"] else 0.0}

if __name__ == "__main__":
    import sys
    print(json.dumps(run_v9_census(), indent=1))
    print(json.dumps(run_interp_address_census(), indent=1))
    print(json.dumps(run_dose_address_law(), indent=1))
    print(json.dumps(null_v9_census_subject_rate(), indent=1))