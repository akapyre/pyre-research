#!/usr/bin/env python3
"""Build interactions.html (the compound interaction checker).

Run from anywhere:  python3 _interactions_src/build.py

Style, nav and footer are lifted from stacks.html so the page stays in step
with the rest of the site. Content and sources are in data.py.
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
import glob  # noqa: E402
import runpy  # noqa: E402
from types import SimpleNamespace  # noqa: E402

idata = SimpleNamespace(**runpy.run_path(os.path.join(HERE, "data.py")))

# --- compound library (names, categories, taglines) -------------------------
sys.path.insert(0, os.path.join(ROOT, "_compounds_src"))
cdata = runpy.run_path(os.path.join(ROOT, "_compounds_src", "data.py"))
COMPOUNDS = list(cdata["COMPOUNDS"])
CATEGORIES = cdata["CATEGORIES"]
for f in sorted(glob.glob(os.path.join(ROOT, "_compounds_src", "extra", "batch*.py"))):
    COMPOUNDS.extend(runpy.run_path(f)["NEW_COMPOUNDS"])
COMPOUNDS = [dict(c) for c in COMPOUNDS]

# The compound build moves the two melanotans into the Tanning section and builds a
# page for each blend. Mirror both here so the picker lists exactly what the library
# lists. BLENDS lives in the shared _compounds_src/data.py, so this stays in step.
TANNING = {
    "afamelanotide": ("Melanotan 1 (Afamelanotide)",
                      ["Melanotan I", "Melanotan 1", "MT-1", "MT1", "Afamelanotide", "Scenesse"]),
    "melanotan-ii": ("Melanotan 2 (Melanotan II)", ["Melanotan II", "Melanotan 2", "MT-2", "MT2", "MT-II"]),
}
for c in COMPOUNDS:
    if c["slug"] in TANNING:
        c["name"], c["aka"] = TANNING[c["slug"]]
        c["category"] = "tanning"

BY_SLUG = {c["slug"]: c for c in COMPOUNDS}
BLEND_PARTS = {}


# Cloudflare Web Analytics beacon, exactly as Jake pasted it (Dec 28, 2026)
CF_BEACON = '<!-- Cloudflare Web Analytics --><script type=\'module\' src=\'https://static.cloudflareinsights.com/beacon.min.js\' data-cf-beacon=\'{"token": "51d80fa80686427d8d39058a47a852fe"}\'></script><!-- End Cloudflare Web Analytics -->'

def _join(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


for _slug, _name, _parts, _other, _md in cdata["BLENDS"]:
    _names = [BY_SLUG[q]["name"] for q in _parts] + list(_other)
    COMPOUNDS.append({"slug": _slug, "name": _name, "category": "blend", "aka": [_join(_names)]})
    BLEND_PARTS[_slug] = list(_parts)
BY_SLUG = {c["slug"]: c for c in COMPOUNDS}

# A blend carries whatever its ingredients carry, so picking one checks the same
# rules the ingredients would have fired on their own.
TAGS_ALL = dict(idata.TAGS)
for _b, _ps in BLEND_PARTS.items():
    _t = []
    for _q in _ps:
        for _x in idata.TAGS.get(_q, []):
            if _x not in _t:
                _t.append(_x)
    if _t:
        TAGS_ALL[_b] = _t

E = html.escape
SRC = os.path.join(ROOT, "stacks.html")
OUT = os.path.join(ROOT, "interactions.html")

NAV_LINK = '      <a href="interactions.html">Interactions</a>\n'


def check_data():
    """Fail loudly on a tag or source that does not exist."""
    bad = [s for s in idata.TAGS if s not in BY_SLUG]
    if bad:
        raise SystemExit("TAGS has slugs not in the compound library: " + ", ".join(bad))
    used = set()
    for r in idata.RULES:
        used.update(r["sources"])
    for flags in idata.FLAGS.values():
        for _t, _x, srcs in flags:
            used.update(srcs)
    missing = used - set(idata.SOURCES)
    if missing:
        raise SystemExit("RULES/FLAGS cite sources that are not in SOURCES: " + ", ".join(sorted(missing)))
    for slug in idata.FLAGS:
        if slug not in BY_SLUG:
            raise SystemExit("FLAGS has a slug not in the compound library: " + slug)
    # every tag in a rule must be carried by at least one compound
    carried = set()
    for t in idata.TAGS.values():
        carried.update(t)
    for r in idata.RULES:
        for side in ("a", "b"):
            if r[side] not in carried:
                raise SystemExit("Rule tag never used by a compound: " + r[side])


def payload():
    """The JSON the page's script works from."""
    comps = []
    for c in sorted(COMPOUNDS, key=lambda x: x["name"].lower()):
        comps.append({
            "slug": c["slug"],
            "name": c["name"],
            "cat": c["category"],
            "catLabel": CATEGORIES[c["category"]]["label"],
            "tags": TAGS_ALL.get(c["slug"], []),
            "aka": c.get("aka", [])[:3],
            "parts": BLEND_PARTS.get(c["slug"], []),
        })
    return {
        "compounds": comps,
        "rules": [{"a": r["a"], "b": r["b"], "v": r["verdict"], "t": r["title"],
                   "x": r["text"], "s": r["sources"]} for r in idata.RULES],
        "flags": {k: [{"t": t, "x": x, "s": s} for t, x, s in v] for k, v in idata.FLAGS.items()},
        "sources": idata.SOURCES,
        "verdicts": idata.VERDICTS,
    }


EXTRA_CSS = """
  /* ==== interaction checker ==== */
  .notice {
    max-width: 1000px; margin: 26px auto 0; padding: 16px 20px;
    border: 1px solid var(--line-2); border-radius: 16px;
    background: linear-gradient(180deg, rgba(255,153,102,0.08), rgba(26,24,34,0.6));
    font-size: 14px; color: var(--text-dim); line-height: 1.55;
  }
  .notice b { color: var(--text); }
  .wrap-tool { max-width: 1000px; margin: 0 auto; padding: 0 20px; }
  .picker {
    margin-top: 26px; padding: 22px;
    background: linear-gradient(180deg, rgba(26,24,34,0.9), rgba(12,11,17,0.92));
    border: 1px solid var(--line-2); border-radius: 22px;
    box-shadow: 0 1px 0 rgba(255,255,255,0.08) inset;
  }
  .picker-head { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; flex-wrap: wrap; }
  .picker-head h2 { font-family: var(--sans); font-weight: 800; font-size: 20px; margin: 0; letter-spacing: -0.01em; }
  .picker-count { font: 500 12px var(--mono); color: var(--text-faint); }
  .chosen { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; min-height: 2px; }
  .chip {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(167,139,250,0.1); border: 1px solid var(--line-2);
    color: var(--text); border-radius: 999px; padding: 6px 8px 6px 13px;
    font-size: 13.5px; font-weight: 600;
  }
  .chip button {
    all: unset; cursor: pointer; width: 18px; height: 18px; border-radius: 50%;
    display: grid; place-items: center; color: var(--text-dim);
    background: rgba(255,255,255,0.06); font-size: 12px; line-height: 1;
  }
  .chip button:hover { color: var(--text); background: rgba(255,255,255,0.14); }
  .search-row { display: flex; gap: 10px; margin-top: 14px; flex-wrap: wrap; }
  .search-row input {
    flex: 1 1 220px; min-width: 0;
    background: rgba(255,255,255,0.03); border: 1px solid var(--line-2);
    border-radius: 12px; padding: 11px 14px; color: var(--text);
    font-family: var(--sans); font-size: 14.5px;
  }
  .search-row input::placeholder { color: var(--text-faint); }
  .search-row input:focus { outline: none; border-color: var(--accent); }
  .search-row select {
    background: rgba(255,255,255,0.03); border: 1px solid var(--line-2);
    border-radius: 12px; padding: 11px 14px; color: var(--text);
    font-family: var(--sans); font-size: 14px;
  }
  .search-row select:focus { outline: none; border-color: var(--accent); }
  .pick-list {
    margin-top: 14px; max-height: 320px; overflow-y: auto;
    display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 220px), 1fr)); gap: 8px;
    padding-right: 4px;
  }
  .pick-list::-webkit-scrollbar { width: 8px; }
  .pick-list::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.12); border-radius: 8px; }
  .pick {
    all: unset; cursor: pointer; box-sizing: border-box;
    border: 1px solid var(--line); border-radius: 12px; padding: 9px 12px;
    background: rgba(255,255,255,0.02); color: var(--text-dim);
    font-size: 13.5px; line-height: 1.3; display: block;
  }
  .pick b { display: block; color: var(--text); font-weight: 600; font-size: 14px; }
  .pick span { font: 500 11.5px var(--mono); color: var(--text-faint); }
  .pick:hover { border-color: rgba(255,255,255,0.28); }
  .pick[aria-pressed="true"] { border-color: var(--accent); background: rgba(167,139,250,0.12); }
  .pick[aria-pressed="true"] b::after { content: " ✓"; color: var(--accent-bright); }
  .pick:disabled { opacity: 0.38; cursor: not-allowed; }
  .pick-empty { grid-column: 1 / -1; font: 500 12.5px var(--mono); color: var(--text-faint); padding: 8px 2px; }

  .results { margin-top: 30px; }
  .headline {
    padding: 20px 22px; border-radius: 20px; border: 1px solid var(--line-2);
    background: linear-gradient(180deg, rgba(26,24,34,0.9), rgba(12,11,17,0.92));
    display: flex; gap: 16px; align-items: flex-start; flex-wrap: wrap;
  }
  .headline h2 { font-family: var(--sans); font-weight: 800; font-size: 19px; margin: 0 0 6px; letter-spacing: -0.01em; }
  .headline p { margin: 0; font-size: 14.5px; color: var(--text-dim); line-height: 1.55; }
  .headline .dot { width: 12px; height: 12px; border-radius: 50%; margin-top: 6px; flex: 0 0 auto; }

  .pair {
    margin-top: 14px; padding: 20px 22px; border-radius: 18px;
    border: 1px solid var(--line-2); background: rgba(255,255,255,0.02);
    position: relative; overflow: hidden;
  }
  .pair::before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 3px; background: var(--vc, #6d6884); }
  .pair-top { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .pair-names { font-family: var(--sans); font-weight: 700; font-size: 16px; }
  .pair-names a { color: var(--text); border-bottom: 1px solid rgba(255,255,255,0.18); }
  .pair-names a:hover { color: var(--accent-bright); border-bottom-color: var(--accent); text-decoration: none; }
  .pair-names i { font-style: normal; color: var(--text-faint); font-weight: 500; margin: 0 4px; }
  .pill {
    font: 600 11.5px var(--sans); letter-spacing: 0.02em; text-transform: lowercase;
    padding: 4px 10px; border-radius: 999px; border: 1px solid var(--vc, #6d6884);
    color: var(--vc, #6d6884); white-space: nowrap;
  }
  .pair h3 { font-family: var(--sans); font-weight: 700; font-size: 15px; margin: 12px 0 6px; color: var(--text); }
  .pair p { margin: 0; font-size: 14.5px; color: var(--text-dim); line-height: 1.6; }
  .srcs { margin-top: 12px; display: flex; flex-direction: column; gap: 5px; }
  .srcs a { font: 500 12px var(--mono); color: var(--text-dim); }
  .srcs a:hover { color: var(--accent-bright); }
  .srcs a::before { content: "→ "; color: var(--text-faint); }
  .pair-foot { margin-top: 12px; font: 500 11.5px var(--mono); color: var(--text-faint); }

  .flags { margin-top: 34px; }
  .flag {
    margin-top: 12px; padding: 18px 20px; border-radius: 16px;
    border: 1px solid var(--line); background: rgba(255,255,255,0.02);
  }
  .flag-top { font-family: var(--sans); font-weight: 700; font-size: 15px; color: var(--text); }
  .flag-top span { font: 500 12px var(--mono); color: var(--text-faint); display: block; margin-bottom: 4px; text-transform: lowercase; }
  .flag p { margin: 6px 0 0; font-size: 14.5px; color: var(--text-dim); line-height: 1.6; }

  .sec-h { font-family: var(--sans); font-weight: 800; font-size: 24px; letter-spacing: -0.01em; margin: 0 0 6px; }
  .sec-k { font: 500 12px var(--mono); color: var(--text-faint); text-transform: lowercase; }
  .block { margin-top: 52px; }
  .block p { font-size: 15px; color: var(--text-dim); line-height: 1.65; max-width: 70ch; }
  .legend { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); gap: 12px; margin-top: 18px; }
  .legend-item { padding: 16px 18px; border-radius: 16px; border: 1px solid var(--line); background: rgba(255,255,255,0.02); }
  .legend-item .pill { display: inline-block; margin-bottom: 8px; }
  .legend-item p { margin: 0; font-size: 13.5px; }
  .plain li { font-size: 15px; color: var(--text-dim); line-height: 1.6; margin-bottom: 8px; max-width: 70ch; }
  .plain li b { color: var(--text); }
  .cta-row { margin-top: 18px; display: flex; gap: 12px; flex-wrap: wrap; }
  .cta-row a {
    font-family: var(--sans); font-weight: 600; font-size: 14px; padding: 11px 18px; border-radius: 999px;
    border: 1px solid var(--line-2); background: rgba(255,255,255,0.03); color: var(--text);
  }
  .cta-row a:hover { border-color: var(--accent); text-decoration: none; }
  .cta-row a.primary { background: var(--accent-bright); color: #0c0a14; border-color: transparent; box-shadow: 0 0 30px rgba(196,181,253,0.4); }
  @media (max-width: 560px) {
    .picker { padding: 18px 16px; }
    .pair { padding: 16px 18px; }
    .headline { padding: 16px 18px; }
  }
"""

BODY = """
<header class="page-head">
  <span class="label">research tool</span>
  <h1>Interaction Checker</h1>
  <svg class="beads" viewBox="0 0 420 34" aria-hidden="true"><path d="M10 17 L70 9 L130 25 L190 9 L250 25 L310 9 L370 25 L410 17"/><circle cx="10" cy="17" r="3"/><circle cx="70" cy="9" r="5"/><circle cx="130" cy="25" r="5"/><circle cx="190" cy="9" r="5"/><circle cx="250" cy="25" r="5"/><circle cx="310" cy="9" r="5"/><circle cx="370" cy="25" r="5"/><circle cx="410" cy="17" r="3"/></svg>
  <p>Pick two or more compounds from the library and see what the published record actually says about putting them together, with the source for every line.</p>
</header>

<div class="wrap-tool">
  <div class="notice">
    <b>Read this first.</b> Almost none of these compounds has ever been given to people in combination, so most pairs
    come back as no data. No data is not the same as no interaction, and it is not the same as safe. This tool reasons
    from drug labels, published studies and shared mechanisms; it says nothing about dose, timing, your own health or
    anything you are prescribed. It is educational, it is not medical advice, and it is not written by a doctor.
  </div>

  <section class="picker" aria-labelledby="pick-h">
    <div class="picker-head">
      <h2 id="pick-h">Pick your compounds</h2>
      <span class="picker-count" id="count">0 of 6 picked</span>
    </div>
    <div class="chosen" id="chosen"></div>
    <div class="search-row">
      <input id="q" type="search" placeholder="Search __NCOMP__ compounds" aria-label="Search compounds" autocomplete="off">
      <select id="cat" aria-label="Filter by category"><option value="">Every category</option></select>
    </div>
    <div class="pick-list" id="list" role="group" aria-label="Compounds"></div>
  </section>

  <div class="results" id="results" aria-live="polite"></div>

  <section class="block" aria-labelledby="legend-h">
    <span class="sec-k">how to read results</span>
    <h2 class="sec-h" id="legend-h">The six verdicts</h2>
    <p>Every pair gets one of these. The headline at the top of your results uses the worst pair in the selection, not
      an average, because an average would hide the one that matters.</p>
    <div class="legend" id="legend"></div>
  </section>

  <section class="block" aria-labelledby="how-h">
    <span class="sec-k">how it works</span>
    <h2 class="sec-h" id="how-h">Why this is not a big table</h2>
    <p>The library holds __NCOMP__ compounds, which is __NPAIRS__ possible pairs. Nobody has data on that many
      pairs, and a table that size would be mostly invention. So instead every compound carries mechanism tags: what it
      acts on, how it is cleared, what it does to blood sugar or the immune system. A pair is checked against a short
      list of rules written from FDA labels, FDA safety communications and published papers, each one carrying its own
      source. If no rule fires, you get no data found, which is the honest answer.</p>
    <p>That means a clean result tells you only that nothing in this tool's rule set applies. It does not tell you the
      combination has been tested, because almost none of them has.</p>
  </section>

  <section class="block" aria-labelledby="not-h">
    <span class="sec-k">limits</span>
    <h2 class="sec-h" id="not-h">What this does not cover</h2>
    <ul class="plain">
      <li><b>Dose and timing.</b> Nothing here changes with amount or schedule, and there are no doses on this page.</li>
      <li><b>Your prescriptions.</b> The biggest interaction risk for most people is with a medicine they already take.
        That belongs with a pharmacist, who can check your actual list.</li>
      <li><b>Your own health.</b> Kidney and liver function, G6PD deficiency, a history of cancer, pregnancy, thyroid
        history — all of these change the picture and none of them is in here.</li>
      <li><b>Product quality.</b> Most of these are sold for research use only and are not made to pharmaceutical
        standard. What is actually in a vial is a separate question from pharmacology.</li>
      <li><b>Whether it works.</b> This tool is about interaction, not benefit. A green verdict means studied, not good.</li>
      <li><b>Three or more at once.</b> Results are pair by pair. Real stacks interact in ways pairs cannot show, and
        nobody has studied that either.</li>
    </ul>
  </section>

  <section class="block" aria-labelledby="go-h">
    <span class="sec-k">go deeper</span>
    <h2 class="sec-h" id="go-h">Where to read more</h2>
    <p>Each compound has a research page in the library with its mechanism, what the studies found and its safety
      unknowns. The deeper breakdowns, and the conversations where members compare notes, are in the Skool community.</p>
    <div class="cta-row">
      <a href="compounds/index.html">The Compound Index</a>
      <a href="stacks.html">Stacks</a>
      <a class="primary" href="https://www.skool.com/peptides-101-9175/about?ref=94d158cb9b9c4572948aa9f240f013f4" target="_blank" rel="noopener noreferrer">Join Peptides 101 →</a>
    </div>
  </section>
</div>
"""

SCRIPT = """
<script>
const DATA = __PAYLOAD__;
const MAX = 6;
const TONE = { red: '#ff8a7a', amber: '#f5b951', teal: '#5ec8c0', blue: '#7dd3fc', green: '#6ee7a8', grey: '#8b85a3' };
const ORDER = ['documented', 'caution', 'timing', 'overlap', 'studied', 'nodata'];
const picked = [];

const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const bySlug = {};
DATA.compounds.forEach(c => { bySlug[c.slug] = c; });

function pillFor(v) {
  const d = DATA.verdicts[v];
  return '<span class="pill" style="--vc:' + TONE[d.tone] + '">' + esc(d.short) + '</span>';
}

function srcList(keys) {
  if (!keys || !keys.length) return '';
  return '<div class="srcs">' + keys.map(k => {
    const s = DATA.sources[k];
    if (!s) return '';
    return '<a href="' + esc(s.url) + '" target="_blank" rel="noopener noreferrer">' +
      esc(s.title) + ' — ' + esc(s.where) + '</a>';
  }).join('') + '</div>';
}

function rulesFor(a, b) {
  const ta = a.tags, tb = b.tags, out = [];
  DATA.rules.forEach(r => {
    let hit = false;
    if (r.a === r.b) hit = ta.includes(r.a) && tb.includes(r.a);
    else hit = (ta.includes(r.a) && tb.includes(r.b)) || (ta.includes(r.b) && tb.includes(r.a));
    if (hit) out.push(r);
  });
  out.sort((x, y) => ORDER.indexOf(x.v) - ORDER.indexOf(y.v));
  return out;
}

function sharedParts(a, b) {
  const pa = a.parts || [], pb = b.parts || [];
  let slugs = [];
  if (pa.length && pb.length) slugs = pa.filter(x => pb.includes(x));
  else if (pa.includes(b.slug)) slugs = [b.slug];
  else if (pb.includes(a.slug)) slugs = [a.slug];
  if (!slugs.length) return null;
  const names = slugs.map(x => bySlug[x] ? bySlug[x].name : x);
  const list = names.length === 1 ? names[0]
    : names.slice(0, -1).join(', ') + ' and ' + names[names.length - 1];
  return {
    v: 'overlap',
    t: 'The same compound on both sides',
    x: 'These two share ' + list + '. A blend is several compounds in one vial, so picking a blend next to one of '
      + 'its own ingredients puts that ingredient in the stack twice. Nothing here says how much of each a vial '
      + 'holds; open either page above for what is in it.',
    s: []
  };
}

function link(c) {
  return '<a href="compounds/' + esc(c.slug) + '.html">' + esc(c.name) + '</a>';
}

function render() {
  // chips
  $('chosen').innerHTML = picked.map(s =>
    '<span class="chip">' + esc(bySlug[s].name) +
    '<button type="button" data-drop="' + esc(s) + '" aria-label="Remove ' + esc(bySlug[s].name) + '">✕</button></span>'
  ).join('');
  $('count').textContent = picked.length + ' of ' + MAX + ' picked';
  $('chosen').querySelectorAll('[data-drop]').forEach(b =>
    b.addEventListener('click', () => toggle(b.getAttribute('data-drop'))));
  renderList();
  renderResults();
}

function renderList() {
  const q = $('q').value.trim().toLowerCase();
  const cat = $('cat').value;
  const rows = DATA.compounds.filter(c => {
    if (cat && c.cat !== cat) return false;
    if (!q) return true;
    if (c.name.toLowerCase().includes(q)) return true;
    return c.aka.some(a => a.toLowerCase().includes(q));
  });
  if (!rows.length) {
    $('list').innerHTML = '<p class="pick-empty">Nothing in the library matches that.</p>';
    return;
  }
  const full = picked.length >= MAX;
  $('list').innerHTML = rows.map(c => {
    const on = picked.includes(c.slug);
    return '<button type="button" class="pick" aria-pressed="' + (on ? 'true' : 'false') + '" data-slug="' +
      esc(c.slug) + '"' + (!on && full ? ' disabled' : '') + '><b>' + esc(c.name) + '</b><span>' +
      esc(c.catLabel.toLowerCase()) + '</span></button>';
  }).join('');
  $('list').querySelectorAll('.pick').forEach(b =>
    b.addEventListener('click', () => toggle(b.getAttribute('data-slug'))));
}

function toggle(slug) {
  const i = picked.indexOf(slug);
  if (i > -1) picked.splice(i, 1);
  else if (picked.length < MAX) picked.push(slug);
  render();
}

function renderResults() {
  const box = $('results');
  if (picked.length < 2) {
    box.innerHTML = '<div class="headline"><span class="dot" style="background:' + TONE.grey + '"></span><div>' +
      '<h2>Pick at least two</h2><p>Choose two or more compounds above and every pair between them gets checked.</p>' +
      '</div></div>';
    return;
  }
  const pairs = [];
  for (let i = 0; i < picked.length; i++) {
    for (let j = i + 1; j < picked.length; j++) {
      const a = bySlug[picked[i]], b = bySlug[picked[j]];
      const hits = rulesFor(a, b);
      const shared = sharedParts(a, b);
      if (shared) {
        hits.push(shared);
        hits.sort((x, y) => ORDER.indexOf(x.v) - ORDER.indexOf(y.v));
      }
      pairs.push({ a, b, hits, worst: hits.length ? hits[0].v : 'nodata' });
    }
  }
  pairs.sort((x, y) => ORDER.indexOf(x.worst) - ORDER.indexOf(y.worst));
  const worst = pairs[0].worst;
  const wd = DATA.verdicts[worst];
  const nWorst = pairs.filter(p => p.worst === worst).length;

  let head = '<div class="headline"><span class="dot" style="background:' + TONE[wd.tone] + '"></span><div><h2>';
  if (worst === 'nodata') {
    head += 'Nothing found on any of these ' + pairs.length + ' pairs</h2><p>No label statement, published study or ' +
      'shared mechanism in this tool matched. That is an absence of information, not a clean bill of health.</p>';
  } else {
    head += esc(wd.label) + ' on ' + nWorst + ' of ' + pairs.length + ' pair' + (pairs.length > 1 ? 's' : '') +
      '</h2><p>' + esc(wd.desc) + '</p>';
  }
  head += '</div></div>';

  const body = pairs.map(p => {
    const v = p.hits.length ? p.hits[0].v : 'nodata';
    const tone = TONE[DATA.verdicts[v].tone];
    let h = '<article class="pair" style="--vc:' + tone + '"><div class="pair-top"><span class="pair-names">' +
      link(p.a) + '<i>+</i>' + link(p.b) + '</span>' + pillFor(v) + '</div>';
    if (!p.hits.length) {
      h += '<h3>' + esc(DATA.verdicts.nodata.label) + '</h3><p>' + esc(DATA.verdicts.nodata.desc) + '</p>';
    } else {
      p.hits.forEach((r, k) => {
        h += (k ? '<div class="pair-foot">Also on this pair</div>' : '') +
          '<h3>' + esc(r.t) + '</h3><p>' + esc(r.x) + '</p>' + srcList(r.s);
      });
    }
    return h + '</article>';
  }).join('');

  const flagged = picked.filter(s => DATA.flags[s]);
  let flags = '';
  if (flagged.length) {
    flags = '<section class="flags"><span class="sec-k">on its own</span>' +
      '<h2 class="sec-h">Worth knowing about what you picked</h2>' +
      '<p style="font-size:15px;color:var(--text-dim);line-height:1.65;max-width:70ch;margin:0">These are true of the ' +
      'single compound, whether or not you stack anything with it.</p>' +
      flagged.map(s => DATA.flags[s].map(f =>
        '<div class="flag"><div class="flag-top"><span>' + esc(bySlug[s].name) + '</span>' + esc(f.t) + '</div><p>' +
        esc(f.x) + '</p>' + srcList(f.s) + '</div>').join('')).join('') + '</section>';
  }

  box.innerHTML = head + body + flags;
}

// category filter options
const cats = {};
DATA.compounds.forEach(c => { cats[c.cat] = c.catLabel; });
$('cat').insertAdjacentHTML('beforeend', Object.keys(cats).sort((a, b) => cats[a].localeCompare(cats[b]))
  .map(k => '<option value="' + esc(k) + '">' + esc(cats[k]) + '</option>').join(''));

// legend
$('legend').innerHTML = ORDER.map(v => {
  const d = DATA.verdicts[v];
  return '<div class="legend-item">' + pillFor(v) + '<div class="flag-top">' + esc(d.label) + '</div><p>' +
    esc(d.desc) + '</p></div>';
}).join('');

$('q').addEventListener('input', renderList);
$('cat').addEventListener('change', renderList);
render();
</script>
"""


def main():
    check_data()
    src = open(SRC, encoding="utf-8").read()

    head = src.split("</head>")[0]
    head = head.replace("<title>Stacks — PYRE</title>", "<title>Interaction Checker — PYRE</title>")
    head = head.replace(
        '<meta name="description" content="My favorite research stack for each type of compound, linked to the compound library.">',
        '<meta name="description" content="Check two or more research compounds against published labels, studies and '
        'shared mechanisms. Every line carries its source, and no data is reported as no data.">')
    head = head.replace('content="https://pyreresearch.com/stacks.html"', 'content="https://pyreresearch.com/interactions.html"')
    head = head.replace('content="Stacks — PYRE"', 'content="Interaction Checker — PYRE"')
    head = head.replace("</style>", EXTRA_CSS + "</style>")

    n = len(COMPOUNDS)
    body = BODY.replace("__NCOMP__", str(n)).replace("__NPAIRS__", "{:,}".format(n * (n - 1) // 2))

    nav = re.search(r'<nav class="nav">.*?</nav>', src, re.S).group(0)
    nav = nav.replace('<a href="stacks.html" class="here" aria-current="page">Stacks</a>',
                      '<a href="stacks.html">Stacks</a>\n'
                      '      <a href="interactions.html" class="here" aria-current="page">Interactions</a>')

    footer = re.search(r"<footer>.*?</footer>", src, re.S).group(0)
    footer = footer.replace(
        "<div class=\"copyright\">",
        '<p><b>About the sources.</b> Every claim on this page links to the FDA label, FDA safety communication or '
        'published paper it came from. Article records come from PubMed. Where a label is quoted, it describes the '
        'approved product named in it, not the research compound people buy under a similar name.</p>\n  '
        '<div class="copyright">')

    out = (head + "</head>\n<body>\n<div class=\"bg-grid\" aria-hidden=\"true\"></div>\n\n"
           + nav + "\n" + body + "\n" + footer + "\n"
           + SCRIPT.replace("__PAYLOAD__", json.dumps(payload(), separators=(",", ":")))
           + "\n" + CF_BEACON + "\n</body>\n</html>\n")
    open(OUT, "w", encoding="utf-8").write(out)
    print("wrote", OUT, len(out), "bytes")

    tagged = sum(1 for _s, t in TAGS_ALL.items() if t)
    print(f"{len(idata.RULES)} rules, {tagged} tagged compounds, {len(COMPOUNDS)} in the picker, "
          f"{len(idata.FLAGS)} flagged, {len(BLEND_PARTS)} blends")


if __name__ == "__main__":
    main()
