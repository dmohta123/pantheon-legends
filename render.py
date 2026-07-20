#!/usr/bin/env python3
"""Renders index.html + one page per legend from data.json. Dark 'Pantheon' theme."""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = ROOT
PLAYERS_DIR = os.path.join(SITE, "players")
os.makedirs(PLAYERS_DIR, exist_ok=True)

with open(os.path.join(ROOT, "data.json"), encoding="utf-8") as f:
    DATA = json.load(f)

SECTIONS = [
    {"id": "golden-era", "title": "Golden Era", "range": "1950s – 1970s"},
    {"id": "modern-greats", "title": "Modern Greats", "range": "1980s – 2000s"},
    {"id": "contemporary-icons", "title": "Contemporary Icons", "range": "2000s – Present"},
    {"id": "sporting-icons", "title": "Sporting Icons", "range": "Beyond the Pitch"},
]

def e(s):
    return html.escape(s, quote=True)

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{cssroot}style.css">
</head>
<body>
"""

NAV = """<header class="site-header">
  <a class="brand" href="{root}index.html"><span class="brand-mark">P</span>Pantheon</a>
  <span class="brand-sub">Greatness, catalogued</span>
</header>
"""

FOOTER = """<footer class="site-footer">
  <p>Pantheon — a fan-made showcase of {count} legends across {sections} eras of sport.</p>
</footer>
{script}</body>
</html>
"""

SCRIPT_TAG = '<script src="{root}script.js"></script>\n'


def render_index():
    parts = [HEAD.format(title="Pantheon — Greatness, Catalogued",
                          desc="A sleek showcase of football's greatest players and sport's defining icons.",
                          cssroot="")]
    parts.append(NAV.format(root=""))

    parts.append('<main class="wrap">')
    parts.append('<section class="hero">')
    parts.append('<p class="eyebrow">Sport&rsquo;s Enduring Greats</p>')
    parts.append('<h1 class="hero-title">The Pantheon</h1>')
    parts.append('<p class="hero-lede">Twenty-three careers that changed how their sports were played — '
                  'from the first World Cup icons to the athletes still writing their chapters today.</p>')
    parts.append('<div class="stat-row">')
    parts.append(f'<div class="stat"><span class="stat-num">{len(DATA)}</span><span class="stat-label">Legends</span></div>')
    parts.append(f'<div class="stat"><span class="stat-num">{len(SECTIONS)}</span><span class="stat-label">Eras</span></div>')
    parts.append('<div class="stat"><span class="stat-num">70+</span><span class="stat-label">Years Spanned</span></div>')
    parts.append('</div>')
    parts.append('</section>')

    # filter tabs
    parts.append('<div class="filter-bar" role="tablist" aria-label="Filter by era">')
    parts.append('<button class="filter-pill is-active" data-filter="all">All</button>')
    for sec in SECTIONS:
        parts.append(f'<button class="filter-pill" data-filter="{sec["id"]}">{e(sec["title"])}</button>')
    parts.append('</div>')

    for sec in SECTIONS:
        entries = [d for d in DATA if d["section"] == sec["id"]]
        parts.append(f'<section class="legend-section" data-section="{sec["id"]}">')
        parts.append(f'<div class="section-head"><h2>{e(sec["title"])}</h2>'
                      f'<span class="section-range">{e(sec["range"])}</span></div>')
        parts.append('<div class="card-grid">')
        for d in entries:
            parts.append(f'''<a class="card" href="players/{d["slug"]}.html" style="--hue:{d["hue"]}">
  <div class="card-top">
    <div class="card-avatar">{e(d["initials"])}</div>
    <span class="card-num">{d["num"]}</span>
  </div>
  <h3>{e(d["name"])}</h3>
  <p class="card-org">{e(d["org"])}</p>
  <p class="card-years">{e(d["years"])}</p>
  <p class="card-title">{e(d["title"])}</p>
</a>''')
        parts.append('</div></section>')

    parts.append('</main>')
    parts.append(FOOTER.format(count=len(DATA), sections=len(SECTIONS), script=SCRIPT_TAG.format(root="")))

    with open(os.path.join(SITE, "index.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def render_player(d, idx):
    prev_d = DATA[idx - 1] if idx > 0 else DATA[-1]
    next_d = DATA[idx + 1] if idx < len(DATA) - 1 else DATA[0]

    parts = [HEAD.format(title=f"{e(d['name'])} — Pantheon",
                          desc=e(d["title"]),
                          cssroot="../")]
    parts.append(NAV.format(root="../"))

    parts.append(f'<main class="wrap profile" style="--hue:{d["hue"]}">')
    parts.append('<a class="back-link" href="../index.html">&larr; All legends</a>')

    parts.append('<section class="profile-hero">')
    parts.append(f'<div class="profile-avatar">{e(d["initials"])}</div>')
    parts.append('<div class="profile-meta">')
    parts.append(f'<span class="card-num">Legend No. {d["num"]}</span>')
    parts.append(f'<h1>{e(d["name"])}</h1>')
    parts.append(f'<p class="profile-org">{e(d["org"])} &middot; {e(d["years"])}</p>')
    parts.append(f'<p class="profile-title">{e(d["title"])}</p>')
    parts.append('</div>')
    parts.append('</section>')

    parts.append(f'<p class="profile-bio">{e(d["bio"])}</p>')

    parts.append('<h2 class="facts-head">Defining Moments</h2>')
    parts.append('<div class="facts-grid">')
    for fact in d["facts"]:
        parts.append(f'<div class="fact-card">{e(fact)}</div>')
    parts.append('</div>')

    parts.append('<nav class="prev-next">')
    parts.append(f'<a href="{prev_d["slug"]}.html"><span>&larr; Previous</span>{e(prev_d["name"])}</a>')
    parts.append(f'<a href="{next_d["slug"]}.html" class="next"><span>Next &rarr;</span>{e(next_d["name"])}</a>')
    parts.append('</nav>')

    parts.append('</main>')
    parts.append(FOOTER.format(count=len(DATA), sections=len(SECTIONS), script=SCRIPT_TAG.format(root="../")))

    with open(os.path.join(PLAYERS_DIR, f"{d['slug']}.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


# spread a distinct accent hue per card (evenly spaced around the color wheel)
for i, d in enumerate(DATA):
    d["hue"] = (i * 47) % 360

render_index()
for i, d in enumerate(DATA):
    render_player(d, i)

print(f"Rendered index.html + {len(DATA)} player pages into {SITE}")
