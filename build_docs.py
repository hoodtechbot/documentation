#!/usr/bin/env python3
"""
Build the HoodTech / UnderTheHood docs into a static site styled to match hood.tech.

Reads the chapter markdown in this folder, renders each to a standalone HTML page
with a shared stylesheet, left sidebar, top nav, and prev/next footer, and writes
the result into ./docs (the GitHub Pages source folder).

Usage:  python build_docs.py
Deps:   pip install markdown
"""
import re
import shutil
from pathlib import Path
import markdown

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
ASSETS_SRC = ROOT.parent / "hoodtech-website" / "assets"

CUSTOM_DOMAIN = "www.underthehood.hood.tech"
SITE = "https://hood.tech"
BOT = "https://t.me/HoodTechBot"
COMMUNITY = "https://t.me/HoodTechRH"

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

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Luckiest+Guy&family=Baloo+2:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');
:root{
  --bg:#04080a; --panel:#0a1214; --panel2:#0c161a;
  --lime:#c9f31d; --lime-dim:#9dc40e; --cyan:#3ee6ff;
  --text:#e6efe9; --dim:#7d9088; --line:rgba(201,243,29,.16);
  --mono:'JetBrains Mono',ui-monospace,Consolas,monospace;
  --sans:'Baloo 2',system-ui,sans-serif;
  --disp:'Luckiest Guy',var(--sans);
  --sidebar:288px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:var(--bg);color:var(--text);font-family:var(--sans);
  font-size:16px;line-height:1.7;-webkit-font-smoothing:antialiased;
  background-image:radial-gradient(900px 500px at 82% -8%,rgba(201,243,29,.06),transparent 60%),
                   radial-gradient(700px 500px at 0% 100%,rgba(62,230,255,.05),transparent 55%);
  background-attachment:fixed;
}
a{color:var(--cyan);text-decoration:none}
a:hover{text-decoration:underline}

/* top nav */
.nav{
  position:sticky;top:0;z-index:40;display:flex;align-items:center;gap:18px;
  height:62px;padding:0 22px;background:rgba(4,8,10,.82);backdrop-filter:blur(12px);
  border-bottom:1px solid var(--line);
}
.brand{display:flex;align-items:center;gap:11px}
.brand img{width:30px;height:30px;object-fit:contain}
.brand b{font-family:var(--disp);font-weight:400;font-size:20px;color:#fff;letter-spacing:.04em}
.brand small{font-family:var(--mono);font-size:10px;letter-spacing:.34em;color:var(--lime);text-transform:uppercase}
.nav .spacer{flex:1}
.nav a.top{font-weight:600;font-size:14px;color:var(--dim)}
.nav a.top:hover{color:var(--text);text-decoration:none}
.pill{
  font-family:var(--disp);font-weight:400;letter-spacing:.06em;font-size:13px;
  padding:8px 15px;border-radius:999px;border:1px solid var(--line);color:var(--text);
}
.pill:hover{text-decoration:none;border-color:var(--lime)}
.pill-lime{background:var(--lime);color:#04080a;border-color:var(--lime)}
.pill-lime:hover{background:#d7ff34}
.menu-btn{display:none;background:none;border:1px solid var(--line);color:var(--text);
  border-radius:9px;width:40px;height:36px;font-size:18px;cursor:pointer}

/* layout */
.wrap{display:grid;grid-template-columns:var(--sidebar) 1fr;max-width:1320px;margin:0 auto}
.sidebar{
  position:sticky;top:62px;align-self:start;height:calc(100vh - 62px);overflow-y:auto;
  padding:26px 14px 60px 22px;border-right:1px solid var(--line);
}
.sidebar .grp{font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.2em;
  text-transform:uppercase;color:var(--dim);margin:22px 0 8px 10px}
.sidebar .grp:first-child{margin-top:0}
.sidebar a{
  display:block;padding:7px 12px;border-radius:8px;color:var(--dim);font-weight:600;
  font-size:14.5px;border-left:2px solid transparent;
}
.sidebar a:hover{color:var(--text);background:rgba(255,255,255,.03);text-decoration:none}
.sidebar a.active{color:var(--lime);background:rgba(201,243,29,.08);border-left-color:var(--lime)}

/* content */
.main{min-width:0;padding:44px clamp(20px,4vw,64px) 90px}
.content{max-width:760px}
.content h1{font-family:var(--disp);font-weight:400;font-size:clamp(30px,4vw,44px);
  line-height:1.1;letter-spacing:.01em;color:#fff;margin:.2em 0 .55em}
.content h2{font-family:var(--sans);font-weight:800;font-size:25px;letter-spacing:.01em;
  color:var(--lime);margin:2em 0 .5em;padding-top:.4em}
.content h3{font-family:var(--sans);font-weight:800;font-size:18px;letter-spacing:.02em;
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
.content pre{background:var(--panel);border:1px solid var(--line);border-radius:12px;
  padding:16px 18px;overflow-x:auto;margin:1.1em 0}
.content pre code{color:var(--text);background:none;border:none;padding:0;font-size:13px;line-height:1.7}
.content blockquote{margin:1.2em 0;padding:14px 20px;border-left:3px solid var(--lime);
  background:rgba(201,243,29,.05);border-radius:0 10px 10px 0;color:var(--text)}
.content blockquote p{margin:.3em 0}
.content hr{border:none;border-top:1px solid var(--line);margin:2.2em 0}
.content table{width:100%;border-collapse:collapse;margin:1.2em 0;font-size:14.5px;display:block;overflow-x:auto}
.content th,.content td{text-align:left;padding:11px 14px;border:1px solid var(--line);vertical-align:top}
.content th{background:rgba(201,243,29,.07);font-family:var(--sans);font-weight:800;
  color:var(--lime);font-size:12.5px;letter-spacing:.05em;text-transform:uppercase}
.content tr:nth-child(even) td{background:rgba(255,255,255,.02)}

/* prev / next */
.pn{display:flex;gap:14px;margin-top:56px;padding-top:26px;border-top:1px solid var(--line)}
.pn a{flex:1;padding:16px 18px;border:1px solid var(--line);border-radius:12px;
  background:var(--panel);color:var(--text)}
.pn a:hover{border-color:var(--lime);text-decoration:none;background:var(--panel2)}
.pn .dir{font-family:var(--mono);font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--dim)}
.pn .lbl{font-weight:700;font-size:15px;margin-top:4px;color:#fff}
.pn a.next{text-align:right}

footer{border-top:1px solid var(--line);padding:26px 22px;text-align:center;
  color:var(--dim);font-size:13px}
footer a{color:var(--dim)}

@media(max-width:860px){
  .menu-btn{display:block}
  .wrap{grid-template-columns:1fr}
  .sidebar{position:fixed;left:0;top:62px;width:280px;z-index:30;background:var(--bg);
    transform:translateX(-102%);transition:transform .22s ease;box-shadow:20px 0 60px rgba(0,0,0,.5)}
  .sidebar.open{transform:none}
  .nav .desk{display:none}
}
"""

def slug_links(text: str) -> str:
    # README.md -> index.html ; NN-name.md(#anchor)? -> NN-name.html(#anchor)?
    text = re.sub(r'\]\(README\.md(#[\w-]+)?\)', r'](index.html\1)', text)
    text = re.sub(r'\]\((\d[\w-]+)\.md(#[\w-]+)?\)', r'](\1.html\2)', text)
    return text

def clean(md: str) -> str:
    md = re.sub(r'<!--.*?-->', '', md, flags=re.DOTALL)          # strip screenshot notes
    md = re.sub(r'^\s*!\[.*?\]\(.*?\)\s*$', '', md, flags=re.M)   # strip image lines (no assets yet)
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

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" type="image/png" href="assets/logo-favicon.png">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<div class="nav">
  <button class="menu-btn" onclick="document.getElementById('sb').classList.toggle('open')">☰</button>
  <a class="brand" href="index.html">
    <img src="assets/logo-emblem.webp" alt="">
    <span><b>HoodTech</b> <small>Docs</small></span>
  </a>
  <div class="spacer"></div>
  <a class="top desk" href="{site}" target="_blank" rel="noopener">← hood.tech</a>
  <a class="pill desk" href="{community}" target="_blank" rel="noopener">Community</a>
  <a class="pill pill-lime" href="{bot}" target="_blank" rel="noopener">Launch bot</a>
</div>
<div class="wrap">
  {sidebar}
  <main class="main">
    <article class="content">
      {content}
      {prevnext}
    </article>
    <footer>
      HoodTech · Say Less · Launch More · Feed The Hood ·
      <a href="{site}" target="_blank" rel="noopener">hood.tech</a> ·
      <a href="{bot}" target="_blank" rel="noopener">@HoodTechBot</a>
    </footer>
  </main>
</div>
</body>
</html>
"""

def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "assets").mkdir(exist_ok=True)
    (OUT / "styles.css").write_text(CSS, encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "CNAME").write_text(CUSTOM_DOMAIN + "\n", encoding="utf-8")

    # bring over a couple of brand assets so the nav/favicon match the site
    for src_name, dst_name in [("logo-emblem-v01.webp", "logo-emblem.webp"),
                               ("logo-favicon-v01.png", "logo-favicon.png")]:
        s = ASSETS_SRC / src_name
        if s.exists():
            shutil.copy(s, OUT / "assets" / dst_name)

    md_engine = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"])

    for idx, (src, html, label, grp) in enumerate(PAGES):
        raw = (ROOT / src).read_text(encoding="utf-8")
        md_engine.reset()
        body = md_engine.convert(clean(raw))
        # page title from first H1, fallback to label; strip "NN — " prefix
        m = re.search(r'<h1[^>]*>(.*?)</h1>', body, flags=re.S)
        h1 = re.sub(r'<.*?>', '', m.group(1)).strip() if m else label
        h1 = re.sub(r'^\d+\s*[—-]\s*', '', h1)
        title = h1 if "HoodTech Docs" in h1 else f"{h1} · HoodTech Docs"
        desc = f"{h1}. HoodTech — launch a token on Robinhood Chain from Telegram in about a minute."
        page = PAGE.format(title=title, desc=desc, sidebar=sidebar(html),
                           content=body, prevnext=prevnext(idx),
                           site=SITE, bot=BOT, community=COMMUNITY)
        (OUT / html).write_text(page, encoding="utf-8")
        print(f"  {src:32} -> docs/{html}")

    print(f"\nBuilt {len(PAGES)} pages into {OUT}")

if __name__ == "__main__":
    main()
