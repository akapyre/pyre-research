#!/usr/bin/env python3
"""Build the compounds library: compounds/index.html and compounds/<slug>.html.

Run from anywhere:  python3 _compounds_src/build.py
Edit data.py (content) or refs.json (citations), then rebuild and commit.
Category icons are from Lucide (ISC license, see icons/LICENSE-lucide).
Structure drawings need RDKit (pip install rdkit); SMILES are in structures.json.
Shop links are in vendors.py.
"""
import html
import json
import math
import os
import re
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "compounds")
sys.path.insert(0, HERE)
import data  # noqa: E402
import vendors  # noqa: E402

STRUCTS = json.load(open(os.path.join(HERE, "structures.json"), encoding="utf-8"))
MAX_ATOMS = 130  # bigger molecules draw as an unreadable tangle; show the chain or icon instead


def structure_svg(slug):
    st = STRUCTS.get(slug)
    if not st:
        return None
    from rdkit import Chem
    from rdkit.Chem import rdDepictor
    from rdkit.Chem.Draw import rdMolDraw2D
    mol = Chem.MolFromSmiles(st["smiles"])
    if mol is None or mol.GetNumHeavyAtoms() > MAX_ATOMS:
        return None
    rdDepictor.SetPreferCoordGen(True)
    rdDepictor.Compute2DCoords(mol)
    d = rdMolDraw2D.MolDraw2DSVG(420, 360)
    o = d.drawOptions()
    o.clearBackground = False
    o.bondLineWidth = 1.6
    o.padding = 0.06
    o.minFontSize = 9
    o.maxFontSize = 13
    o.setAtomPalette({0: (1, 1, 1), 6: (1, 1, 1), 7: (0.65, 0.75, 1), 8: (1, 0.62, 0.7),
                      16: (1, 0.86, 0.45), 15: (1, 0.75, 0.4), 9: (0.6, 1, 0.8), 35: (0.9, 0.6, 0.4), 1: (1, 1, 1)})
    d.DrawMolecule(mol)
    d.FinishDrawing()
    svg = d.GetDrawingText()
    svg = re.sub(r"<\?xml[^>]*>\s*", "", svg)
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r"<rect[^>]*style='opacity:1.0;fill:#FFFFFF[^>]*>\s*</rect>", "", svg)
    svg = svg.replace("<svg ", f'<svg class="mol" role="img" aria-label="{E(BY_SLUG[slug]["name"])} 2D structure" ', 1)
    svg = re.sub(r"width='420px' height='360px'", "", svg)
    return svg


def shop_url(k, p):
    """A listing is a path under the shop's /product/ base, or a full URL (for products with no slug)."""
    url = p if p.startswith("https://") else vendors.SHOPS[k]["base"] + p
    return E(url + ("&" if "?" in url else "?") + "ref=" + vendors.CODE)


def shop_box(slug):
    li = vendors.LISTINGS.get(slug)
    if not li:
        return ""
    links = "".join(
        f'<a class="shop" href="{shop_url(k, p)}" target="_blank" rel="sponsored noopener noreferrer">'
        f'{E(vendors.SHOPS[k]["name"])} <span>&rarr;</span></a>' for k, p in li.items())
    return (f'<div class="shops"><div class="mini-h">where i source it <span>affiliate links</span></div>'
            f'<div class="shop-row">{links}</div>'
            f'<div class="code">use code <b>{vendors.CODE}</b> at checkout</div></div>')

REFS = json.load(open(os.path.join(HERE, "refs.json"), encoding="utf-8"))
# Extra compound batches live in extra/batch*.py (NEW_COMPOUNDS, NEW_REFS, NEW_WEB_REFS).
import glob, runpy  # noqa: E402
for _f in sorted(glob.glob(os.path.join(HERE, "extra", "batch*.py"))):
    _d = runpy.run_path(_f)
    data.COMPOUNDS.extend(_d["NEW_COMPOUNDS"])
    REFS.update(_d["NEW_REFS"])
    data.WEB_REFS.update(_d["NEW_WEB_REFS"])
# Tanning section and Melanotan names (Dec 27, 2026)
for _c in data.COMPOUNDS:
    if _c["slug"] == "afamelanotide":
        _c["name"] = "Melanotan 1 (Afamelanotide)"
        _c["aka"] = ["Melanotan I", "Melanotan 1", "MT-1", "MT1", "Afamelanotide", "Scenesse", "[Nle4, D-Phe7]-alpha-MSH"]
        _c["category"] = "tanning"
    elif _c["slug"] == "melanotan-ii":
        _c["name"] = "Melanotan 2 (Melanotan II)"
        _c["aka"] = ["Melanotan II", "Melanotan 2", "MT-2", "MT2", "MT-II"]
        _c["category"] = "tanning"
# Blend pages, built from each ingredient's own cited research (Dec 27, 2026)
_by = {c["slug"]: c for c in data.COMPOUNDS}
def _join(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
for _slug, _name, _parts, _other, _md in data.BLENDS:
    _cs = [_by[p] for p in _parts]
    _names = [c["name"] for c in _cs] + _other
    data.COMPOUNDS.append({
        "slug": _slug, "name": _name, "aka": [_join(_names)], "category": "blend", "evidence": "blend",
        "kind": f"Blend of {len(_names)} compounds in one vial",
        "status": "Not approved for human use; no published study tests this combination",
        "tagline": f"{_join(_names)} combined in one vial. Each ingredient's research is summarized below.",
        "overview": [f"{_name} combines {_join(_names)} in one vial.",
                     "No published study has tested this combination, so everything below describes each ingredient on its own. "
                     "Each ingredient has its own page with the full research."],
        "mechanism": [f"{c['name']}: {c['mechanism'][0]}" for c in _cs],
        "findings": [f"{c['name']}: {c['findings'][0]}" for c in _cs],
        "safety": [f"{c['name']}: {c['safety'][0]}" for c in _cs],
        "related": list(dict.fromkeys(_parts)),
    })
# Common, brand and street names (Dec 31, 2026): see common_names.py
import common_names  # noqa: E402
def _in_name(n, name):
    return re.search(r"(?<![A-Za-z0-9])" + re.escape(n.lower()) + r"(?![A-Za-z0-9])", name.lower()) is not None
for _c in data.COMPOUNDS:
    _nick = common_names.NICK.get(_c["slug"])
    if _nick:  # nickname first, clinical name after: "Masteron (Drostanolone)"
        _base = re.sub(r"\s*\(.*\)\s*$", "", _c["name"]) or _c["name"]
        _c["name"] = f"{_nick} ({_base})"
        _c["nick"], _c["clinical"] = _nick, _base
    _common = [n for n in common_names.COMMON.get(_c["slug"], []) if not _nick or not _in_name(n, _c["name"])]
    _c["common"] = _common
    _low = {n.lower() for n in common_names.COMMON.get(_c["slug"], [])} | ({_nick.lower()} if _nick else set())
    _c["aka"] = [a for a in _c.get("aka", []) if a.lower() not in _low]
    _c["title_names"] = [n for n in common_names.TITLE.get(_c["slug"], []) if not _in_name(n, _c["name"])]
def base_name(c):
    """Page name without its parenthetical, e.g. 'Drostanolone (drostanolone propionate)' -> 'Drostanolone'."""
    return re.sub(r"\s*\(.*\)\s*$", "", c["name"]) or c["name"]
def seo_name(c):
    """Name for titles and descriptions, with the names people search: 'Drostanolone (Masteron)'."""
    if not c.get("title_names"):
        return c["name"]
    if c.get("nick"):
        return f"{c['nick']}, {', '.join(c['title_names'])} ({c['clinical']})"
    return f"{base_name(c)} ({', '.join(c['title_names'])})"
BY_SLUG = {c["slug"]: c for c in data.COMPOUNDS}
TODAY = date.today()
E = html.escape
LADDER = ["lab", "animal", "human", "approved"]
LADDER_FILL = {"blend": 0, "preclinical": 2, "limited": 2.5, "trials": 3, "approved": 4}

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E"
           "%3Crect width='100' height='100' rx='22' fill='%23060509'/%3E%3Ctext x='50' y='68' "
           "font-family='Georgia, serif' font-weight='700' font-size='56' fill='%23c4b5fd' "
           "text-anchor='middle'%3EP%3C/text%3E%3C/svg%3E")

DISCLAIMER = ("<p><b>educational use only.</b> This library summarizes published research for education. "
              "It is not medical advice, it does not recommend using any compound, and nothing here is a dosing "
              "guide. Many compounds listed are not approved for human use. Talk to a qualified healthcare "
              "professional about any health decision.</p>"
              "<p><b>about the sources.</b> Every claim links to its source. The evidence ladder shows how far the "
              "research has reached, not whether something works or is safe for you.</p>"
              "<p><b>affiliate disclosure.</b> Shop links on these pages are affiliate links. If you buy through them, "
              "I may earn a commission at no extra cost to you.</p>")


def icon(name, size=24, cls="ico"):
    svg = open(os.path.join(HERE, "icons", name + ".svg"), encoding="utf-8").read()
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{inner.strip()}</svg>')


def chain_svg(c, w=320, h=150):
    """Glowing line drawing: the peptide's own residue chain, or its category icon."""
    seq = c.get("sequence")
    if not seq:
        return f'<div class="art-icon">{icon(data.CATEGORIES[c["category"]]["icon"], 72)}</div>'
    res = seq.split()
    n = len(res)
    rows = 1 if n <= 8 else 2
    per = math.ceil(n / rows)
    gap = min(44, (w - 40) / max(per - 1, 1))
    r = 13 if n <= 8 else 11
    pts = []
    for i, _ in enumerate(res):
        row, col = divmod(i, per)
        if row % 2:
            col = per - 1 - col
        x = (w - gap * (per - 1)) / 2 + col * gap
        base = h / 2 if rows == 1 else (h / 2 - 28 + row * 56)
        y = base + (-10 if i % 2 else 10)
        pts.append((x, y))
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    nodes = "".join(
        f'<g><circle cx="{x:.1f}" cy="{y:.1f}" r="{r if len(t) < 3 else r + 3}"/>'
        f'<text x="{x:.1f}" y="{y + 3.6:.1f}">{E(t)}</text></g>' for (x, y), t in zip(pts, res))
    return (f'<svg class="chain" viewBox="0 0 {w} {h}" role="img" aria-label="{E(c["name"])} residue chain: {E(seq)}">'
            f'<path d="{path}"/>{nodes}</svg>')


def ladder(level, big=False):
    fill = LADDER_FILL[level]
    cells = ""
    for i, name in enumerate(LADDER, 1):
        state = "on" if i <= fill else ("half" if i - 0.5 == fill else "")
        cells += f'<span class="rung {state}"><i></i><b>{name}</b></span>'
    return f'<span class="ladder{" big" if big else ""}" title="{E(data.EVIDENCE[level]["label"])}">{cells}</span>'


# Cloudflare Web Analytics beacon, exactly as Jake pasted it (Dec 28, 2026)
CF_BEACON = '<!-- Cloudflare Web Analytics --><script type=\'module\' src=\'https://static.cloudflareinsights.com/beacon.min.js\' data-cf-beacon=\'{"token": "51d80fa80686427d8d39058a47a852fe"}\'></script><!-- End Cloudflare Web Analytics -->'

def page(title, desc, canonical, body, cls="", head_extra=""):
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
<meta property="og:site_name" content="PYRE Research">
<link rel="icon" href="{FAVICON}">{head_extra}
<link rel="stylesheet" href="../compounds/compounds.css">
</head>
<body class="{cls}">
<div class="bg-grid" aria-hidden="true"></div>
<nav class="nav">
  <div class="nav-inner">
    <a class="brand" href="../index.html">pyre<span>.</span></a>
    <div class="nav-links">
      <a href="../index.html">home</a>
      <a href="../compounds/index.html" class="here">compounds</a>
      <a href="../stacks.html">stacks</a>
      <a href="../protocols.html">protocols</a>
      <a href="../interactions.html">interactions</a>
      <a href="../calculators.html">tools</a>
    </div>
    <a class="nav-cta" href="{data.SKOOL_JOIN}" target="_blank" rel="noopener noreferrer">join the skool <span>&rarr;</span></a>
  </div>
</nav>
{body}
<footer>
  {DISCLAIMER}
  <div class="copyright">&copy; 2026 pyre &middot; pyreresearch.com</div>
</footer>
{CF_BEACON}
</body>
</html>
"""


def ref_html(key):
    if key in data.WEB_REFS:
        r = data.WEB_REFS[key]
        return (f'{E(r["title"])}. <span class="ref-src">{E(r["source"])}, {E(r["year"])}.</span> '
                f'<a href="{E(r["url"])}" target="_blank" rel="noopener noreferrer">source</a>'), "official", r["year"]
    r = REFS[key]
    types = r.get("types", [])
    if any("Randomized" in t for t in types):
        tag = "randomized"
    elif any(t in ("Review", "Systematic Review", "Meta-Analysis") for t in types):
        tag = "review"
    elif any("Clinical Trial" in t for t in types):
        tag = "trial"
    else:
        tag = "study"
    links = f'<a href="https://pubmed.ncbi.nlm.nih.gov/{r["pmid"]}/" target="_blank" rel="noopener noreferrer">pubmed</a>'
    if r.get("doi"):
        links += f' &middot; <a href="https://doi.org/{E(r["doi"])}" target="_blank" rel="noopener noreferrer">doi</a>'
    return (f'{E(r["authors"])} {E(r["title"])}. <i>{E(r["journal"])}</i>. {E(str(r["year"]))}. {links}'), tag, r["year"]


def render_text(text, order):
    out, pos = [], 0
    for m in re.finditer(r"\s*\[\[([^\]]+)\]\]", text):
        out.append(E(text[pos:m.start()]))
        key = m.group(1)
        if key not in REFS and key not in data.WEB_REFS:
            raise SystemExit(f"Unknown citation {key!r}")
        if key not in order:
            order.append(key)
        n = order.index(key) + 1
        out.append(f'<sup class="cite"><a href="#ref-{n}">{n}</a></sup>')
        pos = m.end()
    out.append(E(text[pos:]))
    return "".join(out)


def head2(anchor, title, sub):
    return (f'<div class="h2row"><h2 class="glow-soft">{title}</h2><span class="sub">{sub}</span>'
            f'<a class="anchor" href="#{anchor}" aria-label="link to {title}">#</a></div>')


def compound_page(c):
    order = []
    cat = data.CATEGORIES[c["category"]]
    sk_course, sk_url = data.SKOOL_LESSONS.get(c["slug"], (cat["course"], cat["url"]))
    ev = data.EVIDENCE[c["evidence"]]
    if "md=" not in sk_url:  # a bare course link reopens whatever lesson Skool last showed
        sk_url = data.SKOOL_CLASSROOM

    overview = "".join(f"<p>{render_text(t, order)}</p>" for t in c["overview"])
    mechanism = "".join(f"<p>{render_text(t, order)}</p>" for t in c["mechanism"])
    methods = "".join(f'<li><span class="mk">&#9670;</span><span>{render_text(t, order)}</span></li>' for t in c.get("methods", []))
    findings = "".join(f'<li><span class="mk">&rsaquo;</span><span>{render_text(t, order)}</span></li>' for t in c["findings"])
    safety = "".join(f'<li><span class="mk">&minus;</span><span>{render_text(t, order)}</span></li>' for t in c["safety"])

    refs, tags, years = "", [], []
    for i, key in enumerate(order, 1):
        body, tag, year = ref_html(key)
        tags.append(tag)
        years.append(int(year))
        refs += f'<li id="ref-{i}"><span class="ref-tag">{E(tag)}</span> {body}</li>'
    stats = [f"{len(order)} cited"]
    if tags.count("randomized"):
        stats.append(f'{tags.count("randomized")} randomized')
    if tags.count("review"):
        stats.append(f'{tags.count("review")} review' + ("s" if tags.count("review") > 1 else ""))
    stats.append(f"newest {max(years)}")

    related = "".join(
        f'<a class="rel" href="{s}.html"><span class="rel-name">{E(BY_SLUG[s]["name"])} <span>&rarr;</span></span>'
        f'<span class="rel-kind">{E(BY_SLUG[s]["kind"])}</span></a>' for s in c.get("related", []))

    aka = ", ".join(c.get("aka", []))
    mol = structure_svg(c["slug"])
    body = f"""
<div class="secbar">
  <div class="secbar-inner">
    <span class="sec-name">{E(c['name'])} <em>{E(cat['label'].lower())}</em></span>
    <nav class="sec-links"><a href="#overview" class="dot">overview</a><a href="#mechanism">mechanism</a>{'<a href="#methods">methods</a>' if c.get("methods") else ''}<a href="#research">research</a><a href="#safety">safety</a><a href="#references">references</a></nav>
  </div>
</div>
<main class="wrap" style="--glow:{cat['glow']}">
  <article class="panel hero">
    <div class="crumbs"><a class="pill" href="index.html?cat={c['category']}">&larr; {E(cat['label'].lower())}</a><span>{E(c['kind'].lower())}</span></div>
    <h1 class="glow">{E(c['name'])}<span class="dot">.</span></h1>
    {('<div class="common">commonly called ' + ', '.join(f'<b>{E(n)}</b>' for n in c['common']) + '</div>') if c.get('common') else ''}{f'<div class="aka">also known as {E(aka)}</div>' if aka else ''}
    <div class="hero-grid">
      <div class="hero-col">
        <div class="mini-h">what it is</div>
        <p class="tagline">{E(c['tagline'])}</p>
        <dl class="facts">
          <div><dt>type</dt><dd>{E(c['kind'])}</dd></div>
          <div><dt>status</dt><dd>{E(c['status'])}</dd></div>
          <div><dt>category</dt><dd>{E(cat['label'])}</dd></div>
        </dl>
      </div>
      <div class="hero-col">
        <div class="mini-h">evidence <span>{' &middot; '.join(stats)}</span></div>
        {ladder(c['evidence'], big=True)}
        <p class="ev-note"><b>{E(ev['label'])}.</b> {E(ev['desc'])}</p>
        <a class="skool-mini" href="{E(sk_url)}" target="_blank" rel="noopener noreferrer">
          <span><b>go deeper in peptides 101</b><small>{E(sk_course)} &middot; skool classroom</small></span><span class="go">open &rarr;</span>
        </a>
        {shop_box(c['slug'])}
      </div>
      <div class="art{' has-mol' if mol else ''}">{mol or chain_svg(c)}{'<span class="art-cap">2D structure</span>' if mol else ''}</div>
    </div>
  </article>

  <section id="overview" class="block">{head2('overview', 'overview', 'what it is, in brief')}{overview}</section>
  <section id="mechanism" class="block">{head2('mechanism', 'mechanism', 'how it acts')}{mechanism}</section>
  {f'<section id="methods" class="block">' + head2('methods', 'methods', 'how it was studied') + f'<ul class="marks">{methods}</ul></section>' if methods else ''}
  <section id="research" class="block">{head2('research', 'research', 'what the studies found')}<ul class="marks">{findings}</ul></section>
  <section id="safety" class="block">{head2('safety', 'safety', 'risks and unknowns, not medical advice')}<ul class="marks neg">{safety}</ul></section>

  <section class="panel skool-box join-box">
    <div class="mini-h">// peptides 101</div>
    <h2 class="glow">Join Peptides 101<span class="dot">.</span></h2>
    <p>{('Dosing and reconstitution for ' + E(c['name']) + ' live') if sk_course in ('Dosing/Guides', 'Supplements') else 'The full ' + E(c['name']) + ' breakdown lives'} in <b>{E(sk_course)}</b> inside Peptides 101, my Skool community. The classroom also covers stacking, GLPs, nootropics, bioregulators and more, with a community to ask questions about what you're researching.</p>
    <a class="btn" href="{data.SKOOL_JOIN}" target="_blank" rel="noopener noreferrer">join peptides 101 &rarr;</a>
    <p class="member-link">already a member? <a href="{E(sk_url)}" target="_blank" rel="noopener noreferrer">open {E(sk_course.lower())} &rarr;</a></p>
  </section>

  {f'<section class="block">{head2("related", "related", "same pathways or questions")}<div class="rel-grid">{related}</div></section>' if related else ''}

  <section id="references" class="block refs">{head2('references', 'references', 'every source on this page')}<ol>{refs}</ol>
    <p class="reviewed">checked {TODAY.isoformat()}</p>
  </section>
</main>
"""
    url = f"https://pyreresearch.com/compounds/{c['slug']}.html"
    title = f"{seo_name(c)}: Mechanism, Research & Safety | PYRE Research"
    also = [n for n in c.get("common", []) if n not in c.get("title_names", []) and not _in_name(n, c["name"])][:3]
    desc = f"{seo_name(c)}{', also called ' + ', '.join(also) if also else ''}: {c['tagline']}"
    return page(title, desc, url, body, cls="cpage", head_extra=json_ld(c, title, desc, url, cat))


def json_ld(c, title, desc, url, cat):
    """Structured data so search engines read the page as an article inside the library."""
    graph = [
        {"@type": "Article", "@id": url + "#article", "headline": f"{c['name']}: mechanism, research and safety",
         "name": title, "description": desc, "url": url, "mainEntityOfPage": url,
         "inLanguage": "en", "dateModified": TODAY.isoformat(),
         "image": "https://pyreresearch.com/og-image.png",
         "about": {"@type": "Thing", "name": c["name"], **({"alternateName": c.get("common", []) + c.get("aka", [])} if c.get("common") or c.get("aka") else {})},
         "author": {"@type": "Organization", "name": "PYRE Research", "url": "https://pyreresearch.com/"},
         "publisher": {"@type": "Organization", "name": "PYRE Research", "url": "https://pyreresearch.com/"},
         "isPartOf": {"@type": "WebSite", "name": "PYRE Research", "url": "https://pyreresearch.com/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://pyreresearch.com/"},
            {"@type": "ListItem", "position": 2, "name": "Compounds", "item": "https://pyreresearch.com/compounds/"},
            {"@type": "ListItem", "position": 3, "name": cat["label"], "item": f"https://pyreresearch.com/compounds/?cat={c['category']}"},
            {"@type": "ListItem", "position": 4, "name": c["name"], "item": url}]},
    ]
    blob = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return f'\n<script type="application/ld+json">{blob}</script>'


# Pages left out of the sitemap: noindex pages (client intake, personal protocol).
SITEMAP_SKIP = {"intake.html", "protocol.html"}


def sitemap():
    """sitemap.xml at the site root: every indexable page, compound pages included."""
    urls = ["https://pyreresearch.com/"]
    for f in sorted(os.listdir(ROOT)):
        if f.endswith(".html") and f != "index.html" and f not in SITEMAP_SKIP:
            urls.append(f"https://pyreresearch.com/{f}")
    for f in sorted(os.listdir(os.path.join(ROOT, "tools"))):
        if f.endswith(".html"):
            urls.append(f"https://pyreresearch.com/tools/{f}")
    urls.append("https://pyreresearch.com/compounds/")
    urls += [f"https://pyreresearch.com/compounds/{c['slug']}.html" for c in sorted(data.COMPOUNDS, key=lambda c: c["slug"])]
    rows = "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY.isoformat()}</lastmod></url>\n" if "/compounds/" in u
                   else f"  <url><loc>{u}</loc></url>\n" for u in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n')
    return len(urls)


def index_page():
    counts = {k: sum(1 for c in data.COMPOUNDS if c["category"] == k) for k in data.CATEGORIES}
    chips = f'<button class="chip active" data-cat="all">all <span>{len(data.COMPOUNDS)}</span></button>' + "".join(
        f'<button class="chip" data-cat="{k}">{E(v["label"].lower())} <span>{counts[k]}</span></button>'
        for k, v in data.CATEGORIES.items() if counts[k])
    nrefs = len({k for c in data.COMPOUNDS for t in c["overview"] + c["mechanism"] + c.get("methods", []) + c["findings"] + c["safety"]
                 for k in re.findall(r"\[\[([^\]]+)\]\]", t)})
    cards = ""
    for c in sorted(data.COMPOUNDS, key=lambda x: x["name"].lower()):
        cat = data.CATEGORIES[c["category"]]
        names = [c["name"], *c.get("common", []), *c.get("aka", [])]
        search = " ".join([*names, c["kind"], c["tagline"], cat["label"]]).lower()
        search += " " + " ".join(re.sub(r"[^a-z0-9]", "", n.lower()) for n in names)
        cards += f"""
    <a class="card" href="{c['slug']}.html" data-cat="{c['category']}" data-search="{E(search)}" style="--glow:{cat['glow']}">
      <div class="card-art">{chain_svg(c, 300, 120)}</div>
      <div class="card-body">
        <span class="card-cat">{E(cat['label'].lower())}</span>
        <h3 class="glow-soft">{E(c['name'])} <span class="arr">&rarr;</span></h3>{('<span class="card-common">' + E(', '.join(c['common'][:3])) + '</span>') if c.get('common') else ''}
        <p>{E(c['tagline'])}</p>
        {ladder(c['evidence'])}
      </div>
    </a>"""
    legend = "".join(f'<li>{ladder(k)}<span><b>{E(v["label"])}.</b> {E(v["desc"])}</span></li>'
                     for k, v in reversed(list(data.EVIDENCE.items())))
    body = f"""
<header class="lib-hero wrap">
  <p class="kicker"><span class="pulse"></span>pyre // research library &middot; <b>{len(data.COMPOUNDS)}</b> compounds &middot; {nrefs} references</p>
  <h1 class="index-title"><span class="solid glow">The Compound</span> <span class="outline">Index</span></h1>
  <svg class="beads" viewBox="0 0 420 34" aria-hidden="true"><path d="M10 17 L70 9 L130 25 L190 9 L250 25 L310 9 L370 25 L410 17"/><circle cx="10" cy="17" r="3"/><circle cx="70" cy="9" r="5"/><circle cx="130" cy="25" r="5"/><circle cx="190" cy="9" r="5"/><circle cx="250" cy="25" r="5"/><circle cx="310" cy="9" r="5"/><circle cx="370" cy="25" r="5"/><circle cx="410" cy="17" r="3"/></svg>
  <p class="lib-sub">what each compound is, how it works, and what the published studies actually show. every claim is cited.</p>
  <label class="search">
    <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
    <input id="q" type="search" placeholder="search compounds, brand or common names, effects" aria-label="Search compounds" autocomplete="off">
    <kbd>/</kbd>
  </label>
  <div class="chips">{chips}</div>
</header>
<main class="wrap">
  <div class="grid" id="grid">{cards}
  </div>
  <p class="empty" id="empty" hidden>nothing matches that search.</p>
  <section class="panel legend">
    <div class="mini-h">// how to read it</div>
    <h2 class="glow-soft">the evidence ladder</h2>
    <ul>{legend}</ul>
  </section>
</main>
<script>
{{
  const q = document.getElementById('q'), cards = [...document.querySelectorAll('.card')];
  const chips = [...document.querySelectorAll('.chip')], empty = document.getElementById('empty');
  let cat = new URLSearchParams(location.search).get('cat') || 'all';
  const apply = () => {{
    const term = q.value.trim().toLowerCase(), flat = term.replace(/[^a-z0-9]/g, ''); let shown = 0;
    cards.forEach(c => {{
      const s = c.dataset.search;
      const ok = (cat === 'all' || c.dataset.cat === cat) && (!term || s.includes(term) || (flat.length > 1 && s.includes(flat)));
      c.hidden = !ok; if (ok) shown++;
    }});
    chips.forEach(b => b.classList.toggle('active', b.dataset.cat === cat));
    empty.hidden = shown !== 0;
  }};
  chips.forEach(b => b.addEventListener('click', () => {{ cat = b.dataset.cat; apply(); }}));
  q.addEventListener('input', apply);
  addEventListener('keydown', e => {{ if (e.key === '/' && document.activeElement !== q) {{ e.preventDefault(); q.focus(); }} }});
  apply();
}}
</script>
"""
    return page("Peptide & Compound Research Library | PYRE Research",
                f"Research summaries of {len(data.COMPOUNDS)} peptides and related compounds: how each was studied, the proposed mechanism, safety and citations.",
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
    n = sitemap()
    print(f"Built {len(data.COMPOUNDS)} compound pages + index in {OUT}; sitemap.xml has {n} URLs")


if __name__ == "__main__":
    main()
