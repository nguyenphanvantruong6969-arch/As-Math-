#!/usr/bin/env python3
"""Convert the 8 Pure Math 1 markdown chapter files into HTML fragments
for assembly into a single-page study artifact. Protects LaTeX math and
mermaid diagrams from the markdown processor, rewrites cross-file links
into in-page anchors, and returns each file's TOC (h1/h2) for sidebar nav.

Requires: pip install markdown-it-py mdit-py-plugins
Run this, then assemble_html.py, from anywhere -- paths are resolved
relative to this script's location in the repo.

Usage:
    python3 scripts/convert_to_html.py
    python3 scripts/assemble_html.py
    # -> writes html/pure-math-1.html
"""
import re
import html
import json
from pathlib import Path
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "Pure-Mathematics-1"
BUILD_DIR = Path(__file__).resolve().parent / "_build"

CHAPTERS = [
    ("00-Exam-Technique.md", "P1", "Exam Technique"),
    ("01-Quadratics.md", "1.1", "Quadratics"),
    ("02-Functions.md", "1.2", "Functions"),
    ("03-Coordinate-Geometry.md", "1.3", "Coordinate Geometry"),
    ("04-Circular-Measure.md", "1.4", "Circular Measure"),
    ("05-Trigonometry.md", "1.5", "Trigonometry"),
    ("06-Series.md", "1.6", "Series"),
    ("07-Differentiation.md", "1.7", "Differentiation"),
    ("08-Integration.md", "1.8", "Integration"),
]

# filename -> topic anchor id, for rewriting cross-file [text](0X-Name.md) links
FILE_TO_ID = {fname: f"topic-{code.replace('.', '-')}" for fname, code, _ in CHAPTERS}


def protect_math_and_mermaid(text):
    """Replace $$...$$, $...$, and ```mermaid fences with placeholder tokens.
    Returns (text_with_placeholders, store_dict)."""
    store = {}
    counter = [0]

    def stash(kind, content):
        counter[0] += 1
        key = f"XQZTOK{kind}{counter[0]}ZQX"
        store[key] = content
        return key

    # Mermaid fences first (may contain $ or _ that must not be touched as math)
    def mermaid_sub(m):
        return stash("MERM", m.group(1))
    text = re.sub(r"```mermaid\n(.*?)\n```", mermaid_sub, text, flags=re.DOTALL)

    # Display math $$...$$ (non-greedy, allows newlines)
    def disp_sub(m):
        return stash("DISP", m.group(1))
    text = re.sub(r"\$\$(.+?)\$\$", disp_sub, text, flags=re.DOTALL)

    # Inline math $...$ (no newlines inside, avoid matching bare currency by
    # requiring no leading/trailing whitespace immediately inside the delimiters
    # is NOT required here since our source never uses literal $ for currency)
    def inline_sub(m):
        return stash("INL", m.group(1))
    text = re.sub(r"\$(.+?)\$", inline_sub, text)

    return text, store


BREAK_OPS = (r"\implies", r"\Rightarrow", r"\iff", "=")


def top_level_relations(tex):
    """Positions of implies/equals signs that sit outside any {...} group or
    \left...\right pair, as (index, operator) pairs."""
    found, depth, i = [], 0, 0
    while i < len(tex):
        ch = tex[i]
        if tex.startswith("\\left", i) and not tex[i + 5:i + 6].isalpha():
            depth, i = depth + 1, i + 5
            continue
        if tex.startswith("\\right", i) and not tex[i + 6:i + 7].isalpha():
            depth, i = depth - 1, i + 6
            continue
        if ch == "\\" and i + 1 < len(tex) and tex[i + 1] in "{}":
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        elif depth == 0:
            for op in BREAK_OPS:
                if tex.startswith(op, i) and not (op[0] == "\\" and tex[i + len(op):i + len(op) + 1].isalpha()):
                    found.append((i, op))
                    i += len(op) - 1
                    break
        i += 1
    return found


def split_inline_math(tex, limit=24):
    """MathJax never line-breaks inside one inline formula, so a long chain like
    $a=b \implies c=d \implies e$ would run off a phone screen. Split long
    formulas after top-level implies/equals signs into separate formulas the
    browser can wrap between; short formulas are left untouched."""
    if len(tex) <= limit or "\\begin" in tex:
        return [tex]
    pieces, start = [], 0
    for i, op in top_level_relations(tex):
        if tex[start:i].strip():
            pieces.append(tex[start:i + len(op)])
            start = i + len(op)
    pieces.append(tex[start:])
    merged = []
    for piece in (x.strip() for x in pieces):
        # keep tiny fragments (a lone "0", a dangling "=") attached to their neighbour
        if merged and (len(piece) < 6 or len(merged[-1]) < 6):
            merged[-1] = merged[-1] + " " + piece
        elif piece:
            merged.append(piece)
    return merged or [tex]


def align_display_math(tex, limit=34):
    """Long one-line derivations (a = b = c, or p \implies q \implies r) become
    an aligned block with one step per line, which reads like a worked
    solution on paper and fits a phone screen."""
    body = tex.strip()
    if len(body) <= limit or "\\begin" in body or "&" in body or "\\\\" in body:
        return tex
    rels = [(i, op) for i, op in top_level_relations(body) if body[:i].strip()]
    # in a chain of implications, each implied statement stays on one line
    if any(op != "=" for _, op in rels):
        rels = [(i, op) for i, op in rels if op != "="]
    if len(rels) < 2:
        return tex
    lines, start = [], 0
    for i, op in rels:
        lines.append(body[start:i].strip())
        start = i
    lines.append(body[start:].strip())
    # first line: "lhs &= rhs"; every later line starts with its own relation
    out = [lines[0] + " &" + lines[1]] + ["&" + x for x in lines[2:]]
    return "\\begin{aligned}" + " \\\\ ".join(out) + "\\end{aligned}"


# ---------- workflow diagrams ----------
# The Markdown keeps its ```mermaid flowcharts (they render on GitHub). For the
# study page they are redrawn as a vertical HTML flow: numbered steps, a
# decision box, then one card per answer with its condition as a chip. Text
# wraps at full size instead of being shrunk to fit a wide Mermaid fan-out.

FLOW_STATS = {"converted": 0, "fallback": 0}

_NODE = r'([A-Za-z0-9_]+)(?:\[\s*"?(.*?)"?\s*\]|\{\s*"?(.*?)"?\s*\})?'


def parse_flowchart(src):
    lines = [l.strip() for l in src.strip().splitlines()]
    if not lines or not lines[0].startswith("flowchart"):
        raise ValueError("not a flowchart")
    nodes, edges = {}, []

    def node(ident, square, curly):
        if ident not in nodes:
            nodes[ident] = {"text": ident, "decision": False}
        if square is not None:
            nodes[ident] = {"text": square, "decision": False}
        if curly is not None:
            nodes[ident] = {"text": curly, "decision": True}
        return ident

    edge_re = re.compile(r"^" + _NODE + r'\s*-->\s*(?:\|\s*"?(.*?)"?\s*\|\s*)?' + _NODE + r"$")
    for line in lines[1:]:
        if not line:
            continue
        m = edge_re.match(line)
        if not m:
            raise ValueError(f"unparsed line: {line}")
        a = node(m.group(1), m.group(2), m.group(3))
        b = node(m.group(5), m.group(6), m.group(7))
        edges.append((a, b, m.group(4)))
    return nodes, edges


def render_flow(src):
    try:
        nodes, edges = parse_flowchart(src)
        out = {}
        for a, b, label in edges:
            out.setdefault(a, []).append((b, label))
        targets = {b for _, b, _ in edges}
        roots = [n for n in nodes if n not in targets]
        if len(roots) != 1:
            raise ValueError("expected one start node")

        def reach(start):
            order, queue = [], [start]
            while queue:
                n = queue.pop(0)
                if n in order:
                    continue
                order.append(n)
                queue.extend(b for b, _ in out.get(n, []))
            return order

        def text(n):
            return html.escape(nodes[n]["text"], quote=False)

        def chain(n, stop, top):
            parts, count = [], [0]
            while n is not None and n != stop:
                succ = out.get(n, [])
                if nodes[n]["decision"] or len(succ) > 1:
                    parts.append(f'<div class="flow-decision"><span class="flow-q" aria-hidden="true">?</span><div>{text(n)}</div></div>')
                    reaches = [reach(b) for b, _ in succ]
                    merge = next((x for x in reaches[0] if all(x in r for r in reaches[1:])), None)
                    cards = []
                    for b, label in succ:
                        chip = html.escape(label or "then", quote=False)
                        inner = ('<div class="flow-cont">Continue below</div>' if b == merge
                                 else chain(b, merge, False))
                        cards.append(f'<div class="flow-branch"><span class="flow-chip">{chip}</span>{inner}</div>')
                    parts.append('<div class="flow-branches">' + "".join(cards) + "</div>")
                    n = merge
                    continue
                if top and not parts:
                    parts.append(f'<div class="flow-start">{text(n)}</div>')
                elif top:
                    count[0] += 1
                    parts.append(f'<div class="flow-step"><span class="flow-n">{count[0]}</span><div>{text(n)}</div></div>')
                else:
                    parts.append(f'<div class="flow-out">{text(n)}</div>')
                n = succ[0][0] if succ else None
            return "".join(parts)

        FLOW_STATS["converted"] += 1
        return f'<figure class="flow"><div class="flow-body">{chain(roots[0], None, True)}</div></figure>'
    except ValueError:
        FLOW_STATS["fallback"] += 1
        return f'<pre class="mermaid">{html.escape(src, quote=False)}</pre>'


def restore_math_and_mermaid(html_text, store):
    for key, content in store.items():
        if key not in html_text:
            continue
        if "TOKMERM" in key:
            replacement = render_flow(content)
        elif "TOKDISP" in key:
            replacement = "$$" + html.escape(align_display_math(content), quote=False) + "$$"
        else:  # INL
            replacement = " ".join(
                "$" + html.escape(piece, quote=False) + "$" for piece in split_inline_math(content)
            )
        html_text = html_text.replace(key, replacement)
    return html_text


def rewrite_links(text):
    # [Label](0X-Name.md) -> [Label](#topic-1-x)
    def sub(m):
        label, target = m.group(1), m.group(2)
        if target in FILE_TO_ID:
            return f"[{label}](#{FILE_TO_ID[target]})"
        return m.group(0)
    return re.sub(r"\[([^\]]+)\]\((\d\d-[A-Za-z-]+\.md)\)", sub, text)


def convert_file(fname, code, title):
    with open(SRC_DIR / fname, encoding="utf-8") as f:
        raw = f.read()

    # Drop the leading H1 (we render our own section header) and the first
    # "**Paper:** ... **Syllabus reference:** ..." line right after it.
    raw = re.sub(r"^#\s+.*\n", "", raw, count=1)
    raw = re.sub(r"^\*\*Paper:\*\*.*\n", "", raw, count=1, flags=re.M)

    raw = rewrite_links(raw)
    protected, store = protect_math_and_mermaid(raw)

    md = MarkdownIt("commonmark").enable("table")
    md.use(anchors_plugin, min_level=1, max_level=4, permalink=False)
    body_html = md.render(protected)
    body_html = restore_math_and_mermaid(body_html, store)

    return enhance(body_html, FILE_TO_ID[fname])


# ---------- presentation post-processing ----------
# Everything below only restructures the rendered HTML (wrapping sections,
# cards and callouts); it never changes the wording of the Markdown source.

# h2 heading text prefix -> (section kind, short label for the chapter TOC)
SECTION_KINDS = [
    ("Syllabus objectives", "syllabus", "Objectives"),
    ("Quick-reference", "quickref", "Quick reference"),
    ("Why this matters", "why", "Why it matters"),
    ("Concept breakdown", "concepts", "Concepts"),
    ("Workflow diagrams", "workflow", "Workflows"),
    ("Worked examples", "examples", "Worked examples"),
    ("Tips", "tips", "Tips"),
    ("Common mistakes", "mistakes", "Common mistakes"),
    ("From the examiner reports", "examiner", "Examiner reports"),
    ("Practice set", "practice", "Practice"),
    ("Answer key", "answers", "Answer key"),
    ("Verified real exam-style questions", "verified", "Exam questions"),
    ("Spaced recall", "recall", "Spaced recall"),
    ("Further reading", "reading", "Further reading"),
]

CALLOUT_LEADS = ("Critical", "Shortcut", "Vocabulary", "Key ", "Remember", "Warning", "Rule")


def classify(heading_text):
    for prefix, kind, label in SECTION_KINDS:
        if heading_text.startswith(prefix):
            if kind == "verified":
                m = re.search(r"Chapter (\d+)", heading_text)
                if m:
                    label = f"Exam questions (Ch. {m.group(1)})"
            return kind, label
    return "other", heading_text


def cardify_h3(section_html):
    """Turn each '### Step N — title' / '### Example N — title' block into a card."""
    parts = re.split(r"(?=<h3 id=)", section_html)
    out = [parts[0]]
    for part in parts[1:]:
        m = re.match(r'<h3 id="([^"]+)">(.*?)</h3>(.*)', part, flags=re.DOTALL)
        head = re.match(r"((?:Step|Example) \d+|Extension)\s+—\s+(.*)", m.group(2), flags=re.DOTALL) if m else None
        if not head:
            out.append(part)
            continue
        badge, title, body = head.group(1), head.group(2), m.group(3)
        kind = "example" if badge.startswith("Example") else "step"
        out.append(
            f'<article class="card card--{kind}" id="{m.group(1)}">'
            f'<header class="card-head"><span class="badge">{badge}</span><h3>{title}</h3></header>'
            f'<div class="card-body">{body}</div></article>\n'
        )
    return "".join(out)


def questionify(section_html):
    """Turn '**Q1 — Level.** text *Why it matters:* … *Watch out for:* …'
    and '**R3.** text' / '**S3.** text' paragraphs into question cards."""
    def sub(m):
        num, rest_label, body = m.group(1).rstrip("."), m.group(2), m.group(3)
        tag = re.sub(r"^\.?\s*—\s*", "", rest_label).strip().rstrip(".").strip()
        tag = re.sub(r"^<em>(.*)</em>$", r"\1", tag).rstrip(".")
        meta = ""
        mm = re.search(r"\s*<em>Why it matters:</em>\s*(.*?)\s*<em>Watch out for:</em>\s*(.*)$", body, flags=re.DOTALL)
        if mm:
            body = body[: mm.start()]
            meta = (
                '<dl class="q-meta">'
                f'<div class="q-why"><dt>Why it matters</dt><dd>{mm.group(1)}</dd></div>'
                f'<div class="q-watch"><dt>Watch out for</dt><dd>{mm.group(2)}</dd></div>'
                "</dl>"
            )
        tag_html = f'<span class="q-tag">{tag}</span>' if tag else ""
        cls = "q-card q-card--exam" if num[0] in "RS" else "q-card"
        return (
            f'<div class="{cls}"><div class="q-head"><span class="q-num">{num}</span>{tag_html}</div>'
            f'<div class="q-body"><p>{body.strip()}</p></div>{meta}</div>'
        )
    return re.sub(r"<p><strong>((?:Q|R|S)\d+\.?)(.*?)</strong>(.*?)</p>", sub, section_html, flags=re.DOTALL)


def label_answers(section_html):
    return re.sub(
        r"<p><strong>((?:A\d+|Solution [RS]\d+))\.</strong>\s*",
        lambda m: f'<p class="ans"><span class="a-label">{m.group(1).replace("Solution ", "")}</span> ',
        section_html,
    )


def enhance(body_html, chid):
    # Headings get chapter-scoped ids (every chapter shares section names) and
    # lose the math-placeholder fragments the slugger picked up.
    body_html = re.sub(r"-?xqztok[a-z]+\d+zqx", "", body_html)
    body_html = re.sub(r'<(h[1-4]) id="([^"]+)"', lambda m: f'<{m.group(1)} id="{chid}-{m.group(2).strip("-")}"', body_html)
    body_html = body_html.replace("<hr />\n", "")

    # Workflow figures: take the bold "A — title" paragraph above each one as
    # its caption and anchor, then link "See Diagram B" mentions to it.
    def caption(m):
        letter, title, fig = m.group(1), m.group(2), m.group(3)
        title = re.sub(r"^&quot;(.*)&quot;$", r"\1", title.strip())
        fid = f"{chid}-diagram-{letter.lower()}"
        plain = re.sub(r"<[^>]+>", "", title).replace('"', "&quot;")
        return (fig.replace('<figure class="flow">',
                            f'<figure class="flow" id="{fid}" role="group" aria-label="Diagram {letter}: {plain}">'
                            f'<figcaption><span class="flow-letter">{letter}</span><span>{title}</span></figcaption>', 1))
    body_html = re.sub(r'<p><strong>([A-Z]) — (.*?)</strong></p>\s*<p>(<figure class="flow">.*?</figure>)</p>',
                       caption, body_html, flags=re.DOTALL)
    body_html = re.sub(r"<p>(<figure class=\"flow\".*?</figure>)</p>", r"\1", body_html, flags=re.DOTALL)
    body_html = re.sub(r"See Diagram ([A-Z])",
                       lambda m: f'See <a href="#{chid}-diagram-{m.group(1).lower()}">Diagram {m.group(1)}</a>', body_html)

    # Callouts
    body_html = body_html.replace("<blockquote>", '<aside class="callout callout--key">').replace("</blockquote>", "</aside>")
    body_html = re.sub(
        r"<p><strong>(%s)" % "|".join(re.escape(x) for x in CALLOUT_LEADS),
        r'<p class="callout callout--key"><strong>\1',
        body_html,
    )
    body_html = body_html.replace("<p><strong>In plain words:</strong>", '<p class="callout callout--plain"><strong>In plain words:</strong>')
    body_html = re.sub(r"<p><strong>(Mini example[^<]*)</strong>", r'<p class="mini"><strong>\1</strong>', body_html)
    body_html = re.sub(r"<p><strong>(The big picture[^<]*)</strong>", r'<p class="lede"><strong>\1</strong>', body_html)
    body_html = re.sub(r"<p><em>\((Style note|Shortcut worth knowing|The curve's)", r'<p class="note"><em>(\1', body_html)
    body_html = re.sub(r"<p><strong>Workflow:</strong>", '<p class="workflow-tag"><strong>Workflow:</strong>', body_html)
    body_html = body_html.replace(
        "<summary>Click to reveal full worked solutions</summary>",
        '<summary><span class="sum-closed">Show worked solutions</span><span class="sum-open">Hide worked solutions</span></summary>',
    )

    parts = re.split(r"(?=<h2 id=)", body_html)
    out = [parts[0]] if parts[0].strip() else []
    subheads = []
    counts = {"examples": 0, "practice": 0, "exam": 0}
    for part in parts[1:]:
        m = re.match(r'<h2 id="([^"]+)">(.*?)</h2>(.*)', part, flags=re.DOTALL)
        sid, htext, rest = m.group(1), m.group(2), m.group(3)
        kind, label = classify(re.sub(r"<[^>]+>", "", htext))
        if kind == "other" and chid == FILE_TO_ID[CHAPTERS[0][0]]:
            kind = "technique"  # the exam-technique page: every list renders as tip cards
        if kind in ("concepts", "examples"):
            rest = cardify_h3(rest)
            counts["examples"] += rest.count('class="card card--example"')
        if kind in ("practice", "verified"):
            rest = questionify(rest)
            counts["practice" if kind == "practice" else "exam"] += len(re.findall(r'<span class="q-num">', rest))
        if kind in ("answers", "verified"):
            rest = label_answers(rest)
        subheads.append((sid, label, kind))
        out.append(
            f'<section class="blk blk--{kind}" id="{sid}" aria-labelledby="{sid}-h">'
            f'<h2 id="{sid}-h">{htext}</h2>{rest}</section>\n'
        )
    return "".join(out), subheads, counts


def main():
    chapters_out = []
    for fname, code, title in CHAPTERS:
        body_html, subheads, counts = convert_file(fname, code, title)
        chapters_out.append({
            "id": FILE_TO_ID[fname],
            "code": code,
            "title": title,
            "html": body_html,
            "subheads": subheads,
            "counts": counts,
        })
        print(f"converted {fname}: {len(body_html)} chars html, {len(subheads)} subheads")
    print(f"workflow diagrams: {FLOW_STATS['converted']} drawn as HTML flows, {FLOW_STATS['fallback']} left as Mermaid")

    BUILD_DIR.mkdir(exist_ok=True)
    out_path = BUILD_DIR / "chapters.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(chapters_out, f)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
