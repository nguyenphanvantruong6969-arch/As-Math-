r"""Flatten stacked fractions inside inline maths.

A stacked fraction (\frac, \dfrac, \tfrac) in the middle of a sentence makes
that line taller than its neighbours, so a paragraph full of them looks
cluttered and uneven. In running text every fraction is written on one line
instead: \dfrac{\mu W}{\cos\theta+\mu\sin\theta} becomes
\mu W/(\cos\theta+\mu\sin\theta). Display maths ($$...$$) keeps its stacked
fractions; only inline maths passes through flatten_inline_fractions.
"""
import re

FRAC_CMDS = ("\\dfrac", "\\tfrac", "\\frac")

# commands after a fraction that do not multiply it, so no brackets are needed
NON_MULTIPLY = {
    "times", "cdot", "div", "pm", "mp", "leq", "geq", "le", "ge", "lt", "gt",
    "neq", "ne", "approx", "equiv", "implies", "Rightarrow", "iff", "to",
    "right", "end", "quad", "qquad", "text", "textrm", "mathrm", "ldots",
    "dots", "cdots", "in", "notin", "propto", "mid", "therefore", "because",
}
SPACING = ("\\,", "\\;", "\\!", "\\:", "\\ ")


def _read_arg(tex, i):
    """Return (argument, next_index) for one TeX argument starting at i."""
    n = len(tex)
    while i < n and tex[i] == " ":
        i += 1
    if i >= n:
        return "", i
    if tex[i] == "{":
        depth, j = 0, i
        while j < n:
            if tex[j] == "\\":
                j += 2
                continue
            if tex[j] == "{":
                depth += 1
            elif tex[j] == "}":
                depth -= 1
                if depth == 0:
                    return tex[i + 1:j], j + 1
            j += 1
        return tex[i + 1:], n
    if tex[i] == "\\":
        j = i + 1
        if j < n and tex[j].isalpha():
            while j < n and tex[j].isalpha():
                j += 1
        else:
            j += 1
        return tex[i:j], j
    return tex[i], i + 1


def _atoms(tex):
    """Split a (flattened) expression into multiplied atoms at the top level.
    Returns None if it holds a top-level sum, difference or slash."""
    atoms, i, n = [], 0, len(tex)
    while i < n:
        ch = tex[i]
        if ch == " ":
            i += 1
            continue
        if ch in "+-/=<>" or tex.startswith("\\pm", i) or tex.startswith("\\mp", i):
            if atoms or ch not in "+-":  # a leading sign is fine
                return None
            i += 1
            continue
        if ch in "^_":
            _, i = _read_arg(tex, i + 1)
            continue  # a power or subscript stays with its atom
        if ch == "(" or tex.startswith("\\left", i):
            depth, j = 0, i
            while j < n:
                if tex.startswith("\\left", j):
                    depth, j = depth + 1, j + 5
                    continue
                if tex.startswith("\\right", j):
                    depth, j = depth - 1, j + 7
                    if depth == 0:
                        break
                    continue
                if tex[j] == "(":
                    depth += 1
                elif tex[j] == ")":
                    depth -= 1
                    if depth == 0:
                        j += 1
                        break
                j += 1
            atoms.append(tex[i:j])
            i = j
            continue
        if ch.isdigit() or ch == ".":
            j = i
            while j < n and (tex[j].isdigit() or tex[j] == "."):
                j += 1
            atoms.append(tex[i:j])
            i = j
            continue
        if ch == "\\":
            arg, j = _read_arg(tex, i)
            name = arg[1:]
            # \sqrt{..}, \text{..}, \mathrm{..} and friends swallow their argument
            if name in ("sqrt", "text", "textrm", "mathrm", "mathbf", "operatorname", "bar", "hat", "vec", "dot", "ddot"):
                if j < n and tex[j] == "[":
                    j = tex.find("]", j) + 1 or n
                _, j = _read_arg(tex, j)
            elif name in SPACE_NAMES:
                i = j
                continue
            atoms.append(tex[i:j])
            i = j
            continue
        arg, j = _read_arg(tex, i)
        atoms.append(arg)
        i = j
    return atoms


SPACE_NAMES = {",", ";", "!", ":", " ", "quad", "qquad"}


def _is_d_notation(den):
    """dx, dt^2, \\mathrm{d}x: Leibniz denominators read fine without brackets."""
    return re.fullmatch(r"\s*(d|\\mathrm\{d\})\s*[a-zA-Z](\^\{?\d\}?)?\s*", den) is not None


def _wrap(expr, is_den):
    atoms = _atoms(expr)
    if atoms is None:
        return "(" + expr.strip() + ")"
    if is_den and len(atoms) > 1 and not _is_d_notation(expr):
        return "(" + expr.strip() + ")"
    return expr.strip()


def _multiplies_next(tex, i):
    """True if what follows position i multiplies the fraction (1/2 x, 1/2(a+b))."""
    n = len(tex)
    while True:
        while i < n and tex[i] == " ":
            i += 1
        for sp in SPACING:
            if tex.startswith(sp, i):
                i += len(sp)
                break
        else:
            break
    if i >= n:
        return False
    ch = tex[i]
    if ch.isalnum() or ch in "({":
        return True
    if ch == "\\":
        m = re.match(r"\\([a-zA-Z]+)", tex[i:])
        if m and m.group(1) not in NON_MULTIPLY and m.group(1) not in ("dfrac", "tfrac", "frac"):
            return True
        if m and m.group(1) in ("dfrac", "tfrac", "frac"):
            return True
    return False


def flatten_inline_fractions(tex):
    out, i, n = [], 0, len(tex)
    while i < n:
        cmd = next((c for c in FRAC_CMDS if tex.startswith(c, i) and not tex[i + len(c):i + len(c) + 1].isalpha()), None)
        if cmd is None:
            out.append(tex[i])
            i += 1
            continue
        num, j = _read_arg(tex, i + len(cmd))
        den, j = _read_arg(tex, j)
        num, den = flatten_inline_fractions(num), flatten_inline_fractions(den)
        piece = _wrap(num, False) + "/" + _wrap(den, True)
        prev = "".join(out).rstrip()
        # a fraction straight after another slash, or one multiplied by what follows,
        # gets its own brackets so the reading is never ambiguous
        if _multiplies_next(tex, j) or prev.endswith("/"):
            piece = "(" + piece + ")"
        # keep a space between a command name and the fraction (\sin 1/2)
        if out and re.search(r"\\[a-zA-Z]+$", prev) and prev == "".join(out):
            piece = " " + piece
        out.append(piece)
        i = j
    return "".join(out)


if __name__ == "__main__":
    tests = [
        r"\tan\alpha=\dfrac FR",
        r"P= \dfrac{\mu W}{\cos\theta+\mu\sin\theta}",
        r"P=\dfrac{50}{0.6+0.4}=50",
        r"\dfrac{dy}{dx}=3x^2",
        r"\dfrac12 mv^2",
        r"x^{\frac12}",
        r"\dfrac{1}{2a}",
        r"\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}",
        r"\dfrac{\pi}{6}",
        r"\dfrac{1}{\sqrt3}",
        r"\dfrac{1}{x^2}",
        r"\dfrac{\frac12 x}{3}",
        r"\sin\dfrac{\pi}{6}",
        r"\dfrac{d}{dx}(x^2)",
    ]
    for t in tests:
        print(f"{t:45s} -> {flatten_inline_fractions(t)}")
