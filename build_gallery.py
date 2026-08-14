#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build preview.html gallery from preview_data.json + local m2icondb sprite."""
import json, os, html
import names_hu_en as NE

HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(HERE, "preview_data.json"), encoding="utf-8"))

cats = []
seen = set()
for r in rows:
    if r["cat"] not in seen:
        seen.add(r["cat"])
        cats.append(r["cat"])
cats.sort()

def fmt(n):
    if n >= 1_000_000:
        return "%d.%03d.%03d" % (n // 1_000_000, (n // 1000) % 1000, n % 1000)
    if n >= 1000:
        return "%d.%03d" % (n // 1000, n % 1000)
    return str(n)

# ---- shop / map info (which NPC, which map) ----
SHOPS = [
    {"npc": 9003, "name": "Kellékkereskedő (goods)", "map": "1. fóváros", "zone": "Map1 (a1/b1/c1 kontinens)",
     "where": "A piaci körben, a bank és a fegyverkereskedő mellett."},
    {"npc": 9010, "name": "Kellékkereskedő (goods_02)", "map": "2. fóváros", "zone": "Map2 (a2/b2/c2 kontinens)",
     "where": "A piaci körben, a bank (9011) mellett."},
]

def shop_svg(s):
    arms, defc, bank = (9001, 9002, "9004") if s["npc"] == 9003 else (9007, 9008, "9011")
    mark = (
        '<circle cx="200" cy="120" r="48" fill="none" stroke="#ffd76a" stroke-width="3"/>'
        '<circle cx="200" cy="120" r="10" fill="#ffd76a"/>'
        '<text x="200" y="106" text-anchor="middle" class="tgold">Kellékkereskedő (prémium bolt) %d</text>'
    ) % s["npc"]
    return (
        '<svg viewBox="0 0 400 300" class="citymap" xmlns="http://www.w3.org/2000/svg">'
        '<rect width="400" height="300" rx="10" fill="#10151b"/>'
        '<path d="M0 150 H400" stroke="#2c3540" stroke-width="2"/>'
        '<path d="M200 0 V300" stroke="#2c3540" stroke-width="2"/>'
        '<rect x="26" y="28" width="88" height="46" rx="6" fill="#1e242c" stroke="#2c3540"/>'
        '<text x="70" y="57" text-anchor="middle" class="tb">Fegyver %d</text>'
        '<rect x="130" y="28" width="88" height="46" rx="6" fill="#1e242c" stroke="#2c3540"/>'
        '<text x="174" y="57" text-anchor="middle" class="tb">Páncél %d</text>'
        '<rect x="286" y="28" width="88" height="46" rx="6" fill="#1e242c" stroke="#2c3540"/>'
        '<text x="330" y="57" text-anchor="middle" class="tb">Bank %s</text>'
        '<rect x="130" y="212" width="140" height="44" rx="6" fill="#1e242c" stroke="#2c3540"/>'
        '<text x="200" y="239" text-anchor="middle" class="tb">Átjáró (warp)</text>'
        + mark +
        '<text x="200" y="288" text-anchor="middle" class="tnote">vázlat – pontos pozíció a szerver NPC konfigjában</text>'
        '</svg>'
    ) % (arms, defc, bank)

shops_html = (
    '<section class="shops"><h2>Hol vehető</h2><div class="shoprow">'
    + "".join(
        '<div class="shopcard"><h3>%s &mdash; %s</h3><p class="zone">%s</p><p class="where">%s</p>%s</div>'
        % (s["map"], s["name"], s["zone"], s["where"], shop_svg(s)) for s in SHOPS)
    + '</div>'
    + '<p class="tnote">A prémium bolt a 9003-as (1. főváros) és 9010-es (2. főváros) kellékkereskedőn van – '
    + 'mind a 186 tétel mindkét helyen, 3 fülre osztva (58/65/63). A 3. főváros NPC-i (9013+) nincsenek a kliens npclistjében; '
    + 'ha a szerveren létezik, oda is felvehető a shop. A térképvázlat csak tájékoztató.</p></section>'
)

cards = []
for r in rows:
    vnum = r["vnum"]
    ko = r["name"]
    hu, en = NE.NAMES.get(vnum, (ko, ko))
    hu_e, en_e = html.escape(hu), html.escape(en)
    ko_e = html.escape(ko)
    cat = html.escape(r["cat"])
    price = fmt(r["price"])
    ic = r["icon"]
    if ic:
        icon = '<img class="icon" src="icons/items/%d.png" alt="%s" width="%d" height="%d">' % (
            vnum, hu_e, ic["w"] * 2, ic["h"] * 2)
    else:
        icon = '<div class="icon missing">?</div>'
    cards.append(
        '<div class="card" data-name="%s" data-vnum="%d" title="eredeti: %s">%s'
        '<div class="info"><div class="nm">%s</div>'
        '<div class="en">%s</div>'
        '<div class="meta"><span class="vn">v%d</span><span class="cat">%s</span></div>'
        '<div class="price">%s <small>yang</small></div>'
        '<div class="buyat">kellékkereskedő 9003 (Map1) · 9010 (Map2)</div></div></div>'
        % ((hu + " " + en).lower(), vnum, ko_e, icon, hu_e, en_e, vnum, cat, price))

with_count = sum(1 for r in rows if r["icon"])
html_doc = """<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="utf-8">
<title>Prémium bolt — előnézet</title>
<style>
  :root { --bg:#14171c; --card:#1e242c; --line:#2c3540; --txt:#e6edf3; --mut:#8b98a5; --acc:#58a6ff; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--txt); font:14px/1.4 system-ui, sans-serif; }
  header { padding:18px 24px; border-bottom:1px solid var(--line); position:sticky; top:0; background:var(--bg); z-index:5; }
  h1 { margin:0 0 4px; font-size:20px; }
  .sub { color:var(--mut); font-size:13px; }
  input[type=search] { width:100%%; max-width:420px; margin-top:12px; padding:8px 12px; border-radius:8px; border:1px solid var(--line); background:#10151b; color:var(--txt); font-size:13px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:12px; padding:20px 24px; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px; text-align:center; }
  .card.hidden { display:none; }
  .icon { image-rendering:pixelated; margin:6px auto 8px; display:block; }
  .icon.missing { width:64px; height:64px; background:#10151b; border:1px dashed var(--line); border-radius:8px; font-size:28px; color:var(--mut); display:flex; align-items:center; justify-content:center; margin:6px auto 8px; }
  .icon-wrap { height:132px; display:flex; align-items:center; justify-content:center; }
  .nm { font-weight:600; min-height:38px; display:flex; align-items:center; justify-content:center; word-break:break-word; }
  .en { color:var(--mut); font-style:italic; font-size:12px; min-height:30px; display:flex; align-items:center; justify-content:center; word-break:break-word; }
  .meta { color:var(--mut); font-size:11px; margin-top:4px; display:flex; gap:8px; justify-content:center; align-items:center; }
  .meta .vn { color:var(--acc); }
  .price { margin-top:8px; font-size:16px; font-weight:700; color:#ffd76a; }
  .price small { font-weight:400; font-size:11px; color:var(--mut); }
  footer { padding:14px 24px; color:var(--mut); font-size:12px; border-top:1px solid var(--line); }
  .shops { padding:20px 24px 0; }
  .shops h2 { margin:0 0 10px; font-size:17px; }
  .shoprow { display:flex; flex-wrap:wrap; gap:16px; }
  .shopcard { flex:1 1 380px; max-width:560px; background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px; }
  .shopcard h3 { margin:0 0 4px; font-size:15px; }
  .zone { color:var(--mut); font-size:12px; margin:0 0 4px; }
  .where { color:var(--mut); font-size:12px; margin:0 0 10px; }
  .citymap { width:100%%; height:auto; display:block; }
  .citymap .tb { fill:var(--mut); font-size:11px; }
  .citymap .tgold { fill:#ffd76a; font-size:11px; font-weight:700; }
  .citymap .tnote { fill:#55606b; font-size:9px; }
  .buyat { margin-top:6px; font-size:10.5px; color:var(--mut); border-top:1px dashed var(--line); padding-top:5px; }
</style>
</head>
<body>
<header>
  <h1>Prémium bolt — tárgy előnézet</h1>
  <div class="sub">%d tétel · %d hivatalos ikon (m2icondb.com sprite) · árak Yang-ban, vendor-ár alapú gazdaság szerint</div>
  <input type="search" id="q" placeholder="Keresés magyar/angol névre vagy vnumra...">
</header>
%s
<div class="grid" id="grid">%s</div>
<footer>Ikonok: m2icondb.com (Karbust) — a galéria csak a megjelenítéshez. A "?" kártyákhoz nincs hivatalos ikon az adatbázisban.</footer>
<script>
  const q = document.getElementById('q');
  function apply() {
    const s = q.value.trim().toLowerCase();
    document.querySelectorAll('.card').forEach(c => {
      const okS = !s || c.dataset.name.includes(s) || c.dataset.vnum === s;
      c.classList.toggle('hidden', !okS);
    });
  }
  q.addEventListener('input', apply);
</script>
</body>
</html>""" % (len(rows), with_count, shops_html, "".join(cards))

with open(os.path.join(HERE, "preview.html"), "w", encoding="utf-8") as f:
    f.write(html_doc)
print("wrote preview.html (%d cards, %d with icon)" % (len(rows), with_count))
