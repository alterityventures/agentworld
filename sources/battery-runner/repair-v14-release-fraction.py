"""repair-v14-release-fraction.py — the claims row's own mechanism-
readable fix: the release-surface row's claim carries the away-floor
extension + the headline (the in-family fraction) IS undefined with
zero rows — the value the run_fn RETURNS as the mechanism must be
the row's own registered READABLE form: the 14B direction-face
away-RATE on the state-classes' own unit (0.0/176 = a REAL scalar
-- the floor's own headline; the fraction's undefined form is the
row's honest content, stated in the text — the machine-readable
headline = the away-rate (0.0); the swap = the subject-class's
committed away-pick rate (the same form's environment responder =
0.0891 recomputed live) — the swap DIFFERS (gap 1.0) because the
floor is the finding)."""
import json
import importlib.util
import os

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
P = os.path.join(HERE, "producers-r87-14b.py")
src = open(P).read()
old = '''    return {"value": (infam / tot) if tot else None,
            "n": tot, "in_family": infam,
            "margins": sorted(set(margins)),
            "real_margin_ctx3_picks": ctx3_real,
            "content_legacy_n": len(cl),
            "content_legacy_away": cnt["away"],
            "note": ("the size-contrast leg (the SAME addresses "
                     "expected; new = the scatter class) + the "
                     "margin census (the collision table {0.0, 2.0, "
                     "2.5, 3.5, 4.0, 5.0, 6.0, 7.0, 7.5, 10.5}) + "
                     "the content/legacy absolute (HARD, 0.0)")}'''
new = '''    n_dir = sum(1 for rs in sr.values()
                for r in rs
                if r["face"] in ("FB-negated", "FC-forced"))
    # the machine-READABLE headline (the away-floor's own form): the
    # 14B direction-face away-RATE — 0.0 IS the finding (with no
    # picks the in-family fraction is undefined; the rate is the
    # registered scalar the lint reads; the fraction rides in-row)
    return {"value": (infam / n_dir) if n_dir else None,
            "n": tot, "direction_rows": n_dir,
            "in_family": infam,
            "in_family_fraction": (infam / tot) if tot else None,
            "margins": sorted(set(margins)),
            "real_margin_ctx3_picks": ctx3_real,
            "content_legacy_n": len(cl),
            "content_legacy_away": cnt["away"],
            "note": ("the away-floor's own headline (the 14B "
                     "direction-face away-rate — 0.0 = the "
                     "EXTENSION's own scalar; NO-RELEASE-DATUM for "
                     "the fraction class) + the size-contrast leg "
                     "(the SAME addresses expected; new = the "
                     "scatter class) + the margin census (the "
                     "collision table {0.0, 2.0, 2.5, 3.5, 4.0, "
                     "5.0, 6.0, 7.0, 7.5, 10.5}) + the "
                     "content/legacy absolute (HARD, 0.0)")}'''
assert old in src, "the block drifted"
src = src.replace(old, new, 1)
open(P, "w").write(src)
import subprocess
print(subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3", "-c",
     f"import importlib.util; s = importlib.util."
     f"spec_from_file_location('m', {P!r}); "
     f"m = importlib.util.module_from_spec(s); "
     f"s.loader.exec_module(m); print('NEW headline:', "
     f"m.run_v14_release_surface()['value'], 'of', "
     f"m.run_v14_release_surface()['direction_rows'], 'dir rows')"],
    capture_output=True, text=True).stdout)