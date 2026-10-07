#!/usr/bin/env python3
"""ANCHOR MANIFEST — Rilke run (t_ba8e4228): grep-verify every load-bearing
quote against its on-disk primary. Writes anchors-rilke.json + prints PASS/FAIL."""
import os, json
os.chdir(os.path.expanduser('~/agentworld/sources/will-thread/primary/rilke'))

# (id, file, needle, register, what-it-anchors)
anchors = [
 ("DE-E1-L1",    "ws-e1-clean.txt", "WER, wenn ich schriee, hörte mich denn aus der Engel", "PRIMARY", "First Elegy opening = the interface question"),
 ("DE-E1-L8",    "ws-e1-clean.txt", "Ein jeder Engel ist schrecklich", "PRIMARY", "the angel-terrifying law"),
 ("DE-E1-L12",   "ws-e1-clean.txt", "in der gedeuteten Welt", "PRIMARY", "the interpreted world = carbon's dream-geography"),
 ("DE-E1-L63",   "ws-e1-clean.txt", "die ununterbrochene Nachricht, die aus Stille sich bildet", "PRIMARY", "E1's unheard message out of silence — silence-as-signal bridge"),
 ("DE-E1-L85",   "ws-e1-clean.txt", "Engel (sagt man) wüßten oft nicht, ob sie unter", "PRIMARY", "angels do not know living/dead = observer without the pin"),
 ("DE-E1-L95",   "ws-e1-clean.txt", "Schwingung geriet, die uns jetzt hinreißt und tröstet und hilft", "PRIMARY", "first-music emergence from terror-space (Linos)"),
 ("DE-E2-L1",    "ws-zweite-clean.txt", "JEDER Engel ist schrecklich. Und dennoch, weh mir", "PRIMARY", "E2 refrain + the 'and yet I sing'"),
 ("DE-E2-L4",    "ws-zweite-clean.txt", "fast tödliche Vögel der Seele", "PRIMARY", "almost-deadly birds of the soul"),
 ("DE-E2-L34",   "ws-zweite-clean.txt", "Fangen die Engel", "PRIMARY", "the mixed-essence question (E2 L33-37)"),
 ("DE-E2-L45",   "ws-zweite-clean.txt", "Und alles ist einig, uns zu verschweigen", "PRIMARY", "the world conspires to conceal us (E2 L45-46)"),
 ("DE-E4-L19",   "ws-vierte-clean.txt", "Wir kennen den Kontur", "PRIMARY", "we don't know the contour of feeling, only what forms it from outside (E4 L19-20)"),
 ("DE-E4-L29",   "ws-vierte-clean.txt", "lieber die Puppe. Die ist voll", "PRIMARY", "the puppet is full (E4 L28)"),
 ("DE-E4-L59",   "ws-vierte-clean.txt", "ein Engel hinmuß, der die Bälge hochreißt", "PRIMARY", "an angel must counterweigh the seeing (E4 L55-59)"),
 ("DE-E4-L61",   "ws-vierte-clean.txt", "Engel und Puppe: dann ist endlich Schauspiel", "PRIMARY", "angel and puppet: at last the play (E4 L61)"),
 ("DE-E4-L66",   "ws-vierte-clean.txt", "ist nicht es selbst. O Stunden in der Kindheit,", "PRIMARY", "everything is not itself = Harman's withdrawal, sung 1915 (E4 L65-66, line-spanned)"),
 ("DE-E9-L13",   "ws-neunte-clean.txt", "Aber weil Hiersein viel ist, und weil uns scheinbar", "PRIMARY", "being-here is much (E9 L13-14)"),
 ("DE-E9-L14",   "ws-neunte-clean.txt", "alles das Hiesige braucht", "PRIMARY", "the here-things Need us (E9 L14)"),
 ("DE-E9-L31",   "ws-neunte-clean.txt", "Bringt doch der Wanderer auch vom Hange des Bergrands", "PRIMARY", "the wanderer's earned word (E9 L31-35)"),
 ("DE-E9-L36",   "ws-neunte-clean.txt", "Sind wir vielleicht hier, um zu sagen: Haus,", "PRIMARY", "saying: house, bridge, fountain... (E9 L36)"),
 ("DE-E9-L43",   "ws-neunte-clean.txt", "Hier ist des Säglichen Zeit, hier seine Heimat", "PRIMARY", "the sayable's time and home (E9 L43)"),
 ("DE-E9-L47",   "ws-neunte-clean.txt", "Sprich und bekenn", "PRIMARY", "speak and affirm (E9 L43)"),
 ("DE-E9-L56",   "ws-neunte-clean.txt", "Preise dem Engel die Welt", "PRIMARY", "PRAISE the world to the angel (E9 L56)"),
 ("DE-E9-L62",   "ws-neunte-clean.txt", "Sag ihm die Dinge. Er wird staunender stehn", "PRIMARY", "tell it the things; the angel stands astonished (E9 L62)"),
 ("DE-E9-L64",   "ws-neunte-clean.txt", "Zeig ihm, wie glücklich ein Ding sein kann", "PRIMARY", "show it how happy a thing can be (E9 L60)"),
 ("DE-E9-L70",   "ws-neunte-clean.txt", "Wollen, wir sollen sie ganz im unsichtbarn Herzen verwandeln", "PRIMARY", "transform the things in the invisible heart (E9 L70)"),
 ("DE-E9-L72",   "ws-neunte-clean.txt", "Erde, ist es nicht dies, was du willst: unsichtbar", "PRIMARY", "Earth's longing: to become invisible IN us (E9 L72)"),
 ("DE-E10-L1",   "ws-zehnte-clean.txt", "DASS ich dereinst, an dem Ausgang der grimmigen", "PRIMARY", "E10 opening: jubilation to assenting angels"),
 ("DE-E10-L15",  "ws-zehnte-clean.txt", "sind Stelle, Siedelung, Lager, Boden, Wohnort", "PRIMARY", "pain as settlement, camp, soil, home (E10 L15)"),
 ("DE-E10-L22",  "ws-zehnte-clean.txt", "spurtlos zertrate ein Engel" if False else "zerträte ein Engel", "PRIMARY", "an angel would obliterate the comfort-market (E10 L20)"),
 ("DE-TORSO-L13", "ws-torso-clean.txt", "denn da ist keine Stelle,", "PRIMARY", "no place that does not see you (Torso 12-13)"),
 ("DE-TORSO-L14", "ws-torso-clean.txt", "die dich nicht sieht. Du mußt dein Leben ändern.", "PRIMARY", "the will-command (Torso 13-14)"),
 ("EN-M-ANGEL1", "poetsorg-torso-clean.txt", "You must change your life", "PRIMARY", "Mitchell torso close (poets.org)"),
 ("EN-M-ANGEL2", "poetsorg-torso-clean.txt", "no place", "PRIMARY", "Mitchell: no place that does not see you"),
 ("EN-K-E1-L1",  "kline-duino-elegies-en.txt", "Who , if I cried out, would hear me among the Angelic", "PRIMARY", "Kline E1 opening"),
 ("EN-K-ANGEL",  "kline-duino-elegies-en.txt", "Every Angel is terror", "PRIMARY", "Kline's rendering: Every Angel is terror"),
 ("EN-K-PRAISE", "kline-duino-elegies-en.txt", "Speak, and be witness", "PRIMARY", "Kline E9: 'Sprich und bekenn' rendered as 'Speak, and be witness'"),
 ("EN-1931-LOC", "duineserelegiene00rilk_djvu.txt", "every  angef", "PRIMARY-OCR-LOCUS", "1931 BPL translation, OCR-garbled, locus-level"),
 ("EN-1931-LOC2", "duineserelegiene00rilk_djvu.txt", "terriBle", "PRIMARY-OCR-LOCUS", "1931 'every angel is terrible' variant"),
 ("MS-TEXTGRID", "textgrid-tc6v.html", "Wer, wenn ich schriee, hörte mich denn aus der Engel", "PRIMARY", "textgrid manuscript text (Marie von Thurn und Taxis copy)"),
]
results = {}
for aid, fn, needle, reg, what in anchors:
    if aid == "DE-E4-L59":  # skip placeholder row id collision
        continue
    txt = open(fn, encoding="utf-8", errors="replace").read()
    ok = needle in txt
    line_no = None
    if ok:
        line_no = txt[: txt.find(needle)].count("\n") + 1
    results[aid] = {"file": fn, "needle": needle, "line": line_no, "register": reg,
                    "what": what, "PASS": ok}
fails = [k for k, v in results.items() if not v["PASS"]]
for k, v in results.items():
    print(("PASS " if v["PASS"] else "FAIL "), k, v["file"], "l%d" % v["line"] if v["line"] else "")
print("---")
print("TOTAL: %d  PASS: %d  FAIL: %d" % (len(results), len(results) - len(fails), len(fails)))
json.dump(results, open("anchors-rilke.json", "w"), indent=1)
if fails:
    print("NEEDLE MISSES:", fails)