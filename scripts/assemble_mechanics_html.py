#!/usr/bin/env python3
"""Assemble chapters.json (from convert_to_html.py) into the final
single-page HTML artifact at html/mechanics-paper-4.html."""
import json
from html import escape as html_escape
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = Path(__file__).resolve().parent / "_build"

with open(BUILD_DIR / "chapters.json", encoding="utf-8") as f:
    chapters = json.load(f)

# ---------- sidebar nav (chapter + its sections) ----------
nav_items = []
for ch in chapters:
    subs = "".join(
        f'<li><a href="#{sid}" class="sublink" data-sub="{sid}">{label}</a></li>'
        for sid, label, _kind in ch["subheads"]
    )
    nav_items.append(
        f'<li class="navitem" data-chapter="{ch["id"]}">'
        f'<a href="#{ch["id"]}" class="navlink" data-target="{ch["id"]}">'
        f'<span class="navcode">{ch["code"]}</span><span class="navtitle">{ch["title"]}</span></a>'
        f'<ul class="subnav">{subs}</ul></li>'
    )
nav_html = "\n".join(nav_items)


def stats_line(c):
    n = c["counts"]
    if not any(n.values()):
        return "<span>Rules and habits that apply to every question on the paper</span>"
    return (
        f'<span><b>{n["examples"]}</b> worked examples</span>'
        f'<span><b>{n["practice"]}</b> practice questions</span>'
        f'<span><b>{n["samples"]}</b> sample questions</span>'
        f'<span><b>{n["types"]}</b> question types</span>'
    )


# ---------- chapter overview cards in the intro ----------
overview = "\n".join(
    f'<a class="ov-card" href="#{c["id"]}"><span class="ov-code">{c["code"]}</span>'
    f'<span class="ov-title">{c["title"]}</span>'
    + (f'<span class="ov-stats">{c["counts"]["examples"]} examples &middot; '
       f'{c["counts"]["samples"]} questions &middot; {c["counts"]["types"]} types</span></a>'
       if any(c["counts"].values()) else '<span class="ov-stats">Start here before the exam</span></a>')
    for c in chapters
)

def eyebrow(c):
    return "Before the exam" if not any(c["counts"].values()) else f"Chapter {c['code'][1:]}"


# ---------- main content sections ----------
sections = []
for i, ch in enumerate(chapters):
    toc = "".join(
        f'<li><a href="#{sid}" class="toc-{kind}">{label}</a></li>' for sid, label, kind in ch["subheads"]
    )
    prev_link = (
        f'<a class="pn pn--prev" href="#{chapters[i-1]["id"]}"><span>Previous</span>'
        f'<b>{chapters[i-1]["code"]} {chapters[i-1]["title"]}</b></a>'
        if i > 0 else '<span></span>'
    )
    next_link = (
        f'<a class="pn pn--next" href="#{chapters[i+1]["id"]}"><span>Next</span>'
        f'<b>{chapters[i+1]["code"]} {chapters[i+1]["title"]}</b></a>'
        if i + 1 < len(chapters) else '<span></span>'
    )
    sections.append(f"""
<section class="chapter" id="{ch['id']}">
  <header class="chapter-head">
    <p class="eyebrow">{eyebrow(ch)} &middot; Mechanics</p>
    <h1>{ch['title']}</h1>
    <p class="chapter-stats">{stats_line(ch)}</p>
    <nav class="chapter-toc" aria-label="{ch['title']} sections">
      <p class="toc-label">In this chapter</p>
      <ol>{toc}</ol>
    </nav>
  </header>
  <div class="chapter-body">
    {ch['html']}
  </div>
  <nav class="prevnext" aria-label="Chapter navigation">{prev_link}{next_link}</nav>
</section>
""")
sections_html = "\n".join(sections)

total_q = sum(c["counts"]["samples"] for c in chapters)
total_t = sum(c["counts"]["types"] for c in chapters)

all_types = [dict(x, code=c["code"]) for c in chapters for x in c["types"]]
ranked = sorted(all_types, key=lambda x: -len(x["qs"]))
top = ranked[:10]
peak_all = len(top[0]["qs"])
ov_rows = "".join(
    f'<a class="tc-row" href="#{x["id"]}" data-tip="{x["code"]} Type {x["L"]}: {html_escape(x["plain"])} · '
    f'{len(x["qs"])} sample questions · {", ".join("Q%d" % q for q in x["qs"])}">'
    f'<span class="tc-label"><b>{x["code"]}</b> {x["title"]}</span>'
    f'<span class="tc-track"><span class="tc-bar" style="--w:{len(x["qs"]) / peak_all:.3f}"></span>'
    f'<span class="tc-val">{len(x["qs"])}</span></span></a>'
    for x in top
)
ov_table = "".join(
    f'<tr><td>{x["code"]}</td><td>Type {x["L"]}</td><td>{x["title"]}</td><td class="num">{len(x["qs"])}</td></tr>'
    for x in ranked
)
overview_chart = (
    '<figure class="type-chart type-chart--course">'
    '<figcaption><span class="tc-title">Most common question types across the course</span>'
    f'<span class="tc-sub">Top 10 of {len(ranked)} types by number of sample questions · select a bar to open its workflow</span></figcaption>'
    f'<div class="tc-rows">{ov_rows}</div>'
    '<details class="tc-table"><summary><span class="sum-closed">Show all ' + str(len(ranked)) + ' types as a table</span>'
    '<span class="sum-open">Hide table</span></summary>'
    '<table><thead><tr><th>Chapter</th><th>Type</th><th>Name</th><th>Questions</th></tr></thead>'
    f'<tbody>{ov_table}</tbody></table></details></figure>'
)
total_p = sum(c["counts"]["practice"] for c in chapters)
total_ex = sum(c["counts"]["examples"] for c in chapters)

TEMPLATE = r"""<title>9709 Mechanics Workbook</title>
<meta name="description" content="Cambridge 9709 Mechanics (Paper 4) study reference: all nine coursebook chapters with checklists, workflows and every end-of-chapter sample question solved.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,500;0,600;0,700;1,500&family=Source+Sans+3:ital,wght@0,400;0,500;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --paper:#faf7ef;
  --surface:#f2ede0;
  --surface-2:#fffdf8;
  --ink:#20242b;
  --ink-soft:#5c5646;
  --ink-faint:#857f6a;
  --board:#2b5a3d;
  --board-strong:#1e4029;
  --board-tint:#e4ece1;
  --board-line:#b9cdb8;
  --citation:#9a5a1d;
  --citation-tint:#f5e8d3;
  --citation-line:#e2c49a;
  --warn:#a23b2a;
  --warn-tint:#f7e4dc;
  --rule:#ddd4bd;
  --rule-soft:#e9e2cf;
  --zebra:#f7f3e8;
  --shadow: 0 1px 2px rgba(30,26,14,0.05), 0 6px 18px rgba(30,26,14,0.05);
  --measure: 46rem;
  --mark:#3a8a58;
  --mark-strong:#2b5a3d;
  --k-setup:#2a78d6;
  --k-work:#eb6834;
  --k-check:#1baf7a;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    color-scheme: dark;
    --paper:#141719;
    --surface:#1b1f22;
    --surface-2:#1f2427;
    --ink:#e9e5d8;
    --ink-soft:#b0a891;
    --ink-faint:#7d7763;
    --board:#7bc39a;
    --board-strong:#a3dcbc;
    --board-tint:#1a2820;
    --board-line:#2f4a39;
    --citation:#e3a862;
    --citation-tint:#2a2117;
    --citation-line:#5a4225;
    --warn:#f08f78;
    --warn-tint:#2e1c18;
    --rule:#33372f;
    --rule-soft:#2a2e28;
    --zebra:#1c2124;
    --shadow: 0 1px 2px rgba(0,0,0,0.4), 0 6px 18px rgba(0,0,0,0.3);
    --mark:#46a872;
    --mark-strong:#7bc39a;
    --k-setup:#3987e5;
    --k-work:#d95926;
    --k-check:#199e70;
  }
}
:root[data-theme="dark"]{
  color-scheme: dark;
  --paper:#141719;
  --surface:#1b1f22;
  --surface-2:#1f2427;
  --ink:#e9e5d8;
  --ink-soft:#b0a891;
  --ink-faint:#7d7763;
  --board:#7bc39a;
  --board-strong:#a3dcbc;
  --board-tint:#1a2820;
  --board-line:#2f4a39;
  --citation:#e3a862;
  --citation-tint:#2a2117;
  --citation-line:#5a4225;
  --warn:#f08f78;
  --warn-tint:#2e1c18;
  --rule:#33372f;
  --rule-soft:#2a2e28;
  --zebra:#1c2124;
  --shadow: 0 1px 2px rgba(0,0,0,0.4), 0 6px 18px rgba(0,0,0,0.3);
  --mark:#46a872;
  --mark-strong:#7bc39a;
  --k-setup:#3987e5;
  --k-work:#d95926;
  --k-check:#199e70;
}

*{box-sizing:border-box;}
html{scroll-behavior:smooth; scroll-padding-top:24px;}
@media (prefers-reduced-motion: reduce){ html{scroll-behavior:auto;} *{transition:none!important;} }
body{
  margin:0;
  background:var(--paper);
  color:var(--ink);
  font-family:"Source Sans 3", "Segoe UI", system-ui, sans-serif;
  font-size:17.5px;
  line-height:1.7;
  -webkit-font-smoothing:antialiased;
}
::selection{ background: var(--board-tint); color: var(--board-strong); }

a{ color: var(--board); text-decoration-thickness: 1px; text-underline-offset: 3px; }
a:hover{ color: var(--board-strong); }
a:focus-visible, button:focus-visible, summary:focus-visible{
  outline: 2px solid var(--board); outline-offset: 2px; border-radius:4px;
}
h1,h2,h3,h4{
  font-family:"Spectral", Georgia, serif;
  color:var(--ink);
  font-weight:600;
  text-wrap:balance;
  line-height:1.25;
}
b, strong{ font-weight:700; }

/* ---------- reading progress ---------- */
.progress{
  position:fixed; top:0; left:0; right:0; height:3px; z-index:50;
  background:transparent; pointer-events:none;
}
.progress span{ display:block; height:100%; width:0; background:var(--board); }

/* ---------- shell ---------- */
.shell{ display:flex; min-height:100vh; }

.sidebar{
  width:280px; flex:0 0 280px;
  background:var(--surface);
  border-right:1px solid var(--rule);
  position:sticky; top:0; height:100vh;
  overflow-y:auto; overscroll-behavior:contain;
  padding: 24px 0 28px;
}
.brand{ padding: 0 24px 20px; border-bottom:1px solid var(--rule); }
.kicker{
  font-family:"IBM Plex Mono", monospace; font-size:11.5px; letter-spacing:.08em;
  text-transform:uppercase; color:var(--citation); font-weight:500;
}
.brand h2{ margin:8px 0 4px; font-size:1.3rem; }
.brand p{ margin:0; font-size:13.5px; color:var(--ink-soft); }

.nav{ list-style:none; margin:14px 0 0; padding:0 12px; display:flex; flex-direction:column; gap:2px; }
.navlink{
  display:flex; align-items:baseline; gap:12px;
  padding:9px 12px; border-radius:8px;
  color:var(--ink); text-decoration:none;
}
.navlink:hover{ background:var(--board-tint); color:var(--ink); }
.navitem.active > .navlink{ background:var(--board-tint); color:var(--board-strong); font-weight:600; }
.navcode{
  font-family:"IBM Plex Mono", monospace; font-size:12px; color:var(--ink-faint);
  flex:0 0 28px;
}
.navitem.active .navcode{ color:var(--board); }
.navtitle{ font-size:15px; }
.subnav{ list-style:none; margin:4px 0 8px; padding:0 0 0 52px; display:none; }
.navitem.active .subnav{ display:block; }
.sublink{
  display:block; padding:3px 10px; font-size:13.5px; line-height:1.45;
  color:var(--ink-soft); text-decoration:none; border-radius:6px;
}
.sublink:hover{ color:var(--board-strong); background:var(--board-tint); }
.sublink.current{ color:var(--board-strong); font-weight:600; }

.sidebar-foot{
  padding: 18px 24px 0; margin-top:18px; border-top:1px solid var(--rule);
  font-size:12.5px; color:var(--ink-faint); line-height:1.6;
}

.main{ flex:1 1 auto; min-width:0; }
.topbar{
  display:none;
  position:sticky; top:env(safe-area-inset-top, 0px); z-index:20;
  background:var(--paper); border-bottom:1px solid var(--rule);
  padding:10px 16px; align-items:center; justify-content:space-between; gap:12px;
}
.topbar h2{ font-size:1rem; margin:0; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.menu-btn{
  border:1px solid var(--rule); background:var(--surface-2); color:var(--ink);
  border-radius:8px; padding:7px 12px; font-size:14px; cursor:pointer;
  font-family:inherit; flex:0 0 auto;
}

/* ---------- intro ---------- */
.intro, .content{ max-width: calc(var(--measure) + 64px); margin:0 auto; padding-inline:32px; }
.intro{ padding-block: 64px 24px; }
.intro .kicker{ display:block; margin-bottom:12px; }
.intro h1{ font-size:2.5rem; margin:0 0 16px; letter-spacing:-.01em; }
.intro .lead{ font-size:1.12rem; color:var(--ink-soft); max-width:60ch; margin:0 0 28px; }
.howto{
  display:grid; grid-template-columns:repeat(3, 1fr); gap:12px; margin:0 0 36px; padding:0; list-style:none;
  counter-reset: how;
}
.howto li{
  background:var(--surface-2); border:1px solid var(--rule-soft); border-radius:12px;
  padding:14px 16px; font-size:15px; line-height:1.5; color:var(--ink-soft);
  counter-increment: how;
}
.howto li::before{
  content: counter(how); display:inline-grid; place-items:center;
  width:22px; height:22px; border-radius:50%; margin-bottom:8px;
  background:var(--board); color:var(--paper); font:600 12px "IBM Plex Mono", monospace;
}
.howto b{ display:block; color:var(--ink); font-size:15.5px; }
.ov-label{ font-family:"IBM Plex Mono", monospace; font-size:12px; letter-spacing:.06em; text-transform:uppercase; color:var(--ink-faint); margin:0 0 12px; }
.overview{ display:grid; grid-template-columns:repeat(3, 1fr); gap:10px; }
.ov-card{
  display:flex; flex-direction:column; gap:2px;
  padding:14px 14px 12px; border-radius:10px; text-decoration:none;
  background:var(--surface); border:1px solid var(--rule-soft); color:var(--ink);
  transition: border-color .15s ease, background .15s ease;
}
.ov-card:hover{ border-color:var(--board-line); background:var(--board-tint); color:var(--ink); }
.ov-code{ font-family:"IBM Plex Mono", monospace; font-size:12px; color:var(--citation); }
.ov-title{ font-family:"Spectral", Georgia, serif; font-weight:600; font-size:1.05rem; line-height:1.25; }
.ov-stats{ font-size:12.5px; color:var(--ink-faint); margin-top:auto; padding-top:6px; }

/* ---------- chapters ---------- */
.content{ padding-block: 8px 96px; }
.chapter{ padding-top:72px; }
.chapter + .chapter{ border-top:2px solid var(--rule); margin-top:72px; }
.eyebrow{
  font-family:"IBM Plex Mono", monospace; font-size:12.5px; letter-spacing:.06em;
  text-transform:uppercase; color:var(--citation); margin:0 0 10px;
}
.chapter-head h1{ font-size:2.4rem; margin:0 0 12px; letter-spacing:-.01em; }
.chapter-stats{ display:flex; flex-wrap:wrap; gap:6px 20px; margin:0 0 24px; font-size:14.5px; color:var(--ink-soft); }
.chapter-stats b{ color:var(--board-strong); font-variant-numeric:tabular-nums; }
.chapter-toc{
  background:var(--surface); border:1px solid var(--rule-soft); border-radius:12px;
  padding:16px 20px 18px;
}
.toc-label{ font-family:"IBM Plex Mono", monospace; font-size:11.5px; letter-spacing:.07em; text-transform:uppercase; color:var(--ink-faint); margin:0 0 10px; }
.chapter-toc ol{
  margin:0; padding:0; list-style:none; counter-reset: toc;
  display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:4px 18px;
}
.chapter-toc li{ counter-increment: toc; font-size:14.5px; line-height:1.45; }
.chapter-toc a{ display:flex; gap:8px; padding:3px 0; text-decoration:none; color:var(--ink); }
.chapter-toc a::before{
  content: counter(toc, decimal-leading-zero); font:500 11.5px "IBM Plex Mono", monospace;
  color:var(--ink-faint); padding-top:3px;
}
.chapter-toc a:hover{ color:var(--board-strong); text-decoration:underline; }

/* ---------- body typography ---------- */
.chapter-body{ margin-top:16px; overflow-wrap:break-word; }
.chapter-body mjx-container.wide{ display:inline-block; max-width:100%; overflow-x:auto; overflow-y:hidden; vertical-align:middle; }
.chapter-body > .blk:first-child{ margin-top:48px; }
.blk{ margin-top:64px; }
.blk > h2{
  font-size:1.6rem; margin:0 0 20px; color:var(--board-strong);
  display:flex; align-items:baseline; gap:12px;
}
.blk > h2::after{ content:""; flex:1; height:1px; background:var(--rule); transform:translateY(-6px); }
.chapter-body h3{ font-size:1.18rem; margin:32px 0 12px; }
.chapter-body p{ margin:0 0 16px; }
.chapter-body ul, .chapter-body ol{ margin:0 0 18px; padding-left:1.4em; }
.chapter-body li{ margin:6px 0; }
.chapter-body li::marker{ color:var(--ink-faint); }
.chapter-body mjx-container[display="true"]{ margin:18px 0 !important; overflow-x:auto; overflow-y:hidden; padding:2px 0; }

/* tables */
.table-wrap{ overflow-x:auto; margin:8px 0 24px; border:1px solid var(--rule); border-radius:10px; background:var(--surface-2); }
.chapter-body table{ width:100%; border-collapse:collapse; font-size:15.5px; line-height:1.55; }
.chapter-body th, .chapter-body td{
  padding:11px 16px; border-bottom:1px solid var(--rule-soft); text-align:left;
  vertical-align:top; font-variant-numeric:tabular-nums;
}
.chapter-body tbody tr:nth-child(even) td{ background:var(--zebra); }
.chapter-body thead th{
  background:var(--board-tint); color:var(--board-strong);
  font-family:"IBM Plex Mono", monospace; font-size:12px;
  text-transform:uppercase; letter-spacing:.04em; font-weight:600;
  border-bottom:1px solid var(--board-line);
}
.chapter-body tbody tr:last-child td{ border-bottom:none; }

/* section-specific treatments */
.blk--quickref{
  background:var(--surface); border:1px solid var(--rule); border-radius:16px;
  padding:28px 28px 12px;
}
.blk--quickref > h2::after{ display:none; }
.blk--why > p:first-of-type{ font-size:1.08rem; }

.blk--tips ul, .blk--mistakes ul{ list-style:none; padding:0; display:flex; flex-direction:column; gap:12px; }
.blk--tips li, .blk--mistakes li{
  margin:0; padding:14px 18px 14px 50px; position:relative;
  border-radius:10px; line-height:1.6;
}
.blk--tips li{ background:var(--board-tint); }
.blk--mistakes li{ background:var(--warn-tint); }
.blk--tips li::before, .blk--mistakes li::before{
  position:absolute; left:16px; top:15px; width:22px; height:22px; border-radius:50%;
  display:grid; place-items:center; font:700 13px "IBM Plex Mono", monospace; color:var(--paper);
}
.blk--tips li::before{ content:"+"; background:var(--board); }
.blk--mistakes li::before{ content:"!"; background:var(--warn); }

.blk--technique ul{ list-style:none; padding:0; display:flex; flex-direction:column; gap:12px; }
.blk--technique li{ margin:0; padding:14px 18px 14px 50px; position:relative; border-radius:10px; line-height:1.6; background:var(--board-tint); }
.blk--technique li::before{
  content:"+"; position:absolute; left:16px; top:15px; width:22px; height:22px; border-radius:50%;
  display:grid; place-items:center; font:700 13px "IBM Plex Mono", monospace; color:var(--paper); background:var(--board);
}
.blk--examiner{
  background:var(--citation-tint); border:1px solid var(--citation-line); border-radius:16px;
  padding:26px 26px 10px;
}
.blk--examiner > h2{ color:var(--citation); }
.blk--examiner > h2::after{ background:var(--citation-line); }
.blk--examiner ol, .blk--examiner ul{ list-style:none; padding:0; counter-reset: er; display:flex; flex-direction:column; gap:12px; }
.blk--examiner li{
  counter-increment: er; margin:0; padding:12px 16px 12px 48px; position:relative;
  background:var(--surface-2); border-radius:10px; line-height:1.6;
}
.blk--examiner li::before{
  content: counter(er); position:absolute; left:14px; top:13px; width:22px; height:22px; border-radius:50%;
  display:grid; place-items:center; font:600 12px "IBM Plex Mono", monospace; color:var(--paper); background:var(--citation);
}
.blk--examiner > p:last-child, .blk--technique > p:last-child{ font-size:14px; color:var(--ink-soft); }
.blk--recall > p{ background:var(--citation-tint); border:1px solid var(--citation-line); border-radius:12px; padding:16px 20px; }
.blk--reading{ font-size:16px; }
.blk--reading > p:last-child{ color:var(--ink-soft); font-size:14.5px; }

/* cards: concept steps & worked examples */
.card{ margin:0 0 20px; }
.card-head{ display:flex; flex-direction:column; align-items:flex-start; gap:6px; margin-bottom:10px; }
.card-head h3{ margin:0; font-size:1.22rem; }
.badge{
  font:600 11.5px "IBM Plex Mono", monospace; letter-spacing:.06em; text-transform:uppercase;
  padding:3px 9px; border-radius:999px; background:var(--board-tint); color:var(--board-strong);
}
.card--step{ padding:24px 0 8px; border-top:1px solid var(--rule-soft); }
.blk--concepts > .card--step:first-of-type{ border-top:none; padding-top:4px; }
.card--example{
  background:var(--surface-2); border:1px solid var(--rule); border-radius:14px;
  padding:22px 24px 8px; box-shadow:var(--shadow); margin-bottom:24px;
}
.card--example .badge{ background:var(--citation-tint); color:var(--citation); }

/* sample questions */
.blk--samples > p:first-of-type{ color:var(--ink-soft); }
.card--sample{
  background:var(--surface-2); border:1px solid var(--rule); border-radius:14px;
  padding:22px 24px 6px; margin-bottom:24px;
}
.card--sample .card-head h3{ font-size:1.18rem; }
.sq-meta{ display:flex; flex-wrap:wrap; align-items:center; gap:6px; }
.badge--sample{ background:var(--board); color:var(--paper); }
.chip{
  font:500 11.5px "IBM Plex Mono", monospace; letter-spacing:.03em;
  padding:2px 8px; border-radius:999px; border:1px solid var(--rule); color:var(--ink-soft);
}
.chip--paper{ background:var(--citation-tint); border-color:var(--citation-line); color:var(--citation); }
.chip--proof{ border-color:var(--board-line); color:var(--board-strong); }
.chip--problem{ border-color:var(--warn); color:var(--warn); }
.wf{
  margin:16px 0 4px; padding:12px 18px 4px; border-radius:10px;
  background:var(--board-tint); border:1px solid var(--board-line);
}
.wf-label{
  margin:0 0 4px; font:600 11.5px "IBM Plex Mono", monospace; letter-spacing:.08em;
  text-transform:uppercase; color:var(--board-strong);
}
.wf ol{ margin:0 0 8px; padding-left:22px; }
.wf li{ margin:2px 0; }
.card--sample details{ margin:14px 0 18px; }
.blk--checklist > ul{ background:var(--citation-tint); border:1px solid var(--citation-line); border-radius:12px; padding:14px 20px 14px 38px; }
.blk--checklist > p:first-of-type em{ font-size:14.5px; color:var(--ink-soft); }

/* question-type workflows */
.type-chart{
  margin:8px 0 28px; padding:20px 22px 12px; border-radius:14px;
  background:var(--surface-2); border:1px solid var(--rule);
}
.type-chart figcaption{ display:flex; flex-direction:column; gap:2px; margin-bottom:14px; }
.tc-title{ font-family:"Spectral", Georgia, serif; font-weight:600; font-size:1.08rem; color:var(--ink); }
.tc-sub{ font-size:13.5px; color:var(--ink-faint); }
.tc-rows{ display:flex; flex-direction:column; gap:6px; }
.tc-row{
  display:grid; grid-template-columns:minmax(0, 15rem) minmax(0, 1fr); align-items:center; gap:14px;
  padding:6px 8px; margin:0 -8px; border-radius:8px; text-decoration:none; color:var(--ink);
}
.tc-row:hover, .tc-row:focus-visible{ background:var(--zebra); color:var(--ink); }
.tc-label{ font-size:14.5px; line-height:1.35; color:var(--ink-soft); }
.tc-label b{ font:600 12px "IBM Plex Mono", monospace; color:var(--ink); margin-right:4px; }
.tc-track{ display:flex; align-items:center; gap:8px; min-height:24px;
  background:linear-gradient(var(--rule-soft), var(--rule-soft)) left center / 1px 100% no-repeat; }
.tc-bar{
  display:block; height:18px; width:calc(var(--w) * (100% - 2.5rem)); min-width:4px;
  background:var(--mark); border-radius:0 4px 4px 0;
}
.tc-row:hover .tc-bar, .tc-row:focus-visible .tc-bar{ background:var(--mark-strong); }
.tc-val{ font:600 13px "IBM Plex Mono", monospace; font-variant-numeric:tabular-nums; color:var(--ink); }
.type-chart .tc-table{ margin:12px 0 4px; background:var(--surface); }
.type-chart td.num{ text-align:right; font-variant-numeric:tabular-nums; }
.chart-tip{
  position:fixed; z-index:60; pointer-events:none; max-width:280px;
  padding:8px 11px; border-radius:8px; font-size:13px; line-height:1.45;
  background:var(--ink); color:var(--paper); box-shadow:var(--shadow);
}

.type-card{
  margin:0 0 22px; padding:20px 22px 14px; border-radius:14px;
  background:var(--surface-2); border:1px solid var(--rule);
}
.type-head{ display:flex; flex-wrap:wrap; align-items:baseline; gap:6px 12px; margin-bottom:10px; }
.type-head h3{ margin:0; font-size:1.18rem; flex:1 1 14rem; }
.badge--type{ background:var(--mark); color:#fff; }
.type-count{ font:500 12.5px "IBM Plex Mono", monospace; color:var(--ink-faint); font-variant-numeric:tabular-nums; }
.type-k{
  display:inline-block; margin-right:6px; font:600 11px "IBM Plex Mono", monospace;
  letter-spacing:.07em; text-transform:uppercase; color:var(--ink-faint);
}
.type-spot{ margin:0 0 14px; font-size:15.5px; }
.type-trap{ margin:14px 0 8px; font-size:15px; padding:10px 14px; border-radius:10px; background:var(--warn-tint); }
.type-trap .type-k{ color:var(--warn); }
.type-seen{ margin:0; display:flex; flex-wrap:wrap; align-items:center; gap:6px; }
.chip--q, .chip--type{ text-decoration:none; }
.chip--q{ color:var(--board-strong); border-color:var(--board-line); background:var(--board-tint); }
.chip--type{ color:var(--paper); background:var(--mark); border-color:var(--mark); }
.chip--q:hover, .chip--type:hover{ filter:brightness(1.08); }

/* step kinds: colour + icon + label, never colour alone */
.k-setup{ --k:var(--k-setup); }
.k-work{ --k:var(--k-work); }
.k-check{ --k:var(--k-check); }
.kind-legend{
  display:flex; flex-wrap:wrap; align-items:center; gap:8px 18px; margin:6px 0 18px;
  font-size:13.5px; color:var(--ink-soft);
}
.kl{ display:inline-flex; align-items:center; gap:7px; }
.kl-sw{ width:14px; height:14px; border-radius:4px; background:var(--k); }
.kl-dia{ width:11px; height:11px; transform:rotate(45deg); border:2px solid var(--ink-soft); border-radius:2px; margin:0 2px; }
.mstrip{ display:flex; align-items:center; gap:10px; margin:0 0 12px; flex-wrap:wrap; }
.ms-bar{ display:flex; gap:2px; width:9rem; max-width:40%; height:8px; }
.ms-seg{ height:100%; background:var(--k); }
.ms-seg:first-child{ border-radius:4px 0 0 4px; }
.ms-seg:last-child{ border-radius:0 4px 4px 0; }
.ms-seg:only-child{ border-radius:4px; }
.ms-txt{ font:500 12.5px "IBM Plex Mono", monospace; color:var(--ink-faint); }
.finder{ margin:8px 0 22px; }
.finder-title{ margin:0 0 8px; font-family:"Spectral", Georgia, serif; font-weight:600; font-size:1.08rem; }
.finder td:first-child{ color:var(--ink-soft); }
.finder .chip--type{ white-space:normal; display:inline-block; line-height:1.4; }
.type-chart--course{ margin-top:28px; }
.type-chart--course .tc-row{ grid-template-columns:minmax(0, 20rem) minmax(0, 1fr); }

/* the flow: a vertical list of numbered steps; the connector always leads to the next step */
.flow{ list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:14px; max-width:40rem; }
.flow-step{
  position:relative; margin:0; padding:10px 14px 12px; border-radius:10px;
  background:var(--surface-2); border:1px solid var(--rule); border-left:3px solid var(--k);
  display:grid; grid-template-columns:auto minmax(0, 1fr); align-items:start; gap:2px 12px; font-size:15px; line-height:1.5;
}
.flow-head{ display:contents; }
.flow-n{
  grid-row:1 / span 2; width:26px; height:26px; border-radius:50%; display:grid; place-items:center;
  font:600 12px "IBM Plex Mono", monospace; background:var(--k); color:#fff; position:relative; z-index:0; margin-top:2px;
}
.is-dec .flow-n{ background:none; }
.is-dec .flow-n::before{
  content:""; position:absolute; inset:2px; z-index:-1; border-radius:3px;
  background:var(--k); transform:rotate(45deg);
}
.flow-kind{ font:600 10.5px "IBM Plex Mono", monospace; letter-spacing:.07em; text-transform:uppercase; color:var(--ink-faint); }
.flow-t{ grid-column:2; min-width:0; }
.nobr{ white-space:nowrap; }
.flow-t mjx-container{ display:inline-block; max-width:100%; overflow-x:auto; overflow-y:hidden; vertical-align:middle; }
.flow-step:focus-visible{ outline:2px solid var(--k); outline-offset:2px; }
.flow-step:not(:last-child)::after{
  content:""; position:absolute; left:26px; bottom:-15px; width:2px; height:14px; background:var(--ink-faint);
}
.flow-step:last-child{ background:var(--surface); border-style:dashed; border-left-style:solid; }
.type-chart--course .tc-table summary{
  cursor:pointer; padding:8px 12px; font:600 14px "Source Sans 3", sans-serif; color:var(--board-strong);
}
.type-chart--course .tc-table{ border-radius:10px; overflow-x:auto; }
.type-chart--course .tc-table > table{ width:100%; border-collapse:collapse; font-size:14.5px; margin:4px 0 8px; }
.type-chart--course .tc-table th, .type-chart--course .tc-table td{ padding:6px 10px; border-bottom:1px solid var(--rule-soft); text-align:left; }
.type-chart--course .tc-table th{ font:600 11.5px "IBM Plex Mono", monospace; text-transform:uppercase; letter-spacing:.05em; color:var(--ink-faint); }
@media (max-width: 640px){
  .tc-row{ grid-template-columns:1fr; gap:4px; }
  .type-chart--course .tc-row{ grid-template-columns:1fr; }
}

/* callouts & notes */
.callout{
  display:block; margin:18px 0 20px; padding:14px 18px;
  border-radius:10px; background:var(--board-tint); border:1px solid var(--board-line);
}
.callout > p:last-child{ margin-bottom:0; }
aside.callout{ padding:14px 18px 2px; }
.callout--plain{ background:var(--surface-2); border-color:var(--rule); font-size:1.02rem; }
.callout--plain strong:first-child{ color:var(--board-strong); }
.mini{ font-size:16px; color:var(--ink-soft); }
.mini strong:first-child{
  font:600 11.5px "IBM Plex Mono", monospace; letter-spacing:.05em; text-transform:uppercase;
  color:var(--citation); margin-right:4px;
}
.lede{ font-size:1.05rem; }
.note{ font-size:15px; color:var(--ink-soft); }
.workflow-tag{
  display:inline-block; font-size:14.5px; padding:4px 12px; border-radius:8px;
  background:var(--surface); border:1px solid var(--rule-soft); color:var(--ink-soft);
}

/* mermaid */
.chapter-body pre.mermaid, .chapter-body .mermaid-diagram{
  background:var(--surface-2); border:1px solid var(--rule); border-radius:12px;
  padding:18px; margin:12px 0 28px; overflow-x:auto;
}
.blk--workflow > p > strong:only-child{ font-family:"Spectral", Georgia, serif; font-size:1.08rem; }

/* question cards */
.q-card{
  border:1px solid var(--rule); border-radius:12px; background:var(--surface-2);
  padding:16px 20px 14px; margin:0 0 14px;
}
.q-head{ display:flex; flex-wrap:wrap; align-items:center; gap:8px 10px; margin-bottom:8px; }
.q-num{
  font:600 13px "IBM Plex Mono", monospace; min-width:36px; text-align:center;
  padding:2px 8px; border-radius:6px; background:var(--board); color:var(--paper);
}
.q-card--exam .q-num{ background:var(--citation); }
.q-tag{ font-size:13.5px; color:var(--ink-soft); font-style:italic; line-height:1.4; }
.q-body p{ margin:0 0 8px; }
.q-meta{ margin:10px 0 0; padding-top:10px; border-top:1px dashed var(--rule); display:grid; grid-template-columns:1fr 1fr; gap:10px 20px; font-size:14.5px; line-height:1.55; }
.q-meta dt{ font:600 11px "IBM Plex Mono", monospace; letter-spacing:.06em; text-transform:uppercase; margin-bottom:2px; }
.q-meta dd{ margin:0; color:var(--ink-soft); }
.q-why dt{ color:var(--board); }
.q-watch dt{ color:var(--warn); }

/* answer keys */
.chapter-body details{
  background:var(--surface); border:1px solid var(--rule); border-radius:14px;
  margin:20px 0 28px; padding:0 22px;
}
.chapter-body summary{
  cursor:pointer; padding:14px 0; list-style:none;
  font:600 14px "Source Sans 3", sans-serif; color:var(--board-strong);
  display:flex; align-items:center; gap:10px;
}
.chapter-body summary::-webkit-details-marker{ display:none; }
.chapter-body summary::before{
  content:"+"; display:grid; place-items:center; width:24px; height:24px; border-radius:6px;
  background:var(--board); color:var(--paper); font:600 15px "IBM Plex Mono", monospace;
}
.chapter-body details[open] summary::before{ content:"\2212"; }
.sum-open{ display:none; }
details[open] .sum-open{ display:inline; }
details[open] .sum-closed{ display:none; }
.chapter-body details[open]{ padding-bottom:10px; }
.chapter-body details[open] summary{ border-bottom:1px solid var(--rule); margin-bottom:16px; }
p.ans{ padding-left:0; }
.a-label{
  font:600 12px "IBM Plex Mono", monospace; padding:1px 7px; border-radius:5px; margin-right:4px;
  background:var(--board-tint); color:var(--board-strong); border:1px solid var(--board-line);
}

/* prev / next */
.prevnext{ display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-top:56px; }
.pn{
  display:flex; flex-direction:column; gap:2px; padding:14px 18px; border-radius:12px;
  border:1px solid var(--rule); text-decoration:none; color:var(--ink); background:var(--surface-2);
}
.pn:hover{ border-color:var(--board-line); background:var(--board-tint); color:var(--ink); }
.pn span{ font:500 11.5px "IBM Plex Mono", monospace; letter-spacing:.06em; text-transform:uppercase; color:var(--ink-faint); }
.pn b{ font-family:"Spectral", Georgia, serif; font-weight:600; }
.pn--next{ text-align:right; }

::-webkit-scrollbar{ width:11px; height:11px; }
::-webkit-scrollbar-thumb{ background:var(--rule); border-radius:8px; border:3px solid var(--paper); }

.back-to-top{
  position:fixed; right:20px; bottom:calc(20px + env(safe-area-inset-bottom, 0px)); z-index:30;
  background:var(--board); color:var(--paper); border:none; border-radius:999px;
  width:44px; height:44px; font-size:18px; cursor:pointer; box-shadow:var(--shadow);
  opacity:0; pointer-events:none; transition:opacity .2s ease;
}
.back-to-top.show{ opacity:1; pointer-events:auto; }

@media (max-width: 1100px){
  .overview{ grid-template-columns:repeat(3, 1fr); }
  .chapter-toc ol{ grid-template-columns:repeat(2, minmax(0,1fr)); }
}
@media (max-width: 900px){
  .sidebar{
    position:fixed; inset:0 auto 0 0; width:84vw; max-width:320px;
    transform:translateX(-100%); transition:transform .22s ease; z-index:40;
    box-shadow: var(--shadow);
    padding-top:calc(24px + env(safe-area-inset-top, 0px));
  }
  .sidebar.open{ transform:translateX(0); }
  .scrim{ display:none; position:fixed; inset:0; background:rgba(20,20,15,.45); z-index:35; }
  .scrim.show{ display:block; }
  .topbar{ display:flex; }
  html{ scroll-padding-top:64px; }
  .intro, .content{ padding-inline:18px; }
  .intro{ padding-block:36px 8px; }
  .intro h1{ font-size:1.9rem; }
  .howto{ grid-template-columns:1fr; }
  .chapter{ padding-top:48px; }
  .chapter + .chapter{ margin-top:56px; }
  .chapter-head h1{ font-size:1.9rem; }
  .blk{ margin-top:48px; }
  .blk > h2{ font-size:1.4rem; }
  .blk--quickref{ padding:20px 16px 6px; margin-inline:-4px; }
  .blk--examiner{ padding:20px 14px 6px; margin-inline:-4px; }
  .card--example{ padding:18px 16px 6px; }
  .q-card{ padding:14px 16px 12px; }
  .q-meta{ grid-template-columns:1fr; }
  .chapter-body details{ padding:0 16px; }
}
@media (max-width: 600px){
  .table-wrap.stackable table, .table-wrap.stackable tbody, .table-wrap.stackable tr, .table-wrap.stackable td{ display:block; width:100%; }
  .table-wrap.stackable thead{ display:none; }
  .table-wrap.stackable tr{ padding:12px 14px; border-bottom:1px solid var(--rule-soft); }
  .table-wrap.stackable tr:last-child{ border-bottom:none; }
  .table-wrap.stackable tbody tr:nth-child(even) td{ background:none; }
  .table-wrap.stackable tbody tr:nth-child(even){ background:var(--zebra); }
  .chapter-body .table-wrap.stackable td{ padding:0; border:none; }
  .chapter-body .table-wrap.stackable td + td{ margin-top:6px; }
  .table-wrap.stackable td::before{
    content: attr(data-label); display:block; margin-bottom:2px;
    font:600 10.5px "IBM Plex Mono", monospace; letter-spacing:.06em; text-transform:uppercase; color:var(--board);
  }
}
@media (max-width: 520px){
  body{ font-size:16.5px; }
  .overview{ grid-template-columns:1fr; gap:8px; }
  .chapter-toc ol{ grid-template-columns:1fr; }
  .prevnext{ grid-template-columns:1fr; }
  .pn--next{ text-align:left; }
}
</style>

<div class="progress" aria-hidden="true"><span id="progressBar"></span></div>

<div class="shell">
  <div class="scrim" id="scrim"></div>
  <nav class="sidebar" id="sidebar" aria-label="Chapter navigation">
    <div class="brand">
      <span class="kicker">Cambridge 9709 &middot; Paper 4</span>
      <h2>Mechanics</h2>
      <p>Study reference &middot; 9 chapters</p>
    </div>
    <ul class="nav">
      __NAV__
    </ul>
    <div class="sidebar-foot">
      Take g = 10 m s<sup>&minus;2</sup>. Every sample answer was re-computed. Questions tagged 9709/… are real Cambridge past-paper questions.
    </div>
  </nav>

  <div class="main">
    <div class="topbar">
      <h2 id="topbar-title">Mechanics</h2>
      <button class="menu-btn" id="menuBtn" aria-label="Open chapter navigation" aria-expanded="false">&#9776; Chapters</button>
    </div>

    <header class="intro">
      <span class="kicker">9709 &middot; Mechanics &middot; Paper 4</span>
      <h1>Mechanics, chapter by chapter</h1>
      <p class="lead">All nine coursebook chapters in one place: the chapter-end checklist, the method for each question type, __TOTALEX__ worked examples, __TOTALP__ practice questions and all __TOTALQ__ end-of-chapter sample questions, sorted into __TOTALT__ question types. Each type has its own workflow diagram, and each question links back to it.</p>
      <ol class="howto">
        <li><b>Check the checklist</b>Each chapter's checklist is copied from the coursebook, with a summary of what every point asks you to do.</li>
        <li><b>Learn the question types</b>Each chapter charts how often every question type appears, then shows its workflow as a step-by-step diagram.</li>
        <li><b>Solve, then reveal</b>Attempt each question from its workflow alone, then open the worked solution to mark it.</li>
      </ol>
      <p class="ov-label">Chapters</p>
      <div class="overview">
        __OVERVIEW__
      </div>
      __COURSECHART__
    </header>

    <main class="content">
      __SECTIONS__
    </main>
  </div>
</div>

<button class="back-to-top" id="backTop" aria-label="Back to top">&uarr;</button>

<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$']],
    displayMath: [['$$', '$$']],
    processEscapes: true
  },
  svg: { fontCache: 'global' },
  options: { skipHtmlTags: ['script','noscript','style','textarea','pre','code'] },
  startup: {
    pageReady: function(){
      return MathJax.startup.defaultPageReady().then(function(){
        // let an inline formula wider than its line scroll instead of widening the page
        function markWide(root){
          root.querySelectorAll('mjx-container:not([display="true"])').forEach(function(m){
            var box = m.closest('p, li, td, th, dd, div');
            if (box && box.clientWidth > 0 && m.getBoundingClientRect().width > box.clientWidth) m.classList.add('wide');
          });
        }
        markWide(document.querySelector('.content'));
        document.querySelectorAll('.chapter-body details').forEach(function(d){
          d.addEventListener('toggle', function(){ if (d.open) markWide(d); });
        });
      });
    }
  }
};
</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.js" id="MathJax-script" async></script>

<script>
(function(){
  // wrap every table in a scroll container
  document.querySelectorAll('.chapter-body table').forEach(function(t){
    var wrap = document.createElement('div');
    wrap.className = 'table-wrap';
    // two- and three-column tables stack into label + value cards on phones
    var heads = Array.prototype.map.call(t.querySelectorAll('thead th'), function(th){ return th.textContent.trim(); });
    if (heads.length >= 2 && heads.length <= 3){
      wrap.className += ' stackable';
      t.querySelectorAll('tbody tr').forEach(function(tr){
        Array.prototype.forEach.call(tr.children, function(td, i){ td.setAttribute('data-label', heads[i] || ''); });
      });
    }
    t.parentNode.insertBefore(wrap, t);
    wrap.appendChild(t);
  });

  var sidebar = document.getElementById('sidebar');
  var scrim = document.getElementById('scrim');
  var menuBtn = document.getElementById('menuBtn');
  function closeNav(){ sidebar.classList.remove('open'); scrim.classList.remove('show'); menuBtn.setAttribute('aria-expanded','false'); }
  function openNav(){ sidebar.classList.add('open'); scrim.classList.add('show'); menuBtn.setAttribute('aria-expanded','true'); }
  menuBtn.addEventListener('click', function(){
    sidebar.classList.contains('open') ? closeNav() : openNav();
  });
  scrim.addEventListener('click', closeNav);
  sidebar.querySelectorAll('a').forEach(function(a){ a.addEventListener('click', closeNav); });

  var items = Array.prototype.slice.call(document.querySelectorAll('.navitem'));
  var chapters = items.map(function(li){ return document.getElementById(li.dataset.chapter); });
  var subs = Array.prototype.slice.call(document.querySelectorAll('.sublink'));
  var blocks = subs.map(function(a){ return document.getElementById(a.dataset.sub); });
  var topbarTitle = document.getElementById('topbar-title');
  var bar = document.getElementById('progressBar');
  var backTop = document.getElementById('backTop');
  var ticking = false;

  function update(){
    ticking = false;
    var line = window.innerHeight * 0.25;
    var ci = -1;
    chapters.forEach(function(s, i){ if (s && s.getBoundingClientRect().top <= line) ci = i; });
    items.forEach(function(li, i){ li.classList.toggle('active', i === ci); });
    topbarTitle.textContent = ci > -1 ? items[ci].querySelector('.navtitle').textContent : 'Mechanics';
    var bi = -1;
    blocks.forEach(function(b, i){ if (b && b.getBoundingClientRect().top <= line) bi = i; });
    subs.forEach(function(a, i){ a.classList.toggle('current', i === bi); });
    var h = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = (h > 0 ? Math.min(100, window.scrollY / h * 100) : 0) + '%';
    backTop.classList.toggle('show', window.scrollY > 600);
  }
  window.addEventListener('scroll', function(){
    if (!ticking){ ticking = true; requestAnimationFrame(update); }
  }, { passive: true });
  window.addEventListener('resize', update);
  update();

  var tip = document.createElement('div');
  tip.className = 'chart-tip'; tip.hidden = true; tip.setAttribute('role', 'tooltip');
  document.body.appendChild(tip);
  function showTip(el, x, y){
    tip.textContent = el.getAttribute('data-tip'); tip.hidden = false;
    var w = tip.offsetWidth, h = tip.offsetHeight;
    tip.style.left = Math.max(8, Math.min(x + 14, window.innerWidth - w - 8)) + 'px';
    tip.style.top = Math.max(8, y - h - 12) + 'px';
  }
  document.querySelectorAll('[data-tip]').forEach(function(el){
    el.addEventListener('mousemove', function(e){ showTip(el, e.clientX, e.clientY); });
    el.addEventListener('mouseleave', function(){ tip.hidden = true; });
    el.addEventListener('focus', function(){ var r = el.getBoundingClientRect(); showTip(el, r.left + 120, r.top); });
    el.addEventListener('blur', function(){ tip.hidden = true; });
  });
  window.addEventListener('scroll', function(){ tip.hidden = true; }, { passive: true });

  backTop.addEventListener('click', function(){ window.scrollTo({ top: 0, behavior: 'smooth' }); });
})();
</script>
"""

html_out = (
    TEMPLATE
    .replace("__NAV__", nav_html)
    .replace("__OVERVIEW__", overview)
    .replace("__TOTALEX__", str(total_ex))
    .replace("__TOTALQ__", str(total_q))
    .replace("__TOTALP__", str(total_p))
    .replace("__TOTALT__", str(total_t))
    .replace("__COURSECHART__", overview_chart)
    .replace("__SECTIONS__", sections_html)
)

out_dir = REPO_ROOT / "html"
out_dir.mkdir(exist_ok=True)
out_path = out_dir / "mechanics-paper-4.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_out)

print("wrote", out_path, len(html_out), "bytes")
