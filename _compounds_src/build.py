#!/usr/bin/env python3
"""Build the compounds library: compounds/index.html and compounds/<slug>.html.

Run from anywhere:  python3 _compounds_src/build.py
Edit data.py (content) or refs.json (citations), then rebuild and commit.
"""
import html
import json
import os
import re
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "compounds")
sys.path.insert(0, HERE)
import data  # noqa: E402

REFS = json.load(open(os.path.join(HERE, "refs.json"), encoding="utf-8"))
BY_SLUG = {c["slug"]: c for c in data.COMPOUNDS}
REVIEWED = date.today().strftime("%b %-d, %Y")
E = html.escape

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E"
           "%3Crect width='100' height='100' rx='22' fill='%23060509'/%3E%3Ctext x='50' y='68' "
           "font-family='Georgia, serif' font-weight='700' font-size='56' fill='%23c4b5fd' "
           "text-anchor='middle'%3EP%3C/text%3E%3C/svg%3E")

DISCLAIMER = ("<p><b>Educational use only.</b> This library summarizes published research for education. "
              "It is not medical advice, it does not recommend using any compound, and nothing here is a dosing "
              "guide. Many compounds listed are not approved for human use. Talk to a qualified healthcare "
              "professional about any health decision.</p>"
              "<p><b>About the sources.</b> Every claim links to its source. Evidence labels describe how much "
              "human research exists, not whether something works or is safe for you.</p>")


def page(title, desc, canonical, body, depth=1):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="https://pyreresearch.com/og-image.png">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{up}compounds/compounds.css">
</head>
<body>
<nav class="nav">
  <div class="nav-inner">
    <a class="nav-brand" href="{up}index.html"><span class="nav-mark">P</span><span class="nav-brand-text">PYRE<span>.</span></span></a>
    <div class="nav-links">
      <a href="{up}index.html">Home</a>
      <a href="{up}compounds/index.html">Compounds</a>
      <a href="{up}calculators.html">Tools</a>
    </div>
    <a class="nav-cta" href="{data.SKOOL_JOIN}" target="_blank" rel="noopener noreferrer">Join the Skool &rarr;</a>
  </div>
</nav>
{body}
<footer>
  {DISCLAIMER}
  <div class="copyright">&copy; 2026 PYRE &mdash; pyreresearch.com</div>
</footer>
</body>
</html>
"""


def ref_html(key):
    if key in data.WEB_REFS:
        r = data.WEB_REFS[key]
        return (f'{E(r["title"])}. <span class="ref-src">{E(r["source"])}, {E(r["year"])}.</span> '
                f'<a href="{E(r["url"])}" target="_blank" rel="noopener noreferrer">Source</a>'), "Official"
    r = REFS[key]
    types = r.get("types", [])
    if any("Randomized" in t for t in types):
        tag = "Randomized trial"
    elif any(t in ("Review", "Systematic Review", "Meta-Analysis") for t in types):
        tag = "Review"
    elif any("Clinical Trial" in t for t in types):
        tag = "Clinical trial"
    else:
        tag = "Study"
    links = f'<a href="https://pubmed.ncbi.nlm.nih.gov/{r["pmid"]}/" target="_blank" rel="noopener noreferrer">PubMed</a>'
    if r.get("doi"):
        links += f' &middot; <a href="https://doi.org/{E(r["doi"])}" target="_blank" rel="noopener noreferrer">DOI</a>'
    return (f'{E(r["authors"])} {E(r["title"])}. <i>{E(r["journal"])}</i>. {E(str(r["year"]))}. {links}'), tag


def render_text(text, order):
    """Escape text and turn [[key]] markers into numbered citation links."""
    out = []
    pos = 0
    for m in re.finditer(r"\s*\[\[([^\]]+)\]\]", text):
        out.append(E(text[pos:m.start()]))
        key = m.group(1)
        if key not in REFS and key not in data.WEB_REFS:
            raise SystemExit(f"Unknown citation {key!r}")
        if key not in order:
            order.append(key)
        n = order.index(key) + 1
        out.append(f'<sup class="cite"><a href="#ref-{n}">[{n}]</a></sup>')
        pos = m.end()
    out.append(E(text[pos:]))
    return "".join(out)


def badge(level):
    ev = data.EVIDENCE[level]
    return f'<span class="badge tone-{ev["tone"]}">{E(ev["label"])}</span>'


def compound_page(c):
    order = []
    cat = data.CATEGORIES[c["category"]]
    ev = data.EVIDENCE[c["evidence"]]

    def paras(items):
        return "".join(f"<p>{render_text(t, order)}</p>" for t in items)

    def bullets(items):
        return "<ul>" + "".join(f"<li>{render_text(t, order)}</li>" for t in items) + "</ul>"

    overview = paras(c["overview"])
    mechanism = paras(c["mechanism"])
    findings = bullets(c["findings"])
    safety = bullets(c["safety"])

    refs = ""
    for i, key in enumerate(order, 1):
        body, tag = ref_html(key)
        refs += f'<li id="ref-{i}"><span class="ref-tag">{E(tag)}</span> {body}</li>'

    related = ""
    for slug in c.get("related", []):
        r = BY_SLUG[slug]
        related += (f'<a class="rel-card" href="{slug}.html"><span class="rel-name">{E(r["name"])}</span>'
                    f'<span class="rel-kind">{E(r["kind"])}</span></a>')

    aka = ", ".join(c.get("aka", []))
    body = f"""
<main class="wrap article">
  <div class="crumbs"><a href="index.html">Compounds</a> <span>/</span> <a href="index.html?cat={c['category']}">{E(cat['label'])}</a></div>
  <header class="article-head">
    <h1>{E(c['name'])}</h1>
    {f'<div class="aka">Also known as {E(aka)}</div>' if aka else ''}
    <p class="tagline">{E(c['tagline'])}</p>
  </header>

  <section class="facts">
    <div class="fact"><span class="k">Type</span><span class="v">{E(c['kind'])}</span></div>
    <div class="fact"><span class="k">Category</span><span class="v">{E(cat['label'])}</span></div>
    <div class="fact"><span class="k">Regulatory status</span><span class="v">{E(c['status'])}</span></div>
    <div class="fact"><span class="k">Evidence level</span><span class="v">{badge(c['evidence'])}<span class="ev-desc">{E(ev['desc'])}</span></span></div>
  </section>

  <nav class="toc">
    <a href="#overview">Overview</a><a href="#mechanism">How it works</a><a href="#research">Research</a><a href="#safety">Safety</a><a href="#references">References</a>
  </nav>

  <section id="overview" class="block"><h2>Overview</h2>{overview}</section>
  <section id="mechanism" class="block"><h2>How it works</h2>{mechanism}</section>
  <section id="research" class="block"><h2>What the research shows</h2>{findings}</section>
  <section id="safety" class="block"><h2>Safety and unknowns</h2>{safety}</section>

  <section class="skool-box">
    <div class="kicker">Go deeper in Peptides 101</div>
    <h2>{E(c['name'])} in the Classroom</h2>
    <p>The full breakdown lives in <b>{E(cat['course'])}</b> inside my Skool community, with the context, Q&amp;A and updates that don't fit on one page.</p>
    <a class="btn-primary" href="{E(cat['url'])}" target="_blank" rel="noopener noreferrer">Open {E(cat['course'])} &rarr;</a>
  </section>

  {f'<section class="block"><h2>Related compounds</h2><div class="rel-grid">{related}</div></section>' if related else ''}

  <section id="references" class="block refs"><h2>References</h2><ol>{refs}</ol>
    <p class="reviewed">Last reviewed {REVIEWED}.</p>
  </section>
</main>
"""
    desc = f"{c['name']}: {c['tagline']}"
    return page(f"{c['name']} — PYRE Compounds Library", desc,
                f"https://pyreresearch.com/compounds/{c['slug']}.html", body)


def index_page():
    chips = '<button class="chip active" data-cat="all">All</button>' + "".join(
        f'<button class="chip" data-cat="{k}">{E(v["label"])}</button>' for k, v in data.CATEGORIES.items()
        if any(c["category"] == k for c in data.COMPOUNDS))
    levels = "".join(f'<li>{badge(k)} <span>{E(v["desc"])}</span></li>' for k, v in data.EVIDENCE.items())
    cards = ""
    for c in sorted(data.COMPOUNDS, key=lambda x: x["name"].lower()):
        search = " ".join([c["name"], *c.get("aka", []), c["kind"], c["tagline"]]).lower()
        cards += f"""
    <a class="card" href="{c['slug']}.html" data-cat="{c['category']}" data-search="{E(search)}">
      <div class="card-top"><span class="card-cat">{E(data.CATEGORIES[c['category']]['label'])}</span>{badge(c['evidence'])}</div>
      <h3>{E(c['name'])}</h3>
      <div class="card-kind">{E(c['kind'])}</div>
      <p>{E(c['tagline'])}</p>
    </a>"""
    body = f"""
<header class="lib-hero">
  <div class="wrap">
    <div class="eyebrow">Research library</div>
    <h1>Compounds</h1>
    <p class="lib-sub">Plain-English summaries of what each compound is, how it works and what published studies actually show, with every claim linked to its source.</p>
    <div class="search-row">
      <input id="q" type="search" placeholder="Search {len(data.COMPOUNDS)} compounds, e.g. GLP-1, tendon, mitochondria" aria-label="Search compounds">
    </div>
    <div class="chips" role="tablist">{chips}</div>
  </div>
</header>
<main class="wrap">
  <div class="grid" id="grid">{cards}
  </div>
  <p class="empty" id="empty" hidden>No compounds match that search.</p>

  <section class="levels">
    <h2>How to read the evidence labels</h2>
    <ul>{levels}</ul>
  </section>
</main>
<script>
(function () {{
  var q = document.getElementById('q'), cards = [].slice.call(document.querySelectorAll('.card'));
  var chips = [].slice.call(document.querySelectorAll('.chip')), empty = document.getElementById('empty');
  var cat = new URLSearchParams(location.search).get('cat') || 'all';
  function apply() {{
    var term = q.value.trim().toLowerCase(), shown = 0;
    cards.forEach(function (c) {{
      var ok = (cat === 'all' || c.dataset.cat === cat) && (!term || c.dataset.search.indexOf(term) !== -1);
      c.hidden = !ok; if (ok) shown++;
    }});
    chips.forEach(function (b) {{ b.classList.toggle('active', b.dataset.cat === cat); }});
    empty.hidden = shown !== 0;
  }}
  chips.forEach(function (b) {{ b.addEventListener('click', function () {{ cat = b.dataset.cat; apply(); }}); }});
  q.addEventListener('input', apply);
  apply();
}})();
</script>
"""
    return page("Compounds Library — PYRE",
                "Research summaries of peptides and related compounds: mechanism, evidence level and citations.",
                "https://pyreresearch.com/compounds/", body)


def main():
    os.makedirs(OUT, exist_ok=True)
    for c in data.COMPOUNDS:
        for s in c.get("related", []):
            assert s in BY_SLUG, (c["slug"], s)
        with open(os.path.join(OUT, c["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(compound_page(c))
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_page())
    print(f"Built {len(data.COMPOUNDS)} compound pages + index in {OUT}")


if __name__ == "__main__":
    main()
