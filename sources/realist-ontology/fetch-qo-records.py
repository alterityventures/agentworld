#!/usr/bin/env python3
"""Save the session's quote-bearing QO extract records to disk + one
wayback attempt for the 403'd publisher synopsis (lawful public route)."""
import urllib.request, os, json

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qo-mirrors")
HDRS = {"User-Agent": "Mozilla/5.0 research-probe/1.0"}

IVAKHIV = """IVAKHIV (U Vermont) course-doc extract — Process-Relational Theory
and the Eco-Ontological Turn: Clearing the Ground Between Whitehead,
Deleuze, and Harman (studylib.net/doc/5383828) — PAGE-ANCHORED QUO quotes
of Harman, The Quadruple Object (Zer0 Books 2011), fetched via web_extract
2026-10-08 by the agentworld run-62 session; verbatim strings as carried
by the document (secondary, page-anchored):

- "the real object that withdraws from all experience, and the sensual
  object that exists only in experience" (QO; Ivakhiv's slide text)
- Real objects "cannot touch." "Their reality consists solely in being
  what they are, not in some sort of impact on other things" (QO p.73)
- sensual objects as the "sensual caricatures" of the real objects,
  "exaggerated profiles" (QO p.75)
- "any relation immediately generates a new object" (QO p.117)
- "asymmetry on the interior of the object, between the real me and the
  sensual tree [...This duality] is inescapable: there is always a
  non-transitive contact in which a real object caresses merely sensual
  ones. If the tree relates to me as well, this must happen on the
  interior of a separate but related object" (QO p.117-8)
- "two-face theory": "every entity has two sides" (QO p.111)
- Heidegger's "triplicity": "A situation is given (past), but is
  interpreted differently according to which entity is doing the
  interpreting (future), and the two of these combine into a new and
  ambiguous model of the present" (QO p.58)

SEPARATE SURFACE (zer0-books synopsis, collectiveinkbooks page — direct
fetch 403'd, wayback attempt logged beside this file; SNIPPET-SURFACE
from the search result, mirrored below pending the wayback stratum):
- four-pole statement at QO p.94 ("The full fledged quadruple object
  has four poles: real objects, real qualities, sensual objects and
  sensual qualities")
- "Time is the name for this tension between sensual objects and their
  sensual qualities" (QO p.100)
- "Space is the tension between concealed real objects and the sensual
  qualities associated with them" (QO p.100)
- "This tension between sensual objects and their real hidden qualities
  is what Husserl calls the Eidos" (QO p.101)
- the fourth tension: "This tension between the real object and its
  real qualities has always been called its essence" (QO p.101)
"""
open(os.path.join(OUT, "ivakhiv-qo-pageanchors.txt"), "w").write(IVAKHIV)
print("ivakhiv-qo-pageanchors.txt written")

# wayback attempt for the publisher synopsis
q = "https://web.archive.org/web/2024/https://www.collectiveinkbooks.com/zer0-books/our-books/quadruple-object-the"
try:
    req = urllib.request.Request(q, headers=HDRS)
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read().decode("utf-8", "replace")
    p = os.path.join(OUT, "collectiveinkbooks-qo-wayback.html")
    open(p, "w").write(body)
    print("wayback synopsis:", p, len(body), "chars")
except Exception as e:
    print("wayback attempt error:", repr(e)[:200])