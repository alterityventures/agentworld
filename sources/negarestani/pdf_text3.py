"""Extract text streams in file order (not per-page), robust: decompress every
FlateDecode stream, keep those containing BT...ET, extract literals via Tj/TJ.
Token-walk, no catastrophic regex. Outputs stream-separated text.
"""
import re
import sys
import zlib


def unescape(s: str) -> str:
    out = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c == "\\" and i + 1 < n:
            nx = s[i + 1]
            if nx in ("n", "r"):
                out.append("\n"); i += 2
            elif nx == "t":
                out.append("\t"); i += 2
            elif nx in ("b", "f"):
                out.append(" "); i += 2
            elif nx in "() \\":
                out.append(nx); i += 2
            elif nx.isdigit():
                j = i + 1
                o = ""
                while j < n and len(o) < 3 and s[j].isdigit():
                    o += s[j]; j += 1
                try:
                    out.append(chr(int(o, 8) & 0xFF))
                except ValueError:
                    out.append(o)
                i = j
            else:
                out.append(nx); i += 2
        else:
            out.append(c); i += 1
    return "".join(out)


def walk(cs: str):
    """Yield ('lit', s) / ('op', name) / ('num', v) / ('[', None) / (']', None)."""
    i = 0
    n = len(cs)
    while i < n:
        c = cs[i]
        if c == "(":
            depth = 1
            j = i + 1
            buf = []
            while j < n:
                ch = cs[j]
                if ch == "\\":
                    buf.append(cs[j : j + 2])
                    j += 2
                    continue
                if ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
                    if depth == 0:
                        j += 1
                        break
                buf.append(ch)
                j += 1
            yield ("lit", unescape("".join(buf)))
            i = j
        elif c == "[":
            yield ("[", None); i += 1
        elif c == "]":
            yield ("]", None); i += 1
        elif c == "-" or c.isdigit() or (c == "." and i + 1 < n and cs[i + 1].isdigit()):
            j = i
            if cs[j] == "-":
                j += 1
            while j < n and (cs[j].isdigit() or cs[j] == "."):
                j += 1
            try:
                yield ("num", float(cs[i:j]))
            except ValueError:
                yield ("num", 0.0)
            i = j
        elif c == "<":
            j = cs.find(">", i)
            if j < 0:
                j = n
            h = re.sub(r"\s", "", cs[i + 1 : j])
            if len(h) % 2:
                h += "0"
            try:
                raw = bytes.fromhex(h)
                try:
                    t = raw.decode("utf-16-be")
                except Exception:
                    t = raw.decode("latin-1", "replace")
                yield ("lit", t)
            except Exception:
                pass
            i = j + 1
        elif c.isalpha() or c in "*'\"":
            j = i
            while j < n and (cs[j].isalpha() or cs[j] in "*'\""):
                j += 1
            yield ("op", cs[i:j])
            i = j
        else:
            i += 1


def stream_text(cs: str) -> str:
    toks = list(walk(cs))
    lines = []
    line = []
    in_arr = False
    arr_lits = []
    arr_nums = []

    def flush():
        if line:
            s = "".join(line)
            lines.append(s)
            line.clear()

    idx = 0
    nt = len(toks)
    while idx < nt:
        kind, val = toks[idx]
        if kind == "[":
            in_arr = True
            arr_lits = []
            arr_nums = []
        elif kind == "]":
            in_arr = False
        elif kind == "lit":
            if in_arr:
                arr_lits.append(val)
            else:
                # scan forward to next op (skip nums)
                j = idx + 1
                while j < nt and toks[j][0] == "num":
                    j += 1
                if j < nt and toks[j][0] == "op":
                    opn = toks[j][1]
                    if opn == "TJ":
                        # shouldn't happen (TJ args are arrays) but tolerate
                        line.append(val)
                    elif opn in ("Tj", "'", '"', "T*"):
                        line.append(val)
                        if opn in ("'", '"'):
                            flush()
        elif kind == "num" and isinstance(val, float):
            if in_arr and val < -150:
                if arr_lits and arr_lits[-1] and not arr_lits[-1].endswith(" "):
                    arr_lits[-1] += " "
        elif kind == "op":
            opn = val
            if opn in ("Td", "TD", "Tm", "T*"):
                flush()
            elif opn == "TJ":
                if arr_lits:
                    line.extend(arr_lits)
                    arr_lits = []
        idx += 1
    flush()
    return "\n".join(lines)


def main() -> None:
    fname, out = sys.argv[1], sys.argv[2]
    data = open(fname, "rb").read()
    texts = []
    for m in re.finditer(rb"stream\r?\n", data):
        start = m.end()
        e = data.find(b"endstream", start)
        if e <= 0:
            continue
        raw = data[start:e]
        try:
            d = zlib.decompress(raw)
        except Exception:
            d = None
        if d is None:
            try:
                d = zlib.decompress(raw.rstrip(b"\r\n"))
            except Exception:
                continue
        if b"BT" not in d or (b"Tj" not in d and b"TJ" not in d):
            continue
        cs = d.decode("latin-1", "replace")
        if len(cs) > 20_000_000:
            cs = cs[:20_000_000]
        t = stream_text(cs)
        if t.strip():
            texts.append(t)
    print(f"text streams: {len(texts)}")
    full = "\n\n".join(texts)
    open(out, "w").write(full)
    print(f"{out}: {len(full)} chars")


if __name__ == "__main__":
    main()