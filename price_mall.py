#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Price the mall items (70001-71136) in Yang, generate SQL for the premium shop."""
import os, struct, re, sys, json
import parse_proto as P

def parse_item(buf):
    return {
        "vnum": struct.unpack_from("<I", buf, 0)[0],
        "name": buf[29:54].split(b"\x00")[0],
        "type": buf[54], "subtype": buf[55],
        "gold": struct.unpack_from("<I", buf, 74)[0],
        "buy": struct.unpack_from("<I", buf, 78)[0],
    }

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
data = P.main(os.path.join(REPO, "Madocsa2/pack/root/20110915_ymir_item_proto"))
items = [parse_item(data[i:i+152]) for i in range(0, len(data), 152)]
mall = [it for it in items if 70001 <= it["vnum"] <= 71136]

def nm(it):
    try: return it["name"].decode("euc-kr")
    except: return repr(it["name"])

# ---- pricing rules: (keyword, price, category) checked in order; first match wins ----
RULES = [
    ("도화주", 30000, "buff poti"),
    ("쾌속주", 50000, "speed poti"),
    ("이속주", 50000, "speed poti"),
    ("속영주", 100000, "att-speed poti"),
    ("허브", 30000, "stat herb"),
    ("생명의 환", 100000, "life pill"),
    ("정신의 환", 100000, "mind pill"),
    ("용신의 환", 200000, "dragon pill"),
    ("단약", 50000, "potion"),
    ("복숭아", 100000, "heaven peach"),
    ("사탕", 10000, "candy"),
    ("각설탕", 10000, "sugar cube"),
    ("구멍난양말", 10000, "joke item"),
    ("폭죽", 10000, "firework"),
    ("둔갑", 50000, "transformation"),
    ("광맥", 100000, "mine-vein summon"),
    ("조개무더기", 100000, "clams summon"),
    ("메틴석소환", 200000, "metin summon"),
    ("소환서", 150000, "boss summon"),
    ("임무수행서", 100000, "mission scroll"),
    ("레벨업", 50000, "levelup quest"),
    ("보물상자", 100000, "treasure box"),
    ("통행증명서", 100000, "pass paper"),
    ("통행증명패", 500000, "pass badge"),
    ("염색", 300000, "hair dye"),
    ("탈색", 300000, "hair dye"),
    ("망각의 서", 800000, "forget book"),
    ("파해망각서", 500000, "forget book"),
    ("초기화문서", 500000, "reset scroll"),
    ("스킬초기화", 500000, "skill reset"),
    ("망각비전서", 500000, "forget book"),
    ("비전서", 300000, "skill book"),
    ("환성비급", 300000, "skill book"),
    ("재경비서", 500000, "rare skill book"),
    ("재가비서", 500000, "rare skill book"),
    ("공척비서", 500000, "skill book"),
    ("수련서", 100000, "training book"),
    ("축복의 구슬", 300000, "EXP buff"),
    ("불경", 300000, "EXP buff"),
    ("금강경", 200000, "EXP buff"),
    ("용신의 가호", 200000, "dragon buff"),
    ("용신의 축복서", 300000, "dragon buff"),
    ("무신의 축복서", 300000, "buff"),
    ("경험의 반지", 200000, "EXP ring"),
    ("경험의반지", 200000, "EXP ring"),
    ("행운의 반지", 1500000, "lucky ring (drop)"),
    ("행운의 금화", 800000, "lucky coin"),
    ("크리티컬", 200000, "crit book"),
    ("관통", 200000, "pierce book"),
    ("선인의 교훈", 150000, "buff"),
    ("용신의 생명", 100000, "dragon stat"),
    ("용신의 공격", 100000, "dragon stat"),
    ("용신의 지능", 100000, "dragon stat"),
    ("용신의 방어", 100000, "dragon stat"),
    ("용신의 지원", 100000, "dragon stat"),
    ("여신인형", 500000, "goddess doll"),
    ("여신의눈물", 1500000, "goddess tear"),
    ("거대 여신의 눈물", 2000000, "giant tear"),
    ("제삼의손", 1500000, "third hand"),
    ("제3의 손", 1500000, "third hand"),
    ("초승달의 반지", 2000000, "crescent ring"),
    ("개명서", 2000000, "name change"),
    ("제국망명서", 1500000, "empire change"),
    ("은둔자의 망토", 2000000, "cloak costume"),
    ("용기의 망토", 1000000, "cape"),
    ("열정의 가면", 1000000, "mask"),
    ("붉은 외알 안경", 800000, "glasses costume"),
    ("선왕의 증표", 1500000, "king token"),
    ("선왕의 장갑", 1500000, "king gloves"),
    ("도둑의 장갑", 1000000, "thief gloves"),
    ("흑신의 손톱", 1000000, "dark-god claw"),
    ("웅귀의 뚝심", 1000000, "bravery item"),
    ("육도", 1000000, "six-paths item"),
    ("근면함의 훈장", 1000000, "diligence medal"),
    ("언어반지(견본)", 100000, "sample ring"),
    ("언어반지", 500000, "language ring"),
    ("월간어심", 500000, "month ring"),
    ("창고확장권", 1000000, "warehouse expand"),
    ("창고이용권", 200000, "warehouse ticket"),
    ("등급상승물약", 500000, "rank potion"),
    ("이용권", 1000000, "mount ticket"),
    ("입장권", 500000, "entry ticket"),
    ("흑마소환권", 800000, "black horse"),
    ("사랑의 귀걸이", 1000000, "love earring"),
    ("사랑의 팔찌", 1000000, "love bracelet"),
    ("사랑의 목걸이", 1000000, "love necklace"),
    ("화목의 귀걸이", 1000000, "harmony earring"),
    ("화목의 팔찌", 1000000, "harmony bracelet"),
    ("화목의 목걸이", 1000000, "harmony necklace"),
    ("봉황 귀걸이", 1000000, "phoenix earring"),
    ("갑부의 목걸이", 1000000, "rich necklace"),
    ("군주의 증표", 1000000, "lord token"),
    ("웅신의 심장", 1000000, "bear heart"),
    ("현인의 지팡이", 800000, "sage staff"),
    ("시공의 반지", 1000000, "space ring"),
    ("인디언 인형", 500000, "indian doll"),
    ("인디언 팔찌", 800000, "indian bracelet"),
    ("철나한의 주먹", 800000, "iron fist"),
    ("악마의 가시", 800000, "demon thorn"),
    ("사라짐의 손거울", 300000, "mirror"),
    ("무기장의 메모", 200000, "weapon note"),
    ("무기장의 비전서", 300000, "weapon book"),
    ("진병기비급서", 300000, "skill book"),
    ("양손검 비전서", 300000, "2h skill book"),
    ("한손검 비전서", 300000, "1h skill book"),
    ("단검 비전서", 300000, "dagger book"),
    ("수석 수련자의 메모", 200000, "memo"),
    ("야공의 비전서", 300000, "skill book"),
    ("천명의 서", 300000, "destiny book"),
    ("선두", 100000, "head item"),
    ("주안술서", 300000, "spell book"),
    ("망각비전서", 500000, "forget book"),
    ("군직초기화", 500000, "rank reset"),
    ("체력초기화", 500000, "HP stat reset"),
    ("지능초기화", 500000, "INT stat reset"),
    ("근력초기화", 500000, "STR stat reset"),
    ("민첩초기화", 500000, "DEX stat reset"),
    ("길드인장", 500000, "guild seal"),
    ("비단보따리", 500000, "silk bundle"),
    ("동료와 회포", 100000, "companion"),
    ("전광판보따리", 100000, "billboard bundle"),
    ("원앙의 깃털", 200000, "mandarin feather"),
    ("청룡의숨결", 150000, "dragon breath"),
    ("탈석서", 100000, "stone remove"),
    ("만년한철", 200000, "eternal iron"),
    ("야공석", 100000, "stone"),
    ("현철", 100000, "iron"),
    ("수룡방", 500000, "dungeon"),
    ("수룡비늘", 100000, "scale"),
    ("수룡발톱", 150000, "claw"),
    ("초재부", 500000, "talisman"),
    ("재수대길부", 500000, "talisman"),
    ("삼재예방부", 500000, "talisman"),
    ("백기", 100000, "flag"),
    ("사제붓", 100000, "brush"),
    ("언어반지(견본)", 100000, "sample ring"),
]

# type-based fallback
TYPE_DEFAULT = {0: 500000, 3: 100000, 5: 100000, 6: 100000, 16: 1000000, 18: 500000, 19: 50000, 22: 500000, 23: 150000}

# ---------------------------------------------------------------------------
# De-duplikacio: a 70001-71136 tartomanyban tobb azonos nev, azonos funkcioju
# item van ket (vagy tobb) vnum alatt. Ezek egy resze igazi duplikatum
# (ugyanaz a proto-rekord, csak mas vnum), masik resze idotartam- vagy
# tipus-varians. A DEDUP tarolo a {eldobando_vnum: megtartando_vnum}
# lekepezest tartalmazza. Reszletek: DUPLIKATUMOK.md
#
# Szabalyok:
#  - a 71xxx sorozat az ujabb (mall) bejegyzes -> azt tartjuk meg,
#    kiveve ahol a USE (t3) verzio a rendes hasznalati utvonal
#  - a 70104-70107 negy teljesen azonos rekord (byte-idenikus) -> 1 marad
#  - 70006 nyelvgyuru 60mp-es selejt -> a 30 napos (71007) helyettesiti
DEDUP = {
    # third hand (제3의 손) - mall verzio
    70002: 71010,
    # six-paths item (육도) - mall verzio (180 vs 120)
    70003: 71012,
    # EXP ring (경험의 반지) - USE (t3) verzio
    70005: 71015,
    # language ring 60mp selejt -> 30 napos
    70006: 71007,
    # thief gloves (도둑의 장갑) - USE (t3) verzio
    70043: 71016,
    # true skill book (眞·재가비서) - mall verzio
    70045: 71051,
    # true skill book (眞·재경비서) - mall verzio
    70046: 71052,
    # cape of courage (용기의 망토) - azonos, az elso (ikonos) marad
    70057: 70038,
    # transformation orb (둔갑구) - 4 byte-azonos rekord, a mall verzio marad
    70104: 71093,
    70105: 71093,
    70106: 71093,
    70107: 71093,
    # hair dye - az 702xx regi shop, a 710xx a mall sorozat
    70202: 71075,
    70203: 71076,
    70204: 71077,
    70205: 71078,
    70206: 71079,
    # buff poti (도화주+) - az erosebb (1000 vs 800) marad
    71108: 70056,
    # mount tickets - a t16 st2 (idotartamos) verzio marad
    71114: 71115,
    71116: 71117,
    71118: 71119,
    71120: 71121,
}
DROPS = set(DEDUP.keys())

# embernek ertelmezheto indok minden eldobott vnumhoz (JSON export)
DEDUP_REASON = {
    70002: "Azonos a 71010-zel (Harmadik kéz) - a mall-sorozat marad",
    70003: "Azonos a 71012-vel (Hat út) - a mall-sorozat marad",
    70005: "Azonos a 71015-tel (Tapasztalat gyűrűje) - a USE (t3) változat marad",
    70006: "60 mp-es selejt nyelvgyűrű - helyette a 71007 (30 nap)",
    70043: "Azonos a 71016-tal (Tolvajkesztyű) - a USE (t3) változat marad",
    70045: "Azonos a 71051-gyel (skill könyv) - a mall-sorozat marad",
    70046: "Azonos a 71052-vel (skill könyv) - a mall-sorozat marad",
    70057: "Azonos a 70038-cal (Bátorság köpenye) - teljesen azonos rekord",
    70104: "Azonos a 71093-mal (átváltozás) - 4 bájt-azonos rekord",
    70105: "Azonos a 71093-mal (átváltozás) - 4 bájt-azonos rekord",
    70106: "Azonos a 71093-mal (átváltozás) - 4 bájt-azonos rekord",
    70107: "Azonos a 71093-mal (átváltozás) - 4 bájt-azonos rekord",
    70202: "Azonos a 71075-tel (hajfesték) - a 702xx régi shop-verzió",
    70203: "Azonos a 71076-tal (hajfesték) - a 702xx régi shop-verzió",
    70204: "Azonos a 71077-tel (hajfesték) - a 702xx régi shop-verzió",
    70205: "Azonos a 71078-cal (hajfesték) - a 702xx régi shop-verzió",
    70206: "Azonos a 71079-cel (hajfesték) - a 702xx régi shop-verzió",
    71108: "Azonos a 70056-tal (buff poti) - gyengébb (800 vs 1000)",
    71114: "Azonos a 71115-tel (lóbérlet) - t18, nincs lejárata",
    71116: "Azonos a 71117-tel (lóbérlet) - t18, nincs lejárata",
    71118: "Azonos a 71119-cel (lóbérlet) - t18, nincs lejárata",
    71120: "Azonos a 71121-gyel (lóbérlet) - t18, nincs lejárata",
}

TAB_NAMES = ("Támogatás / poti-buff-könyv", "Fejlődés / skill-reset-szórás", "Prémium / divat-ékszer-ló")

# Idotartam-alapu arazas: ezek NEM duplikatumok, hanem ugyanaz a targy
# mas lejarattal (a proto 107. offsetu erteke: nyelvgyuru/maszk = masodperc,
# fekete lo = nap). Az arat a lejartahoz igazitjuk.
# (vnum: (ar, kategoria))
DURATION_PRICE = {
    # language ring (언어반지)
    71005: (300000,  "language ring (7 nap)"),
    71006: (500000,  "language ring (15 nap)"),
    71007: (800000,  "language ring (30 nap)"),
    # passion mask (열정의 가면)
    71033: (600000,  "mask (15 nap)"),
    71011: (1000000, "mask (30 nap)"),
    # black horse ticket (흑마소환권) - 30/60/120/180 nap
    71131: (600000,  "black horse (30 nap)"),
    71132: (900000,  "black horse (60 nap)"),
    71133: (1400000, "black horse (120 nap)"),
    71134: (1800000, "black horse (180 nap)"),
}

# Fül-beosztas a shopban (a kliens max 3 fult tamogat NPC-nkent, uishop.py).
# A SQL pozicio = fül*100 + slot, tehat 0-99 / 100-199 / 200-299.
TAB1 = set(  # fül 1: kellek / poti / buff
    "buff poti,speed poti,att-speed poti,stat herb,life pill,mind pill,dragon pill,"
    "potion,heaven peach,candy,sugar cube,joke item,firework,EXP buff,dragon buff,buff,"
    "dragon stat,rank potion,dragon breath,transformation,treasure box,flag,brush,mirror,"
    "head item,weapon note,memo,crit book,pierce book,eternal iron,stone,iron,stone remove,"
    "talisman,type3-default,type6-default,type0-default".split(","))
TAB2 = set(  # fül 2: skill / reset / szorodas / kuldetes
    "skill book,rare skill book,spell book,destiny book,forget book,reset scroll,"
    "mission scroll,levelup quest,boss summon,mine-vein summon,metin summon,clams summon,"
    "pass paper,pass badge,entry ticket,scale,claw,silk bundle,billboard bundle,companion,"
    "mandarin feather,guild seal,empire change,name change,type18-default,EXP ring,"
    "lucky coin".split(","))
TAB3 = set(  # fül 3: premium / divat / ekszer / lo
    "third hand,language ring,month ring,sample ring,mask,cape,cloak costume,"
    "glasses costume,king token,king gloves,thief gloves,dark-god claw,bravery item,"
    "six-paths item,lucky ring (drop),love earring,love bracelet,love necklace,"
    "harmony earring,harmony bracelet,harmony necklace,phoenix earring,rich necklace,"
    "lord token,bear heart,sage staff,space ring,indian doll,indian bracelet,iron fist,"
    "demon thorn,crescent ring,goddess tear,giant tear,goddess doll,diligence medal,"
    "hair dye,mount ticket,black horse,warehouse ticket,warehouse expand,"
    "type16-default".split(","))

def tab_of(cat):
    if cat in TAB1:
        return 0
    if cat in TAB2:
        return 1
    return 2  # TAB3 + ismeretlen

priced = []
for it in mall:
    if it["vnum"] in DROPS:
        continue
    name = nm(it)
    price = None; cat = "misc"
    for kw, p, c in RULES:
        if kw in name:
            price, cat = p, c
            break
    if price is None:
        price = TYPE_DEFAULT.get(it["type"], 500000)
        cat = "type%d-default" % it["type"]
    # idotartam-alapu arazas felulirja a nev-alaput
    if it["vnum"] in DURATION_PRICE:
        price, cat = DURATION_PRICE[it["vnum"]]
    priced.append((it["vnum"], name, it["type"], price, cat))

print("total items after dedup: %d" % len(priced))
for vnum, name, t, price, cat in priced:
    print("%6d %-24s type=%-2d %9d  %s" % (vnum, name, t, price, cat))

# ---- output: SQL + listing ----
def tab_order(priced):
    return sorted(priced, key=lambda x: (tab_of(x[4]), x[0]))

with open("premium_shop.sql", "w", encoding="utf-8") as f:
    f.write("-- ============================================================================\n")
    f.write("-- Madocsa2 - Premium bolt (ex dragon-coin mall) Yang-arak\n")
    f.write("-- Alap: vendor-eladasi ar gazdasag (~20-30 ezer yang/ora, lvl 20-30)\n")
    f.write("-- Item nevek az item_proto-bol (EUC-KR), vnum az iranyado\n")
    f.write("-- Sema: klasszikus Ymir shop/shop_item; a szervered oszlopaihoz igazitsd\n")
    f.write("-- %d tetel (22 duplikatum vnum eltavolitva, reszletek: DUPLIKATUMOK.md)\n" % len(priced))
    f.write("-- 3 ful NPC-nkent: position = ful*100 + slot (0-99 / 100-199 / 200-299)\n")
    f.write("--   ha a szerver nem fuloz, max 100 tetel/NPC -> 2-3 NPC-re kell osztani\n")
    f.write("-- ============================================================================\n\n")
    f.write("CREATE TABLE IF NOT EXISTS `shop` (\n")
    f.write("  `shop_id` INT NOT NULL,\n")
    f.write("  `npc_vnum` INT NOT NULL DEFAULT 0,\n")
    f.write("  `name` VARCHAR(64) NOT NULL DEFAULT '',\n")
    f.write("  PRIMARY KEY (`shop_id`)\n);\n\n")
    f.write("CREATE TABLE IF NOT EXISTS `shop_item` (\n")
    f.write("  `shop_id` INT NOT NULL,\n")
    f.write("  `item_id` INT NOT NULL,\n")
    f.write("  `price` BIGINT NOT NULL DEFAULT 0,\n")
    f.write("  `position` INT NOT NULL DEFAULT 0,\n")
    f.write("  `count` INT NOT NULL DEFAULT 1,\n")
    f.write("  PRIMARY KEY (`shop_id`, `position`)\n);\n\n")
    f.write("-- Premium bolt az 1. es 2. fovaros kellekkereskedojen (9003 / 9010)\n")
    f.write("INSERT INTO `shop` (`shop_id`, `npc_vnum`, `name`) VALUES\n")
    f.write("  (1, 9003, 'Premium bolt'),\n")
    f.write("  (2, 9010, 'Premium bolt');\n\n")
    tabs = ("Támogatás / poti-buff-könyv", "Fejlődés / skill-reset-szórás", "Prémium / divat-ékszer-ló")
    for shop_id, npc in ((1, 9003), (2, 9010)):
        f.write("-- shop %d (NPC %d) - 3 ful\n" % (shop_id, npc))
        for tab in range(3):
            items = [x for x in tab_order(priced) if tab_of(x[4]) == tab]
            f.write("-- fül %d (%s): %d tetel\n" % (tab + 1, tabs[tab], len(items)))
            for slot, (vnum, name, t, price, cat) in enumerate(items):
                pos = tab * 100 + slot
                f.write("INSERT INTO `shop_item` (`shop_id`, `item_id`, `price`, `position`, `count`) VALUES (%d, %d, %d, %d, 1); -- %s [%s]\n"
                        % (shop_id, vnum, price, pos, name, cat))
        f.write("\n")

with open("premium_items.txt", "w", encoding="utf-8") as f:
    f.write("vnum\tnev\ttype\tar_yang\tkategoria\tful\n")
    for vnum, name, t, price, cat in tab_order(priced):
        f.write("%d\t%s\t%d\t%d\t%s\t%d\n" % (vnum, name, t, price, cat, tab_of(cat) + 1))

# ---- output: JSON (Lovable / egyeb felhasznalo oldalak szamara) ----
try:
    import names_hu_en as NE
except ImportError:
    NE = None

try:
    import descriptions_hu as DH
except ImportError:
    DH = None

order = tab_order(priced)
tab_counts = {}
for _, _, _, _, cat in order:
    tab_counts[tab_of(cat) + 1] = tab_counts.get(tab_of(cat) + 1, 0) + 1

by_vnum = {x[0]: x for x in order}
dups = {}
for drop, keep in sorted(DEDUP.items()):
    entry = dups.setdefault(keep, {"dropped": [], "reasons": []})
    entry["dropped"].append(drop)
    entry["reasons"].append(DEDUP_REASON.get(drop, ""))
duplicates = []
for keep, e in sorted(dups.items()):
    name = by_vnum.get(keep, (keep, ""))[1]
    duplicates.append({
        "kept_vnum": keep,
        "name": name,
        "dropped_vnums": e["dropped"],
        "reason": "; ".join(r for r in e["reasons"] if r),
    })

items = []
for vnum, name, t, price, cat in order:
    icon = "icons/items/%d.png" % vnum if os.path.exists(os.path.join(HERE, "icons", "items", "%d.png" % vnum)) else None
    hu = en = ""
    if NE:
        hu, en = NE.NAMES.get(vnum, ("", ""))
    desc_hu = ""
    if DH:
        desc_hu = DH.DESC.get(vnum, DH.CATEGORY_FALLBACK.get(cat, ""))
    items.append({
        "vnum": vnum,
        "name": name,
        "name_hu": hu,
        "name_en": en,
        "type": t,
        "price": price,
        "category": cat,
        "tab": tab_of(cat) + 1,
        "icon": icon,
        "desc_hu": desc_hu,
    })

payload = {
    "meta": {
        "project": "Madocsa2 premium bolt (ex dragon-coin mall, Yang-arak)",
        "total_items": len(items),
        "total_before_dedup": len(mall),
        "dropped_duplicates": len(DROPS),
        "currency": "yang",
        "shops": [
            {"npc_vnum": 9003, "map": "1. fovaros (Map1)", "npc_name": "goods / kellekkereskedo"},
            {"npc_vnum": 9010, "map": "2. fovaros (Map2)", "npc_name": "goods_02 / kellekkereskedo"},
        ],
        "tabs": [{"tab": i + 1, "name": TAB_NAMES[i], "count": tab_counts.get(i + 1, 0)} for i in range(3)],
        "icon_note": "A galeria-ikonok az m2icondb.com sprite-bol szarmaznak; jatekban a kliens sajat packjai rajzoljak az ikonokat, ott minden tetelnek lesz kepe.",
    },
    "items": items,
    "duplicates": duplicates,
}

with open("premium_items.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)
print("wrote premium_items.json (%d items)" % len(items))

print("wrote premium_shop.sql (%d items, 3 tabs/shop) and premium_items.txt" % len(priced))
