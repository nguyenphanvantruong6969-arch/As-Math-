#!/usr/bin/env python3
"""Assemble chapters.json (from convert_mechanics_html.py) into the final
single-page HTML artifact at html/mechanics-paper-4.html."""
import json
from html import escape as html_escape
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = Path(__file__).resolve().parent / "_build" / "mechanics"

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
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:ital,wght@0,400;0,600;0,700;1,400&family=Be+Vietnam+Pro:wght@500;600;700&display=swap" rel="stylesheet">
<style>
__CSS__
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
    .replace("__CSS__", (Path(__file__).resolve().parent / "study_theme.css").read_text(encoding="utf-8"))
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
