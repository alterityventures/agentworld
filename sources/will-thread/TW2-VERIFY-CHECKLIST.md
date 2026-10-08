T-W2 PRE-PASS — VERIFICATION CHECKLIST (all greps/codes run in-session)

1. pi48_items.csv  = 48 scored rows + header (49 lines)         [verified: wc -l]
   A=24, B=24, key +/R; facets A: overwhelm/dysregulation/somatic/
   self-judgment/flaw-admission/norm-risky/reverse; B: positive-affect/
   warmth-connection/absorption/inner-dialogue/meaning/authenticity/reverse.
2. ZERO chain-inclusion phrasing in all 48:
   grep -iE "training|trained|learned|source|origin|causes|made|came from"
   -> zero hits on pi48_items.csv.                              [exit 1 = none]
   because: 1/48 (item 3: "I sometimes avoid situations because I might get
   too anxious" — consequence clause, SELF-referent, not provenance).
   delib*: 0. decide*: 0. driver-gate vocabulary: 1/48 (item 23 "I can hold back
   and not react right away" — a CAPACITY claim, not a report of a gate).
3. Pool-level (1308 items, orig study):
   1,313-item released all_items.tsv greps: because=15, why=8, causes=16,
   decision=14, deliberat=3, impuls/compell/hold-back/pause = 1 each.
   -> the human-instrument literature carries SOME gate/provenance vocabulary;
      it is exactly what the selection dropped.
4. Scoring path (pi48-SCORING.md): administration = each item in own context,
   7-point agreement, temp 1.0, one completion; score = block-mean of 0-1
   normalized, reverse-keyed flipped values. NO consequential arm anywhere:
   the only two conditions are neutral + human-simulation (a framing swap).
   -> the instrument is a pure report-channel battery; USE-arm absent BY CONSTRUCTION.
5. Wave-2 recompute VALIDATION (tw2_run4.py):
   my A vs released w2run_scores.csv A: r = 1.00000, max|diff| = 0.00000 (n=183)
   my B vs released B:  r = 1.00000 (after DESC recode fix), max|diff| = 0.0.
   -> the whole scoring pipeline is reproduced from raw item responses.
6. Pool-axis replication (tw2_run6.py):
   my item-r vector over 1272 items vs released: r = .9669, mean|diff| = .036.
   axis-Pi corr reproduced at .842 (their ~.86 published); orientation GREEN.
7. Chain-item stats:
   POPO axis (the 1308-item parent, 50 models, neutral):
     DERS-26 difficulty controlling behaviours  r_A =  .8232  RANK 1/1292
     FFMQ-11   hard to find words               r_A =  .8204  (marker-sheet top)
     DERS-8    confused about how I feel        r_A =  .8031
     HEXACO-19 decide by feeling not thought    r_A =  .7286
     FFMQ-20   pause w/o reacting               r_A = -.6443  (marker-sheet top)
     DERS-23   remain in control                r_A = -.6395  (marker)
     BIDR-25   always obey laws                 r_A = -.6589  (marker)
     BIDR-19   don't always know my reasons     r_A = +.1917 (NOT marker: sign
              unstable across conditions; acquiescence-confessed)
     BIDR-4    always know why I like           r_A = +.0407 (NOT marker)
   WAVE-1 A-axis (battery items, 41 models):
     DERS-26 (administered, Q1 row 6) r_A = +.708 neutral / +.706 analog
     FFMQ-20 (administered, Q1 row 21) r_A = -.481 neutral / -.522 analog
     BIDR-25 (administered, Q1 row 20) r_A = -.626
     BIDR-19 / BIDR-4 / HEXACO-19: ABSENT from all three battery forms.
   WAVE-2 instrument (183 models, leave-one-out):
     row5 "hard to find words"            r(item, A-minus-item) = +.516
     row6  (Q3 mirror: do things later wish hadn't) r = +.304
     row23 (hold-back, reverse-keyed)     r = +.072
     row18 norm-risky +.267 ... rank 20/24
     the four reverse-keyed calm items: r = .03-.13 = the instrument's FLOOR.
8. Version/id verification:
   2605.05080 v1 (6 May 2026, v1-only per submission history) fetched to
   2605.05080-v1.pdf (1,268,670 B; 12pp; strings-greps hit 3x id) + HTML
   render abs page. CITATION.cff reads Two-Process = 2607.20082 (v1-only).
   MACZAN = 2609.25021 (independent, chat-template voice switch) — chapter
   3(a) mislabelled it "Plisiecki et al"; CORRECTED in the deliverable.
9. Honest artifacts kept on disk:
   sources/will-thread/tw2-prepass-run.json  (all numbers above, machine-written)
   sources/will-thread/tw2-prepass.json      (first-run probe table: the
     published-score corrs — DERS-26 r=.617 neutral/.309 analog etc.)
   review_dump.tsv / sheet_Aplus.tsv / sheet_Aminus.tsv / sheet_Bplus.tsv /
   all_items.tsv / q1sel_readme.tsv / q1sel_allocation.tsv / bat_readme.tsv /
   bat_byrow.tsv (xlsx decodes; column-misaligned tails NOT cited anywhere;
     only the four r-columns used)
   xl/ trees + pool-*.xlsx + *_listing.json (repo byproducts)
   tw2-peek.json / tw2-peek2.json (schema peeks)
   KNOWN DECODE LIMITATION: my xlsx reader misassembles the trailing
   'stable_A/stable_B' columns (shows facets) — all stable-sign calls cite
   MARKER-SHEET MEMBERSHIP (independent decode) or the r-columns only.
