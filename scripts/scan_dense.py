#!/usr/bin/env python3
"""List dense prose paragraphs in a note: one line of Markdown holding many words (authoring helper).

    python3 scripts/scan_dense.py NOTE [--min N]

Prints  LINE  WORDS  start-of-paragraph. Maths inside $...$ counts as one word. Figures, tables,
headings, lists, code and display maths are skipped. A hit is only a hint: transcribed exam
questions and source notes stay as they are.
"""
import re
import sys


def main(path, min_words=55):
    n, infig, incode = 0, False, False
    for i, line in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        s = line.strip()
        if s.startswith("```"):
            incode = not incode
        if s.startswith("<figure"):
            infig = True
        if infig:
            infig = "</figure>" not in s
            continue
        if incode or not s or s.startswith(("#", "|", "<", "$$", "- ", "* ", ">")) or re.match(r"\d+\. ", s):
            continue
        words = len(re.sub(r"\$[^$]*\$", "X", s).split())
        if words >= min_words:
            n += 1
            print(f"{i:5}  {words:3}w  {re.sub(r'[$*]', '', s)[:110]}")
    print(f"\n{n} dense paragraphs")


if __name__ == "__main__":
    a = sys.argv[1:]
    mn = 55
    if "--min" in a:
        k = a.index("--min"); mn = int(a[k + 1]); del a[k:k + 2]
    if len(a) != 1:
        sys.exit(__doc__)
    main(a[0], mn)
