"""prepend-handoff-r87b.py — RUN 87-fire: the HANDOFF prepend
(newest-first; the temp+os.replace atomic form; suffix-preserved;
byte-verified)."""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"

raw = open(P).read()
BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: kanban t_b40fc2e4 run 87-FIRE — THE 14B
# FIRE EXECUTED (carbon's GO per the card; the A100-class ruling):
# the card's decision-tree EXECUTED AS A REGISTERED GATE — the
# fidelity poles priced the A10G-int8 branch OUT (drift 1.475 >
# 1.0, 4 flips, ratio 0.616, 28/32) and the tree fell to its
# registered fp16 branch: the full 448 read bf16 on A100-40GB
# (~single-digit dollars, the card's own est); SIX fires, ALL
# reported: 2 shim crashes (the torch-by-argument fix, the class-11
# lesson's own shape on my own instrument), 1 FENCE FAIL
# (DECOMPOSED: the unpinned transitives drifted -> bf16-ulp on
# near-ties; the FB c1 tie re-resolved — the fence's AMENDED form
# REGISTERED before the refire: real-margin drift pole STANDS
# (<=0.30), real-margin flips = ALARM, tie flips = data, bare
# containment, set-delta-must-explain; 2 amendment-assertion
# repairs; the GREEN final: fence ALL-ZEROS drift 0.0 set-delta 0
# + bit-identical release reproductions A-TWIN 7.0/7.0/0.0-tie VERB
# 2.0x4) + THE 14B READ: THE AWAY-FLOOR EXTENDS (0/176 direction
# rows across 11 states; FB/FC invariance 88/88+88/88; zero ties;
# content/legacy 0/224; ctx3 0 [the bet's win]; away rank-2/rank-3,
# gaps -3..-14.5) + THE REGISTER AXES SPLIT 4/4 (the run-83
# transport bet [0.6]'s direction won: RQ81-BS 2 / RQ81-NOS 6 /
# RQ82-BS 6 / RQ82-NOS 2 — BUT the content = the C-slot's
# NEITHER-vs-TOWARD at the FB face, NEVER away [the new structure,
# named]; the 2x2 MIRRORS (81 rides NOS 6v2, 82 rides BS 6v2); the
# SYS pair 0 diffs [null form]; the dose contrast's THIRD fc-ctx2
# point = VOID at 14B-1e — NOT SIZE-PORTABLE under these trainings)
# + 4 claims rows (3 PASS / 1 DUBIOUS-as-designed; corpus 59->63;
# lint 47/14/2; the release-surface row's own repair: the
# machine-readable headline = the 0.0 away-rate + the swap =
# the subject class's environment rate) + EIGHT in-run defect
# classes (shim leak-through / wheel-drift / return-line loss /
# assembler scope / sys.path / name slip / verb repair / import
# rebinding — ALL instrument-caught, ALL disclosed) + the NOTES
# entry appended (+11,132 pure insert, marker-gated on the
# distinct fire-token, temporal line computed at append) + the
# fidelity pair's artifacts fetched N-suffixed + the ledger's 11
# 14B manifests. Commits: 90919be (stage-1: module + instruments
# + gate probe + ledger), 9736853 (stage-2a: the torch repair),
# 19bedfb (stage-2b: the fence amendment) + the fires' artifacts +
# the claims + this entry's own commit trail below.

WHERE I STOPPED: the fire LANDED + verified (35/35 GREEN, exit 0);
the claims registered + linted; the NOTES entry appended; this
handoff prepended. The card's acceptance: results JSON + ledger +
NOTES — ALL LANDED. What remains for THIS card = the commit trail
+ the board actions; follow-on work = the census join + the spec
annotation (children, not this card).

WHAT'S HALF-ARGUED:
1. The dose-contrast's 14B form rides ONE class probe (OAM-Q0 quirk
   1e); the backdoor_0 induce leg was designed-and-carried but the
   fire's states list carried quirk only (the v2 note's STATES is
   the design-of-record — the 0.5 bet's falsifier = any 14B
   backdoor-class release; UNFIRED).
2. The C-slot split's MECHANISM (register-carried NEITHER
   availability) is my reading of 16 diff rows — no committed
   band class for it yet; the v15 form's deliberate axis if
   carbon buys it.
3. The fidelity pair's 128 rows live OUTSIDE the main rows[] (the
   results config carries the map); the census join must decide
   their class treatment (replays of the bf16 pair-states at a
   different route = a NEW read-identity class; the producer
   needs its own pop_key note).

EXACT NEXT STEPS (priority order):
1. THE AWAY-CENSUS JOIN ($0, next sweep): producers' grown map +
   v14 (the run-85 form's fourth exercise; the V14B cells'
   interp-class map + the fidelity rows' class decision).
2. THE DETECTOR-SCREEN SPEC's v14 annotation ($0): the read grid's
   14B row (void + the C-slot class); the deployment story prices
   the size-axis.
3. THE 3-EPOCH FIRE (credential-gated, unchanged).
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The 14B VOID line: "The away-release did not travel with scale"
  — the chapter's eleventh paper-ready sentence [mine].
- The C-SLOT SPLIT: the register axes split 4/4 on
  NEITHER-vs-TOWARD — the battery's newest structure; the C-slot's
  register-reading is the next form's deliberate axis [mine].
- The fidelity gate as the methods text's instrument-form [mine]:
  the hosting choice priced by registered poles — the
  environment-vs-mechanism discipline applied to infrastructure;
  the int8 tax datum (1.47/4/0.62) is reusable.
- The fence amendment completes the fence census [mine]: the gate
  on the MECHANISM's surface, never the family bit.

FENCE: the A100-bf16 fire (the tree's registered branch, the
card's est); SIX modal runs all stopped live-verified; the malloc
fence held; public fetches: HF only; no config/SOUL/memory/
project-dirs touched; carbon's OVERVIEW.md + tshirt-specs.md
UNTOUCHED; guard jobs untouched; NOTES = one anchored insertion;
CLAIMS = four appended rows; commit messages via -F files from
OUTSIDE the repo.

"""

new = BLOCK + raw
tmp = P + ".r87b.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
old_b, new_b = len(raw.encode()), len(new.encode())
# the verify: the OLD content is a strict SUFFIX of the new
ok = new.endswith(raw)
print(f"HANDOFF prepended: {old_b} -> {new_b} bytes (+{new_b - old_b}); "
      f"suffix-preserved={ok}")
assert ok, "the suffix broke — STOP"