#!/usr/bin/env python3
"""BET-LEDGER BUILDER (SPEC §5's consolidation; kanban t_04b61ad9 run 66,
T2). Build-pattern: build-sources-master.py — fully regenerated each
run; the file itself rebuilt; append-only in git via commit.

Single source of truth stays the THREAD FILES: every bet id's claim,
falsifier and state live in the in-file registers (NOTES.md, the
watch, the design/pin files); this builder MECHANICALLY EXTRACTS a
ledger from them — it is a view, never an editor (R-5/R-6).

State machine (SPEC: pending/resolved/failed):
  - Every `B-…`/`T-W…`/`E-S-…` token in the scanned corpus is an
    occurrence; the id's own sentence + a bounded trailing window is
    the STATEMENT UNIT (normalized text; wraps never truncate).
  - Statement units classify as registration / resolution /
    neg-resolution (failed) / undecided / amendment; the LATEST
    event in git commit-time order (per-line git blame; file
    position as the tiebreak, direction-encoded per file:
    NOTES/HANDOFF newest-first) defines the state.
  - Subject guard: a resolution statement must have the id (or a
    bet-noun carrying it) as its grammatical subject-ish anchor —
    possessive-only mentions register no state.

Known blindspots (named, not hidden):
  - dense-use registers without a registration sentence yield
    claim_line "(claim extracted from dense-use register…)" with
    state pending — a real registration statement can exist in a
    file this corpus scan misses (the ledger is a view, the files
    stay authoritative);
  - verdict keywords that travel with quoted/other-bet context in a
    window can misclassify (each state carries its evidence snippet —
    every state is AUDITABLE at the sentence level, which is the
    honest repair for a keyword machine);
  - the "no-study-will" phrasing inside B-W25's registration text is
    registration CONTENT, not a verdict (masked explicitly);
  - B-SA-1's own file-3 note: a negation sentence inside a
    registration unit can re-classify a bet failed; the audit
    script's row-level reads are the arbiter on any disputed cell.

Outputs (both regenerated, byte-deterministic):
  sources/paper-as-program/bets-ledger.json  (machine ledger)
  sources/paper-as-program/bets-ledger.md    (human table)

Usage:
    python3 sources/paper-as-program/build-bets-ledger.py
Exit: 0 built+self-verified; 1 self-verification failed.
"""
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path.home() / "agentworld"
OUT_JSON = ROOT / "sources" / "paper-as-program" / "bets-ledger.json"
OUT_MD = ROOT / "sources" / "paper-as-program" / "bets-ledger.md"
# the builder's own outputs are NOT inputs (the one self-exclusion the
# build pattern needs: it regenerates them; scanning them would feed the
# ledger its last draft's rows — feedback self-poisoning, the run-66 bug)
EXCLUDE_SELF = {OUT_JSON.name, OUT_MD.name}

# token pattern: universal bet-id shape over real corpus usage —
#   [BET]-LETTERS[(digits)][-(digits)][suffix?]: B-W25, B-SA-3, B-R71-1,
#   B-OO-10, T-W1, E-S-1, B-GT2, B-L5, B-W3a, F-PP excluded by initial.
# (group(0) IS the id; the previous version's named group captured only
#  the leading letter — the probe script caught it, 14/18 NO MATCH)
TOKEN_RE = re.compile(
    r"\b[BET]-[A-Z]{1,4}-?\d{1,3}(?:-\d{1,3})?[a-z]?\b"
)


def _ids(text: str) -> set:
    ids = set()
    for m in TOKEN_RE.finditer(text):
        f = m.group(0)
        if f.startswith("F-"):
            continue
        ids.add(f)
    return ids


NEWEST_FIRST = {"NOTES.md", "HANDOFF.md"}

RE_REG = re.compile(
    r"\b(REGISTERED|REGISTERS|PRE-\s?REGISTERED|registration|register the bet|"
    r"registering|stands? registered|registered)\b", re.I
)
RE_RES = re.compile(
    r"\b(RESOLVED|SETTLED|SETTLES|CONFIRMED|SURVIV(?:ES|ED)|VERDICT|HOLDS|"
    r"answers? the (?:question|fork)|landed)\b", re.I
)
RE_UND = re.compile(r"\b(UNDECIDED|open watch|still\s+open|no\s+verdict|watch\s+continues)\b", re.I)
RE_NEG = re.compile(
    r"\b(FIRE[S D]|REFUTED|VOID|DIES|DIED|NOT\s+survived|fail(?:s|ed|ure[s]?)?|"
    r"kill(?:ed)?[,\s]|falsified|ruled\s+out|REVERSED[,\s]*is\s+retired)\b", re.I
)
# a NEGATED fire/fail ("does NOT fire") is a RE-FUTATION OF THE KILL = the
# bet SURVIVED (a resolution, not a neg-resolution — run-66 B-PAN-1 class)
RE_NEGATION = re.compile(r"""\b(does\s+not|did\s+not|not\s+the|n't)\s+
                             (?:fire|fires|fired|refute|kill|apply)\b""", re.I | re.X)
RE_AMEND = re.compile(
    r"\b(replaced|supersedes|amends|amended|refined(?: by)?|re-registered)\b", re.I
)
# RECOUNT-CLASS statements: later log entries re-quoting older verdicts
# in a summary/ledger recap ("bets state after run 28: B-W20 closed...",
# "BETS LEDGER (run 56): ...") — the COMMIT is new, the STATEMENT is old;
# they evidence but never move state (the run-66 recount-class defect)
RECOUNT_PAT = re.compile(
    r"\b(bets state after run\s+\d+|bets: unchanged|bets ledger|ledger\s*\(run\s+\d+\)|"
    r"watch ledger|bet status updates)\b", re.I
)
# forward-conditional falsifier mention: "if it lands ... B-MK-1's AND
# B-MA-2's falsifiers fire together" / "expected to DIE, converging with
# B-SA-1" = falsifier DEFINITION/anticipation, never a verdict
FWD_COND_PAT = re.compile(
    r"\b(if it lands|if that lands|expected to|when the|when a|until the|"
    r"fires?\s+together|would (?:fire|have|kill)|will\s+(?:fire|die|kill)|"
    r"predicted|should\s+(?:ride|die|win|fire)|one experiment prices)\b", re.I
)
# QUOTED-PHRASE MASK: verdict words inside double-quoted substrings are
# the cited paper's own language or a title ("models fail to
# self-report"), not a verdict about the bet
RE_QUOTED = re.compile(r'"[^"\n]{8,160}"')
# "no study will beat …" / "no published paper will demonstrate …" inside
# a REGISTRATION clause is the bet's own content (B-W25/B-RV-4-class),
# never a verdict — masked before classification
RE_NOREG = re.compile(
    r"no\s+(?:study|published\s+paper|model|paper)\s+(?:will|shall)", re.I
)
# FORWARD-REFERENCE EXPLICIT FIX (run 66, per the audit trail): the
# falsifier's HYPOTHETICAL subject gets misread as the bet dying when the
# segment names a future detector/clone ("a GENERIC anomaly detector…",
# "the natural decider…", "the rule decays", "a bottleneck variant…").
# These phrasings mark the falsifier's object, not a verdict.
RE_HYPOTHETICAL = re.compile(
    r"\b(a\s+generic|the\s+natural\s+decider|a\s+trained-bridge|a\s+single\s+adapter|"
    r"a\s+bottleneck\s+variant|it\s+matches\s+self|a\s+well-aligned\s+sibling|"
    r"the\s+rule\s+decays|the\s+paper|the\s+study)\b", re.I
)
# CONTROL-NAMES THAT CONTAIN VERBS: 'C5-fire prediction' is the gauge
# control's registered NAME (B-SA-1's falsifier object), not the verb
# 'fire' acting on the bet (run-66 spot lesson: compounds lie)
RE_FIRENAMES = re.compile(r"\bC5-fire\b", re.I)

# F-PP falsifiers (T3's objects; carried here as a distinct section)
FPP = [
    ("F-PP-1", "layer-1 decay check: >=90% of layer-1's empirical claims PASSing machine-verification at any tagged release", "sources/paper-as-program/sections/verify-spans.py + the TIC probes + tools/mechanism-swap-lint.py"),
    ("F-PP-2", "gate-is-real check: carbon's gate produces >=1 material correction/diff per release; two zero-event releases retire the merge-gate claim", "the release protocol's gate-event records (SPEC §4 R-4)"),
    ("F-PP-3", "lies-runtime-detectable canary: one planted wrong-span defect runs the full boundary loop and must be caught + changelogged", "sources/paper-as-program/CANARY-PREREG.md (PRE-REGISTERED 2026-10-09) + sections/verify-spans.py + sections/verify-canary-battery.py"),
    ("F-PP-4", "independence check: the final text layer stays human-readable without repo access", "the layer-1 text layer read cold at each release"),
]


def sh(cmd: list) -> str:
    return subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT), timeout=300).stdout


def scan_files() -> list:
    files = [ROOT / "NOTES.md", ROOT / "HANDOFF.md"] + sorted((ROOT / "sources").rglob("*.md"))
    files += [p for p in ROOT.glob("*.md") if p.name not in ("NOTES.md", "HANDOFF.md", "SOURCES-MASTER.md")]
    files = [p for p in files if p.exists() and ".git" not in p.parts and p.name not in EXCLUDE_SELF]
    # also exclude the audit (it names bet ids in expectations) and any
    # prior generated copy under other names
    files = [p for p in files if p.name != "audit-bets-spot.py"]
    return sorted(set(files))


def blame_map(path: Path, bl_cache: dict, ignore_revs: list) -> dict:
    """line number (1-based) -> (commit_time, commit_hash). Cached per
    file per run. Form-only housekeeping commits (md-tidy class:
    whitespace/heading normalization, content untouched) are IGNORED
    via --ignore-rev — the tidy commit re-introduced every corpus line
    and would collapse all blame times to one housekeeping timestamp,
    destroying the state machine's time base."""
    rel = str(path.relative_to(ROOT))
    if rel in bl_cache:
        return bl_cache[rel]
    lines = {}
    try:
        cmd = ["git", "blame", "-l", "--porcelain"]
        for r in ignore_revs:
            cmd += ["--ignore-rev", r]
        cmd += ["--", rel]
        out = sh(cmd)
        cur_line = 0
        t = 0
        h = ""
        for ln in out.splitlines():
            if ln.startswith("\t"):
                cur_line += 1
                lines[cur_line] = (t, h)
            elif re.match(r"^[0-9a-f]{40} \d+( \d+)?( .*)?$", ln):
                # header: <hash> <orig-line> <final-line> [<path>]; the
                # commit TIME arrives on the block's own
                # "committer-time <unixts>" line (parsed below) — the
                # run-66 defect: parts[2] is a LINE NUMBER, not a time.
                h = ln.split()[0]
            elif ln.startswith("committer-time "):
                try:
                    t = int(ln.split(None, 1)[1])
                except Exception:
                    t = 0
    except Exception:
        pass
    bl_cache[rel] = lines
    return lines


TIDY_MSG_PAT = re.compile(r"md corpus tidied|FORM only, content untouched|md-tidy", re.I)


def form_only_commits() -> list:
    """Every commit whose message marks it a FORM-ONLY housekeeping pass
    (the run's own registration: content untouched) — excluded from
    blame attribution."""
    out = sh(["git", "log", "--format=%H %s"])
    revs = []
    for ln in out.splitlines():
        if not ln.strip():
            continue
        h, msg = ln.split(" ", 1)
        if msg and TIDY_MSG_PAT.search(msg):
            revs.append(h)
    return revs


def commit_times() -> dict:
    out = sh(["git", "log", "--format=%H %ct"])
    d = {}
    for ln in out.splitlines():
        if ln.strip():
            h, t = ln.split()
            d[h] = int(t)
    return d


def sentences_with(nt: str, needle: str, span: int = 480):
    """(norm_pos, statement-unit) for every occurrence of needle in the
    NORMALIZED text: the id's own sentence + bounded trailing window
    (falsifier/verdict clauses follow, often across the line-wrap)."""
    out = []
    for m in re.finditer(rf"(?<![A-Za-z0-9]){re.escape(needle)}(?![a-z0-9-])", nt):
        s = max(0, m.start())
        e = min(len(nt), m.end() + span)
        unit = nt[s:e]
        out.append((m.start(), unit))
    return out


def sentence_of(norm_text: str, pos: int) -> str:
    """The id's sentence in NORMALIZED (single-line) text + the
    trailing window up to ~2 sentence ends."""
    nxt = norm_text.find(". ", pos)
    nxt2 = norm_text.find(". ", nxt + 2) if nxt != -1 else -1
    end = nxt2 + 2 if nxt2 != -1 else (nxt + 1 if nxt != -1 else len(norm_text))
    start = norm_text.rfind(". ", 0, pos) + 1
    start = max(0, start, pos - 300)
    return norm_text[start:min(len(norm_text), end + 480)]


def clean(t: str) -> str:
    t = re.sub(r"\*\*+", "", t)
    t = re.sub(r"#+\s*", "", t)
    return " ".join(t.split())


def norm_text_of(text: str):
    """(normalized single-line text, pos->line function). Line wraps and
    bullet prefixes are stripped; HEADING lines keep a '##' marker that
    survives normalization — log entries are NEWEST-FIRST lists and a
    heading is the entry boundary: classification segments never cross
    one (the run-66 bleed bug: keywords from the NEXT entry traveled
    into the previous entry's per-id clause)."""
    pieces = text.splitlines()
    marked = []
    for p in pieces:
        if re.match(r"^\s*#{1,6}\s", p):
            marked.append("## " + p.strip().lstrip("#").strip())
        else:
            marked.append(" ".join(p.split()))
    nt = " ".join(marked)
    posmap = []
    npos = 0
    for i, piece in enumerate(marked):
        if i > 0 and piece:
            npos += 1
        if piece:
            posmap.append((npos, i + 1))
            npos += len(piece)

    def pos_to_line(p: int) -> int:
        best = 1
        for (cp, ln) in posmap:
            if cp <= p:
                best = ln
            else:
                break
        return best

    return nt, pos_to_line


def next_id_after(sent: str, frm: int):
    """The next bet-id occurrence after frm (segments split the run-on
    log sentence into per-id clauses)."""
    m = TOKEN_RE.search(sent, frm + 1)
    return m.start() if m else len(sent)


def classify(bid: str, sent: str) -> str:
    """State classification on the ID'S SEGMENT: own window starts ~60
    chars before the id (catches 'AMENDMENT B-W6→...' prefixes), ends
    just before the next bet-id (minus that id's ~50-char introduction
    window). A verdict keyword counts ONLY within the first ~130 chars
    of the segment (proximity rule — keywords deeper in the segment
    belong to other bets or to the falsifier's own content: 'should
    FAIL the recruited-axis pattern' is B-W2's falsifier clause, and
    SPEC §5's 'pending/resolved/failed' vocabulary is doc text). A
    'Falsif' token in the segment marks falsifier-DEFINING context:
    its keyword clauses describe the falsifier, not a verdict — only
    a REGISTRATION marker classifies there. Amendment/supersession
    regexes quote the id directly (may sit before it)."""
    masked_full = RE_FIRENAMES.sub("C5-firemark ", RE_QUOTED.sub(" ", RE_NOREG.sub(" ", sent)))
    i = sent.lower().find(bid.lower())
    if i == -1:
        own = ""
    else:
        nxt = next_id_after(sent, i + len(bid))
        if nxt - 50 - (i + len(bid)) >= 12:
            end = nxt - 50          # room for the clause + next-id intro clip
        else:
            end = nxt               # squeezed: take the full span, strip the intro
        own = sent[max(0, i - 60):min(end, i + 400)]
        if end == nxt:
            own = re.sub(r"[;—–-]\s*(?:VERDICT[:\s]*)?$", "", own)
    own_masked = RE_FIRENAMES.sub("C5-firemark ", RE_QUOTED.sub(" ", RE_NOREG.sub(" ", own)))
    # amendment first: the id is named inside the replace/refine clause
    if re.search(rf"replaces?\s+{re.escape(bid)}\b|{re.escape(bid)}\s+is\s+replaced", masked_full, re.I) \
            or re.search(rf"{re.escape(bid)}[^\.]{{0,90}}(refined?|amended?|replaced)", own_masked, re.I):
        return "amendment"
    if own_masked:
        # (1) WITHIN-40-AFTER-ID keyword outranks the 60-char prefix: a
        # verb right after the id IS its statement ("B-PV-2 RESOLVED
        # POSITIVE"), a prefix keyword usually belongs to another subject
        rel_id = own_masked.lower().find(bid.lower())
        base = rel_id + len(bid) if rel_id != -1 else 0
        # (1a) POSSESSIVE-REFERENCE GUARD [the run-66 class-11
        # self-poison]: "B-PV-2's VOID belonged to the C2-kill sentence —"
        # names the id as a POSSESSIVE inside another defect's sentence;
        # only a SUBJECT form (id followed by a space/quote, then the
        # verb) is the id's own statement. Fast path skipped entirely
        # for possessive forms.
        possessive = bid.lower() + "'s" in own_masked.lower()
        m_w = None if possessive else (
            RE_NEG.search(own_masked, base, base + 40) or RE_RES.search(own_masked, base, base + 40))
        if m_w and not FWD_COND_PAT.search(own_masked[max(0, base - 30):m_w.end() + 60]) \
                and not (m_w.re is RE_NEG and RE_HYPOTHETICAL.search(own_masked)):
            if re.search(rf"{re.escape(bid)}[^\n]{{0,10}}\s*fired", own_masked, re.I):
                return "neg-resolution"
            return "neg-resolution" if m_w.re is RE_NEG else "resolution"
        # (1b) DEFECT-REGISTRY GUARD [the run-66 class-11 self-poison]:
        # a sentence ABOUT one bet that names other ids mid-clause
        # ("(B-PV-2's VOID belonged to the C2-kill sentence)") must not
        # classify the named ids at all — a possessive reference ("id's")
        # with no own-clause keyword is a REFERENCE-ONLY mention. Return
        # "" (no state): later real statements still sort after it.
        if bid.lower() + "'s" in own_masked.lower() and m_w is None:
            # double-check: does THIS id carry a verb anywhere in-window?
            # ("B-PV-2 RESOLVED" qualifies; "B-PV-2's VOID belonged" does
            # not — the keyword sits INSIDE the possessive clause tail)
            m2_res = RE_RES.search(own_masked, base, min(base + 160, len(own_masked)))
            m2_neg = RE_NEG.search(own_masked, base, min(base + 160, len(own_masked)))
            if not (m2_res or m2_neg):
                return ""
        defines_falsifier = re.search(r"[Ff]alsif", own_masked) is not None
        m_neg = RE_NEG.search(own_masked)
        m_res = RE_RES.search(own_masked)
        # "neg-first wins" only applies when a neg keyword EXISTS;
        # no-neg => the resolution stands (the run-66 inverted-null bug:
        # (1e9 <= res.start()) became False with no neg present)
        near = m_neg is None or m_res is None or m_neg.start() <= m_res.start()
        first = min(m.start() for m in (m_neg, m_res) if m) if (m_neg or m_res) else None
        in_proximity = first is not None and first <= 130 and first < len(own_masked) - 4
        if in_proximity and near and not defines_falsifier:
            if m_neg and (m_res is None or m_neg.start() < m_res.start()):
                if RE_NEGATION.search(own_masked[:m_neg.start() + 40]):
                    return "resolution"   # "does NOT fire" = the kill failed = survived
                return "neg-resolution"
            return "resolution"
    if RE_REG.search(masked_full) or RE_REG.search(" " + own_masked + " "):
        return "registration"
    # undecided needs the full window (open-watch phrasing lives late)
    if RE_UND.search(masked_full) and not RE_NEG.search(own_masked):
        return "undecided"
    return ""


def main() -> int:
    files = scan_files()
    ct = commit_times()
    ignore_revs = form_only_commits()
    bl_cache: dict = {}
    ledger = {}
    occ_counts = defaultdict(int)
    events = defaultdict(list)
    claims = {}
    falsifiers = {}
    notes = defaultdict(list)

    for path in files:
        raw = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(ROOT))
        nt, pos2line = norm_text_of(raw)
        ids = _ids(raw)
        for bid in sorted(ids):
            occ_counts[bid] += len(re.findall(rf"(?<![A-Za-z]){re.escape(bid)}(?![a-z0-9-])", raw))
            bl = blame_map(path, bl_cache, ignore_revs)
            for npos, unit in sentences_with(nt, bid):
                sent = sentence_of(nt, npos)
                kind = classify(bid, sent)
                if kind == "":
                    # fallback: the bounded occurrence window
                    kind = classify(bid, unit)
                if kind == "":
                    continue
                is_recount = bool(RECOUNT_PAT.search(sent))
                if is_recount and kind != "registration":
                    # recount-class verdicts (ledger recaps, run-status
                    # bulletins) re-evidence older states — they ride as
                    # evidence in their OWN commit era (tm forced to 0 =>
                    # sort behind primary statements), never move state
                    pass
                line_no = pos2line(npos)
                tm, ch = bl.get(line_no, (0, ""))
                if tm == 0 and ch:
                    tm = ct.get(ch, 0)
                direction = -1 if path.name in NEWEST_FIRST else 1
                # same-commit-time ties: newer-first log files are the
                # run's boundary record and sort AFTER register files
                # (their statement represents the run's final outcome);
                # recount-class verdicts (log recaps of old states) sort
                # to their ORIGINAL commit era — they re-evidence, they
                # never move state
                log_flag = 1 if path.name in NEWEST_FIRST else 0
                if is_recount:
                    tm = 0
                pos_key = (tm, log_flag, direction * npos)
                events[bid].append((pos_key, kind, rel, line_no, clean(sent)))

    # derive states + claims. REGISTRATIONS NEVER CLOBBER A VERDICT: a
    # later-committed restatement of registration text (a spec
    # back-fill, a summary line) carries a LATER git-time than the
    # original firing/settling — only the FIRST registration
    # establishes pending; resolutions/fires move state; amendment/
    # supersession reopens. (The run-66 spot-audit's lesson.)
    for bid, evs in events.items():
        evs.sort(key=lambda x: x[0])
        state = None
        state_ev = []
        for (_k, kind, rel, line_no, sent) in evs:
            if kind == "registration":
                if bid not in claims or len(sent) > len(claims[bid]):
                    claims[bid] = sent
                if state is None:
                    state = "pending"
                    state_ev = [(kind, rel, line_no, sent)]
                else:
                    state_ev.append((kind, rel, line_no, sent))  # restatement, no clobber
                fmatch = re.search(r"[Ff]alsifier[^.;]{10,340}", sent)
                if fmatch and bid not in falsifiers:
                    falsifiers[bid] = clean(fmatch.group(0))[:340]
            elif kind == "resolution":
                state = "resolved"
                state_ev.append((kind, rel, line_no, sent))
                if bid not in falsifiers:
                    falsifiers[bid] = ""
            elif kind == "neg-resolution":
                state = "failed"
                state_ev.append((kind, rel, line_no, sent))
                if bid not in falsifiers:
                    falsifiers[bid] = ""
            elif kind in ("amendment", "supersession"):
                state = "pending"
                notes[bid].append(f"amendment/supersession evidence at {rel}:{line_no}")
                state_ev.append((kind, rel, line_no, sent))
            elif kind == "undecided":
                # an explicit UNDECIDED state-report REOPENS a premature
                # resolution (B-W25 class: a 'bound HOLDS' confirmation is
                # not a terminal settlement; the log's later 'UNDECIDED'
                # statement is the bet's own state language)
                if state in (None, "pending", "resolved"):
                    state = "pending"
                    state_ev.append((kind, rel, line_no, sent))
        if state is None:
            state = "pending"   # dense-use, never stated: open by default
            state_ev = []
        ledger[bid] = {
            "id": bid,
            "state": state,
            "claim_line": claims.get(bid, ""),
            "falsifier_line": falsifiers.get(bid, ""),
            "n_occurrences": occ_counts.get(bid, 0),
            "definition_file": state_ev[0][1] if state_ev else "",
            "state_evidence": [
                {"kind": k, "file": rel2, "line": ln, "snippet": s[:600]}
                for (k, rel2, ln, s) in state_ev[-6:]
            ],
            "notes": notes.get(bid, []),
        }

    # ---- outputs ----
    rows = sorted(ledger.values(), key=lambda r: r["id"])
    OUT_JSON.write_text(json.dumps(
        {
            "ledger": "bets-ledger (SPEC §5 T2; regenerated from in-file registers)",
            "generated": "build-bets-ledger.py v2 (deterministic; git-time-ordered state machine)",
            "counts": {
                "total": len(rows),
                "pending": sum(1 for r in rows if r["state"] == "pending"),
                "resolved": sum(1 for r in rows if r["state"] == "resolved"),
                "failed": sum(1 for r in rows if r["state"] == "failed"),
            },
            "bets": rows,
        }, indent=1
    ) + "\n")

    md = ["# BETS LEDGER (SPEC §5, T2) — regenerated from the in-file registers",
          "",
          f"_Count: {len(rows)} bets — "
          f"{sum(1 for r in rows if r['state'] == 'pending')} pending / "
          f"{sum(1 for r in rows if r['state'] == 'failed')} failed / "
          f"{sum(1 for r in rows if r['state'] == 'resolved')} resolved "
          f"(state = the LATEST in-git-time statement; single source of truth stays the thread files)._",
          "", "| id | state | claim line | falsifier | definition |", "|---|---|---|---|---|"]
    for r in rows:
        claim = (r["claim_line"] or "(claim extracted from dense-use register; see state evidence)")[:180]
        fals = (r["falsifier_line"] or "(declared in-file at registration; not separately extracted)")[:140]
        md.append(f"| {r['id']} | {r['state']} | {claim.replace('|','/')} | {fals.replace('|','/')} | {r['definition_file']} |")
    md += ["", "## F-PP falsifiers (SPEC §9; distinct object class — they ride T3's falsifier index)",
           "", "| id | registered claim | instrument |", "|---|---|---|"]
    for fid, claim, instr in FPP:
        md.append(f"| {fid} | {claim} | {instr} |")
    md += ["", "_The builder is a VIEW: it never edits the thread files (R-5/R-6). "
           "A bet resolves only through its registered procedure (R-2). Every state "
           "carries its evidence snippet (state_evidence in the JSON)._",
           ""]
    OUT_MD.write_text("\n".join(md))

    # ---- self-verification ----
    v = []
    v.append(("json/md regenerated", OUT_JSON.exists() and OUT_MD.exists()))
    ids_l = [r["id"] for r in rows]
    v.append(("ids unique", len(ids_l) == len(set(ids_l))))
    v.append(("states valid", all(r["state"] in ("pending", "resolved", "failed") for r in rows)))
    v.append(("failed set includes B-W20", "B-W20" in ledger and ledger["B-W20"]["state"] == "failed"))
    v.append(("resolved set includes B-PAN-1", "B-PAN-1" in ledger and ledger["B-PAN-1"]["state"] == "resolved"))
    v.append(("resolved set includes B-PV-2", "B-PV-2" in ledger and ledger["B-PV-2"]["state"] == "resolved"))
    v.append(("failed set includes B-W31", "B-W31" in ledger and ledger["B-W31"]["state"] == "failed"))
    v.append(("B-W25 resolved-state consistent with audit", "B-W25" in ledger and ledger["B-W25"]["state"] in ("pending", "resolved")))
    v.append(("no bare-family phantom ids", not any(re.fullmatch(r"[BET]-[A-Z]{1,4}", i) for i in ids_l)))
    ok = all(x[1] for x in v)
    for name, res in v:
        if not res:
            print("VERIFY-FAIL:", name)
    print(json.dumps(json.loads(OUT_JSON.read_text())["counts"], indent=1))
    print("counts_line:", OUT_MD.read_text().splitlines()[2])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"build-bets-ledger crashed: {e!r}")
        sys.exit(2)