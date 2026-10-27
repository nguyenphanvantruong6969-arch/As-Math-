#!/usr/bin/env python3
"""Check the inline SVG graphs in a Markdown note against their equations.

    python3 scripts/check_figures.py Pure-Mathematics-1/01-Quadratics.md scripts/expect_quadratics.py

The figures are read back from the Markdown exactly as published, not from the
script that drew them, so a typo pasted into the note is caught too. For every
`<figure class="graph">`:

* each `<g class="panel" data-frame=...>` gives the pixel <-> data mapping;
* every `<path data-fn=...>` must declare the equation the expectation file
  lists, and every point on its drawn path must lie on that equation;
* every marked point (`data-id`) must sit at the hand-worked (x, y) in the
  expectation file, and that (x, y) must satisfy the equations listed for it;
* shaded polygons and solution segments must span the expected x-intervals;
* nothing is drawn outside its panel, and the block has no blank line or `$`.

The expectation module defines EXPECT = {figure id: [panel, ...]}, one dict per
panel with keys "curves" (list of fn strings in drawing order), "points"
({id: (x, y, [fn strings the point lies on])}), and optionally "shades"
([(xa, xb), ...]) and "segments" ([(xa, xb), ...], drawn on y = 0).
Exit status is 1 if any check fails.
"""
import importlib.util
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PX_TOL = 0.25  # pixels; the SVG rounds coordinates to 0.1 px


def parse_fn(spec):
    kind, nums = spec.split(":")
    return [float(v) for v in nums.split(",")]


def fn_kind(spec):
    return spec.split(":")[0]


def fval(spec, x):
    """y of a `poly`/`line`/`rat` function at x (the `inv` kind is a relation, see on_fn)."""
    c = parse_fn(spec)
    kind = fn_kind(spec)
    if kind in ("sin", "cos", "tan", "rsin", "rcos", "rtan"):  # a * f(b x + c) + d, degrees unless prefixed r
        arg = c[1] * x + c[2]
        arg = arg if kind.startswith("r") else math.radians(arg)
        return c[0] * getattr(math, kind.lstrip("r"))(arg) + c[3]
    if kind in ("asin", "acos", "atan"):  # y = arcsin x etc. in radians (arguments clamped for the slope estimate)
        return getattr(math, kind)(max(-1.0, min(1.0, x)) if kind != "atan" else x)
    if kind == "pow":  # a * x^n for x > 0 (reciprocal-type curves in improper integrals)
        return c[0] * x ** c[1]
    if kind == "exp":  # a * r^x + c (sequences and partial sums drawn against n)
        return c[0] * c[1] ** x + c[2]
    if kind == "rat":
        return (c[0] * x + c[1]) / (c[2] * x + c[3])
    return ev(c, x)


def on_fn(spec, x, y):
    """Residual of (x, y) against the function: 0 when the point lies on it."""
    if fn_kind(spec) == "inv":
        return ev(parse_fn(spec), y) - x
    if fn_kind(spec) == "circ":
        h, k, r2 = parse_fn(spec)
        return (x - h) ** 2 + (y - k) ** 2 - r2
    return fval(spec, x) - y


def ev(coefs, x):
    r = 0.0
    for c in coefs:
        r = r * x + c
    return r


class Frame:
    def __init__(self, attr):
        self.x0, self.x1, self.y0, self.y1, self.left, self.top, self.w, self.h = (float(v) for v in attr.split())

    def px(self, x):
        return self.left + (x - self.x0) / (self.x1 - self.x0) * self.w

    def py(self, y):
        return self.top + (self.y1 - y) / (self.y1 - self.y0) * self.h

    def dx(self, px):
        return self.x0 + (px - self.left) / self.w * (self.x1 - self.x0)

    def dy(self, py):
        return self.y1 - (py - self.top) / self.h * (self.y1 - self.y0)

    def inside_box(self, px, py, slack=1.0):
        return (self.left - slack <= px <= self.left + self.w + slack
                and self.top - slack <= py <= self.top + self.h + slack)


def path_pieces(d):
    """('M'|'L'|'Q', [(x, y), ...]) for the commands our figures use."""
    pieces = []
    for cmd, args in re.findall(r"([MLQHVZ])([^MLQHVZ]*)", d):
        nums = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", args)]
        pts = list(zip(nums[0::2], nums[1::2]))
        pieces.append((cmd, pts))
    return pieces


def sample_curve(d):
    """Points along the drawn path: Bezier segments sampled, polylines at their vertices."""
    out, cur = [], None
    for cmd, pts in path_pieces(d):
        if cmd == "M":
            cur = pts[0]
            out.append(cur)
        elif cmd == "L":
            for p in pts:
                out.append(p)
                cur = p
        elif cmd == "Q":
            (cx, cy), (ex, ey) = pts[0], pts[1]
            sx, sy = cur
            for i in range(1, 11):
                t = i / 10
                out.append(((1 - t) ** 2 * sx + 2 * (1 - t) * t * cx + t * t * ex,
                            (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy + t * t * ey))
            cur = (ex, ey)
    return out


class Report:
    def __init__(self):
        self.rows, self.failed = [], 0

    def add(self, fig, what, ok, detail=""):
        self.rows.append((fig, what, ok, detail))
        if not ok:
            self.failed += 1


def figures_in(text):
    return re.findall(r'<figure class="graph[^"]*" id="([^"]+)">.*?</figure>', text, flags=re.S), \
        re.findall(r'(<figure class="graph[^"]*" id="[^"]+">.*?</figure>)', text, flags=re.S)


def check_figure(fid, block, expect, rep):
    rep.add(fid, "block has no blank line", "\n\n" not in block)
    rep.add(fid, "block has no dollar sign", "$" not in block)
    rep.add(fid, 'svg has viewBox, width="100%", role="img", aria-label',
            all(k in block for k in ('viewBox="', 'width="100%"', 'role="img"', 'aria-label="')))
    rep.add(fid, "no inline colours or fixed pixel width (class styling only)",
            not re.search(r'\b(?:fill|stroke|style)="', block) and not re.search(r'<svg[^>]*\swidth="\d+(?:px)?"', block))
    root = ET.fromstring(block)
    panels = [g for g in root.iter("{http://www.w3.org/2000/svg}g") if g.get("class") == "panel"] or \
             [g for g in root.iter("g") if g.get("class") == "panel"]
    rep.add(fid, f"{len(expect)} panel(s) found", len(panels) == len(expect), f"found {len(panels)}")
    for pi, (g, exp) in enumerate(zip(panels, expect), 1):
        tag = f"{fid} panel {pi}"
        fr = Frame(g.get("data-frame"))
        curves = [e for e in g.iter() if e.tag.split("}")[-1] == "path" and e.get("data-fn")]
        declared = [e.get("data-fn") for e in curves]
        rep.add(tag, "curve equations as expected", declared == exp["curves"], f"{declared} vs {exp['curves']}")
        for e in curves:
            spec = e.get("data-fn")
            coefs = parse_fn(spec)
            pts = sample_curve(e.get("d"))
            worst = 0.0
            for px, py in pts:
                if fn_kind(spec) == "circ":  # distance from the centre, in pixels (square frames only)
                    h0, k0, r2 = coefs
                    x, y = fr.dx(px), fr.dy(py)
                    worst = max(worst, abs(((x - h0) ** 2 + (y - k0) ** 2) ** 0.5 - r2 ** 0.5) * fr.w / (fr.x1 - fr.x0))
                    continue
                if fn_kind(spec) == "inv":  # p(y) = x: measure the horizontal miss, scaled by the slope dx/dy in pixels
                    y = fr.dy(py)
                    h = 1e-6
                    slope = (fr.px(ev(coefs, y + h)) - fr.px(ev(coefs, y - h))) / (fr.py(y + h) - fr.py(y - h))
                    worst = max(worst, abs(fr.px(ev(coefs, y)) - px) / (1 + slope * slope) ** 0.5)
                    continue
                # perpendicular distance in pixels: a vertical offset is amplified where the curve is steep,
                # and coordinates are rounded to 0.1 px, so divide by sqrt(1 + slope^2)
                x = fr.dx(px)
                h = 1e-6
                slope = (fr.py(fval(spec, x + h)) - fr.py(fval(spec, x - h))) / (fr.px(x + h) - fr.px(x - h))
                worst = max(worst, abs(fr.py(fval(spec, x)) - py) / (1 + slope * slope) ** 0.5)
            rep.add(tag, f"path {e.get('data-fn')} lies on its equation ({len(pts)} sampled points)",
                    worst <= PX_TOL, f"worst perpendicular deviation {worst:.2f} px")
            rep.add(tag, f"path {e.get('data-fn')} stays inside the panel", all(fr.inside_box(px, py) for px, py in pts))
        by_id = {}
        for e in g.iter():
            if e.get("data-id"):
                by_id[e.get("data-id")] = e
        rep.add(tag, "marked points as expected", set(by_id) == set(exp["points"]), f"{sorted(by_id)} vs {sorted(exp['points'])}")
        for pid, (x, y, fns) in exp["points"].items():
            e = by_id.get(pid)
            if e is None:
                continue
            for spec in fns:
                val = on_fn(spec, x, y)
                rep.add(tag, f"hand value: ({x:g}, {y:g}) satisfies {spec}", abs(val) < 1e-9, f"{spec} misses by {val:.6f}")
            if e.get("cx") is not None:
                px, py = float(e.get("cx")), float(e.get("cy"))
            else:
                px, py = (float(v) for v in e.get("data-at").split(","))
            err = max(abs(px - fr.px(x)), abs(py - fr.py(y)))
            rep.add(tag, f"point {pid} drawn at ({x:.4g}, {y:.4g})", err <= PX_TOL,
                    f"drawn at ({fr.dx(px):.4f}, {fr.dy(py):.4f}); offset {err:.2f} px")
        if "arrows" in exp:  # force/velocity arrows: shaft ends read back from the path and compared with the hand-worked vectors
            got = []
            for e in g.iter():
                if e.tag.split("}")[-1] == "path" and e.get("class") == "guide-arrow":
                    (ax, ay), (bx, by) = path_pieces(e.get("d"))[0][1][0], path_pieces(e.get("d"))[1][1][0]
                    got.append((fr.dx(ax), fr.dy(ay), fr.dx(bx), fr.dy(by)))
            want_a = exp["arrows"]
            ok = len(got) == len(want_a) and all(max(abs(a - b) for a, b in zip(g1, w1)) < 0.02 for g1, w1 in zip(got, want_a))
            rep.add(tag, "arrows run between the hand-worked end points", ok,
                    f"drawn {[tuple(round(v, 3) for v in x) for x in got]} vs {want_a}")
        shades = [e for e in g.iter() if e.tag.split("}")[-1] == "polygon"]
        spans = []
        for e in shades:
            xs = [fr.dx(float(p.split(",")[0])) for p in e.get("points").split()]
            spans.append((min(xs), max(xs)))
        want = exp.get("shades", [])
        ok = len(spans) == len(want) and all(abs(a - wa) < 0.02 and abs(b - wb) < 0.02 for (a, b), (wa, wb) in zip(spans, want))
        if shades or want:
            rep.add(tag, "shaded regions span the expected x-intervals", ok,
                    f"drawn {[(round(a, 3), round(b, 3)) for a, b in spans]} vs {want}")
        segs = [e for e in g.iter() if e.get("class") == "solution"]
        got = []
        for e in segs:
            pcs = path_pieces(e.get("d"))
            (ax, ay), (bx, by) = pcs[0][1][0], pcs[1][1][0]
            got.append((fr.dx(ax), fr.dx(bx), fr.dy(ay), fr.dy(by)))
        want_s = exp.get("segments", [])
        ok = len(got) == len(want_s) and all(abs(ga - wa) < 0.02 and abs(gb - wb) < 0.02 and abs(ya) < 0.02 and abs(yb) < 0.02
                                             for (ga, gb, ya, yb), (wa, wb) in zip(got, want_s))
        if segs or want_s:
            rep.add(tag, "solution stretches lie on y = 0 over the expected intervals", ok,
                    f"drawn {[(round(a, 3), round(b, 3)) for a, b, _, _ in got]} vs {want_s}")


def main(note, expect_path):
    spec = importlib.util.spec_from_file_location("expect", expect_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    text = Path(note).read_text(encoding="utf-8")
    ids, blocks = figures_in(text)
    rep = Report()
    rep.add("note", f"{len(mod.EXPECT)} expected figures all present, none extra", sorted(ids) == sorted(mod.EXPECT),
            f"present {sorted(ids)}")
    for fid, block in zip(ids, blocks):
        if fid in mod.EXPECT:
            check_figure(fid, block, mod.EXPECT[fid], rep)
    for fig, what, ok, detail in rep.rows:
        print(f"{'PASS' if ok else 'FAIL'}  {fig}: {what}" + (f"  [{detail}]" if detail else ""))
    print(f"\n{len(rep.rows) - rep.failed} of {len(rep.rows)} checks passed")
    return 1 if rep.failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
