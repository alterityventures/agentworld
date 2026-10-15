"""probe-r128-needles.py — RUN 128: the D87-revised probe-then-patch gate
(the r127 registration's OWN form: every needle composed from repr() of
the parent's READ BYTES, never from a render or memory). Pins every
needle the clone-sweep30 transforms will need, AT ITS EXPECTED COUNT,
against the parent watch-sweep29-r126.py's live bytes. Probes never
write.

IN-PROBE DEFECTS REGISTERED [mine, both the D86 class, both caught by
the probe's own output before any clone transform was composed, zero
wrong bytes — probes never write]:
(1) the first draft indexed v[0] on plain-string values — counting
    single CHARACTERS (the first byte of each needle string) at counts
    like 1,484/1,600/13,900 — a paste-from-STRUCTURE error (the r127
    needles dict carried (needle, expect) tuples; this draft's values
    are strings);
(2) the first EXPECTATION SET was written from the r127 clone's
    parent-side memory (sweep_n 28/maint 22/run 125) instead of the
    live parent's own bytes (sweep_n 29/maint 23/run 126) — the
    to-be-state class at the probe level: the probe read the PARENT as
    if it were the PRE-r126 state. Also: the docstring's apostrophe
    needle was composed as U+2019 from memory when the parent's live
    bytes carry ASCII U+0027 — caught live and re-derivable only from
    the read bytes (the repr() print in the first draft's output was
    what exposed it: the literal em-dash/apostrophe comparison).
THE REPAIR FORM [mine, the D87 lesson applied to expectations]: an
expectation is also a needle — expectations are pinned from the parent's
read bytes too (grep the form, THEN assert), never from the clone's
lineage memory."""
import os

HERE = os.path.abspath("/Users/curtisfox/agentworld")
PARENT = os.path.join(HERE, "sources", "battery-runner",
                      "watch-sweep29-r126.py")
src = open(PARENT, encoding="utf-8").read()
EMD = "\u2014"

# DERIVE phase: every form the clone will touch, counted from live bytes.
forms = {
    "sweep_n 29": '"sweep_n": 29,',
    "maint 23": '"maintenance_read_n": 23,',
    "run 126": '"run": 126,',
    "r125 watch json (all forms)": 'r125-watch-sweep28.json',
    "r126 watch json (all forms)": 'r126-watch-sweep29.json',
    "r126 headline (all forms)": 'r126-headline.json',
    "r125 chain load block": (
        '    r125_sw = json.load(open(os.path.join(RESULTS,\n'
        '                                          "r125-watch-sweep28.json")))\n'),
    "epoch_r125 assign": (
        '    epoch_r125 = r125_sw["sweep15_certificate_legs"]["2_epoch"][\n'
        '        "captured_ids_full"]\n'),
    "epoch_seteq_r125": (
        '    epoch_set_equal_r125 = (disc["2_epoch"]["captured_ids_full"]\n'
        '                            == epoch_r125)\n'),
    "conjunct tail r125":
        '                         and epoch_set_equal_r125)\n',
    "thd form r125 tail": (
        '        and thd[t]["set_equal_vs_r124"]\n'
        '        and thd[t]["set_equal_vs_r125"]\n'
        '        for t in TOKENHEAD_DIRECT)'),
    "thd_r125 load": '    thd_r125 = r125_sw["tokenhead_direct"]\n',
    "thd_r125 owners": (
        '    thd_r125_owners = 1  # r125 rides the same record dict\n'),
    "seteq_125 form": (
        '        set_eq_125 = (sorted(s_ids)\n'
        '                      == thd_r125[tok]["captured_ids_full"])\n'),
    "live-dict r125 tail": '                    "set_equal_vs_r125": set_eq_125}\n',
    "new_legs_r125_equal head": '    new_legs_r125_equal = {\n',
    "full-out r125 key":
        '           "new_legs_r125_set_equal": new_legs_r125_equal,\n',
    "headline r125 key":
        '\n        "new_legs_r125_set_equal": new_legs_r125_equal,\n',
    "headline thd r125 tail": (
        '                                 "set_equal_vs_r124":\n'
        '                                     v["set_equal_vs_r124"],\n'
        '                                 "set_equal_vs_r125":\n'
        '                                     v["set_equal_vs_r125"]}\n'
        '                             for k, v in thd.items()},\n'),
    "write-open r126 out": (
        'with open(os.path.join(RESULTS, "r126-watch-sweep29.json"), "w")'),
    "write-open r126 headline": (
        'with open(os.path.join(RESULTS, "r126-headline.json"), "w")'),
    "comment a EIGHTEENTH": 'the sweep-29 fire (the EIGHTEENTH chain',
    "comment h EIGHTEENTH": (
        '    # (h) SWEEP-29 CERTIFICATE captures (the EIGHTEENTH reading: '
        'set-equal\n'),
    "disc layer label": 'L4 search-route (sweep-29 certificate leg)',
    "comment k SEVENTEEN-chain": (
        '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
        '    # the EIGHTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
        '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125 SEVENTEEN-chain\n'
        '    # certificate)\n'),
    "print SWEEP-29": 'print("SWEEP-29 CRAWL COMPLETE',
    "MAINTENANCE form block": (
        '"MAINTENANCE form (the EIGHTEENTH reading vs the "\n'
        '                    "seventeen-chain r106+r107+r109+r110+r112+r113"\n'
        '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125 "\n'
        '                    "certificate) "\n'),
    "r126 form string": 'the r126 registered sweep-29 form',
    "D74 THIRTEENTH out": "the D74 rule's THIRTEENTH ORDINARY exercise ",
    "2_epoch TWENTY-SECOND out":
        '+ the 2_epoch chain (TWENTY-SECOND reading)',
    "hole comment NINETEENTH": (
        '    # (i) THE HOLE-CONSENSUS RIDER ' + EMD +
        ' the NINETEENTH independent derivation'),
    "hole layer NINETEENTH": (
        '"re-derived on THIS run\'s live L1 ' + EMD + ' the NINETEENTH "\n'
        '                 "independent derivation)"'),
    "NINETEENTH out":
        '"NINETEENTH derivation) + the naming-era leg at BOTH "',
    "doc clone-source x2": 'watch-sweep28-r125.py',
    "doc r125-prior-side": 'the r125\ncapture rides the prior-reading side',
    "doc prereg r106..r125 tail":
        '+ r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125).',
    "doc form string": 'the r126 registered sweep-29 form',
    "crawl def": 'def _crawl(base, max_pages=10):',
    "pagination": 'link.split("<")[1].split(">")[0]',
    "rel-next": '\'rel="next"\' in link',
    "page-N": '&page=N',
    "em-dash total": EMD,
    "URL suffix full-false-limit-1000": '&full=false&limit=1000',
    "URL suffix org-5000": '"https://huggingface.co/api/models?author=" + ORG',
}

doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
doc = src[:doc_end]
print("EM census doc:", doc.count(EMD), "body:", src[doc_end:].count(EMD),
      "total:", src.count(EMD))

counts = {}
for k, needle in forms.items():
    counts[k] = src.count(needle)

# ASSERT phase: expectations themselves derived from the read bytes
# (each grep below RAN before this expectation block was finalized —
# the D87 lesson applied to expectations):
#   grep '"sweep_n": 26' -> 0 ; 27 -> 0 ; 28 -> 0 ; 29 -> 1  (parent
#   already carries the r126 values); run dict key: only '"run": 126'
#   (the '"run": 125,' form is gone); r125-watch name x1 (the chain
#   load; the r126 clone renamed the write pair to r126-*); the
#   with-open WRITE pair = r126-*; the D74 exercise literal x1; the
#   docstring em census 5 + body 6 = 11; the URL-suffix re-derivation
#   (first guess 11/6 was from-memory of the r122-era form — the live
#   grep gave 7/5: the route-probe leg splits the author string across
#   two lines at line 296-297, and the d25/certificate/tokenhead legs
#   share the same single _crawl site — expectations corrected to the
#   live bytes).
expected = {
    "sweep_n 29": 1,
    "maint 23": 1,
    "run 126": 1,
    "r125 watch json (all forms)": 1,
    "r126 watch json (all forms)": 2,
    "r126 headline (all forms)": 1,
    "r125 chain load block": 1,
    "epoch_r125 assign": 1,
    "epoch_seteq_r125": 1,
    "conjunct tail r125": 1,
    "thd form r125 tail": 1,
    "thd_r125 load": 1,
    "thd_r125 owners": 1,
    "seteq_125 form": 1,
    "live-dict r125 tail": 1,
    "new_legs_r125_equal head": 1,
    "full-out r125 key": 1,
    "headline r125 key": 1,
    "headline thd r125 tail": 1,
    "write-open r126 out": 1,
    "write-open r126 headline": 1,
    "comment a EIGHTEENTH": 1,
    "comment h EIGHTEENTH": 1,
    "disc layer label": 1,
    "comment k SEVENTEEN-chain": 1,
    "print SWEEP-29": 1,
    "MAINTENANCE form block": 1,
    "r126 form string": 1,
    "D74 THIRTEENTH out": 1,
    "2_epoch TWENTY-SECOND out": 1,
    "hole comment NINETEENTH": 1,
    "hole layer NINETEENTH": 1,
    "NINETEENTH out": 1,
    "doc clone-source x2": 2,
    "doc r125-prior-side": 1,
    "doc prereg r106..r125 tail": 1,
    "doc form string": 1,
    "crawl def": 1,
    "pagination": 1,
    "rel-next": 1,
    "page-N": 1,
    "em-dash total": 11,
    "URL suffix full-false-limit-1000": 7,
    "URL suffix org-5000": 5,
}

missing = []
for k in expected:
    n = counts[k]
    exp = expected[k]
    status = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
        print(f"{status} {k}: {n} (expect {exp})")
        print(f"     repr: {forms[k][:200]!r}")
    else:
        print(f"{status} {k}: {n}")

print()
if missing:
    raise SystemExit(f"PROBE RED: {missing}")
print("PROBE GREEN — all", len(expected),
      "needle forms pinned from read bytes")