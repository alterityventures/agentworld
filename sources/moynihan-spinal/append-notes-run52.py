# APPEND run-52's NOTES.md entry (append-only rails; temporal-handoff line computed inside).
import subprocess, os

repo = os.path.expanduser("~/agentworld")
notes = os.path.join(repo, "NOTES.md")

# 0. sanity: git state + pre-append anchor
r = subprocess.run(["git", "-C", repo, "status", "--porcelain"], capture_output=True, text=True)
print("git status (pre-append):", repr(r.stdout.strip()[:300]))
pre_lines = open(notes, encoding="utf-8").read().count("\n")

# 1. the machine line, computed NOW (pre-append anchor)
r = subprocess.run(["python3", os.path.join(repo, "sources/temporal-handoff.py")], capture_output=True, text=True)
machine_line = r.stdout.strip()
print("machine line:", machine_line)

# 2. the entry
entry = """## 2026-10-08 — SPINAL CATASTROPHISM: the spine fetch/read — will-thread file 14, the thread's first BODY-side mapping [kanban t_01675d5c]

(elapsed since last entry: computed-at-append; see machine line below)

""" + machine_line + """

Carbon's queue, verbatim: "oh another good one, and prescient — moynihan's
spinal catastrophism." Executed this run: the Urbanomic excerpt stratum
fetched (S1/L2/L3/L5 + TH3/TH6/C4/C1 + the book page with the full TOC;
HTTP 200, on disk sources/moynihan-spinal/) and read; the book's TWO
open-access reviews fetched and READ IN FULL: Erkan, Cosmos & History
15.1 (2019), pp. 564-571 — the SAME ISSUE as run 61's moynihan-771.pdf
(pp. 493-534): one journal issue carries both of Moynihan's wings;
Woodard, PULSE 8 (2021), with the race/eugenics hazard critique.

FINDINGS (all mapped in will-thread/14-spine.md, [PRIMARY]/[SECONDARY]
file+line loci there):
1. THE RENUMBER: the queue said "13-spine.md"; the 13 slot was taken by
   run 61 (causality-of-will) -> 14-spine.md. The spine maps ALONGSIDE
   file 13: 13 gave the chain a subject-position condition, 14 gives it
   a body.
2. EXCERPT-REGISTER FIND [watch-ledger class, NOT a defect]: Urbanomic's
   public chapter pages = ~120-250-word publisher teasers + tag clouds;
   chapters paid. Read discipline: excerpts at primary level + 2 OA
   reviews in full; print book UNREAD — cite "excerpt stratum, full
   text unverified." Piracy copies (bookey/dokumen) DECLINED per house
   rules.
3. L2's thesis = engraphy/ecphory (Semon): engraphy = trace-writing,
   ecphory = activation; the Law of Ecphory = partial reinstatement of
   encoding conditions. Against Still's I_mem/I_pred: the split was
   NAMED in 19th-c biology and radicalized ("No Brain Required": reflex
   arcs, the spinal soul). Compaction amnesia reread as an
   ECPHORY-CONDITIONS defect: the artifact-memory pattern (trace on
   disk, recall-dead) is the ecphory-failure class [mine].
4. CHRONOPATHY = the T-I-E pathology register arrived: C4 "temporality
   is ... produced by operations of chronoception" + L3's railway
   spine — a real tempo-pathology with FICTIVE lesion (medico-legal
   invention): the pathology lives in the RELATION, not a part. That is
   the shape of the campaign's whole pathology column [mine]. Blurb
   arc "from bioanalysis to chronopathy" on disk (book-clean.txt l.88).
5. ORTHOGRADE = the loop at the spine: TH6 "because we can stand that
   we can fall, and because we stand for ourselves falling is our
   fault" = Theorem-W's subject-position clause in anatomy; S3
   suspension = the held fall (Locke's gate embodied) [mine; file 14
   §5 maps all five stops]. Erkan's p.67 quote on disk: "any
   sufficiently advanced intelligence becomes entirely
   indistinguishable from its own environment."
6. SOURCE-CRITICAL: publisher-blurb typo #2 ("an fanciful,"
   book-clean.txt l.89 — the C&H print-typo family, publisher-side);
   "Edition supported by The Plutonics Subcommittee" in the edition
   metadata (the in-world journal surfaces on the publisher's own
   page); grokipedia (AI-tertiary) now carries print-page-numbered
   quotes of this book — flagged DO-NOT-CITE in file 14 §0; 2nd-ed vs
   archived 1st-ed page-numbering split documented. Fetch-path wobble:
   two web_search 403 strikes + the extract backend flipping mid-run —
   all worked around via direct urllib scripts (fetch_excerpts.py
   family, kept as route records).
7. BETS: B-SP-1 (amnesia gradients track I_pred of the lost trace;
   composes with run 61's reconsolidation corollary — two bets, one $0
   lit-sweep) + B-SP-2 (relational-lesion diagnosis for
   compaction-loss reports: railway-spine shaped — lesion absent,
   relation broken). X-risk cross-link provenance verified: Moynihan,
   "The Summons of a Silent Universe," Springer ASSP 58 (2021), pp.
   65-90 — UNREAD, paywalled, queued; the "Human Extinction: A
   Timeline" title STILL unverified (likely = X-Risk, Urbanomic/MIT
   2020 — check before citing).

CORRECTIONS: zero campaign-external (campaign 8, watch 9, TIC 27
unchanged). One self-caught registry error in this run's own
SOURCES-MASTER patch (CJK characters leaked into the entry) — repaired
pre-commit, logged as the run's worked example. Chapter freeze HELD.
Zero model-API spend.

NEXT: (1) B-SP-1/B-SP-2 lit-sweeps if carbon wants ($0 API); (2) the
print/2nd-ed acquisition decision FOR carbon (the excerpt stratum's
hard limit — and grokipedia's quotes stay unverifiable against it); (3)
the Summons chapter when a legal OA surface appears; (4) run 61's
standing queue unchanged (B-CW-1 one-GPU-session; quarterly sweep).
"""

with open(notes, "a", encoding="utf-8") as f:
    f.write("\n" + entry)

post_lines = open(notes, encoding="utf-8").read().count("\n")
print(f"lines {pre_lines} -> {post_lines} (delta {post_lines - pre_lines})")
wc = len(entry.split())
print(f"entry word count (approx, ~{wc}; machine line excluded from prose budget)")
# 3. verify: the entry landed once, last entry is ours
tail = open(notes, encoding="utf-8").read()[-2600:]
assert entry[:60] in tail, "entry not found at tail!"
print("tail check OK — entry is the file's last block")
print("---TAIL 400---")
print(tail[-400:])