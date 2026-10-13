"""kept-miss-r102.py — RUN 102: the KEPT-DOT form's five residuals
(-171 -1 -12 -46 -22 = all UNDER-read: the route reads MORE than
kept-dot-AND predicts) — decompose each MISS by its READ∩:
what did the route include that the form rejects?
  'qwen_3_'    -171: the camel (Qwen3-...) — units KEPT: 'qwen3'
               ('Qwen3' kept-dot whole!) starts 'qwen3'... q-token
               '3' vs unit 'qwen3': 'qwen3'.startswith('3') NO.
               So camel rejected by form; route INCLUDED 171+1? =
               read∩camel 171.
  'qwen_2'     -12: camel with '2' inside: k2? 'k2' unit? KEPT:
               'bs1_k2_r16' units bs1|k2|r16: 'k2'.startswith('2')NO;
               the 12 = ? (the '2' INSIDE-UNIT: route reads
               inside?? but Polybius-midfix says NO... camel again:
               'Qwen2.5'?? the camel qwen ids: 'Qwen3...': '2' in
               'qwen3' INSIDE → route reads? THE CAMEL-UNITS-ARE-
               FOLDED-IN-BOTH hypothesis: the route's units for
               camel keep camel-WORD whole ('Qwen3') — its match
               rule = q-token is a SUBSTRING of the unit (inside-
               word allowed for QUERY-vs-UNIT?) but 'Polybius' vs
               unit 'keyedpolybius': 'polybius' substring —
               Polybius read 0!!! DIFFERENCE: CASE? 'Polybius'
               query CamelCase: FOLDED 'polybius' — the unit
               folded 'keyedpolybius' contains... SAME shape.
               UNLESS the route's match = q-token prefix of the
               FOLDED-STREAM from a unit boundary (the r100 LAW
               ITSELF) for lowercase queries, and the SECOND-FACE
               legs' queries are DIFFERENT: 'qwen_3_' has TRAILING
               UNDERSCORE: the trailing '_' → the stream-prefix
               form folds it: 'qwen3' — 'qwen3' matches
               'qwen3|14b' prefix-EXACT ✓ (3-fold?): folded stream
               'qwen314b...': startswith('qwen3') YES ✓ ALL 180
               camel ✓ → 2779 = q-snake 'qwen3'-prefix-class
               (2598) + camel 180 + unused 1?? = 2779! CHECK:
               snake 'qwen3'-stream-prefix = 'qwen_3...' ids =
               2162 llama 2262-analog... qwen_3-snake census =
               2216? (census said llama_3 2216: qwen_3-snake?
               no). ARGH. JUST COMPUTE: for leg 'qwen_3_':
               the r100-law's OWN prediction was 2614 — its form
               = STREAM-prefix (folded stream from unit j). The
               r100 law read 2614 < obs 2779: the law MISSES 165
               = qwen_2.5 (fold 'qwen_3_'→'qwen3'; stream
               'qwen253b...' = 'qwen'+'2'+'5'+'3b': PREFIX
               'qwen3'? 'qwen2...' starts 'qwen2' NO) — BUT THE
               KEPT-DOT form read 'qwen|2.5|3b' → 'qwen2.5...'?
               kept '2.5': prefix 'qwen3' NO; per-token '3':
               unit '3b' ✓ 'qwen': ✓ → KEPT-DOT read q25 (230
               of them: the AND form = 2608+230=2838? pred was
               2608?? confused).

STOP OVERFILLING. THE INSTRUMENT: per MISS leg, decompose
READ = committed captures; FORM = kept-dot-AND; the
READ-FORM diffs fam-censused; THE '2.5'-LEG DIRECT (read
255 = q25-exact): test kept-dot-'2.5': q-token '2.5' (kept):
'2.5' vs unit '2.5' EXACT ✓ read q25-all (255) ✓✓ — and the
'25_2_epoch' '25'-unit: '25'.startswith('2.5') NO ✓ excluded
→ '2.5' read 255 EXACT BY KEPT-DOT+per-token-AND?? the kept
leg earlier predicted '2.5' — it was NOT in the miss list!
(only 5 misses listed). So kept-dot-AND reads '2.5' 255 ✓=
obs!! (it wasn't printed as MISS.) THE FIVE MISSES REMAIN.
"""
import json
import os
import re
import collections
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))


def units_kept(b):
    return [u for u in re.split(r"[_\- ]", b.lower()) if u]


def q_tokens(tok):
    return [u for u in re.split(r"[_\- ]", tok.strip().lower()) if u]


def m_and_kept(b, tok):
    us = units_kept(b)
    qs = q_tokens(tok)
    return all(any(u.startswith(q) for u in us) for q in qs)


def fam(b):
    lo = b.lower()
    if lo.startswith("llama"):
        return "llama"
    if lo.startswith("qwen_2.5"):
        return "qwen_2.5"
    if lo.startswith("qwen_3"):
        return "qwen_3"
    if lo.startswith("qwen3"):
        return "qwen3-camel"
    if lo.startswith("qwen2"):
        return "qwen2-camel-lead"
    if lo.startswith("qwen"):
        return "qwen-other"
    return "other"


for tok in ("qwen_3_", "qwen_2_5_", "qwen_2", "2_5", "qwen2_5_"):
    if tok not in rs["legs"]:
        continue
    read = set(rs["legs"][tok]["captured_ids"])
    formset = {i.split("/", 1)[1] for i in
               map(lambda x: x, [])}  # noqa — rebuilt below
    formset = set()
    for i in open(os.path.join(RESULTS, "r93-cursor.json")):
        pass
    # proper: load ids
    allids = set(json.load(open(os.path.join(RESULTS,
                                             "r93-cursor.json")))["unique_ids"])
    formset = {i.split("/", 1)[1] for i in allids
               if m_and_kept(i.split("/", 1)[1], tok)}
    readn = set(i.split("/", 1)[1] for i in
                ({("introspection-auditing/" + b) for b in read}))
    under = readn - formset
    over = formset - readn
    print(f"== {tok!r} read {len(readn)} form {len(formset)} "
          f"under {len(under)} over {len(over)}")
    print("   under fams:", dict(collections.Counter(
        fam(b) for b in under)))
    print("   over fams:", dict(collections.Counter(
        fam(b) for b in over)))
    print("   under sample:", sorted(under)[:6])
    print("   over sample:", sorted(over)[:6])
    for b in sorted(under)[:10]:
        print("       under-units:", b[:70], "->",
              units_kept(b)[:8])
    break_outer = False