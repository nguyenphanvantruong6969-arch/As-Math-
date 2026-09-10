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


def restore_math_and_mermaid(html_text, store):
    for key, content in store.items():
        if key not in html_text:
            continue
        if "TOKMERM" in key:
            replacement = f'<pre class="mermaid">{html.escape(content, quote=False)}</pre>'
        elif "TOKDISP" in key:
            replacement = "$$" + html.escape(content, quote=False) + "$$"
        else:  # INL
            replacement = "$" + html.escape(content, quote=False) + "$"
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
    raw = re.sub(r"^\*\*Paper:\*\*.*\n", "", raw, count=1)

    raw = rewrite_links(raw)
    protected, store = protect_math_and_mermaid(raw)

    md = MarkdownIt("commonmark").enable("table")
    md.use(anchors_plugin, min_level=1, max_level=4, permalink=False)
    body_html = md.render(protected)
    body_html = restore_math_and_mermaid(body_html, store)

    # Collect h2 sub-headings (with the ids toc extension assigned) for the
    # per-chapter mini table of contents.
    subheads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body_html)
    # strip any residual tags inside heading text (shouldn't be any, but safe)
    subheads = [(sid, re.sub(r"<[^>]+>", "", txt)) for sid, txt in subheads]

    return body_html, subheads


def main():
    chapters_out = []
    for fname, code, title in CHAPTERS:
        body_html, subheads = convert_file(fname, code, title)
        chapters_out.append({
            "id": FILE_TO_ID[fname],
            "code": code,
            "title": title,
            "html": body_html,
            "subheads": subheads,
        })
        print(f"converted {fname}: {len(body_html)} chars html, {len(subheads)} subheads")

    BUILD_DIR.mkdir(exist_ok=True)
    out_path = BUILD_DIR / "chapters.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(chapters_out, f)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
