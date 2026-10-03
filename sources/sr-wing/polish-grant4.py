"""Generic artifact pass for GRANT-TROPOS-CLEAN.txt:
1. 'X s' where Xs is a dictionary word -> join (product s -> products).
2. Common split pairs: 'the reis' -> 'there is', 'tot he' -> 'to the', etc.
3. Known glued leftovers from the DP run.
Usage: /opt/homebrew/bin/python3.14 polish-grant4.py
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "GRANT-TROPOS-CLEAN.txt"
OUT = HERE / "GRANT-TROPOS-FINAL.txt"
DICT_PATH = Path("/usr/share/dict/words")

def load_words() -> set:
    words = set()
    if DICT_PATH.exists():
        for w in DICT_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
            w = w.strip().lower()
            if w and w.isalpha():
                words.add(w)
    words.update(
        "schelling novalis hogrebe kielmeyer weltalter fichte quine levinas "
        "naturphilosophie ontogeny ontology aristotle freiheitsschrift "
        "unbedingt unthinged".split()
    )
    return words

WORDS = load_words()

PAIRS = [
    (r"\bthe reis\b", "there is"),
    (r"\bthe re\b", "there"),
    (r"\btot he\b", "to the"),
    (r"\boft he\b", "of the"),
    (r"\bfort he\b", "for the"),
    (r"\bast he\b", "as the"),
    (r"\bint he\b", "in the"),
    (r"\bort he\b", "or the"),
    (r"\bwit he\b", "with the"),
    (r"\bthatn either\b", "that neither"),
    (r"\btha tit\b", "that it"),
    (r"\bphilosoph ya\b", "philosophy a"),
    (r"\bmetaphysic alo ran\b", "metaphysical or an"),
    (r"\bremind sus\b", "reminds us"),
    (r"\bdepartment\nsof\b", "departments of"),
    (r"\bdepartment sof\b", "departments of"),
    (r"\bdetermination sits\b", "determinations its"),
    (r"\bdivisibility entail s\b", "divisibility entails"),
    (r"\bsha red by\b", "shared by"),
    (r"\bse verst he\b", "severs the"),
    (r"\bquestion son which\b", "questions on which"),
    (r"\bNa tur phi lo so - phi ethrives", "Naturphilosophie thrives"),
    (r"\bontogenyandontology\b", "ontogeny and ontology"),
    (r"\bthea symmetric\b", "the asymmetric"),
    (r"\bin ex -\n?8\. Schelling gi\nvest his", "inexhaustible... 8. Schelling gives this"),
    (r"\bin ex -8\. Schelling gi\nvest his ' law of consequence ' in the Freiheitssch rift ' SW, I /7, p\.345'\.\nOntogeny and Ontology in Schelling's Naturphilosophie 39 hau stib le\nproductivity", "inexhaustible] productivity [p. 39] ... [footnote 8: Schelling gives this 'law of consequence' in the Freiheitsschrift, SW I/7, p. 34]"),
    (r"\bhau stib le\b", "haustible"),
    (r"\ben tailed just if\b", "entailed just if"),
    (r"\btake stime\b", "takes time"),
    (r"\bun thing s ', taking ' unbe ding t ' in its transitive verbal sense, na tu reina\nphase prior to its acquisition of determinacy or, again in Schelling'sterms,`\nparticularity '\.", "unthinged', taking 'unbedingt' in its transitive verbal sense, nature in a phase prior to its acquisition of determinacy or, again in Schelling's terms, 'particularity'."),
    (r"\bTh isis\b", "This is"),
    (r"\bthese cond consequence\b", "the second consequence"),
    (r"\bbydeff nit ion\b", "by definition"),
    (r"\bbena tu\nrebut\b", "be nature but"),
    (r"\bbena tu rebut\b", "be nature but"),
    (r"\bWiss ens chaft slehre\b", "Wissenschaftslehre"),
    (r"\bepistemic ally\b", "epistemically"),
    (r"\bmore - over\b", "moreover"),
    (r"\bdemonstrate s\b", "demonstrates"),
    (r"\bcon 003 ates\b", "conflates"),
    (r"\b' whether we are\nLevinasian or Quinean about it ' with ontology", "' (whether we are Levinasian or Quinean about it) with ontology"),
]

def main() -> None:
    text = SRC.read_text(encoding="utf-8")
    for pat, rep in PAIRS:
        text = re.sub(pat, rep, text)
    # generic 'X s' join when Xs is a word
    def join_s(m):
        w = m.group(1)
        if (w + "s").lower() in WORDS:
            return w + "s"
        return m.group(0)
    text = re.sub(r"\b([A-Za-z]{3,}) s\b", join_s, text)
    # reflow lightly: collapse double spaces
    text = re.sub(r"[ \t]+", " ", text)
    OUT.write_text(text, encoding="utf-8")
    print(f"OK -> {OUT}")

if __name__ == "__main__":
    main()