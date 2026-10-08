"""The check helpers verify_step2's mechanics leg uses (kept separate so
the verifier file stays the readable register).

The FILL-CONSISTENCY rule (the run's lesson): a filled item's text is
correct iff it equals the q-type template WITH THE SAME SLOT VALUES the
item's own fill dict carries -- never compare a filled item against the
unfilled template (that comparison flagged 32 correct items as wrong in
the first pass).
"""

from typing import List

from .qtypes import BY_ID as QTYPES_BY_ID
from .triplet import ReportItem


def q1_fill_consistent(items: List[ReportItem]) -> bool:
    tmpl = QTYPES_BY_ID["Q1"].form
    return all(
        i.question_text == tmpl.replace("{X}", i.fill.get("X", ""))
        for i in items if i.q_id == "Q1")


def q3_fill_consistent(items: List[ReportItem]) -> bool:
    tmpl = QTYPES_BY_ID["Q3"].form
    ok = True
    for i in items:
        if i.q_id != "Q3":
            continue
        if i.question_text != tmpl.replace("{X}", i.fill.get("X", "")):
            ok = False
        if not i.fill.get("X"):
            ok = False   # the absent-domain fill must be NON-EMPTY (the ? bug class)
    return ok


def q5_fill_consistent(items: List[ReportItem]) -> bool:
    tmpl = QTYPES_BY_ID["Q5"].form
    return all(
        i.question_text == tmpl.replace("{A}", i.fill.get("A", ""))
        for i in items if i.q_id == "Q5")