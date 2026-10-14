r"""append-claims-r118.py — the registered pure-append producer, run-118 row.

Rules honored: (1) snapshot the pre-row file byte-preserved (scratch);
(2) append EXACTLY one row; (3) verify json parses, rows 98 -> 99, the sha
chain (sha_prev = the pre-append file hash), prefix-identity (the bytes
before the final ']') — abort on any drift. The fetch census is read FROM
the sweep record (the D54 rule): the sweep-21 result file must exist on
disk with its own declared census BEFORE this producer runs.
"""
import hashlib, json, sys

P = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
RECORD = '/Users/curtisfox/agentworld/sources/battery-runner/results/r118-watch-sweep21.json'
SCRATCH = '/Users/curtisfox/.hermes/cache/scratch/r118-claims-prerow.json'
SHAS_OUT = '/Users/curtisfox/.hermes/cache/scratch/r118-shas.json'

pre_bytes = open(P, 'rb').read()
open(SCRATCH, 'wb').write(pre_bytes)
pre_sha = hashlib.sha256(pre_bytes).hexdigest()

rec = json.load(open(RECORD))
census = rec.get('fetch_census', {})
total = census.get('total')
assert total == 36, total

row = {
  "claim_id": "battery-P6-r118-oface-arithmetic-sweep21",
  "registration": (
    "run-118: THE O-FACE ARITHMETIC + THE SOURCE-FACE READ + SWEEP-21 (the "
    "harness lane's B-BUS-3 follow-up, all desk-side from the r116/r117 "
    "committed bytes: (a) the twenty cross rows re-derived — the "
    "receiver/source variance partition [receiver 95% / source 15% of SS]; "
    "(b) the O-as-SOURCE face [out-mean +0.0007 = the table's LOWEST; "
    "agree-gains +12.2..+26.1 pp = F-class normal — the front face is flat "
    "across sources INCLUDING O]; (c) O-as-receiver POWERED [mean 0.3165, "
    "SD 0.0457, t=11.87 at df=3, one-sided p~0.0006 — a regime, not the "
    "noise band's top edge]; (d) the Falcon face's power clip [t=-2.90, "
    "one-sided p~0.9688 — the 'improvement' leg UNSUPPORTED at n=4; the "
    "min-of-5 permutation form p~0.0052 registers the MEAN as unusual "
    "structure — B-BUS-2 stays 0.7 with the sharpened census; successor "
    "0.35 registered on the significance arm]; (e) the dual-control census "
    "exact [T19-T14: L +0.002 / Q -0.003 / S +0.001 / F 0.000 / O +0.002 "
    "— the two-draws reading's directional form]; (f) B-BUS-4 0.8 NEW "
    "[consensus-drag's source face: O's translations OUT near-zero in any "
    "future consensus-onboarded member]; D79 registered [the appender's "
    "split-anchor repair, four-step, disclosed in-entry]) "
    "+ SWEEP-21 the FIFTEENTH maintenance read CLEAN at every layer under "
    "the r117 D75 counted-replace rule (the D74 rule's FIFTH ordinary "
    "exercise; OWNED watch-sweep21-r118.py authored by "
    "clone-sweep21-r118.py; chains NINE — the ninth member joins at its "
    "own register: org 5,136 exactly 0/0 TWENTY-SECOND consecutive; L2/L3 "
    "zero — MAINTENANCE 15; law-fit 14/14; certified five 0/0 "
    "TWENTY-THIRD; d25 (27,25); D1 TWELFTH 2,262 vs pred 2,162 (+100 "
    "STABLE); tokenhead TENTH 1/1/1 set-equal vs ALL NINE committed "
    "records; 2_epoch FOURTEENTH 4,678 chain-equal; new-legs set-equal vs "
    "r117 x3; hole rider ELEVENTH 30/9/21/0/0; naming-era NO-CHANGE "
    "EIGHTH 70/469; every leg err null; census 36 = the record's own "
    "arithmetic)"
  ),
  "artifact": "sources/harness-probe/sweep-2026-10/bus-t19-parsed-r116.json",
  "headline_metric": "oface_t_stat",
  "run_fn": "null", "swap_fn": "null",
  "params": {"oface_mean": 0.3165, "oface_sd": 0.0457, "oface_t": 11.87,
             "oface_p_one_sided": 0.00064, "falcon_t": -2.90,
             "falcon_p_improve": 0.9688, "falcon_min5_perm_p": 0.0052,
             "receiver_var_share": 0.9488, "source_var_share": 0.1481,
             "o_out_mean": 0.0007, "front_gain_uniform": [19.2, 19.3, 18.7, 16.4, 18.1],
             "t19_t14_diffs": {"L": 0.002, "Q": -0.003, "S": 0.001,
                                "F": 0.000, "O": 0.002},
             "bet_B_BUS_2": 0.75, "bet_B_BUS_3": 0.65, "bet_B_BUS_4": 0.8,
             "sweep21_org": 5136, "sweep21_tokenset": "1/1/1", "chains": 9},
  "sha_prev": pre_sha[:16]
}

post_bytes = pre_bytes.rstrip(b']\n ') + b',\n ' + json.dumps(
    row, ensure_ascii=False, indent=2).encode() + b'\n]'
post = json.loads(post_bytes)
assert len(post) == 99, len(post)
assert post[-1]['claim_id'] == 'battery-P6-r118-oface-arithmetic-sweep21'
assert post[-1]['sha_prev'] == pre_sha[:16], (post[-1]['sha_prev'], pre_sha[:16])
pre_prefix = pre_bytes.rstrip(b']\n ')
post_prefix = post_bytes[:post_bytes.rindex(b',')]
assert pre_prefix == post_prefix[:len(pre_prefix)], "prefix drift — ABORT"

post_sha = hashlib.sha256(post_bytes).hexdigest()
print("APPENDED row 99; bytes", len(pre_bytes), "->", len(post_bytes))
print("pre sha:", pre_sha[:12])
print("post sha:", post_sha[:12])
with open(P, 'wb') as f:
    f.write(post_bytes)
out = {'pre': pre_sha[:12], 'post': post_sha[:12]}
with open(SHAS_OUT, 'w') as f:
    json.dump(out, f, indent=1)
print("shas written to", SHAS_OUT)