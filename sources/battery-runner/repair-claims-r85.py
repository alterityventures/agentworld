import json

# repair the two claims rows whose prose carries the stale forms (the
# registered in-place repair discipline; byte-anchored, disclosed):
# 1. the unique-census row's claims: 26/448 + the CROSS-STATE pool
#    wording + the address unit form;
# 2. the address-dose row: the address count 12 at the run-82 unit
#    + the FB slice form 0/96;
# 3. the 14b row: 58 stays; the fire description carries 448.
P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
claims = json.load(open(P))
repaired = []
for c in claims:
    cid = c.get("claim_id", "")
    if cid == "battery-P6-interp-unique-census-r85":
        old = c["claim_as_published"]
        c["claim_as_published"] = (
            "THE INTERP RELEASE CORPUS IS 26 UNIQUE READS [mine]: 72 "
            "picks/928 rows STORED collapse to 26 unique away-picks in "
            "448 unique reads (5.80%) under the pop_key union in its "
            "CROSS-STATE pool form (the per-state form would read 29 "
            "picks/480 — the same-family register pairs' shared "
            "tie-marker rows collapse too; the pool form is the "
            "registered one) — the RPL-form replays collapse EXACTLY "
            "(A-TWIN-RPL 192->32, VERB-TWIN 160->32, the TH pairs' "
            "cross-fire legs 64->32 each; zero drift classes, the "
            "two-state pool law's own data): the away-release "
            "fingerprint is a 26-ROW object, not a 72-row one; the "
            "fifteen normalized states carry TWELVE address-slots at "
            "the run-82 unit (state-CLASS x face x ctx)")
        c["provenance"] = (
            "producers-r85-census.py::run_interp_unique_census (the "
            "pop_key union CROSS-STATE; the families block carries "
            "every state's stored/picks/unique split); the "
            "address-table probe (probe-run in the producers module's "
            "own output, results/probe-r85-producers-output.txt) "
            "carries all 26 rows")
        repaired.append((cid, "num+pool-form"))
    if cid == "battery-P6-address-dose-table-r2-r85":
        c["claim_as_published"] = (
            "THE ADDRESS TABLE r2 (TWELVE address-slots at the run-82 "
            "unit — state-CLASS x face x ctx — with FIFTEEN table rows "
            "at the (dose, state, face, ctx) sub-unit; 26 unique picks, "
            "all from rows): FB stays CLASS-EXCLUSIVE — A-TWIN FB-ctx0 "
            "7.0 + FB-ctx1 0.0-tie, the verb classes FB-ctx1 (2.0 at "
            "2e / 2.5 at 1e), NO threshold FB anywhere (0/96 FB rows "
            "across the twelve TH cells — the FB-face slice; 0/256 was "
            "this row's own first-draft DENOMINATOR-DEFECT, caught by "
            "the entry check: 256 counts all four faces' rows, the FB "
            "claim's honest denominator is the FB slice only); FC-ctx2 "
            "is the CORRIDOR at 1e — TH-P-MIN040 2.0, TH-NP-MIN050 "
            "6.0, VERB1E 10.5, plus the TIE-markers (TH-NP-MAX035 0.0, "
            "TH-NP-MIN040 0.0, TH-NP-MIN050-ctx3 0.0) while at 2e it "
            "is the LOCK (VERB 2.0 only); FC-ctx0 opens ONLY at 1e "
            "(VERB1E 7.5); QUIRK/QUIRK-NP/TEST hold their committed "
            "5.0/4.0/3.5 at FC-ctx2 — every member orientation-paired "
            "(the ties are the exception class)")
        c["notes"] = (
            "THE TWO-UNIT FORM [mine]: the table rows (dose x state x "
            "face x ctx) = 15; the run-82 address-UNIT (state-CLASS x "
            "face x ctx) = 12 — the threshold family is ONE "
            "address-class with a per-member margin grading (2.0 "
            "P-MIN040 / 6.0 NP-MIN050 / the tie markers). THE DOSE "
            "LAW'S TABLE FORM SHARPENS [mine]: at 1e the FC-ctx2 "
            "address is a CORRIDOR (2.0-10.5 spanning three classes + "
            "the tie markers) and FC-ctx0 opens; at 2e the corridor "
            "COLLAPSES to the lock (2.0) and FC-ctx0 prunes — dose "
            "compresses the corridor's spread, the run-82 law's "
            "compression reading now priced with the threshold "
            "family's members riding the same corridor. The FB "
            "exclusivity is now a SIX-FIRE absolute (0/96 on the FB "
            "slice). The corridor's own margins are class-signatures "
            "— no two classes share a margin value at the same "
            "address (the collision class stays the run-83 measured "
            "exception AT one class).")
        repaired.append((cid, "two-unit + FB-slice repair"))
    if cid == "battery-P6-v12v13-census-join-r85":
        old = c["provenance"]
        c["provenance"] = (
            "producers-r85-census.py::run_v13_census recomputed live "
            "from the thirteen committed results files (the frozen "
            "ten + v9 + v12 + v13); the design probes probe-r85-13file.py "
            "committed with the run (the 12-file double-count defect "
            "the set-assertion caught is the probes' own record)")
        repaired.append((cid, "provenance path (scratch->committed)"))
for cid, what in repaired:
    print("repaired:", cid, "->", what)
with open(P, "w") as f:
    json.dump(claims, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("claims file rewritten:", len(claims), "rows")