#!/usr/bin/env python3
"""Small toolkit for drawing the study notes' inline SVG graphs.

Nothing here is run by the build. It is an authoring helper: a figure script
(e.g. scripts/figures_quadratics.py) calls these functions, prints a
`<figure class="graph">` block, and that block is pasted into the topic's
Markdown. Curves are computed from their equations, never eyeballed:

* a parabola is an exact quadratic Bezier segment (a parabola is one), so the
  path has a handful of numbers and is smooth at any zoom;
* any other polynomial is sampled finely and clipped to the plotting window;
* every curve carries a `data-fn` attribute with its coefficients, and every
  panel carries a `data-frame` attribute, so scripts/check_figures.py can read
  the finished Markdown back and test the picture against the equations.

All styling is by CSS class (see the "graphs" block in study_theme.css); the
markup holds no colours, so the figures follow the cream theme.

Markdown pitfalls handled here: no blank lines inside a figure, no dollar
signs, text escaped for XML.
"""
import math
import re
from xml.sax.saxutils import escape

MINUS = "−"


def num(v):
    """Pixel coordinate with at most one decimal."""
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def txt(v):
    """A plain number as typeset text (real minus sign, no trailing zeros)."""
    s = f"{v:g}"
    return s.replace("-", MINUS)


def poly_eval(coefs, x):
    """Coefficients are highest power first: [a, b, c] is ax^2 + bx + c."""
    r = 0.0
    for c in coefs:
        r = r * x + c
    return r


class Frame:
    """Maps a data window onto a pixel box inside the figure's viewBox."""

    def __init__(self, xr, yr, box):
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr
        self.left, self.top, self.w, self.h = box

    def X(self, x):
        return self.left + (x - self.x0) / (self.x1 - self.x0) * self.w

    def Y(self, y):
        return self.top + (self.y1 - y) / (self.y1 - self.y0) * self.h

    def attr(self):
        vals = (self.x0, self.x1, self.y0, self.y1, self.left, self.top, self.w, self.h)
        return " ".join(f"{v:g}" for v in vals)

    def inside(self, y):
        return self.y0 - 1e-9 <= y <= self.y1 + 1e-9


# ---------- curves ----------

def _fn_attr(kind, coefs):
    return f"{kind}:" + ",".join(f"{c:g}" for c in coefs)


def _window_pieces(fr, coefs, xa, xb):
    """Intervals of [xa, xb] on which the polynomial stays inside the y-window."""
    pts = {xa, xb}
    if len(coefs) == 3:
        a, b, c = coefs
        for yb in (fr.y0, fr.y1):
            disc = b * b - 4 * a * (c - yb)
            if disc >= 0:
                for sgn in (1, -1):
                    r = (-b + sgn * math.sqrt(disc)) / (2 * a)
                    if xa < r < xb:
                        pts.add(r)
    pts = sorted(pts)
    pieces = []
    for p, q in zip(pts, pts[1:]):
        if fr.inside(poly_eval(coefs, (p + q) / 2)):
            if pieces and abs(pieces[-1][1] - p) < 1e-12:
                pieces[-1][1] = q
            else:
                pieces.append([p, q])
    return pieces


def parabola_d(fr, coefs, xa, xb):
    """Exact path for ax^2+bx+c on [xa, xb], clipped to the window."""
    a, b, c = coefs
    d = []
    for p, q in _window_pieces(fr, coefs, xa, xb):
        yp, yq = poly_eval(coefs, p), poly_eval(coefs, q)
        xc = (p + q) / 2
        yc = yp + (2 * a * p + b) * (xc - p)  # tangents at p and q meet over the midpoint
        d.append(f"M{num(fr.X(p))} {num(fr.Y(yp))}Q{num(fr.X(xc))} {num(fr.Y(yc))} {num(fr.X(q))} {num(fr.Y(yq))}")
    return "".join(d)


def _edge_x(coefs, x_in, x_out, yb):
    """The x between x_in (inside the window) and x_out (outside) where the curve meets y = yb."""
    for _ in range(60):
        mid = (x_in + x_out) / 2
        if (poly_eval(coefs, mid) - yb) * (poly_eval(coefs, x_in) - yb) > 0:
            x_in = mid
        else:
            x_out = mid
    return (x_in + x_out) / 2


def sampled_d(fr, coefs, xa, xb, n=240):
    """Polyline for any polynomial, broken wherever it leaves the window; the
    break points are found by bisection so they sit exactly on the curve."""
    d, pen = [], False
    prev = None
    for i in range(n + 1):
        x = xa + (xb - xa) * i / n
        y = poly_eval(coefs, x)
        ok = fr.inside(y)
        if ok and not pen:
            if prev is not None:  # enter exactly on the window edge
                yb = fr.y1 if prev[1] > fr.y1 else fr.y0
                xe = _edge_x(coefs, x, prev[0], yb)
                d.append(f"M{num(fr.X(xe))} {num(fr.Y(yb))}L")
            else:
                d.append("M")
            pen = True
            d.append(f"{num(fr.X(x))} {num(fr.Y(y))}")
        elif ok:
            d.append(f"L{num(fr.X(x))} {num(fr.Y(y))}")
        elif pen:  # leave exactly on the window edge
            yb = fr.y1 if y > fr.y1 else fr.y0
            xe = _edge_x(coefs, prev[0], x, yb)
            d.append(f"L{num(fr.X(xe))} {num(fr.Y(yb))}")
            pen = False
        prev = (x, y)
    return "".join(d)


def curve(fr, coefs, xa=None, xb=None, cls="curve"):
    """<path> for a polynomial given highest power first."""
    xa = fr.x0 if xa is None else xa
    xb = fr.x1 if xb is None else xb
    d = parabola_d(fr, coefs, xa, xb) if len(coefs) == 3 and coefs[0] != 0 else sampled_d(fr, coefs, xa, xb)
    kind = "line" if len(coefs) == 2 else "poly"
    return f'<path class="{cls}" data-fn="{_fn_attr(kind, coefs)}" d="{d}"/>'

def _polyline(fr, pts):
    """Polyline through data points, broken wherever a point leaves the window."""
    d, pen = [], False
    for x, y in pts:
        ok = fr.x0 - 1e-9 <= x <= fr.x1 + 1e-9 and fr.inside(y)
        if ok:
            d.append(("L" if pen else "M") + f"{num(fr.X(x))} {num(fr.Y(y))}")
            pen = True
        else:
            pen = False
    return "".join(d)


def inverse_curve(fr, coefs, ta, tb, cls="curve-2", n=300):
    """The reflection in y = x of the polynomial y = p(t) for ta <= t <= tb: points (p(t), t).
    data-fn is `inv:` + coefficients, meaning every drawn point satisfies p(y) = x."""
    pts = [(poly_eval(coefs, ta + (tb - ta) * i / n), ta + (tb - ta) * i / n) for i in range(n + 1)]
    return f'<path class="{cls}" data-fn="{_fn_attr("inv", coefs)}" d="{_polyline(fr, pts)}"/>'


def rational_curve(fr, a, b, c, d, xa=None, xb=None, cls="curve", n=900):
    """y = (a x + b) / (c x + d), broken at the vertical asymptote and wherever it leaves the window."""
    xa = fr.x0 if xa is None else xa
    xb = fr.x1 if xb is None else xb
    pts = []
    for i in range(n + 1):
        x = xa + (xb - xa) * i / n
        den = c * x + d
        pts.append((x, (a * x + b) / den if abs(den) > 1e-9 else 1e9))
    return f'<path class="{cls}" data-fn="{_fn_attr("rat", [a, b, c, d])}" d="{_polyline(fr, pts)}"/>'



def circle(fr, h, k, r2, cls="curve", n=360):
    """The circle (x - h)^2 + (y - k)^2 = r2 as a polyline, broken where it leaves the window.
    data-fn is `circ:h,k,r2` (r2 is the squared radius, so hand values stay exact). Needs equal x and y scales."""
    r = math.sqrt(r2)
    pts = [(h + r * math.cos(2 * math.pi * i / n), k + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
    return f'<path class="{cls}" data-fn="{_fn_attr("circ", [h, k, r2])}" d="{_polyline(fr, pts)}"/>'


def arc_pts(h, k, r, a0, a1, n=120):
    """Points on the circle of radius r about (h, k) from angle a0 to a1 (radians, anticlockwise)."""
    return [(h + r * math.cos(a0 + (a1 - a0) * i / n), k + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def arc(fr, h, k, r2, a0, a1, cls="curve", n=120):
    """An arc of (x - h)^2 + (y - k)^2 = r2 between angles a0 and a1 (radians). data-fn is the full circle."""
    return f'<path class="{cls}" data-fn="{_fn_attr("circ", [h, k, r2])}" d="{_polyline(fr, arc_pts(h, k, math.sqrt(r2), a0, a1, n))}"/>'


def region(fr, pts, cls="shade"):
    """Filled polygon through data points (a sector, segment, ring piece or lens)."""
    return f'<polygon class="{cls}" points="' + " ".join(f"{fr.X(x):.1f},{fr.Y(y):.1f}" for x, y in pts) + '"/>'


def func_curve(fr, spec, f, xa=None, xb=None, cls="curve", n=720):
    """Any function y = f(x) sampled finely and broken where it leaves the window (asymptotes, domain ends).
    `spec` is the data-fn string check_figures.py understands, e.g. "sin:2,1,0,0" or "asin:1"."""
    xa = fr.x0 if xa is None else xa
    xb = fr.x1 if xb is None else xb
    pts = []
    for i in range(n + 1):
        x = xa + (xb - xa) * i / n
        try:
            y = f(x)
        except (ValueError, ZeroDivisionError):
            y = 1e9
        pts.append((x, y))
    return f'<path class="{cls}" data-fn="{spec}" d="{_polyline(fr, pts)}"/>'


def trig_curve(fr, kind, a, b, c, d, xa=None, xb=None, cls="curve", deg=True):
    """y = a * kind(b x + c) + d for kind in sin, cos, tan; angles in degrees (deg=True) or radians.
    data-fn is `sin:a,b,c,d` (degrees) or `rsin:a,b,c,d` (radians)."""
    fn = {"sin": math.sin, "cos": math.cos, "tan": math.tan}[kind]
    conv = math.radians if deg else (lambda v: v)
    return func_curve(fr, _fn_attr(("" if deg else "r") + kind, [a, b, c, d]),
                      lambda x: a * fn(conv(b * x + c)) + d, xa, xb, cls)


def tick_labels(fr, xs=(), ys=()):
    """Ticks with their own text, e.g. [(1.5708, "π/2")], on axes drawn by axes() with no numeric ticks."""
    ax = 0 if fr.x0 <= 0 <= fr.x1 else fr.x0
    ay = 0 if fr.y0 <= 0 <= fr.y1 else fr.y0
    px, py = fr.X(ax), fr.Y(ay)
    out = []
    for v, t in xs:
        out.append(f'<path class="tick" d="M{num(fr.X(v))} {num(py - 3.5)}V{num(py + 3.5)}"/>')
        out.append(f'<text class="tick-num" x="{num(fr.X(v))}" y="{num(py + 18)}" text-anchor="middle">{escape(t)}</text>')
    for v, t in ys:
        out.append(f'<path class="tick" d="M{num(px - 3.5)} {num(fr.Y(v))}H{num(px + 3.5)}"/>')
        out.append(f'<text class="tick-num" x="{num(px - 11)}" y="{num(fr.Y(v) + 4)}" text-anchor="end">{escape(t)}</text>')
    return "\n".join(out)


def line_curve(fr, m, c, xa=None, xb=None, cls="curve-2"):
    """The straight line y = mx + c, clipped to the window."""
    return curve(fr, [m, c], xa, xb, cls)


def _sample_x(xa, xb, n):
    return [xa + (xb - xa) * i / n for i in range(n + 1)]


def shade_between(fr, upper, lower, xa, xb, cls="shade", n=64):
    """Filled region between two polynomials (coefficient lists) on [xa, xb];
    values are clamped to the window so a steep curve still closes neatly."""
    def clamp(y):
        return min(max(y, fr.y0), fr.y1)
    xs = _sample_x(xa, xb, n)
    top = [(fr.X(x), fr.Y(clamp(poly_eval(upper, x)))) for x in xs]
    bot = [(fr.X(x), fr.Y(clamp(poly_eval(lower, x)))) for x in reversed(xs)]
    pts = " ".join(f"{num(px)},{num(py)}" for px, py in top + bot)
    return f'<polygon class="{cls}" points="{pts}"/>'


# ---------- axes, marks, text ----------

def axes(fr, xticks=(), yticks=(), xlabel="x", ylabel="y", y_axis_at=None, x_axis_at=None):
    """Axis lines with arrow heads, tick marks and numbers, and axis names."""
    ax = 0 if y_axis_at is None and fr.x0 <= 0 <= fr.x1 else (fr.x0 if y_axis_at is None else y_axis_at)
    ay = 0 if x_axis_at is None and fr.y0 <= 0 <= fr.y1 else (fr.y0 if x_axis_at is None else x_axis_at)
    xl, xr, yb, yt = fr.X(fr.x0), fr.X(fr.x1), fr.Y(fr.y0), fr.Y(fr.y1)
    px, py = fr.X(ax), fr.Y(ay)
    out = [
        f'<path class="axis" d="M{num(xl)} {num(py)}H{num(xr)}"/>',
        f'<path class="axis" d="M{num(px)} {num(yb)}V{num(yt)}"/>',
        f'<path class="axis-head" d="M{num(xr + 7)} {num(py)}L{num(xr - 3)} {num(py - 4.5)}L{num(xr - 3)} {num(py + 4.5)}Z"/>',
        f'<path class="axis-head" d="M{num(px)} {num(yt - 7)}L{num(px - 4.5)} {num(yt + 3)}L{num(px + 4.5)} {num(yt + 3)}Z"/>',
        f'<text class="label label-sm" x="{num(xr + 4)}" y="{num(py + 20)}" text-anchor="end">{escape(xlabel)}</text>',
        f'<text class="label label-sm" x="{num(px + 10)}" y="{num(yt + 4)}">{escape(ylabel)}</text>',
    ]
    for t in xticks:
        if t == ax:
            continue
        out.append(f'<path class="tick" d="M{num(fr.X(t))} {num(py - 3.5)}V{num(py + 3.5)}"/>')
        out.append(f'<text class="tick-num" x="{num(fr.X(t))}" y="{num(py + 18)}" text-anchor="middle">{txt(t)}</text>')
    for t in yticks:
        if t == ay:
            continue
        out.append(f'<path class="tick" d="M{num(px - 3.5)} {num(fr.Y(t))}H{num(px + 3.5)}"/>')
        out.append(f'<text class="tick-num" x="{num(px - 11)}" y="{num(fr.Y(t) + 4)}" text-anchor="end">{txt(t)}</text>')
    out.append(f'<text class="tick-num" x="{num(px - 8)}" y="{num(py + 17)}" text-anchor="end">0</text>' if fr.x0 < 0 < fr.x1 and fr.y0 < 0 < fr.y1 else "")
    return "\n".join(o for o in out if o)


def guide(fr, x0, y0, x1, y1, cls="guide"):
    """Straight guide between two data points (dashed by CSS)."""
    return f'<path class="{cls}" d="M{num(fr.X(x0))} {num(fr.Y(y0))}L{num(fr.X(x1))} {num(fr.Y(y1))}"/>'


def segment(fr, x0, y0, x1, y1, cls="solution"):
    return guide(fr, x0, y0, x1, y1, cls)


def arrow(fr, x0, y0, x1, y1, cls="guide-arrow", head=9):
    """Line from (x0,y0) to (x1,y1) with a filled head at the second point."""
    ax, ay, bx, by = fr.X(x0), fr.Y(y0), fr.X(x1), fr.Y(y1)
    ang = math.atan2(by - ay, bx - ax)
    hx = [bx - head * math.cos(ang - 0.4), bx - head * math.cos(ang + 0.4)]
    hy = [by - head * math.sin(ang - 0.4), by - head * math.sin(ang + 0.4)]
    return (f'<path class="{cls}" d="M{num(ax)} {num(ay)}L{num(bx - 0.6 * head * math.cos(ang))} {num(by - 0.6 * head * math.sin(ang))}"/>\n'
            f'<path class="{cls}-head" d="M{num(bx)} {num(by)}L{num(hx[0])} {num(hy[0])}L{num(hx[1])} {num(hy[1])}Z"/>')


def force_arrow(fr, x0, y0, x1, y1, cls="guide-arrow", head=9):
    """Force or velocity arrow from (x0, y0) to (x1, y1): a shaft that runs exactly to the tip (so check_figures.py
    can read both ends back from the path) and a filled head. The length is the force on the figure's stated scale."""
    ax, ay, bx, by = fr.X(x0), fr.Y(y0), fr.X(x1), fr.Y(y1)
    ang = math.atan2(by - ay, bx - ax)
    hx = [bx - head * math.cos(ang - 0.4), bx - head * math.cos(ang + 0.4)]
    hy = [by - head * math.sin(ang - 0.4), by - head * math.sin(ang + 0.4)]
    return (f'<path class="{cls}" d="M{num(ax)} {num(ay)}L{num(bx)} {num(by)}"/>\n'
            f'<path class="{cls}-head" d="M{num(bx)} {num(by)}L{num(hx[0])} {num(hy[0])}L{num(hx[1])} {num(hy[1])}Z"/>')


def box(fr, x0, y0, x1, y1, cls="dim"):
    """Outline of a rectangle (a block, lift or table) from four straight segments."""
    return "\n".join([guide(fr, x0, y0, x1, y0, cls), guide(fr, x1, y0, x1, y1, cls),
                       guide(fr, x1, y1, x0, y1, cls), guide(fr, x0, y1, x0, y0, cls)])


def point(fr, x, y, cls="point", pid=None, r=4.6):
    ident = f' data-id="{pid}"' if pid else ""
    return f'<circle class="{cls}"{ident} cx="{num(fr.X(x))}" cy="{num(fr.Y(y))}" r="{r}"/>'


def cross(fr, x, y, pid=None, s=5.5):
    """A rejected-value mark: two short strokes crossing at (x, y)."""
    cx, cy = fr.X(x), fr.Y(y)
    ident = f' data-id="{pid}"' if pid else ""
    return (f'<path class="cross"{ident} data-at="{cx:.1f},{cy:.1f}" '
            f'd="M{num(cx - s)} {num(cy - s)}L{num(cx + s)} {num(cy + s)}M{num(cx - s)} {num(cy + s)}L{num(cx + s)} {num(cy - s)}"/>')


def label(fr, x, y, text, cls="label", anchor="start", dx=0, dy=0):
    """Text anchored at a data point, nudged by a pixel offset."""
    return (f'<text class="{cls}" x="{num(fr.X(x) + dx)}" y="{num(fr.Y(y) + dy)}" text-anchor="{anchor}">'
            f'{escape(text)}</text>')


def text_px(x, y, text, cls="label", anchor="start"):
    return f'<text class="{cls}" x="{num(x)}" y="{num(y)}" text-anchor="{anchor}">{escape(text)}</text>'


def tag(fr, x, y, n, dx=0, dy=0):
    """Numbered disc (1, 2, 3 ...) used to key a picture to a list in the caption."""
    cx, cy = fr.X(x) + dx, fr.Y(y) + dy
    return (f'<circle class="tag" cx="{num(cx)}" cy="{num(cy)}" r="9.5"/>'
            f'<text class="tag-num" x="{num(cx)}" y="{num(cy + 4.6)}" text-anchor="middle">{n}</text>')


def legend(x, y, items, gap=24):
    """One row of line samples with names: items are (css class, text, text width in px)."""
    out, cx = [], x
    for cls, text, width in items:
        out.append(f'<path class="{cls}" d="M{num(cx)} {num(y)}H{num(cx + 28)}"/>')
        out.append(text_px(cx + 36, y + 5, text, "label label-sm"))
        cx += 36 + width + gap
    return "\n".join(out)


def panel(fr, body, title=None, title_cls="panel-title"):
    """Group one frame's drawing; `data-frame` lets check_figures.py invert pixels."""
    head = ""
    if title:
        head = text_px(fr.left + fr.w / 2, fr.top - 12, title, title_cls, "middle") + "\n"
    return f'<g class="panel" data-frame="{fr.attr()}">\n{head}{body}\n</g>'


def figure(fig_id, vb, aria, panels, caption, wide=False):
    """Complete <figure class="graph"> block. No blank lines inside (CommonMark)."""
    w, h = vb
    caption = re.sub(r"<(?=[\s\d=])", "&lt;", caption)  # a bare "<" in prose is a less-than sign, not a tag
    cls = "graph graph--wide" if wide else "graph"
    inner = "\n".join(panels)
    block = (f'<figure class="{cls}" id="{fig_id}">\n'
             f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{escape(aria, {chr(34): "&quot;"})}">\n'
             f'{inner}\n</svg>\n'
             f'<figcaption>{caption}</figcaption>\n</figure>')
    assert "\n\n" not in block, "blank line inside figure would end the Markdown HTML block"
    assert "$" not in block, "dollar sign would be taken as maths by the converter"
    return block


def splice(note_path, blocks):
    """Replace each `<figure class="graph" id=ID>...</figure>` in a Markdown note by the
    freshly drawn block with the same id (ids not already in the note are an error:
    a new figure is pasted in by hand, once, next to the text that introduces it)."""
    from pathlib import Path
    path = Path(note_path)
    text = path.read_text(encoding="utf-8")
    for fid, block in blocks.items():
        pat = re.compile(r'<figure class="graph[^"]*" id="%s">.*?</figure>' % re.escape(fid), re.S)
        if len(pat.findall(text)) != 1:
            raise SystemExit(f"{fid}: expected exactly one existing figure in {note_path}")
        text = pat.sub(lambda m: block, text)
    path.write_text(text, encoding="utf-8")
