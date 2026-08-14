#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parse m2icondb sprite CSS -> icon positions; build preview.json for the gallery."""
import json, os, re, struct
import parse_proto as P

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

# ---- 1) parse sprite CSS ----
css = open(os.path.join(HERE, "icons", "icons-sprite-official.css"), encoding="utf-8").read()

# final icon data: id -> {x, y, w, h}
icons = {}

# iterate rules in order (later wins)
for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', css):
    selectors, body = m.group(1), m.group(2)
    ids = [s.strip() for s in selectors.split(",") if s.strip().startswith(".icon-")]
    if not ids:
        continue
    pos = re.search(r'background-position:([-\d]+)px ([-\d]+)px', body)
    w = re.search(r'width:([-\d]+)px', body)
    h = re.search(r'height:([-\d]+)px', body)
    for cid in ids:
        cid = cid[6:]  # strip ".icon-"
        d = icons.setdefault(cid, {})
        if pos:
            d["x"] = -int(pos.group(1)); d["y"] = -int(pos.group(2))
        if w:
            d["w"] = int(w.group(1))
        if h:
            d["h"] = int(h.group(1))

print("total icon ids in sprite:", len(icons))

# ---- 2) load mall items + prices (reuse price_mall rules) ----
import price_mall as PM  # noqa
priced = PM.priced

# ---- 3) map to icons, check coverage ----
rows = []
missing = []
for vnum, name, t, price, cat in priced:
    key = str(vnum)
    ic = icons.get(key)
    if ic is None:
        # try variants: some vnums may be stored without leading zeros handled differently
        missing.append((vnum, name))
        rows.append({"vnum": vnum, "name": name, "price": price, "cat": cat, "icon": None})
    else:
        rows.append({"vnum": vnum, "name": name, "price": price, "cat": cat,
                     "icon": {"x": ic["x"], "y": ic["y"], "w": ic["w"], "h": ic["h"]}})

print("with icon:", len(rows) - len(missing), "/", len(rows))
print("missing icons:")
for vnum, name in missing:
    print("  ", vnum, name)

with open(os.path.join(HERE, "preview_data.json"), "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False)
print("wrote preview_data.json")
