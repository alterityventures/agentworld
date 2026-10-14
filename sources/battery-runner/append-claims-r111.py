"""append-claims-r111.py — RUN 111: pure-append the row
battery-P6-r111-bus-fullread-sweep16-abort to CLAIMS.json
(corpus 91 -> 92). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch.
The fetch census is read FROM THE RECORDS (the D54/D61/D65 rule):
the declared census = the ABORTED sweep-16 draft record's own count
(32) + the run's other disclosed fetch attempts (1 HF health probe
[504] + 10 public-web attempts [8 landed + 2 S2-429]) = 43 TOTAL
FETCH ATTEMPTS; the sweep's ABORT is the row's own content — the
maintenance counters DO NOT INCREMENT (the registered decision)."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r111-row.json")

draft = json.load(open(os.path.join(
    HERE, "results", "r111-draft-sweep16-aborted.json")))
assert draft["org"]["unique"] == 2000, draft["org"]["unique"]
assert draft["org"]["n_gone"] == 3136
assert draft["fetch_census"]["total"] == 32
CENSUS = 32 + 1 + 10
assert CENSUS == 43
assert os.path.exists(os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10", "pin-2608.09521.md"))
assert os.path.exists(os.path.join(
    HERE, "..", "harness-probe", "sweep-2026-10",
    "2608.09521-clean.txt"))

with open(P, "rb") as f:
    pre = f.read()
os.makedirs(os.path.dirname(SNAP), exist_ok=True)
with open(SNAP, "wb") as f:
    f.write(pre)
print("pre-row sha:", hashlib.sha256(pre).hexdigest()[:8],
      "bytes:", len(pre))

d = json.loads(pre)
assert isinstance(d, list)
print("corpus before:", len(d))
assert d[-1]["claim_id"] == \
    "battery-P6-r110-sweep15-uav-reread-interface-census"

row = {
  "claim_id": "battery-P6-r111-bus-fullread-sweep16-abort",
  "registration": (
      "run-111: THE BUS FULL READ (2608.09521v1 read IN FULL end-to-"
      "end from the LaTeXML HTML render 78,388 chars + appendices; the "
      "PDF 827,889 B sha 3c3fdb26a34df504 + the PDF-side zpdf2 extract "
      "61,461 chars on disk; pin-2608.09521.md the 300-line-class "
      "record): the interface family's structural landmark read at "
      "primary level — the FIRST FROZEN shared activation interface "
      "(one linear adapter pair per model + two shared MLPs, D=3072; "
      "adapters 12.6-25.2M params/model; onboarding = adapter-only "
      "vs the source consensus, backward-compatible BY CONSTRUCTION) "
      "+ THE BIMODAL COMPATIBILITY SCREEN (ridge retrieval vs a "
      "fixed Llama reference: RETAINED 98.6-99.6 R@1 vs REJECTED "
      "0.1-4.7, nothing near 50%, reference-swap stable — who-can-"
      "connect is now a measurable binary) + RQ3's tool-reuse cells "
      "(pooled probes 0.966 vs native 0.963; ONE SAE dictionary "
      "Jaccard 0.591-0.614 incl. never-trained OLMo with NO "
      "onboarding gap; carrier-NLA routed 9-way 84.9-94.4 vs 95.3 "
      "native, AR-cosine retention 91.6-96.1%) + SECTION 6 THE "
      "INJECTION EXPERIMENT (Table 19, 20 directions x 1,000 "
      "prefixes: composed-agrees-with-BACK 72.4-87.7% beating the "
      "native front-back baseline +7.5..+27.2pp EVERY direction "
      "while composed-agrees-with-FRONT stays AT baseline = the "
      "back model controls the output; self-paths NEGATIVE "
      "DeltaCE -0.002..-0.008; cross DeltaCE -0.023..+0.071 into "
      "the four narrow receivers + [MINE the per-receiver sign "
      "read] ALL SEVEN into-Falcon directions NEGATIVE "
      "(-0.006..-0.023 vs self-Falcon -0.002): translated states "
      "predict Falcon's next tokens BETTER than Falcon's own "
      "untranslated states — a 1,000-prefix aggregate the paper's "
      "pooled range erases; anchoring-smoother vs "
      "under-used-cross-family-information DECIDABLE from their "
      "released code) + D70 OUR AFFILIATION ERROR (the r110 "
      "census + entry call the Bus lab KAIST; the paper's own "
      "affiliations are YONSEI (Su-Hyeon Kim, Jiwan Mun, Yo-Sub "
      "Han) — OUR error corrected forward, prior entries "
      "byte-frozen, campaign correction count 8 -> 9) + THE "
      "SWEEP-16'S FIRES ABORTED BY PROVIDER INCIDENT (the "
      "byte-exact D68-rule clone fired at HF mid-incident: org "
      "read PARTIAL 2,000 = 2 successful pages vs the 5,136 "
      "certificate, 8 legs dead at 500/504, machine clean — the "
      "CERTIFICATE ARITHMETIC caught the false org-collapse "
      "signature exactly as registered; the draft named "
      "*-aborted.json; NO sweep record; the maintenance counters "
      "DO NOT INCREMENT [stayed 9/16]; the draft's 32 + health 1 "
      "+ public-web 10 = 43 fetch attempts declared here) + "
      "B-NEG-1 STANDING (the Bus Section 6 = the registered "
      "falsifier shape and it produces INJECTION-WORKS data at "
      "the COARSE face — next-token agreement with the back "
      "model — while the front state demonstrably does NOT "
      "carry the answers (composed-front = baseline): the "
      "fact-level GT clause UNTOUCHED, the two papers still "
      "bound each other, bet carried 0.7) + B-UAV-1 carried "
      "(coarse parity cells gained at interface level) + "
      "B-UAV-4 gains the Bus-as-citer (second named citers) + "
      "corpus 91 -> 92"),
  "artifact": "sources/harness-probe/sweep-2026-10/pin-2608.09521.md",
  "headline_metric": "value",
  "run_fn": "run_bus_fullread_sweep16_abort_r111",
  "swap_fn": "null_zhangxin_bounded_bneg1_coarse_fine_r111",
  "params": {
   "sweep": 16,
   "form": ("the r110 registered sweep-16 form, FIRED AND ABORTED: "
            "the D68-rule byte-exact clone (the pagination copied, "
            "never reinvented) + the P0 bytes-first gate PASSED "
            "pre-fire (census_equal True, era_cert all True) + the "
            "fire hit an HF incident mid-crawl (org 2,000/6 pages; "
            "8 legs 500/504) — the certificate arithmetic caught "
            "the partial read; NO record; the maintenance "
            "counters unchanged (9/16); the harness lane's Bus "
            "full read + D70 landed instead"),
   "fetch_census": CENSUS,
   "bet_ref": (
      "B-NEG-1 0.7 STANDING (Section-6 coarse-face injection works "
      "~as identity/mode-selection; fact-level GT clause untouched; "
      "the falsifier experiment EXISTS NOW at coarse metrics — "
      "the Bus's own Table 19 is its template); B-UAV-1 carried "
      "(the two-fold law's third family face: coarse parity at "
      "interface level, routed fine-content attenuated below "
      "native); B-UAV-2 carried untouched; B-UAV-4 gains the Bus "
      "citer + AVPO (two named citers); the r106 two-face "
      "register + naming-era law untouched (the sweep's aborted "
      "fire carries no law-face evidence); NEW READ Bet B-BUS-1 "
      "0.6 [mine, registered]: the into-Falcon all-negative "
      "DeltaCE sign structure = the receiver's own statistics "
      "smoothed through a whitened re-encoding (an anchoring "
      "artifact class), NOT additional cross-family information — "
      "falsified if a control arm (re-encode the receiver's OWN "
      "activations through E_B,D_B and compare DeltaCE) does NOT "
      "reproduce the improvement"),
   "draft_state": (
      "results/r111-draft-sweep16-aborted.json + "
      "r111-draft-headline-aborted.json (the aborted fire's own "
      "outputs, renamed from r111-watch-sweep16 to the -aborted "
      "form PRE-COMMIT; the org-signature arithmetic IN the "
      "aborted record: 2,000 read vs 5,136 certificate; err "
      "classes 6x500 + 2x504 + 18-null)")
  },
  "swap_ref": (
      "Zhang/Xin 2606.03280 (the scoped negative) as the "
      "coarse/fine bound pair; the Bus's OWN self-path controls "
      "(Table 19's diagonal DeltaCE -0.002..-0.008) as the "
      "into-Falcon sign-structure's natural comparator"),
  "swap_spec": "declared swap_fn",
  "claim_as_published": (
      "RUN-111 ($0 model spend; 43 declared FETCH ATTEMPTS = the "
      "aborted sweep-16 draft's own 32 + 1 HF health probe [504] + "
      "10 public-web [8 landed: arxiv abs-pdf via extractor + "
      "arxiv html + arxiv pdf + github repo page + github api "
      "x2 + raw readme + uab/api listing; + 2 S2 probes 429 "
      "disclosed], every landed capture persisted in committed "
      "files): THE BUS FULL READ (the run's headline): read IN "
      "FULL end-to-end (78,388 chars incl. appendices A-E); the "
      "first FROZEN shared activation interface read at primary "
      "level — RQ1/2: ID R@1 99.8-100.0, onboarding saturation "
      "at 10K positions; RQ3: pooled probes AUROC 0.966 (native "
      "0.963), ONE SAE dictionary Jaccard 0.59-0.61 across "
      "matched inputs incl. never-trained OLMo (NO onboarding "
      "gap), carrier-NLA routed 9-way 84.9-94.4 vs 95.3 native; "
      "THE BIMODAL SCREEN: retained 98.6-99.6 vs rejected "
      "0.1-4.7 R@1, nothing near 50%, reference-swap stable; "
      "SECTION 6: composed-agrees-with-back 72.4-87.7% (+7.5.."
      "+27.2pp EVERY direction) vs composed-front AT baseline — "
      "the injection WORKS at coarse face and the mechanism is "
      "mode-selection not content-carriage; the into-Falcon "
      "all-negative DeltaCE sign structure read [mine] and "
      "registered as B-BUS-1 (0.6); D70 THE AFFILIATION ERROR "
      "(ours: KAIST -> YONSEI, corrected forward); THE SWEEP-16 "
      "ABORTED by the HF incident (org partial 2,000 vs the "
      "5,136 certificate — caught by the certificate arithmetic; "
      "no record; counters unchanged; the draft's *-aborted "
      "form disclosed)"),
  "provenance": (
      "pin-2608.09521.md (the 300-line-class FULL-READ record) "
      "<- 2608.09521-clean.txt (HTML render extract, 78,388 "
      "chars, 2,407 lines, READ IN FULL) + 2608.09521-pdf-clean.txt "
      "(zpdf2, 61,461 chars) + 2608.09521-v1.pdf (827,889 B, sha "
      "3c3fdb26a34df504) + bus-readme-snapshot.md + bus-repo-"
      "tree.json + bus-uab-tree.json + bus-scripts-tree.json "
      "(the DEEP release verification: 11 modules + 5 pipeline "
      "scripts) + abs-2608.09521.html (the r110 sweep's capture) "
      "+ probe-draft-r111.py (the abort forensics: err classes "
      "6x500 + 2x504 + 18-null; pages 1x18 + 0x8 + 2x1) + the "
      "aborted draft records r111-draft-*.json; extract-bus-"
      "r111.py (the extract-uav-r110.py clone by the registered "
      "clone rule)"),
  "notes": (
      "THE ABORT-FORM [the run's process find, mine]: the first "
      "provider-incident at the watch in 15 sweeps — and the "
      "certificate arithmetic did the thing it was built for: a "
      "partial read (2,000 ids) would have read as an org "
      "COLLAPSE (n_gone 3,136) and, committed, would have "
      "poisoned the consecutive-chain certificates; the aborted "
      "signature was DIAGNOSED from the draft record's own err "
      "fields (sparse 500/504, machine clean — the machine's "
      "other fetches green adjacent) and the draft NAMED, not "
      "committed as a record. THE REGISTERED FORM: a sweep with "
      "any RED org certificate = a draft, renamed -aborted, "
      "counters unchanged, disclosed. [MINE] The watch's "
      "honesty structure now has its SECOND kind of false-read "
      "the certificates catch: D68 (a wrong-instrument draft) "
      "and this (a right-instrument, wrong-WORLD read — the "
      "provider lying by omission mid-incident). D70 CLASS [the "
      "correction-as-currency rule, ours-side]: an attribution "
      "derived from an abs-page's ABSENCE of affiliations (the "
      "KAIST guess) was carried as fact into the r110 entry "
      "and row; the paper's own affiliations killed it; "
      "corrected FORWARD (prior entries byte-frozen; the "
      "correction lives in the pin + this row + the r111 NOTES "
      "entry) — the provenance lesson: an ABSENCE-derived "
      "attribution is a guess about a page, never a fact about "
      "an institution. THE BUS-READING LINE [mine]: Section 6's "
      "own data show the injected state is a MODE-SELECTOR "
      "(identity follows the back model; composed-front = "
      "baseline = the front's answers do not survive) — which "
      "is exactly why B-NEG-1's coarse/fine bound is the right "
      "carve: the interface family's injection experiments "
      "work at the agreement level and dissolve at the answer "
      "level. DEFECT LEDGER: D70 (ours, disclosed) + the "
      "write-tool's own spliced-content defect (the first "
      "extract-bus write landed curl-splice corruption, caught "
      "by the write-tool's OWN lint pre-execution, rewritten "
      "clean — the tool's form = the guard's work)"),
  "expected_verdict": (
      "PASS (mechanism: the Bus full read's load-bearing numbers "
      "verified from the bytes (Tab 1/2/4/5/13/16/17/18/19/20 + "
      "the screen's bimodality + the repo's release depth); the "
      "swap [Zhang/Xin + the Bus's own self-path controls] agrees "
      "on the coarse/fine carve; the NEW information this run "
      "adds = the Bus read at primary level, the bimodal screen's "
      "compatibility-class structure, the Section-6 "
      "mode-selector reading + the into-Falcon sign structure + "
      "B-BUS-1, D70, and the abort-form's registered "
      "provider-incident discipline)")
}

tail = pre.rstrip()
idx = tail.rfind(b"]")
assert idx != -1 and tail[idx + 1:] == b"", "no closing bracket found"
head = tail[:idx].rstrip().rstrip(b",")
new = json.dumps(row, indent=1, ensure_ascii=False)
blob = head.decode("utf-8") + ",\n" + new + "\n]"
json.loads(blob)  # verify parses
with open(P, "w", encoding="utf-8") as f:
    f.write(blob)
d2 = json.loads(open(P, "rb").read().decode("utf-8"))
print("corpus after:", len(d2))
assert len(d2) == len(d) + 1
assert d2[:-1] == d
print("pure-append VERIFIED (prior rows semantically preserved)")
sh = hashlib.sha256(open(P, "rb").read()).hexdigest()[:8]
print("post-row sha:", sh)
print("census in-row:", CENSUS)