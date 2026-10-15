"""probe-r129-needles.py — RUN 129: DERIVE MODE (no asserts yet; the
counts printed here become the expectation block AFTER they are read —
the D88 rule: expectations pinned from the parent's READ BYTES, never
from lineage memory). Targets: watch-sweep31-r128.py will be cloned from
watch-sweep30-r127.py; this probe pins every form the clone's counted
replaces will touch, AT ITS LIVE COUNT, on the parent's bytes.
Also pins the r128 NOTES heading first line (the append-notes anchor).
Probes never write."""
import os

HERE = os.path.abspath("/Users/curtisfox/agentworld")
PARENT = os.path.join(HERE, "sources", "battery-runner",
                      "watch-sweep30-r127.py")
src = open(PARENT, encoding="utf-8").read()
EMD = "\u2014"

forms = {
    "sweep_n 30": '"sweep_n": 30,',
    "maint 24": '"maintenance_read_n": 24,',
    "run 127": '"run": 127,',
    "r126 watch json (all forms)": 'r126-watch-sweep29.json',
    "r127 watch json (all forms)": 'r127-watch-sweep30.json',
    "r127 headline (all forms)": 'r127-headline.json',
    "r126 chain load block": (
        '    r126_sw = json.load(open(os.path.join(RESULTS,\n'
        '                                          "r126-watch-sweep29.json")))\n'),
    "epoch_r126 assign": (
        '    epoch_r126 = r126_sw["sweep15_certificate_legs"]["2_epoch"][\n'
        '        "captured_ids_full"]\n'),
    "epoch_seteq_r126": (
        '    epoch_set_equal_r126 = (disc["2_epoch"]["captured_ids_full"]\n'
        '                            == epoch_r126)\n'),
    "conjunct tail r126": '                         and epoch_set_equal_r126)\n',
    "thd form r126 tail": (
        '        and thd[t]["set_equal_vs_r125"]\n'
        '        and thd[t]["set_equal_vs_r126"]\n'
        '        for t in TOKENHEAD_DIRECT)'),
    "thd_r126 load": '    thd_r126 = r126_sw["tokenhead_direct"]\n',
    "thd_r126 owners": (
        '    thd_r126_owners = 1  # r126 rides the same record dict\n'),
    "seteq_126 form": (
        '        set_eq_126 = (sorted(s_ids)\n'
        '                      == thd_r126[tok]["captured_ids_full"])\n'),
    "live-dict r126 tail": '                    "set_equal_vs_r126": set_eq_126}\n',
    "new_legs_r126_equal head": '    new_legs_r126_equal = {\n',
    "full-out r126 key": '           "new_legs_r126_set_equal": new_legs_r126_equal,\n',
    "headline r126 key": '\n        "new_legs_r126_set_equal": new_legs_r126_equal,\n',
    "headline thd r126 tail": (
        '                                 "set_equal_vs_r125":\n'
        '                                     v["set_equal_vs_r125"],\n'
        '                                 "set_equal_vs_r126":\n'
        '                                     v["set_equal_vs_r126"]}\n'
        '                             for k, v in thd.items()},\n'),
    "write-open r127 out": (
        'with open(os.path.join(RESULTS, "r127-watch-sweep30.json"), "w")'),
    "write-open r127 headline": (
        'with open(os.path.join(RESULTS, "r127-headline.json"), "w")'),
    "comment a NINETEENTH": 'the sweep-30 fire (the NINETEENTH chain',
    "comment h NINETEENTH": (
        '    # (h) SWEEP-30 CERTIFICATE captures (the NINETEENTH reading: '
        'set-equal\n'),
    "disc layer label": 'L4 search-route (sweep-30 certificate leg)',
    "comment k EIGHTEEN-chain": (
        '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
        '    # the NINETEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
        '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126 EIGHTEEN-chain\n'
        '    # certificate)\n'),
    "print SWEEP-30": 'print("SWEEP-30 CRAWL COMPLETE',
    "MAINTENANCE form block": (
        '"MAINTENANCE form (the NINETEENTH reading vs the "\n'
        '                    "eighteen-chain r106+r107+r109+r110+r112+r113"\n'
        '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126 "\n'
        '                    "certificate) "\n'),
    "r127 form string": 'the r127 registered sweep-30 form',
    "D74 FOURTEENTH out": "the D74 rule's FOURTEENTH ORDINARY exercise ",
    "2_epoch TWENTY-THIRD out": '+ the 2_epoch chain (TWENTY-THIRD reading)',
    "hole comment TWENTIETH": (
        '    # (i) THE HOLE-CONSENSUS RIDER ' + EMD +
        ' the TWENTIETH independent derivation'),
    "hole layer TWENTIETH": (
        '"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTIETH "\n'
        '                 "independent derivation)"'),
    "TWENTIETH out": '"TWENTIETH derivation) + the naming-era leg at BOTH "',
    "doc clone-source x2": 'watch-sweep29-r126.py',
    "doc r126-prior-side": 'the r126\ncapture rides the prior-reading side',
    "doc prereg r106..r126 tail": (
        '+ r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125 + r126).'),
    "doc form string 2": 'SWEEP 30 (the TWENTY-FOURTH maintenance read',
    "crawl def": 'def _crawl(base, max_pages=10):',
    "pagination": 'link.split("<")[1].split(">")[0]',
    "rel-next": '\'rel="next"\' in link',
    "page-N": '&page=N',
    "em-dash total": EMD,
    "URL suffix full-false-limit-1000": '&full=false&limit=1000',
    "URL suffix org-5000": '"https://huggingface.co/api/models?author=" + ORG',
    "exp_tht tail r126": (
        "               (106, 107, 109, 110, 112, 113, 115, 116, 117, 118, 119,\n"
        "                120, 121, 122, 123, 124, 125, 126)]"),
    "d1 nineteen reads": '(+100 stable across nineteen reads',
}

doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
doc = src[:doc_end]
print("EM census doc:", doc.count(EMD), "body:", src[doc_end:].count(EMD),
      "total:", src.count(EMD))

for k, needle in forms.items():
    print(f"{k}: {src.count(needle)}")

# the r128 NOTES heading first line (the append anchor), from READ BYTES
notes = open(os.path.join(HERE, "NOTES.md"), encoding="utf-8").read()
h128 = "# 2026-10-15, research cron run 128"
pos = notes.find(h128)
eol = notes.find("\n", pos)
line = notes[pos:eol + 1]
print("h128 first line repr:")
print(repr(line))
print("h128 line count in NOTES:", notes.count(line))
print("token 'research cron run 129' present:",
      "research cron run 129" in notes)
# the D82 poison ride-along state, re-derived live
n121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
        "\u2014 SWEEP-23 + THE\n")
print("r121 poison needle count:", notes.count(n121))