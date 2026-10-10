#!/usr/bin/env python3
"""Assemble chapters.json (from convert_to_html.py) into the final
single-page HTML artifact at html/pure-math-1.html."""
import json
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
        f'<span><b>{n["exam"]}</b> exam questions</span>'
    )


# ---------- chapter overview cards in the intro ----------
overview = "\n".join(
    f'<a class="ov-card" href="#{c["id"]}"><span class="ov-code">{c["code"]}</span>'
    f'<span class="ov-title">{c["title"]}</span>'
    + (f'<span class="ov-stats">{c["counts"]["examples"]} examples &middot; '
       f'{c["counts"]["practice"] + c["counts"]["exam"]} questions</span></a>'
       if any(c["counts"].values()) else '<span class="ov-stats">Start here before the exam</span></a>')
    for c in chapters
)

def eyebrow(c):
    return "Before the exam" if not any(c["counts"].values()) else f"Syllabus {c['code']}"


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
    <p class="eyebrow">{eyebrow(ch)} &middot; Pure Mathematics 1</p>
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

total_q = sum(c["counts"]["practice"] + c["counts"]["exam"] for c in chapters)
total_ex = sum(c["counts"]["examples"] for c in chapters)

TEMPLATE = r"""<title>9709 Pure Maths 1</title>
<meta name="description" content="Complete Cambridge 9709 Pure Mathematics 1 study reference: all eight syllabus topics, worked examples, workflow diagrams and verified exam questions in one page.">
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
      <span class="kicker">Cambridge 9709 &middot; Paper 1</span>
      <h2>Pure Mathematics 1</h2>
      <p>Study reference &middot; 8 topics</p>
    </div>
    <ul class="nav">
      __NAV__
    </ul>
    <div class="sidebar-foot">
      Worked examples checked by hand. Exam questions with a citation are real Cambridge past-paper questions.
    </div>
  </nav>

  <div class="main">
    <div class="topbar">
      <h2 id="topbar-title">Pure Mathematics 1</h2>
      <button class="menu-btn" id="menuBtn" aria-label="Open chapter navigation" aria-expanded="false">&#9776; Topics</button>
    </div>

    <header class="intro">
      <span class="kicker">9709 &middot; Pure Mathematics 1 &middot; Paper 1</span>
      <h1>Pure Mathematics 1, topic by topic</h1>
      <p class="lead">Every syllabus topic for Paper 1 in one place: what each objective means, how to solve each question type, and __TOTALEX__ worked examples and __TOTALQ__ questions with full solutions.</p>
      <ol class="howto">
        <li><b>Read the concepts</b>Each chapter builds from the smallest idea up, one step at a time.</li>
        <li><b>Follow the examples</b>Every example names the method it uses, so you can reuse it.</li>
        <li><b>Test yourself</b>Try the practice set cold, then open the answer key to mark it.</li>
      </ol>
      <p class="ov-label">Chapters</p>
      <div class="overview">
        __OVERVIEW__
      </div>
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
    topbarTitle.textContent = ci > -1 ? items[ci].querySelector('.navtitle').textContent : 'Pure Mathematics 1';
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
    .replace("__SECTIONS__", sections_html)
)

out_dir = REPO_ROOT / "html"
out_dir.mkdir(exist_ok=True)
out_path = out_dir / "pure-math-1.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_out)

print("wrote", out_path, len(html_out), "bytes")
