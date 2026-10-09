"""verify-run83-notes-append.py — RUN 83 (the corrected final form;
the first draft shipped two wrong self-checks — the mid-file anchored
insertion is HEAD[:A] + ENTRY + HEAD[A:], not a top-append; the
draft's 'bottom-closed' check read the FILE's end, not the block's).
The insertion is PURE at the anchor: new == head[:A] + ENTRY +
head[A:] where A = the anchor end (the RUN-82 marker's close);
growth == the entry + the computed temporal line; marker singular.
(Disclosed in-entry; the corrected form re-run GREEN 6/6 pre-commit.)
"""
import hashlib
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"
new = open(P, "rb").read()

head = subprocess.run(["git", "-C", "/Users/curtisfox/agentworld",
                       "show", "HEAD:NOTES.md"],
                      capture_output=True).stdout

anchor = (b"## RUN-82 ENTRY MARKER (do not re-append; the append tool "
          b"gates on\n## this string)")
A = head.find(anchor) + len(anchor)
growth = len(new) - len(head)

prefix_ok = new[:A] == head[:A]
tail_ok = new[A + growth:] == head[A:]
marker_ok = new.count(b"## RUN-83 ENTRY MARKER") == 1
block_closed_ok = new[A:A + growth].rstrip(b"\n").endswith(
    b"## this string)")
temporal_ok = (b"(elapsed since last entry: 1h 35m; gap-cause: "
               b"run-adjacent (<2h))") in new

ok = True
for name, val in (("prefix (head[:A]) byte-equal", prefix_ok),
                  ("tail (head[A:]) byte-equal", tail_ok),
                  ("growth == 11326 (entry 11248 + temporal 78)",
                   growth == 11326),
                  ("RUN-83 marker singular", marker_ok),
                  ("inserted block ends WITH the marker",
                   block_closed_ok),
                  ("computed temporal line present", temporal_ok)):
    print(("PASS " if val else "FAIL "), name)
    ok = ok and val
print("byte growth:", growth)
print("sha1(new)[16]:", hashlib.sha1(new).hexdigest()[:16])
print("VERDICT:", "PURE INSERTION VERIFIED" if ok else "DEFECT")