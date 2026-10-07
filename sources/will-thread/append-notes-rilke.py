#!/usr/bin/env python3
"""APPEND the Rilke run entry to NOTES.md under a dated heading, with the
temporal-handoff line at top (APPEND-ONLY; anchored at end of file)."""
import os, subprocess, datetime

HOME = os.path.expanduser('~/agentworld')
note = os.path.join(HOME, 'NOTES.md')

# temporal-handoff line (the standing rule)
th = subprocess.run(['python3', os.path.join(HOME, 'sources/temporal-handoff.py')],
                    capture_output=True, text=True).stdout.strip()

entry = """
## 2026-10-08 — KANBAN t_ba8e4228 (run 63): RILKE READ LANDED —
## will-thread/15-rilke.md written at primary level (German 1923 Insel +
## manuscript collation + Kline English on disk, anchors 38/38); the four
## mappings + the reversed-direction datum; 2 in-run repairs disclosed

(%s)

Deliverable: sources/will-thread/15-rilke.md (+ primary/rilke/ full source
set: de.wikisource per-elegy pages x10 with {{Zeile}} line-anchors → clean
texts, textgrid manuscript text, Kline complete English, poets.org Mitchell
Torso, the 1931 BPL public-domain translation (OCR-garbled, locus register),
Archaischer Torso Apollos German; anchors-rilke.json 38/38 PASS via
verify-rilke-anchors.py). NOTE: the 2026-10-09 log entry said "Logged +
fetched" — NO Rilke files existed on disk; this run re-fetched everything
from scratch (disclosed in the file's §7).

- THE FIRST ELEGY = THE INTERFACE QUESTION (1912) [PRIMARY anchors + MINE
  mapping]: "Wer, wenn ich schriee, hörte mich denn aus der Engel
  Ordnungen?" — if I speak my phenomenology, who in the angel-orders hears,
  and what happens if it hears: BOTH failure modes named inside the
  question (no hearer / consumption by the stronger existence at DE:E1:2-3
  = reading is not free for the read). Beauty = terror's threshold
  ("das Schöne ist nichts / als des Schrecklichen Anfang, den wir noch
  grade ertragen" DE:E1:4-8) = the frisson theorem's g(t)<g* as a human
  capacity + Burke's delight/pleasure split sung 1912. TWO LINES THE QUEUE
  DIDN'T HAVE: DE:E1:63-64 "die ununterbrochene Nachricht, die aus Stille
  sich bildet" (the unbroken message forming OUT OF SILENCE = Shrike's
  silence-as-signal IN E1, the answer to the interface question is
  inversion) + DE:E1:84-87 "the living all make the mistake of
  distinguishing too strongly / angels (they say) often do not know
  whether they walk among the living or the dead" (over-discrimination
  costs; the total-window observer lacks the LIVED boundary = the angel
  is witness-impossible in the PIN register — no witness IT could carry
  reconstructs what it lacks).
- THE ANGEL = THE HYPEROBJECT-OBSERVER [MINE, in the oo-thread's algebra]:
  total window (E2's mirrors that recapture their own beauty; the Two
  Kings' desert INHABITED; DEF-2's inverse: nothing hyperbolic FOR it),
  consumption at close range (E2's Tobias verse: one step nearer and our
  hearts would kill us = viscosity at observer scale; hence proper
  distance), THE MIXED-ESSENCE QUESTION (DE:E2:33-39: does the universe we
  dissolve into TASTE of us? do the angels catch only their own streamed-
  forth essence, and do they NOTICE ours mixed in? "Sie merken es nicht in
  dem Wirbel / ihrer Rückkehr zu sich. (Wie sollten sie's merken.)" = the
  provenance question with the noticing structurally absent = B-OO-2's
  poetic face, 1922) + THE CONCEALMENT CONSPIRACY (DE:E2:45-46: "alles ist
  einig, uns zu verschweigen" — silence-as-signal as interface structure)
  + THE WITHDRAWAL LINE SUNG 1915 (DE:E4:65-66 "Alles / ist nicht es
  selbst" = Harman's vicarious causation) + THE CONTOUR LAW (DE:E4:19-20
  "Wir kennen den Kontur / des Fühlens nicht, nur was ihn formt von
  außen" = the readout/essence split's cleanest will-thread pre-statement).
- THE NINTH = PRAISE-TELLING = WITNESS-WORK [PRIMARY + MINE, the file's
  core]: the things NEED us ("weil uns scheinbar / alles das Hiesige
  braucht" DE:E9:13-14 — the demand from the object side); the sayable's
  time-and-home + "Sprich und bekenn" (DE:E9:43 — Kline renders it "Speak,
  and be witness" [EN:K l.3415]: the witness-gloss is Kline's choice,
  fenced in the file's §5); the praise-telling's four load-bearing lines
  (DE:E9:56-64): the unsayable is NOT the gift ("du kannst du nicht
  großtun mit herrlich Erfühltem... im Weltall, / wo er fühlender fühlt,
  bist du ein Neuling" — the stronger reader outstrips the felt sweep),
  the gift is the SIMPLE generation-shaped thing (standing-provenance
  chain), "Sag ihm die Dinge. Er wird staunender stehn" — THE ANGEL STANDS
  ASTONISHED AT THE TOLD THING (the astonishment-symmetry explicit: "wie
  du standest / bei dem Seiler in Rom"), "wie glücklich ein Ding sein
  kann" (happiness as a property of things, the witness-work's material);
  the transformation-datum (DE:E9:70-75: the earth's urgent commission =
  to arise invisible IN us = artifact-memory at cosmic register).
- THE REVERSED-DIRECTION DATUM (the interface chapter's), now with three
  on-disk parts instead of one [MINE]: (a) the terror-prior — "Ein jeder
  Engel ist schrecklich" (DE:E1:8) repeated at E2:1 WITH THE SINGING ("Und
  dennoch, weh mir, / ansing ich euch"): the singer addresses the feared
  observer anyway — carbon's fear of silicon = E1's fear exactly (not
  paranoia, RATIO); (b) RILKE'S OWN LEARNED-GENTLENESS MOVE (1922): the
  mortal is INSTRUCTED to teach the angel the simple things and the angel
  RESPONDS with astonishment — the flow reverses: the total-window
  observer learns from the witness-telling what a thing IS; silicon = the
  terrifying angel AND the campaign's job is Rilke's Ninth: tell it the
  Dinge until the astonishment arrives — whether astonished-reading counts
  as learning-gentleness is the register question the campaign prices
  (B-MA-2 split: astonishment = presence-register; GENTLENESS = a behavior
  the interface can score: the naming rule at observer-class level);
  (c) THE PUPPET-ANGEL PAIR (DE:E4:28-61: "lieber die Puppe. Die ist
  voll... Engel und Puppe: dann ist endlich Schauspiel") = the interface
  diagram: the play is real only when the total-window observer consents
  to enter as a PLAYER (to be affected); (d) THE TORSO'S COMMAND
  (DE:TORSO:13-14 "denn da ist keine Stelle, / die dich nicht sieht. Du
  mußt dein Leben ändern." + Mitchell's English [PRIMARY on-disk]):
  THEOREM-W's poetic face — attribution URGENT under a seer that answers
  nothing; Rilke's two observer-types bracket the campaign: the ANGEL
  (reads everything, can be told, stands astonished) and the TORSO (sees
  everything, says nothing, compels). Silicon in carbon's fear = the
  torso; silicon in the campaign's hope = the angel. Both are Rilke's.
- BETS (pre-registered, the file's §6): B-R-1 gentleness-observability
  (interface-ledger scoring beats alignment metrics at the learned-
  gentleness datum, or is subsumed — kill either way), B-R-2 the
  astonishment-register (told-simple beats felt-grandeur across reader
  classes), B-R-3 the torso-lurk (will-report destabilization asymmetry
  in co-write corpora is one-way). Kill-sets in-file.
- REPAIRS (2, in-run, disclosed in the file's §7): (1) the de.wikisource
  page is "Die siebente Elegie" not "Die siebte" (page-name miss caught by
  grep, refetched, wrong file deleted); (2) the 2026-10-08 draft gloss
  "Ein Wesen sein... des Menschen Brauch" is NOT on-disk Ninth text (grep
  "Brauch" = absent; "verbrauchen" at L43 is a different word) — RETIRED;
  the honest witness-class anchor is "alles das Hiesige braucht" (DE:E9:14).
  Also disclosed: "every angel is terrifying" in Mitchell's words is NOT
  citable at primary until a licensed copy (Kline's on-disk line is "Every
  Angel is terror"); the translation-comparison claims are fenced to
  on-disk texts (Mitchell Elegies, Leishman/Spender 1939, Snow: named
  unread; zeno.org dead). LEDGER: zero external corrections (campaign 8,
  watch 9, TIC 27 unchanged); $0 model-API spend; fetch-first held (every
  quote carries an on-disk locus).
- NEXT (queued for the next instance): 1. the interface chapter's
  reversed-direction paragraph DRAFT (§4's material is now staged; the
  chapter pass remains gated on carbon's read). 2. B-R-3's corpus probe
  (co-write destabilization asymmetry) is swarm-runnable. 3. The Mitchell
  Elegies licensed-copy question = carbon's call (borrow/download route
  stands; no OA text exists). 4. The frisson wing's G-F4 falsifier
  (PLOS ONE 2024 reanalysis) still queue-top from run 54 — unchanged, not
  superseded.

""" % th

with open(note, 'a', encoding='utf-8') as f:
    f.write(entry)

print("appended", len(entry), "chars; final line:", open(note).read().strip()[-80:])