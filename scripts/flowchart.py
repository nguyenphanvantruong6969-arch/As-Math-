"""Redraw the chapter files' ```mermaid flowcharts as HTML decision flows.

The Markdown keeps its Mermaid (it renders on GitHub). On the study pages each
flowchart becomes a vertical flow that reads top to bottom: a start pill,
numbered steps, a decision box marked with a diamond, then one card per answer
led by its condition. Text wraps at full size instead of shrinking to fit a
wide Mermaid fan-out, and no Mermaid library is needed.

Shared by convert_to_html.py (Pure Mathematics 1) and
convert_mechanics_html.py (Mechanics).
"""
import html
import re

FLOW_STATS = {"converted": 0, "failed": []}

# a node reference: id, then optional [text] (step) or {text} (decision), quoted or not
_NODE = r'([A-Za-z0-9_]+)(?:\[\s*"?(.*?)"?\s*\]|\{\s*"?(.*?)"?\s*\})?'
# an edge: A --> B, A -->|label| B, A -- label --> B
_EDGE = re.compile(
    r"^" + _NODE + r'\s*(?:--\s+"?([^>]*?)"?\s+-->|-->\s*(?:\|\s*"?(.*?)"?\s*\|)?)\s*' + _NODE + r"$"
)


def parse_flowchart(src):
    lines = [l.strip() for l in src.strip().splitlines()]
    if not lines or not re.match(r"flowchart (TD|TB|LR)$", lines[0]):
        raise ValueError(f"not a flowchart: {lines[:1]}")
    nodes, edges = {}, []

    def node(ident, square, curly):
        nodes.setdefault(ident, {"text": ident, "decision": False})
        if square is not None:
            nodes[ident] = {"text": square, "decision": False}
        if curly is not None:
            nodes[ident] = {"text": curly, "decision": True}
        return ident

    for line in lines[1:]:
        if not line:
            continue
        m = _EDGE.match(line)
        if not m:
            raise ValueError(f"unparsed line: {line}")
        a = node(m.group(1), m.group(2), m.group(3))
        b = node(m.group(6), m.group(7), m.group(8))
        edges.append((a, b, m.group(4) or m.group(5)))
    return nodes, edges


# ASCII shorthand in node text -> typeset symbols
_PRETTY = [
    (r"\bsqrt (\w)\^2\s*\+\s*(\w)\^2", r"√(\1² + \2²)"),
    (r"(\w)\^2", r"\1²"),
    (r"\bmu\b", "μ"),
    (r"\btheta\b", "θ"),
    (r"&lt;=", "≤"),
    (r"&gt;=", "≥"),
    (r"\bF_(net|max)\b", r"F<sub>\1</sub>"),
    (r" x (?=[a-z]\b)", " × "),
    (r" - ", " − "),
]


def pretty(text):
    out = html.escape(text, quote=False)
    for pat, rep in _PRETTY:
        out = re.sub(pat, rep, out)
    return out


def render_ladder(nodes, edges):
    """A chart with no start node: a chain whose neighbours point both ways
    (s -> v -> a by differentiating, back by integrating). Drawn as a row of
    nodes with the forward operation above each gap and the reverse below."""
    fwd = {}
    for a, b, label in edges:
        fwd.setdefault(a, {})[b] = label
    order = list(nodes)
    for x, y in zip(order, order[1:]):
        if y not in fwd.get(x, {}) or x not in fwd.get(y, {}):
            raise ValueError("cycle that is not a two-way chain")
    if len(edges) != 2 * (len(order) - 1):
        raise ValueError("cycle that is not a two-way chain")
    parts = []
    for i, n in enumerate(order):
        parts.append(f'<div class="df-node df-rung"><div class="df-t">{pretty(nodes[n]["text"])}</div></div>')
        if i + 1 < len(order):
            m = order[i + 1]
            parts.append(
                '<div class="df-link">'
                f'<span class="df-op df-op--fwd"><span class="df-arr" aria-hidden="true">→</span>{pretty(fwd[n][m])}</span>'
                f'<span class="df-op df-op--back"><span class="df-arr" aria-hidden="true">←</span>{pretty(fwd[m][n])}</span>'
                "</div>")
    return '<div class="df-ladder">' + "".join(parts) + "</div>"


def render_flow(src):
    """Return the flow's HTML; raise ValueError if the chart can't be drawn faithfully
    (every node exactly once, every edge either drawn or shown as 'continue below')."""
    nodes, edges = parse_flowchart(src)
    out = {}
    for a, b, label in edges:
        out.setdefault(a, []).append((b, label))
    targets = {b for _, b, _ in edges}
    roots = [n for n in nodes if n not in targets]
    if not roots:
        FLOW_STATS["converted"] += 1
        return f'<figure class="dflow"><div class="df-body">{render_ladder(nodes, edges)}</div></figure>'
    drawn = set()

    def reach(start, stop):
        order, queue = [], [start]
        while queue:
            n = queue.pop(0)
            if n in order or n == stop:
                continue
            order.append(n)
            queue.extend(b for b, _ in out.get(n, []))
        return order

    def first_common(reaches):
        return next((x for x in reaches[0] if all(x in r for r in reaches[1:])), None)

    def branch(b, label, stop):
        chip = f'<span class="df-chip">{pretty(label)}</span>' if label else ""
        return f'<div class="df-branch">{chip}{chain(b, stop, False)}</div>'

    def fan(succ, stop):
        """Branches out of one node. Returns (html, node to continue from)."""
        reaches = [reach(b, stop) for b, _ in succ]
        merge = first_common(reaches) if len(succ) > 1 else None
        if merge is not None:
            cards = [branch(b, label, merge) for b, label in succ]
            return f'<div class="df-branches" data-n="{len(cards)}">' + "".join(cards) + "</div>", merge
        # no shared continuation: group the branches that join each other
        groups = []
        for i, r in enumerate(reaches):
            hit = [g for g in groups if any(set(r) & set(reaches[j]) for j in g)]
            for g in hit:
                groups.remove(g)
            groups.append(sorted(sum(hit, []) + [i]))
        cols = []
        for g in groups:
            if len(g) == 1:
                b, label = succ[g[0]]
                cols.append(branch(b, label, stop))
                continue
            join = first_common([reaches[j] for j in g])
            if join is None:
                raise ValueError("branches meet without a common node")
            inner = "".join(branch(succ[j][0], succ[j][1], join) for j in g)
            cols.append(
                '<div class="df-branch df-group">'
                f'<div class="df-branches" data-n="{len(g)}">{inner}</div>'
                f'<div class="df-join">{chain(join, stop, False)}</div></div>')
        return f'<div class="df-branches" data-n="{len(cols)}">' + "".join(cols) + "</div>", stop

    def chain(n, stop, top):
        parts, count, after_fan = [], 0, False
        while n is not None and n != stop:
            after_fan = False
            if n in drawn:
                raise ValueError(f"node {n} reached twice (cycle or unmerged join)")
            drawn.add(n)
            succ = out.get(n, [])
            text = pretty(nodes[n]["text"])
            if nodes[n]["decision"]:
                parts.append(
                    '<div class="df-node df-decision"><span class="df-mark" aria-hidden="true"></span>'
                    f'<div class="df-t">{text}</div></div>')
            elif top and not parts:
                parts.append(f'<div class="df-node df-start"><div class="df-t">{text}</div></div>')
            elif top:
                count += 1
                parts.append(f'<div class="df-node df-step"><span class="df-n">{count}</span><div class="df-t">{text}</div></div>')
            else:
                end = " df-end" if not succ else ""
                parts.append(f'<div class="df-node df-out{end}"><div class="df-t">{text}</div></div>')
            if nodes[n]["decision"] or len(succ) > 1:
                html_, n = fan(succ, stop)
                parts.append(html_)
                after_fan = True  # its branches already say where each one goes
                continue
            n = succ[0][0] if succ else None
        if n is not None and n == stop and not top and not after_fan:
            parts.append('<div class="df-cont">Continue below</div>')
        return "".join(parts)

    tracks = [chain(r, None, True) for r in roots]
    if drawn != set(nodes):
        raise ValueError(f"nodes left undrawn: {sorted(set(nodes) - drawn)}")
    if len(tracks) == 1:
        body = f'<div class="df-body">{tracks[0]}</div>'
    else:
        body = '<div class="df-tracks">' + "".join(
            f'<div class="df-body df-track"><span class="df-case">Case {i}</span>{t}</div>'
            for i, t in enumerate(tracks, 1)) + "</div>"
    FLOW_STATS["converted"] += 1
    return f'<figure class="dflow">{body}</figure>'


def safe_render(src):
    """Render, recording failures; the converter refuses to write a page with any."""
    try:
        return render_flow(src)
    except ValueError as e:
        FLOW_STATS["failed"].append(f"{e}\n{src}")
        return f'<pre class="mermaid">{html.escape(src, quote=False)}</pre>'


def caption_flows(body_html, chid, plain_bold=False):
    """Use the bold 'A — title' paragraph above each flow as its caption and
    anchor, then link 'See Diagram B' mentions to it."""
    def caption(m):
        letter, title, fig = m.group(1), m.group(2), m.group(3)
        title = re.sub(r"^&quot;(.*)&quot;$", r"\1", title.strip())
        fid = f"{chid}-diagram-{letter.lower()}"
        plain = re.sub(r"<[^>]+>", "", title).replace('"', "&quot;")
        return fig.replace(
            '<figure class="dflow">',
            f'<figure class="dflow" id="{fid}" role="group" aria-label="Diagram {letter}: {plain}">'
            f'<figcaption><span class="df-letter">{letter}</span><span>{title}</span></figcaption>', 1)
    body_html = re.sub(r'<p><strong>([A-Z]) — (.*?)</strong></p>\s*<p>(<figure class="dflow">.*?</figure>)</p>',
                       caption, body_html, flags=re.DOTALL)
    body_html = re.sub(r'<p>(<figure class="dflow".*?</figure>)</p>', r"\1", body_html, flags=re.DOTALL)
    body_html = re.sub(r"See Diagram ([A-Z])",
                       lambda m: f'See <a href="#{chid}-diagram-{m.group(1).lower()}">Diagram {m.group(1)}</a>', body_html)
    return body_html


def report():
    print(f"workflow diagrams: {FLOW_STATS['converted']} drawn as HTML flows, {len(FLOW_STATS['failed'])} failed")
    if FLOW_STATS["failed"]:
        raise SystemExit("could not draw these flowcharts:\n\n" + "\n\n".join(FLOW_STATS["failed"]))
