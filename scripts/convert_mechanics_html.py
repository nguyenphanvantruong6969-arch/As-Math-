#!/usr/bin/env python3
"""Convert the 9 Mechanics (Paper 4) markdown chapter files into HTML fragments
for assembly into a single-page study artifact. Protects LaTeX math and
mermaid diagrams from the markdown processor, rewrites cross-file links
into in-page anchors, and returns each file's TOC (h1/h2) for sidebar nav.

Requires: pip install markdown-it-py mdit-py-plugins
Run this, then assemble_mechanics_html.py, from anywhere -- paths are resolved
relative to this script's location in the repo.

Usage:
    python3 scripts/convert_mechanics_html.py
    python3 scripts/assemble_mechanics_html.py
    # -> writes html/mechanics-paper-4.html
"""
import re
import html
import json
from pathlib import Path
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

import flowchart
from inline_fractions import flatten_inline_fractions

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "Mechanics-Paper-4"
BUILD_DIR = Path(__file__).resolve().parent / "_build" / "mechanics"

CHAPTERS = [
    ("01-Velocity-and-Acceleration.md", "M1", "Velocity and acceleration"),
    ("02-Force-and-Motion-in-One-Dimension.md", "M2", "Force and motion in one dimension"),
    ("03-Forces-in-Two-Dimensions.md", "M3", "Forces in two dimensions"),
    ("04-Friction.md", "M4", "Friction"),
    ("05-Connected-Particles.md", "M5", "Connected particles"),
    ("06-General-Motion-in-a-Straight-Line.md", "M6", "General motion in a straight line"),
    ("07-Momentum.md", "M7", "Momentum"),
    ("08-Work-and-Energy.md", "M8", "Work and energy"),
    ("09-The-Work-Energy-Principle-and-Power.md", "M9", "The work–energy principle and power"),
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
        # keep a full stop / comma / colon glued to the formula it follows, so a
        # long formula never leaves its punctuation alone on the next line
        return stash("INL", m.group(1) + ("\x00" + m.group(2) if m.group(2) else ""))
    text = re.sub(r"\$(.+?)\$([.,;:](?![0-9]))?", inline_sub, text)

    return text, store


BREAK_OPS = (r"\implies", r"\Rightarrow", r"\iff", "=")


def top_level_relations(tex):
    r"""Positions of implies/equals signs that sit outside any {...} group or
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
    r"""MathJax never line-breaks inside one inline formula, so a long chain like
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
    r"""Long one-line derivations (a = b = c, or p \implies q \implies r) become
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


def restore_math_and_mermaid(html_text, store):
    for key, content in store.items():
        if key not in html_text:
            continue
        if "TOKMERM" in key:
            replacement = flowchart.safe_render(content)
        elif "TOKDISP" in key:
            replacement = "$$" + html.escape(align_display_math(content), quote=False) + "$$"
        else:  # INL
            content, _, punct = content.partition("\x00")
            pieces = ["$" + html.escape(piece, quote=False) + "$" for piece in split_inline_math(flatten_inline_fractions(content))]
            if punct:
                pieces[-1] = f'<span class="nobr">{pieces[-1]}{punct}</span>'
            replacement = " ".join(pieces)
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
    ("Chapter sections", "syllabus", "Sections"),
    ("Syllabus objectives", "syllabus", "Objectives"),
    ("Checklist of learning", "checklist", "Checklist"),
    ("Question-type workflows", "types", "Question types"),
    ("Sample questions", "samples", "Sample questions"),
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


# ---------- workflow step kinds ----------
# Every workflow step is tagged Set up / Work / Check from its opening words, so the
# diagram shows the shape of a method; decision steps also get a diamond marker.
STEP_SETUP = ("draw", "sketch", "choose", "pick", "decide", "list", "split into", "treat", "use the string length",
              "take up as positive", "start with", "a particle launched", "for several", "if the forces change",
              "for two balls", "take the collisions", "write both unknown", "write each position", "give each",
              "call the speed", "if two situations")
STEP_CHECK = ("check", "give the answer", "answer", "say whether", "reject", "state", "if needed", "a negative",
              "if asked", "to criticise", "write the answer", "no further", "solve. check", "solve. keep")
STEP_DECIDE = ("if ", "at maximum", "at the highest", "where only", "for the maximum", "side by side", "same height",
               "case 1", "case 2", "joining", "splitting", "with no resistance", "at the still")
STEP_OVERRIDE = {
    "cross out the one": "setup", "if asked, the acceleration": "work", "point friction against": "setup",
    "if asked for the total contact": "work", "treat the particles as one system": "work",
    "treat both bodies as one system": "work", "the tension is the same all along": "setup",
    "write every velocity with its sign": "setup", "joining:": "setup", "splitting:": "setup",
    "for two balls, write": "work", "no further collisions means": "work", "if two situations are given": "work",
}
KIND_LABEL = {"setup": "Set up", "work": "Work", "check": "Check"}
KIND_ICON = {"setup": "\u270e", "work": "=", "check": "\u2713"}


def step_kind(step):
    s = re.sub(r"<[^>]+>|\$", "", step).strip().lower()
    k = "setup" if s.startswith(STEP_SETUP) else "check" if s.startswith(STEP_CHECK) else "work"
    for prefix, forced in STEP_OVERRIDE.items():
        if s.startswith(prefix):
            k = forced
    return k, s.startswith(STEP_DECIDE)


# per-chapter type summaries collected by typify() for the course-wide overview chart
TYPE_SUMMARY = []


def typify(section_html, chid):
    """Turn the '### Type X — title' blocks into (1) a bar chart of how many
    sample questions each type covers and (2) one flow diagram per type.
    Returns the new html and a map {question number: (letter, title, anchor)}."""
    parts = re.split(r"(?=<h3 id=)", section_html)
    intro, types = parts[0], []
    for part in parts[1:]:
        m = re.match(r'<h3 id="[^"]+">Type ([A-Z])\s+—\s+(.*?)</h3>(.*)', part, flags=re.DOTALL)
        body = m.group(3)
        qs = [int(q) for q in re.findall(r"Q(\d+)", re.search(r"<strong>Seen in:</strong>(.*?)</p>", body).group(1))]
        spot = re.search(r"<strong>Spot it:</strong>\s*(.*?)</p>", body, flags=re.DOTALL).group(1)
        steps = re.findall(r"<li>(.*?)</li>", re.search(r"<ol>(.*?)</ol>", body, flags=re.DOTALL).group(1), flags=re.DOTALL)
        trap = re.search(r"<strong>Trap:</strong>\s*(.*?)</p>", body, flags=re.DOTALL).group(1)
        types.append({"L": m.group(1), "title": m.group(2), "qs": qs, "spot": spot, "steps": steps,
                      "trap": trap, "id": f"{chid}-type-{m.group(1).lower()}"})
    total = sum(len(x["qs"]) for x in types)
    peak = max(len(x["qs"]) for x in types)
    plain = lambda s: re.sub(r"<[^>]+>|\$|\\", "", s)
    qmap = {q: (x["L"], plain(x["title"]), x["id"]) for x in types for q in x["qs"]}

    # chart: one series, sorted by count, value at the bar tip, hover/focus tooltip
    rows = []
    for x in sorted(types, key=lambda x: (-len(x["qs"]), x["L"])):
        n = len(x["qs"])
        qlist = ", ".join(f"Q{q}" for q in x["qs"])
        tip = f"Type {x['L']}: {plain(x['title'])} · {n} of {total} questions · {qlist}"
        rows.append(
            f'<a class="tc-row" href="#{x["id"]}" data-tip="{html.escape(tip)}">'
            f'<span class="tc-label"><b>{x["L"]}</b> {x["title"]}</span>'
            f'<span class="tc-track"><span class="tc-bar" style="--w:{n / peak:.3f}"></span>'
            f'<span class="tc-val">{n}</span></span></a>'
        )
    table = "".join(
        f'<tr><td>Type {x["L"]}</td><td>{x["title"]}</td><td class="num">{len(x["qs"])}</td>'
        f'<td>{", ".join(f"Q{q}" for q in x["qs"])}</td></tr>' for x in types
    )
    chart = (
        '<figure class="type-chart">'
        f'<figcaption><span class="tc-title">Sample questions per type</span>'
        f'<span class="tc-sub">{total} questions · {len(types)} types · select a bar to jump to its workflow</span></figcaption>'
        f'<div class="tc-rows">{"".join(rows)}</div>'
        '<details class="tc-table"><summary><span class="sum-closed">Show as table</span>'
        '<span class="sum-open">Hide table</span></summary>'
        '<table><thead><tr><th>Type</th><th>Name</th><th>Questions</th><th>Question numbers</th></tr></thead>'
        f'<tbody>{table}</tbody></table></details></figure>'
    )

    # finder: cue in plain words -> type, so a student can name the type of the question in front of them
    finder = "".join(
        f'<tr><td>{x["spot"]}</td><td><a class="chip chip--type" href="#{x["id"]}">Type {x["L"]} · {x["title"]}</a></td></tr>'
        for x in types
    )
    finder = (
        '<div class="finder"><p class="finder-title">Which type is this question?</p>'
        '<table><thead><tr><th>If the question…</th><th>…it is</th></tr></thead>'
        f'<tbody>{finder}</tbody></table></div>'
    )
    legend = (
        '<div class="kind-legend" aria-label="Step kinds">'
        + "".join(f'<span class="kl k-{k}"><i class="kl-sw"></i>{KIND_ICON[k]} {KIND_LABEL[k]}</span>' for k in KIND_LABEL)
        + '<span class="kl kl-dec"><i class="kl-dia"></i>Decision point</span></div>'
    )
    cards = []
    for x in types:
        tagged = [step_kind(s) for s in x["steps"]]
        n = len(tagged)
        nodes = "".join(
            f'<li class="flow-step k-{k}{" is-dec" if d else ""}" tabindex="0" '
            f'data-tip="Step {i} of {n} · {KIND_LABEL[k]}{" · decision point" if d else ""}">'
            f'<span class="flow-head"><span class="flow-n">{i}</span>'
            f'<span class="flow-kind">{KIND_ICON[k]} {KIND_LABEL[k]}</span></span>'
            f'<span class="flow-t">{s}</span></li>'
            for i, (s, (k, d)) in enumerate(zip(x["steps"], tagged), 1)
        )
        tally = {k: sum(1 for kk, _ in tagged if kk == k) for k in KIND_LABEL}
        segs = "".join(f'<span class="ms-seg k-{k}" style="flex:{c}"></span>' for k, c in tally.items() if c)
        words = " · ".join(f"{c} {KIND_LABEL[k].lower()}" for k, c in tally.items() if c)
        strip = (f'<div class="mstrip" role="img" aria-label="{n} steps: {words}">'
                 f'<span class="ms-bar">{segs}</span><span class="ms-txt">{n} steps · {words}</span></div>')
        seen = "".join(f'<a class="chip chip--q" href="#{chid}-sq{q}">Q{q}</a>' for q in x["qs"])
        cards.append(
            f'<article class="type-card" id="{x["id"]}">'
            f'<header class="type-head"><span class="badge badge--type">Type {x["L"]}</span>'
            f'<h3>{x["title"]}</h3><span class="type-count">{len(x["qs"])} of {total}</span></header>'
            f'{strip}'
            f'<p class="type-spot"><span class="type-k">Spot it</span> {x["spot"]}</p>'
            f'<ol class="flow">{nodes}</ol>'
            f'<p class="type-trap"><span class="type-k">Trap</span> {x["trap"]}</p>'
            f'<p class="type-seen"><span class="type-k">Practise with</span> {seen}</p>'
            '</article>\n'
        )
        TYPE_SUMMARY.append({"chid": chid, "L": x["L"], "title": x["title"], "plain": plain(x["title"]),
                             "id": x["id"], "qs": x["qs"]})
    return intro + finder + chart + legend + "".join(cards), qmap


def samplify(section_html, chid="", qmap=None):
    """Turn each '### Sample Qn — title' block into a question card whose
    'Workflow' list is boxed and whose worked solution stays collapsed."""
    parts = re.split(r"(?=<h3 id=)", section_html)
    out = [parts[0]]
    for part in parts[1:]:
        m = re.match(r'<h3 id="([^"]+)">Sample (Q\d+)\s+—\s+(.*?)</h3>(.*)', part, flags=re.DOTALL)
        if not m:
            out.append(part)
            continue
        sid, num, title, body = m.groups()
        qn = int(num[1:])
        cite = re.search(r"\((9709/[^)]*)\)", title)
        tags = re.findall(r"<em>\(([^)]*)\)</em>", title)
        title = re.sub(r"\s*<em>\([^)]*\)</em>", "", title)
        title = re.sub(r"\s*\(9709/[^)]*\)", "", title)
        chips = "".join(f'<span class="chip chip--{x.split()[0].lower().strip(",")}">{x}</span>'
                        for tag in tags for x in (y.strip() for y in tag.split(",")))
        if cite:
            chips += f'<span class="chip chip--paper">{cite.group(1)}</span>'
        if qmap and qn in qmap:
            L, tname, tid = qmap[qn]
            chips += f'<a class="chip chip--type" href="#{tid}" title="{html.escape(tname)}">Type {L} · workflow</a>'
        body = re.sub(
            r"<p><strong>Workflow</strong>(.*?)</p>\n(<ol>.*?</ol>)?",
            lambda w: ('<div class="wf"><p class="wf-label">Workflow</p>'
                       + (f"<p>{w.group(1).lstrip(' —')}</p>" if w.group(1).strip() else "")
                       + (w.group(2) or "") + "</div>"),
            body, count=1, flags=re.DOTALL)
        body = re.sub(
            r"<summary>(Worked solution|Answers)</summary>",
            lambda s: (f'<summary><span class="sum-closed">Show {s.group(1).lower()}</span>'
                       f'<span class="sum-open">Hide {s.group(1).lower()}</span></summary>'),
            body)
        out.append(
            f'<article class="card card--sample" id="{sid}">'
            f'<header class="card-head"><div class="sq-meta"><span class="badge badge--sample" id="{chid}-sq{qn}">{num}</span>{chips}</div>'
            f'<h3>{title}</h3></header><div class="card-body">{body}</div></article>\n'
        )
    return "".join(out)


def enhance(body_html, chid):
    # Headings get chapter-scoped ids (every chapter shares section names) and
    # lose the math-placeholder fragments the slugger picked up.
    body_html = re.sub(r"-?xqztok[a-z]+\d+zqx", "", body_html)
    body_html = re.sub(r'<(h[1-4]) id="([^"]+)"', lambda m: f'<{m.group(1)} id="{chid}-{m.group(2).strip("-")}"', body_html)
    body_html = body_html.replace("<hr />\n", "")
    body_html = flowchart.caption_flows(body_html, chid)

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
    counts = {"examples": 0, "practice": 0, "samples": 0, "types": 0}
    qmap = {}
    for part in parts[1:]:
        m = re.match(r'<h2 id="([^"]+)">(.*?)</h2>(.*)', part, flags=re.DOTALL)
        sid, htext, rest = m.group(1), m.group(2), m.group(3)
        kind, label = classify(re.sub(r"<[^>]+>", "", htext))
        if kind in ("concepts", "examples"):
            rest = cardify_h3(rest)
            counts["examples"] += rest.count('class="card card--example"')
        if kind in ("practice", "verified"):
            rest = questionify(rest)
            counts["practice" if kind == "practice" else "exam"] += len(re.findall(r'<span class="q-num">', rest))
        if kind == "types":
            rest, qmap = typify(rest, chid)
            counts["types"] = rest.count('class="type-card"')
        if kind == "samples":
            rest = samplify(rest, chid, qmap)
            counts["samples"] += rest.count('class="card card--sample"')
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
        TYPE_SUMMARY.clear()
        body_html, subheads, counts = convert_file(fname, code, title)
        chapters_out.append({
            "id": FILE_TO_ID[fname],
            "code": code,
            "title": title,
            "html": body_html,
            "subheads": subheads,
            "counts": counts,
            "types": list(TYPE_SUMMARY),
        })
        print(f"converted {fname}: {len(body_html)} chars html, {len(subheads)} subheads")

    flowchart.report()
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    out_path = BUILD_DIR / "chapters.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(chapters_out, f)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
