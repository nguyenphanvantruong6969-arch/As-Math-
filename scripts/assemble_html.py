#!/usr/bin/env python3
"""Assemble chapters.json (from convert_to_html.py) into the final
single-page HTML artifact at html/pure-math-1.html."""
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = Path(__file__).resolve().parent / "_build"

with open(BUILD_DIR / "chapters.json", encoding="utf-8") as f:
    chapters = json.load(f)

# ---------- sidebar nav ----------
nav_items = []
for ch in chapters:
    nav_items.append(
        f'<li><a href="#{ch["id"]}" class="navlink" data-target="{ch["id"]}">'
        f'<span class="navcode">{ch["code"]}</span><span class="navtitle">{ch["title"]}</span>'
        f"</a></li>"
    )
nav_html = "\n".join(nav_items)

# ---------- main content sections ----------
sections = []
for ch in chapters:
    sections.append(f"""
<section class="chapter" id="{ch['id']}">
  <div class="chapter-head">
    <p class="eyebrow">Syllabus {ch['code']} &middot; Pure Mathematics 1</p>
    <h1>{ch['title']}</h1>
  </div>
  <div class="chapter-body">
    {ch['html']}
  </div>
</section>
""")
sections_html = "\n".join(sections)

TEMPLATE = r"""<title>9709 Pure Maths 1</title>
<meta name="description" content="Complete Cambridge 9709 Pure Mathematics 1 study reference: all eight syllabus topics, worked examples, workflow diagrams and verified exam questions in one page.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Spectral:wght@500;600;700&family=Source+Sans+3:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --paper:#faf7ef;
  --surface:#f2ede0;
  --surface-2:#ffffff;
  --ink:#20242b;
  --ink-soft:#655f4e;
  --ink-faint:#8b8570;
  --board:#2b5a3d;
  --board-strong:#1e4029;
  --board-tint:#e6ede4;
  --citation:#9a5a1d;
  --citation-tint:#f2e3cd;
  --rule:#ddd4bd;
  --code-bg:#eee7d6;
  --code-ink:#3a4530;
  --shadow: 0 1px 2px rgba(30,26,14,0.06), 0 8px 24px rgba(30,26,14,0.06);
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --paper:#15181b;
    --surface:#1c2023;
    --surface-2:#20252a;
    --ink:#e9e5d8;
    --ink-soft:#a9a18a;
    --ink-faint:#726c5a;
    --board:#7bc39a;
    --board-strong:#a3dcbc;
    --board-tint:#1c2921;
    --citation:#e3a862;
    --citation-tint:#2c2318;
    --rule:#33362f;
    --code-bg:#1a2420;
    --code-ink:#c9d6c0;
    --shadow: 0 1px 2px rgba(0,0,0,0.4), 0 8px 24px rgba(0,0,0,0.35);
  }
}
:root[data-theme="dark"]{
  --paper:#15181b;
  --surface:#1c2023;
  --surface-2:#20252a;
  --ink:#e9e5d8;
  --ink-soft:#a9a18a;
  --ink-faint:#726c5a;
  --board:#7bc39a;
  --board-strong:#a3dcbc;
  --board-tint:#1c2921;
  --citation:#e3a862;
  --citation-tint:#2c2318;
  --rule:#33362f;
  --code-bg:#1a2420;
  --code-ink:#c9d6c0;
  --shadow: 0 1px 2px rgba(0,0,0,0.4), 0 8px 24px rgba(0,0,0,0.35);
}

*{box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{
  margin:0;
  background:var(--paper);
  color:var(--ink);
  font-family:"Source Sans 3", "Segoe UI", system-ui, sans-serif;
  font-size:17px;
  line-height:1.65;
}
::selection{ background: var(--board-tint); color: var(--board-strong); }

a{ color: var(--board); text-decoration-thickness: 1px; text-underline-offset: 2px; }
a:hover{ color: var(--board-strong); }
a:focus-visible, button:focus-visible, summary:focus-visible{
  outline: 2px solid var(--board); outline-offset: 2px;
}

h1,h2,h3,h4{
  font-family:"Spectral", Georgia, serif;
  color:var(--ink);
  font-weight:600;
  text-wrap:balance;
  line-height:1.25;
}

/* ---------- shell layout ---------- */
.shell{ display:flex; min-height:100vh; }

.sidebar{
  width:264px; flex:0 0 264px;
  background:var(--surface);
  border-right:1px solid var(--rule);
  position:sticky; top:0; height:100vh;
  overflow-y:auto;
  padding: 22px 0 24px;
}
.brand{ padding: 0 22px 18px; border-bottom:1px solid var(--rule); margin-bottom:10px; }
.brand-kicker{
  font-family:"IBM Plex Mono", monospace; font-size:11.5px; letter-spacing:.08em;
  text-transform:uppercase; color:var(--citation); font-weight:500;
}
.brand h2{
  margin:6px 0 4px; font-size:1.28rem; line-height:1.2;
}
.brand p{ margin:0; font-size:13px; color:var(--ink-soft); }

.nav{ list-style:none; margin:8px 0 0; padding:0 12px; }
.nav li{ margin:2px 0; }
.navlink{
  display:flex; align-items:baseline; gap:10px;
  padding:9px 10px; border-radius:8px;
  color:var(--ink); text-decoration:none;
  border-left:3px solid transparent;
}
.navlink:hover{ background:var(--board-tint); color:var(--ink); }
.navlink.active{
  background:var(--board-tint); border-left-color:var(--board);
  color:var(--board-strong); font-weight:600;
}
.navcode{
  font-family:"IBM Plex Mono", monospace; font-size:12px; color:var(--ink-faint);
  flex:0 0 auto; min-width:28px;
}
.navlink.active .navcode{ color:var(--board); }
.navtitle{ font-size:14.5px; }

.sidebar-foot{
  padding: 16px 22px 0; margin-top:14px; border-top:1px solid var(--rule);
  font-size:12.5px; color:var(--ink-faint); line-height:1.55;
}

.main{ flex:1 1 auto; min-width:0; }
.topbar{
  display:none;
  position:sticky; top:0; z-index:20;
  background:var(--paper); border-bottom:1px solid var(--rule);
  padding:12px 18px; align-items:center; justify-content:space-between;
}
.topbar h2{ font-size:1.05rem; margin:0; }
.menu-btn{
  border:1px solid var(--rule); background:var(--surface-2); color:var(--ink);
  border-radius:8px; padding:8px 12px; font-size:14px; cursor:pointer;
  font-family:"Source Sans 3", sans-serif;
}

.intro{
  max-width:760px; margin: 0 auto; padding: 56px 28px 8px;
}
.intro .brand-kicker{ display:block; margin-bottom:10px; }
.intro h1{ font-size:2.3rem; margin:0 0 14px; }
.intro p.lead{ font-size:1.08rem; color:var(--ink-soft); max-width:62ch; }
.chip-row{ display:flex; flex-wrap:wrap; gap:8px; margin:22px 0 6px; }
.chip{
  font-family:"IBM Plex Mono", monospace; font-size:12px;
  background:var(--surface-2); border:1px solid var(--rule); color:var(--ink-soft);
  padding:6px 10px; border-radius:999px;
}

.content{ max-width:760px; margin:0 auto; padding: 8px 28px 90px; }

.chapter{ padding-top:52px; border-top:1px solid var(--rule); margin-top:46px; }
.chapter:first-of-type{ border-top:none; margin-top:8px; }
.eyebrow{
  font-family:"IBM Plex Mono", monospace; font-size:12.5px; letter-spacing:.06em;
  text-transform:uppercase; color:var(--citation); margin:0 0 8px;
}
.chapter-head h1{ font-size:2rem; margin:0 0 6px; }

.chapter-body h2{
  font-size:1.4rem; margin:40px 0 14px; padding-top:14px;
  border-top:1px solid var(--rule); color:var(--board-strong);
}
.chapter-body h2:first-of-type{ border-top:none; padding-top:0; margin-top:26px; }
.chapter-body h3{ font-size:1.12rem; margin:26px 0 10px; }
.chapter-body p{ margin:0 0 14px; }
.chapter-body ul, .chapter-body ol{ margin:0 0 14px; padding-left:1.3em; }
.chapter-body li{ margin:5px 0; }
.chapter-body strong{ font-weight:700; }
.chapter-body hr{ border:none; border-top:1px solid var(--rule); margin:34px 0; }

.chapter-body table{
  width:100%; border-collapse:collapse; margin:6px 0 20px;
  font-size:15px; background:var(--surface-2);
  border:1px solid var(--rule); border-radius:10px; overflow:hidden;
}
.table-wrap{ overflow-x:auto; margin:6px 0 20px; border-radius:10px; }
.table-wrap table{ margin:0; }
.chapter-body th, .chapter-body td{
  padding:9px 13px; border-bottom:1px solid var(--rule); text-align:left;
  vertical-align:top; font-variant-numeric:tabular-nums;
}
.chapter-body thead th{
  background:var(--board-tint); color:var(--board-strong);
  font-family:"IBM Plex Mono", monospace; font-size:12.5px;
  text-transform:uppercase; letter-spacing:.03em; font-weight:600;
}
.chapter-body tbody tr:last-child td{ border-bottom:none; }

.chapter-body pre.mermaid{
  background:var(--surface-2); border:1px solid var(--rule); border-radius:12px;
  padding:18px; margin:18px 0; overflow-x:auto; box-shadow:var(--shadow);
}

.chapter-body details{
  background:var(--surface); border:1px solid var(--rule); border-radius:12px;
  padding:4px 18px 6px; margin:16px 0 22px;
}
.chapter-body summary{
  cursor:pointer; padding:12px 0; font-family:"IBM Plex Mono", monospace;
  font-size:13px; letter-spacing:.02em; color:var(--board-strong); font-weight:600;
  list-style:none;
}
.chapter-body summary::-webkit-details-marker{ display:none; }
.chapter-body summary::before{
  content:"▸ "; color:var(--board);
}
.chapter-body details[open] summary::before{ content:"▾ "; }
.chapter-body details > *:not(summary){ margin-top:2px; }
.chapter-body details p:last-child{ margin-bottom:14px; }

::-webkit-scrollbar{ width:11px; height:11px; }
::-webkit-scrollbar-thumb{ background:var(--rule); border-radius:8px; border:3px solid var(--paper); }

.mathjax-fallback-note{ display:none; }

.back-to-top{
  position:fixed; right:22px; bottom:22px; z-index:30;
  background:var(--board); color:var(--paper); border:none; border-radius:999px;
  width:42px; height:42px; font-size:18px; cursor:pointer; box-shadow:var(--shadow);
  opacity:0; pointer-events:none; transition:opacity .2s ease;
}
.back-to-top.show{ opacity:1; pointer-events:auto; }

@media (max-width: 900px){
  .sidebar{
    position:fixed; inset:0 auto 0 0; width:82vw; max-width:320px;
    transform:translateX(-100%); transition:transform .22s ease; z-index:40;
    box-shadow: var(--shadow);
  }
  .sidebar.open{ transform:translateX(0); }
  .scrim{
    display:none; position:fixed; inset:0; background:rgba(20,20,15,.4); z-index:35;
  }
  .scrim.show{ display:block; }
  .topbar{ display:flex; }
  .intro{ padding:34px 20px 4px; }
  .intro h1{ font-size:1.7rem; }
  .content{ padding:8px 20px 70px; }
  .chapter-head h1{ font-size:1.6rem; }
}
</style>

<div class="shell">
  <div class="scrim" id="scrim"></div>
  <nav class="sidebar" id="sidebar" aria-label="Chapter navigation">
    <div class="brand">
      <span class="brand-kicker">Cambridge 9709 &middot; Paper 1</span>
      <h2>Pure Mathematics 1</h2>
      <p>Complete study reference &middot; 8 topics</p>
    </div>
    <ul class="nav">
      __NAV__
    </ul>
    <div class="sidebar-foot">
      Every worked example independently verified by hand. Citations mark real Cambridge past-paper questions.
    </div>
  </nav>

  <div class="main">
    <div class="topbar">
      <h2 id="topbar-title">Pure Mathematics 1</h2>
      <button class="menu-btn" id="menuBtn" aria-label="Open chapter navigation" aria-expanded="false">&#9776; Topics</button>
    </div>

    <header class="intro">
      <span class="brand-kicker">9709 &middot; Pure Mathematics 1 &middot; Paper 1</span>
      <h1>Study reference: all eight topics</h1>
      <p class="lead">Syllabus objectives, worked examples, workflow diagrams, and verified real exam questions for every topic in Pure Mathematics 1 &mdash; built for review, not for a first read.</p>
      <div class="chip-row">
        __CHIPS__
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
  options: { skipHtmlTags: ['script','noscript','style','textarea','pre','code'] }
};
</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.js" id="MathJax-script" async></script>

<script>
(function(){
  // wrap every table in a scroll container
  document.querySelectorAll('.chapter-body table').forEach(function(t){
    var wrap = document.createElement('div');
    wrap.className = 'table-wrap';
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
  sidebar.querySelectorAll('.navlink').forEach(function(a){
    a.addEventListener('click', closeNav);
  });

  var links = Array.prototype.slice.call(document.querySelectorAll('.navlink'));
  var sections = links.map(function(a){ return document.getElementById(a.dataset.target); });
  var topbarTitle = document.getElementById('topbar-title');

  function setActive(id, title){
    links.forEach(function(a){ a.classList.toggle('active', a.dataset.target === id); });
    if (title) topbarTitle.textContent = title;
  }

  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(entry){
      if (entry.isIntersecting){
        var idx = sections.indexOf(entry.target);
        if (idx > -1) setActive(entry.target.id, links[idx].querySelector('.navtitle').textContent);
      }
    });
  }, { rootMargin: '-15% 0px -70% 0px', threshold: 0 });
  sections.forEach(function(s){ if (s) io.observe(s); });

  var backTop = document.getElementById('backTop');
  window.addEventListener('scroll', function(){
    backTop.classList.toggle('show', window.scrollY > 600);
  });
  backTop.addEventListener('click', function(){
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
})();
</script>
"""

html_out = (
    TEMPLATE
    .replace("__NAV__", nav_html)
    .replace("__SECTIONS__", sections_html)
    .replace(
        "__CHIPS__",
        "\n".join(f'<span class="chip">{c["code"]} {c["title"]}</span>' for c in chapters),
    )
)

out_dir = REPO_ROOT / "html"
out_dir.mkdir(exist_ok=True)
out_path = out_dir / "pure-math-1.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_out)

print("wrote", out_path, len(html_out), "bytes")
