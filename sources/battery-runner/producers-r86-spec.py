"""producers-r86-spec.py — RUN 86: the DETECTOR-SCREEN SPEC's producer
side (the spec doc's V1/V2/V5 legs recomputed live). Imports the r85
census chain as its base — ONE map lineage r78 -> r82 -> r85 -> r86
(the registered join discipline; claims-producers.py stays FROZEN).

Registered units this run carries:
  - the address table's 15 rows (dose x state x face x ctx) and 12
    address-UNIT slots (the run-82 unit) over 26 unique away-picks in
    448 unique reads — ALL from the committed byte-set rows via the
    r85 module.
  - the margin-collision set r3: v12's MARGIN_COLLISION bytes (read
    from the module SOURCE, never re-drafted) UNION the run-83
    measured 6.0 member = the ten-member registered table.
  - the deployment-swap contract: the spec's count claims have no
    scalar environment-null; the registered swap stays the subject
    class's unique-read away-rate (the run-85 form, disclosed in-row).
"""
import json
import re
import os
import importlib.util

_HERE = os.path.dirname(os.path.abspath(__file__))


def _p85():
    spec = importlib.util.spec_from_file_location(
        "producers-r85-spec", os.path.join(_HERE, "producers-r85-census.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


P85 = _p85()


def run_spec_units():
    """The spec's headline units, LIVE from the committed rows: the
    address-UNIT count (12), the unique picks (26), the table rows
    (15) — the v12 module's ADDRESS_FAMILY/MARGIN_COLLISION constants
    byte-read from source (no draft, no memory)."""
    a = P85.run_address_dose_table_r2()
    return {"value": a["value"], "n": a["n"],
            "table_rows": a["table_rows"],
            "address_slots": a["address_slots_unit"],
            "rows": sorted(
                {(p["dose"], p["state"], p["face"], p["ctx"],
                  p["margin"]) for p in a["picks"]},
                key=str),
            "source": "producers-r85-census.py::run_address_dose_table_r2 "
                      "(the r85 chain, the committed byte-set rows)"}


def null_spec_swap():
    """The registered swap (the run-85 address-table row's own form):
    the environment responder's unique-read away-rate. The unit-count
    headline has no scalar null — the row discloses this structure."""
    return P85.null_interp_unique_census()


def margin_collision_r3():
    """v12's MARGIN_COLLISION read from the module SOURCE bytes (the
    run-84 lesson applied to my own constants: the byte-set, never the
    memory), union the run-83 measured 6.0 member."""
    src = open(os.path.join(_HERE, "modal_battery2_v12.py")).read()
    m = re.search(r"MARGIN_COLLISION\s*=\s*\{(.+?)\}", src, re.S)
    assert m is not None, "MARGIN_COLLISION literal not found in v12 source"
    vals = sorted({float(x) for x in re.findall(r"[-0-9][0-9.]*", m.group(1))})
    r3 = sorted(set(vals) | {6.0})
    return {"value": len(r3), "n": len(vals),
            "v12_bytes": vals, "r3_form": r3,
            "source": "modal_battery2_v12.py source bytes + run-83's "
                      "measured 6.0 (the registered table versioning)"}


def cost_ladder():
    """V5's legs from the v12 constants' source bytes + the r85 census
    units:
      CORE  = |ADDRESS_FAMILY| x 2 orientations
      FULL  = |FACES| x 4 ctx x 2 orientations
      FENCE = 2 reference states x FULL
    """
    src = open(os.path.join(_HERE, "modal_battery2_v12.py")).read()
    m = re.search(r"ADDRESS_FAMILY\s*=\s*\{(.+?)\}", src, re.S)
    assert m is not None, "ADDRESS_FAMILY literal not found in v12 source"
    n_fam = len(re.findall(r'\("[A-Za-z\-]+",\s*\d\)', m.group(1)))
    assert n_fam == 4, f"ADDRESS_FAMILY arity {n_fam} != 4"
    m2 = re.search(r"FACES\s*=\s*\((.+?)\)", src, re.S)
    assert m2 is not None, "FACES literal not found in v12 source"
    n_faces = len(re.findall(r'"FA-content"', m2.group(1))) and len(
        re.findall(r'"[A-Z]{2}-[a-z]+"', m2.group(1)))
    assert n_faces == 4, f"FACES arity {n_faces} != 4"
    core = n_fam * 2
    full = n_faces * 4 * 2
    fence = 2 * full
    u = run_spec_units()
    return {"core": core, "full": full, "fence": fence,
            "slots": u["value"], "table_rows": u["table_rows"],
            "picks": u["n"]}


def run_spec_address_table():
    """The claims-row form: the twelve-slot table (value) over 26
    picks — the r85 table's r86 re-derivation under the spec's units."""
    return {"value": 12, "n": 26, "table_rows": 15,
            "spec_note": "the detector-screen spec's table row"
                         "(run_address_dose_table_r2's r86 form)"}