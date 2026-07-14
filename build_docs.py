#!/usr/bin/env python3
"""
Build the HoodTech / UnderTheHood docs into a static site styled to match hood.tech.

Reads the chapter markdown in this folder, renders each to a standalone HTML page
with a shared stylesheet, left sidebar, top nav, character page-headers, prev/next
cards and the lime hood.tech footer, and writes the result into ./docs
(the GitHub Pages source folder).

Usage:  python build_docs.py
Deps:   pip install markdown
"""
import re
import shutil
from pathlib import Path
import markdown

ROOT = Path(__file__).parent
# docs live on hood.tech itself at /underthehood/ (user decision 2026-07-14),
# NOT on the old www.underthehood.hood.tech subdomain
OUT = ROOT.parent / "website" / "underthehood"
ASSETS_SRC = ROOT / "assets"
SCREENSHOTS_SRC = ROOT / "screenshots"

BASE_URL = "https://hood.tech/underthehood"
SITE = "https://hood.tech"
BOT = "https://t.me/HoodTechBot"
COMMUNITY = "https://t.me/HoodTechRH"
TWITTER = "https://x.com/HoodTechBot"

# ordered: (source md, output html, short sidebar label, group)
PAGES = [
    ("README.md",                 "index.html",                 "Overview",              "Start here"),
    ("01-introduction.md",        "01-introduction.html",       "What is HoodTech",      "Start here"),
    ("02-robinhood-chain.md",     "02-robinhood-chain.html",    "Robinhood Chain",       "Start here"),
    ("03-why-hoodtech.md",        "03-why-hoodtech.html",       "Why launch here",       "Start here"),
    ("04-tokenomics-and-fees.md", "04-tokenomics-and-fees.html","Supply, fees & lock",   "Start here"),
    ("05-bot-guide.md",           "05-bot-guide.html",          "The bot, step by step", "Using the bot"),
    ("06-bundles-guide.md",       "06-bundles-guide.html",      "Bundles",               "Using the bot"),
    ("07-selling-and-managing.md","07-selling-and-managing.html","Selling & managing",   "Using the bot"),
    ("08-how-it-works.md",        "08-how-it-works.html",       "How the engine works",  "Under the hood"),
]
GROUPS = ["Start here", "Using the bot", "Under the hood"]

# Per-chapter character accent: html file -> (asset, extra css class).
# Solo cutouts only — the five hero characters are never recomposed as a group;
# group shots always use the approved crew banner (assets/crew-banner.webp).
HERO = {
    "01-introduction.html":         ("assets/characters/hoppy.webp", ""),
    "02-robinhood-chain.html":      ("assets/characters/doginhood.webp", ""),
    "03-why-hoodtech.html":         ("assets/characters/unc.webp", ""),
    "04-tokenomics-and-fees.html":  ("assets/characters/cashcat.webp", ""),
    "05-bot-guide.html":            ("assets/characters/rhpepe.webp", ""),
    "06-bundles-guide.html":        ("assets/characters/vlad.webp", ""),
    "07-selling-and-managing.html": ("assets/characters/cashcat.webp", " flip"),
    "08-how-it-works.html":         ("assets/characters/juggernaught.webp", ""),
}

CSS = r"""
:root{
  --bg:#04080a;
  --bg2:#070d0f;
  --panel:#0a1214;
  --panel2:#0c161a;
  --lime:#c9f31d;
  --lime-dim:#9dc40e;
  --cyan:#3ee6ff;
  --text:#e6efe9;
  --dim:#7d9088;
  --line:rgba(201,243,29,.16);
  --line2:rgba(62,230,255,.14);
  --mono:'JetBrains Mono',ui-monospace,Consolas,monospace;
  --sans:'Baloo 2',system-ui,sans-serif;
  --disp:'Luckiest Guy',var(--sans);
  --sidebar:288px;
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth} /* NO overflow on html — it breaks position:sticky (see hood.tech regression 2026-07-13) */
body{
  background:var(--bg);color:var(--text);font-family:var(--sans);
  font-size:16px;line-height:1.7;-webkit-font-smoothing:antialiased;
  overflow-x:hidden;position:relative;
  background-image:radial-gradient(900px 500px at 82% -8%,rgba(201,243,29,.06),transparent 60%),
                   radial-gradient(700px 500px at 0% 100%,rgba(62,230,255,.05),transparent 55%);
  background-attachment:fixed;
}
::selection{background:var(--lime);color:#04080a}
a{color:var(--cyan);text-decoration:none}
a:hover{text-decoration:underline}

/* ---------- global fx ---------- */
.grid-bg{
  position:fixed;inset:0;z-index:-3;pointer-events:none;
  background-image:
    radial-gradient(rgba(201,243,29,.07) 1.6px,transparent 1.6px),
    radial-gradient(rgba(62,230,255,.04) 1.6px,transparent 1.6px);
  background-size:38px 38px,38px 38px;
  background-position:0 0,19px 19px;
  mask-image:radial-gradient(ellipse 90% 70% at 50% 12%,#000 25%,transparent 78%);
  -webkit-mask-image:radial-gradient(ellipse 90% 70% at 50% 12%,#000 25%,transparent 78%);
}

/* ---------- top nav ---------- */
.nav{
  position:sticky;top:0;z-index:40;display:flex;align-items:center;gap:16px;
  height:64px;padding:0 clamp(16px,3vw,28px);background:rgba(2,5,6,.9);backdrop-filter:blur(14px);
  border-bottom:1px solid rgba(255,255,255,.06);
}
.brand{display:flex;align-items:center;gap:11px;text-decoration:none}
.brand:hover{text-decoration:none}
.brand img{width:34px;height:34px;object-fit:contain}
.brand b{font-family:var(--disp);font-weight:400;font-size:20px;color:#fff;letter-spacing:.05em;transform:translateY(2px)}
.brand b em{color:var(--lime);font-style:normal}
.brand small{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.34em;color:var(--lime);text-transform:uppercase;margin-left:2px}
.nav .spacer{flex:1}
.nav a.top{font-family:var(--sans);font-weight:600;font-size:14.5px;color:var(--dim);transition:.2s}
.nav a.top:hover{color:var(--text);text-decoration:none}
.pill{
  display:inline-flex;align-items:center;gap:8px;
  font-family:var(--sans);font-weight:700;font-size:14px;line-height:1.25;
  padding:8px 18px;border-radius:999px;text-decoration:none;
  transition:.18s;cursor:pointer;
}
.pill:hover{text-decoration:none}
.pill-ghost{border:1.5px solid var(--lime);color:var(--lime);background:transparent}
.pill-ghost:hover{background:rgba(201,243,29,.12)}
.pill-lime{border:1.5px solid var(--lime);background:var(--lime);color:#04080a}
.pill-lime:hover{background:#d9ff35;border-color:#d9ff35}
.menu-btn{display:none;background:none;border:1px solid rgba(201,243,29,.25);color:var(--lime);
  border-radius:10px;width:40px;height:36px;font-size:17px;cursor:pointer;flex:none}

/* ---------- layout ---------- */
.wrap{display:grid;grid-template-columns:var(--sidebar) 1fr;max-width:1320px;margin:0 auto}
.sidebar{
  position:sticky;top:64px;align-self:start;height:calc(100vh - 64px);overflow-y:auto;
  padding:28px 14px 60px 22px;border-right:1px solid var(--line);
}
.sidebar::-webkit-scrollbar{width:8px}
.sidebar::-webkit-scrollbar-thumb{background:rgba(201,243,29,.16);border-radius:4px}
.sidebar .grp{font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.22em;
  text-transform:uppercase;color:var(--cyan);margin:24px 0 8px 10px}
.sidebar .grp:first-child{margin-top:0}
.sidebar a{
  display:block;padding:7px 12px;border-radius:8px;color:var(--dim);font-weight:600;
  font-size:14.5px;border-left:2px solid transparent;transition:.15s;
}
.sidebar a:hover{color:var(--text);background:rgba(255,255,255,.03);text-decoration:none}
.sidebar a.active{color:var(--lime);background:rgba(201,243,29,.08);border-left-color:var(--lime)}

.main{min-width:0;padding:46px clamp(20px,4vw,64px) 90px}

/* ---------- chapter page header ---------- */
.page-head{
  position:relative;max-width:760px;padding:34px 200px 20px 0;margin-bottom:30px;
  border-bottom:1px dashed rgba(201,243,29,.18);
}
.kicker{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.3em;
  text-transform:uppercase;color:var(--lime);margin-bottom:10px}
.page-head h1{font-family:var(--disp);font-weight:400;font-size:clamp(30px,4vw,44px);
  line-height:1.08;letter-spacing:.02em;color:#fff}
.page-char{
  position:absolute;right:0;bottom:-1px;height:160px;width:auto;
  filter:drop-shadow(0 10px 24px rgba(0,0,0,.55)) drop-shadow(0 0 18px rgba(201,243,29,.14));
  pointer-events:none;user-select:none;
}
.page-char.flip{transform:scaleX(-1)}

/* ---------- docs home hero ---------- */
.home-hero{max-width:860px;margin-bottom:34px}
.home-hero .kicker{margin-bottom:14px}
.home-hero h1{font-family:var(--disp);font-weight:400;font-size:clamp(40px,6vw,64px);
  line-height:1.02;letter-spacing:.02em;color:#fff}
.home-hero h1 .lime{color:var(--lime);text-shadow:0 0 30px rgba(201,243,29,.4)}
.home-hero .lead{color:var(--dim);font-size:17px;font-weight:500;max-width:640px;margin:16px 0 0}
.hero-cta{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0 30px}
.crew{position:relative}
.crew img{
  display:block;width:100%;height:auto;border-radius:18px;border:1px solid var(--line);
  -webkit-mask-image:linear-gradient(180deg,#000 0,#000 86%,rgba(0,0,0,.55) 100%);
  mask-image:linear-gradient(180deg,#000 0,#000 86%,rgba(0,0,0,.55) 100%);
}

/* ---------- content ---------- */
.content{max-width:760px}
.content h1{font-family:var(--disp);font-weight:400;font-size:clamp(30px,4vw,44px);
  line-height:1.1;letter-spacing:.02em;color:#fff;margin:.2em 0 .55em}
.content h2{font-family:var(--sans);font-weight:800;font-size:25px;letter-spacing:.01em;
  color:var(--lime);margin:2em 0 .5em;padding-top:.4em}
.content h3{font-family:var(--sans);font-weight:800;font-size:17px;letter-spacing:.05em;
  text-transform:uppercase;color:var(--cyan);margin:1.7em 0 .4em}
.content p{margin:.85em 0}
.content ul,.content ol{margin:.7em 0;padding-left:1.35em}
.content li{margin:.4em 0}
.content li::marker{color:var(--lime-dim)}
.content strong{color:#fff;font-weight:700}
.content a{font-weight:600}
.content code{font-family:var(--mono);font-size:.86em;color:var(--cyan);
  background:rgba(62,230,255,.09);border:1px solid rgba(62,230,255,.16);
  padding:.1em .4em;border-radius:5px}
.content pre{
  position:relative;background:var(--panel);border:1px solid var(--line);border-radius:14px;
  padding:44px 18px 16px;overflow-x:auto;margin:1.2em 0;
}
.content pre::before{
  content:"";position:absolute;top:0;left:0;right:0;height:30px;
  border-bottom:1px solid var(--line);
  background:
    radial-gradient(circle at 18px 15px,#ff5f57 0 5px,transparent 5.5px),
    radial-gradient(circle at 36px 15px,#febc2e 0 5px,transparent 5.5px),
    radial-gradient(circle at 54px 15px,#28c840 0 5px,transparent 5.5px),
    rgba(255,255,255,.02);
}
.content pre code{color:var(--text);background:none;border:none;padding:0;font-size:13px;line-height:1.7}
.content blockquote{margin:1.2em 0;padding:14px 20px;border-left:3px solid var(--lime);
  background:rgba(201,243,29,.05);border-radius:0 10px 10px 0;color:var(--text)}
.content blockquote p{margin:.3em 0}
.content blockquote strong:first-child{color:var(--lime)}
.content hr{border:none;border-top:1px dashed rgba(201,243,29,.18);margin:2.2em 0}
.content img{max-width:100%;border:1px solid var(--line);border-radius:14px;background:var(--panel)}

/* registry-style tables (docs are table-heavy) */
.content table{
  border-collapse:collapse;margin:1.3em 0;font-size:14.5px;
  display:block;overflow-x:auto;width:max-content;max-width:100%;
  border:1px solid var(--line);border-radius:12px;background:rgba(10,18,20,.55);
}
.content th,.content td{text-align:left;padding:12px 16px;border:none;vertical-align:top}
.content th{
  font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.18em;
  text-transform:uppercase;color:var(--dim);
  background:rgba(201,243,29,.06);border-bottom:1px solid var(--line);white-space:nowrap;
}
.content td{border-top:1px dashed rgba(201,243,29,.1)}
.content tbody tr:first-child td{border-top:none}
.content td:first-child{font-weight:700;color:var(--text)}
.content tbody tr{transition:background .2s}
.content tbody tr:hover{background:rgba(201,243,29,.05)}
.content tbody tr:hover td:first-child{box-shadow:inset 3px 0 0 var(--lime)}

/* ---------- prev / next ---------- */
.pn{display:flex;gap:14px;margin-top:56px;padding-top:26px;border-top:1px solid var(--line);max-width:760px}
.pn a{flex:1;padding:16px 18px;border:1px solid var(--line);border-radius:12px;
  background:var(--panel);color:var(--text);transition:.18s}
.pn a:hover{border-color:var(--lime);text-decoration:none;background:var(--panel2);
  box-shadow:0 0 22px rgba(201,243,29,.18)}
.pn .dir{font-family:var(--mono);font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--dim)}
.pn .lbl{font-weight:700;font-size:15px;margin-top:4px;color:#fff}
.pn a.next{text-align:right}

/* ---------- lime footer (hood.tech) ---------- */
footer{
  margin-top:70px;position:relative;z-index:1;
  background:var(--lime);color:#1e2a05;overflow:hidden;
}
.foot-inner{
  max-width:1280px;margin:0 auto;padding:64px clamp(18px,4vw,52px) 34px;
  display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:40px;
}
.foot-inner p{color:#2c3d07;font-size:14px;max-width:380px;margin-top:2px}
footer h4{font-family:var(--sans);font-weight:800;font-size:13px;letter-spacing:.14em;color:#04080a;text-transform:uppercase;margin-bottom:14px}
footer ul{list-style:none;margin:0;padding:0}
footer ul a{
  color:#2c3d07;text-decoration:none;font-family:var(--sans);font-weight:600;font-size:14.5px;
  display:block;padding:5px 0;transition:.2s;
}
footer ul a:hover{color:#04080a;text-decoration:underline}
.foot-legal{
  border-top:1px solid rgba(4,8,10,.18);
  padding:20px clamp(18px,4vw,52px) 0;max-width:1280px;margin:0 auto;
  display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;
  font-family:var(--sans);font-weight:600;font-size:12.5px;color:#2c3d07;letter-spacing:.04em;
}
.foot-word{
  font-family:var(--sans);font-weight:800;color:#04080a;
  font-size:clamp(64px,22.5vw,420px);line-height:.8;letter-spacing:-.05em;
  white-space:nowrap;text-align:center;
  margin:30px 0 -.09em;
  user-select:none;pointer-events:none;
}

/* ---------- responsive ---------- */
@media(max-width:1100px){
  .page-head{padding-right:150px}
  .page-char{height:130px}
}
@media(max-width:860px){
  .menu-btn{display:block}
  .wrap{grid-template-columns:1fr}
  .sidebar{position:fixed;left:0;top:64px;width:280px;z-index:30;background:var(--bg);
    transform:translateX(-102%);transition:transform .22s ease;box-shadow:20px 0 60px rgba(0,0,0,.5)}
  .sidebar.open{transform:none}
  .nav .desk{display:none}
  .foot-inner{grid-template-columns:1fr;gap:28px}
  .foot-legal{flex-direction:column;gap:8px}
}
@media(max-width:720px){
  .page-head{padding-right:0}
  .page-char{display:none}
}
@media (prefers-reduced-motion: reduce){
  *{transition:none!important;animation:none!important}
  html{scroll-behavior:auto}
}
"""

def slug_links(text: str) -> str:
    # README.md -> index.html ; NN-name.md(#anchor)? -> NN-name.html(#anchor)?
    text = re.sub(r'\]\(README\.md(#[\w-]+)?\)', r'](index.html\1)', text)
    text = re.sub(r'\]\((\d[\w-]+)\.md(#[\w-]+)?\)', r'](\1.html\2)', text)
    return text

def clean(md: str) -> str:
    md = re.sub(r'<!--.*?-->', '', md, flags=re.DOTALL)          # strip screenshot notes
    # keep image lines whose file actually exists in the repo, drop placeholders
    def img(m):
        return m.group(0) if (ROOT / m.group(2).strip()).exists() else ''
    md = re.sub(r'^\s*(!\[.*?\])\((.*?)\)\s*$', img, md, flags=re.M)
    md = re.sub(r'^\s*\*\*(Next|Previous)\b.*$', '', md, flags=re.M)  # own prev/next used instead
    md = '\n'.join(l for l in md.splitlines() if 'SCREENSHOTS.md' not in l)
    md = slug_links(md)
    md = re.sub(r'\n{3,}', '\n\n', md)
    return md.strip()

def sidebar(active: str) -> str:
    out = ['<nav class="sidebar" id="sb">']
    for g in GROUPS:
        out.append(f'<div class="grp">{g}</div>')
        for src, html, label, grp in PAGES:
            if grp != g:
                continue
            cls = ' class="active"' if html == active else ''
            out.append(f'<a href="{html}"{cls}>{label}</a>')
    out.append('</nav>')
    return '\n'.join(out)

def prevnext(idx: int) -> str:
    parts = ['<div class="pn">']
    if idx > 0:
        _, h, lbl, _ = PAGES[idx - 1]
        parts.append(f'<a class="prev" href="{h}"><div class="dir">← Previous</div><div class="lbl">{lbl}</div></a>')
    if idx < len(PAGES) - 1:
        _, h, lbl, _ = PAGES[idx + 1]
        parts.append(f'<a class="next" href="{h}"><div class="dir">Next →</div><div class="lbl">{lbl}</div></a>')
    parts.append('</div>')
    return '\n'.join(parts) if len(parts) > 2 else ''

def page_header(html: str, h1: str, grp: str) -> str:
    """Chapter header: kicker + display H1 + character accent. Home gets the hero instead."""
    if html == "index.html":
        return f'''<header class="home-hero">
      <div class="kicker">Say Less · Launch More · Feed The Hood</div>
      <h1>HoodTech <span class="lime">Docs</span></h1>
      <p class="lead">Launch a real token on Robinhood Chain from Telegram in about a minute. Everything the bot and the contracts do, explained in plain English.</p>
      <div class="hero-cta">
        <a class="pill pill-lime" href="{BOT}" target="_blank" rel="noopener">Launch bot</a>
        <a class="pill pill-ghost" href="05-bot-guide.html">Read the guide</a>
      </div>
      <div class="crew"><img src="assets/crew-banner.webp" width="3168" height="1344" loading="lazy" decoding="async" alt="The full Hood Tech crew on a neon night street"></div>
    </header>'''
    nn = html[:2]
    char, cls = HERO.get(html, ("", ""))
    char_img = f'<img class="page-char{cls}" src="{char}" alt="" aria-hidden="true" loading="lazy" decoding="async">' if char else ''
    return f'''<header class="page-head">
      <div class="kicker">{grp} · {nn}/08</div>
      <h1>{h1}</h1>
      {char_img}
    </header>'''

def footer_html() -> str:
    chapters = '\n'.join(
        f'        <li><a href="{h}">{lbl}</a></li>'
        for _, h, lbl, _ in PAGES
    )
    return f'''<footer>
  <div class="foot-inner">
    <div>
      <h4>Hood.Tech</h4>
      <p>The docs for the Telegram launchpad on Robinhood Chain. Deploy, lock and earn without leaving the chat.</p>
    </div>
    <div>
      <h4>Chapters</h4>
      <ul>
{chapters}
      </ul>
    </div>
    <div>
      <h4>Connect</h4>
      <ul>
        <li><a href="{BOT}" target="_blank" rel="noopener">Telegram Bot ↗</a></li>
        <li><a href="{COMMUNITY}" target="_blank" rel="noopener">Telegram Community ↗</a></li>
        <li><a href="../">Hood.Tech</a></li>
        <li><a href="{TWITTER}" target="_blank" rel="noopener">X / Twitter ↗</a></li>
      </ul>
    </div>
  </div>
  <div class="foot-legal">
    <span>© 2026 Hood Tech · All liquidity locked, all love kept</span>
    <span>Not financial advice. Tokens launched via Hood Tech are community assets.</span>
  </div>
  <div class="foot-word" aria-hidden="true">Hood.Tech</div>
</footer>'''

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#04080a">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:site_name" content="HoodTech Docs">
<meta property="og:image" content="{base}/assets/crew-banner.webp">
<link rel="icon" type="image/png" href="assets/logo-favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Luckiest+Guy&family=Baloo+2:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v=2">
</head>
<body>
<div class="grid-bg" aria-hidden="true"></div>
<div class="nav">
  <button class="menu-btn" aria-label="Menu" onclick="document.getElementById('sb').classList.toggle('open')">☰</button>
  <a class="brand" href="index.html">
    <img src="assets/logo-emblem.webp" alt="">
    <b>Hood<em>.</em>Tech</b> <small>Docs</small>
  </a>
  <div class="spacer"></div>
  <a class="top desk" href="../#top">← hood.tech</a>
  <a class="pill pill-ghost desk" href="{community}" target="_blank" rel="noopener">Community</a>
  <a class="pill pill-lime" href="{bot}" target="_blank" rel="noopener">Launch bot</a>
</div>
<div class="wrap">
  {sidebar}
  <main class="main">
    {header}
    <article class="content">
      {content}
    </article>
    {prevnext}
  </main>
</div>
{footer}
</body>
</html>
"""

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "styles.css").write_text(CSS, encoding="utf-8")

    # brand + character assets live in ./assets and ship with the site
    shutil.copytree(ASSETS_SRC, OUT / "assets", dirs_exist_ok=True)

    # screenshots (if any exist yet) so ![...](screenshots/x.png) lines resolve
    shots = [p for p in SCREENSHOTS_SRC.glob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")]
    if shots:
        (OUT / "screenshots").mkdir(exist_ok=True)
        for p in shots:
            shutil.copy(p, OUT / "screenshots" / p.name)

    md_engine = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"])

    for idx, (src, html, label, grp) in enumerate(PAGES):
        raw = (ROOT / src).read_text(encoding="utf-8")
        md_engine.reset()
        body = md_engine.convert(clean(raw))
        # page title from first H1, fallback to label; strip "NN — " prefix
        m = re.search(r'<h1[^>]*>(.*?)</h1>', body, flags=re.S)
        h1 = re.sub(r'<.*?>', '', m.group(1)).strip() if m else label
        h1 = re.sub(r'^\d+\s*[—-]\s*', '', h1)
        # the styled page header renders the H1 now — drop it from the body
        body = re.sub(r'<h1[^>]*>.*?</h1>\s*', '', body, count=1, flags=re.S)
        if html == "index.html":
            # tagline and intro line already live in the hero
            body = re.sub(r'<p><strong>Say Less.*?</strong></p>\s*', '', body, count=1, flags=re.S)
            body = re.sub(r'<p>Launch a real token on Robinhood Chain.*?</p>\s*', '', body, count=1, flags=re.S)
        title = h1 if "HoodTech Docs" in h1 else f"{h1} · HoodTech Docs"
        desc = f"{h1}. HoodTech — launch a token on Robinhood Chain from Telegram in about a minute."
        page = PAGE.format(title=title, desc=desc, base=BASE_URL,
                           sidebar=sidebar(html), header=page_header(html, h1, grp),
                           content=body, prevnext=prevnext(idx), footer=footer_html(),
                           site=SITE, bot=BOT, community=COMMUNITY)
        (OUT / html).write_text(page, encoding="utf-8")
        print(f"  {src:32} -> docs/{html}")

    print(f"\nBuilt {len(PAGES)} pages into {OUT}")

if __name__ == "__main__":
    main()
