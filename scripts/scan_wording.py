#!/usr/bin/env python3
"""Flag prose sentences in a note whose wording may confuse a student (authoring helper, not run by the build).

    python3 scripts/scan_wording.py NOTE [--max N]

Prints candidates as  LINE  [reasons]  sentence. A candidate is only a hint: a person decides whether
it needs rewording. Figures, tables, headings, code, display maths and maths inside $...$ are ignored
when measuring length, so a short sentence with a long formula is not flagged as long.
"""
import re
import sys

CHECKS = [
    ("former/latter", re.compile(r"\b(former|latter)\b", re.I)),
    ("respectively", re.compile(r"\brespectively\b", re.I)),
    ("vice versa", re.compile(r"\bvice versa\b", re.I)),
    ("above/below ref", re.compile(r"\bthe (above|below)\b|\bas (above|below)\b", re.I)),
    ("Latin abbrev", re.compile(r"\b(i\.e\.|e\.g\.|etc\.|cf\.|viz\.)", re.I)),
    ("double negative", re.compile(r"\bnot (un|in|im|non)\w+|\bno(t)? .{0,20}\b(never|nothing|none)\b", re.I)),
    ("hedge", re.compile(r"\b(arguably|essentially|basically|somewhat|fairly|quite|rather)\b", re.I)),
    ("jargon", re.compile(r"\b(canonical|trivially|WLOG|degenerate|orthogonal|monotonic|bijective|injective|surjective|aforementioned|heuristic)\b", re.I)),
    ("dash chain", re.compile(r"—[^—]+—[^—]+—")),
    ("nested brackets", re.compile(r"\([^()]*\([^()]*\)[^()]*\)")),
]


def prose_lines(text):
    infig = incode = indisplay = False
    for i, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if s.startswith("```"):
            incode = not incode
            continue
        if s.startswith("<figure"):
            infig = True
        if infig:
            if "</figure>" in s:
                infig = False
            continue
        if s.startswith("$$") and not (len(s) > 2 and s.endswith("$$") and s != "$$"):
            indisplay = not indisplay
            continue
        if incode or indisplay or not s or s.startswith(("#", "|", "<", "$$")):
            continue
        yield i, line


def sentences(line):
    plain = re.sub(r"\$[^$]*\$", "X", line)            # maths counts as one word
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", plain)  # link text only
    plain = re.sub(r"[*_`]", "", plain)
    plain = re.sub(r"\b(e\.g|i\.e|etc|cf|viz)\.", lambda m: m.group(1).replace(".", "\u2024") + "\u2024", plain, flags=re.I)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", plain)
    return [p.strip().replace("\u2024", ".") for p in parts if p.strip()]


def main(path, max_words=38):
    text = open(path, encoding="utf-8").read()
    n = 0
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    for i, line in prose_lines(text):
        for s in sentences(line):
            reasons = [name for name, rx in CHECKS if rx.search(s)]
            words = len(s.split())
            if words > max_words:
                reasons.append(f"long ({words} words)")
            if reasons:
                n += 1
                print(f"{i:5}  [{', '.join(reasons)}]  {s[:260]}")
    print(f"\n{n} candidates")


if __name__ == "__main__":
    args = sys.argv[1:]
    mx = 38
    if "--max" in args:
        k = args.index("--max")
        mx = int(args[k + 1])
        del args[k:k + 2]
    if len(args) != 1:
        sys.exit(__doc__)
    main(args[0], mx)
