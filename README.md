# Prémium bolt — a sárkányérme (item mall) Yang-alapú átállása

Élő előnézet (Lovable): https://madocsa2premium.lovable.app/

## Cél

A szerveren a **sárkányérmés item mall megszüntetése** és a benne lévő
tárgyak **Yang-ért vásárolhatóvá tétele NPC shopból**. Árképzés kizárólag a
**vendor eladási árakra** épül, mert a szerveren nincs játékos piac (piaci ár irreleváns).

## Állapot (teendő-lista)

- [x] **Kliens oldali mall kikapcsolás** — 3 módosítás a `Madocsa2/pack/root/` fájlokban (részletek: `KLIENS_VALTOZASOK.md`)
- [x] **Item proto dekódolás** — a kliens saját `20110915_ymir_item_proto`-jából kinyerve a valós árak
- [x] **208 mall item árazása** Yang-ban, SQL + lista generálva
- [x] **Duplikátum-szűrés** — 22 vnum kikerült, 186 tétel maradt (részletek: `DUPLIKATUMOK.md`)
- [ ] **Szerver oldali integráció** — séma/NPC bekötés a szerver forrásában (részletek: `SZERVER_INTEGRACIO.md`)
- [ ] **Szerver oldali mall/másodlagos érme kikapcsolás** — a szerver mall pakettjeinek eltávolítása

## Fájlok

| Fájl | Tartalom |
|---|---|
| `premium_shop.sql` | `shop`/`shop_item` séma + 372 INSERT (186 item × 2 bolt: NPC 9003 és 9010), 3 fülre bontva |
| `DUPLIKATUMOK.md` | Duplikátum-elemzés: 22 vnum törlésének oka, időtartam-árazás, kereskedő-ajánlás |
| `premium_items.txt` | Tab-elt lista: vnum / név / type / ár / kategória / fül |
| `premium_items.json` | **JSON export (Lovable/weboldal)** — 186 tétel HU/EN/KO névvel, magyar leírással (`desc_hu`), árral, füllel, ikonnal + duplikátum-leképezés |
| `descriptions_hu.py` | A 186 tétel magyar tárgyleírása (vnum → "mire jó") — a JSON `desc_hu` mezőjének forrása |
| `price_mall.py` | Az árképző generátor — szabályok a tetején, újrafuttatható |
| `parse_proto.py` | A kliens item_proto dekódolója (MIPX/MCOZ/TEA/LZO1X) |
| `items_dump.txt` | A teljes 5227 itemes dump (minden tétel árai) |
| `ARAK_ES_GAZDASAG.md` | Árképzési módszertan, ársávok, kutatási források |
| `SZERVER_INTEGRACIO.md` | Szerver bekötés lépésről lépésre (agent-nek) |
| `KLIENS_VALTOZASOK.md` | Kliens módosítások pontos helye és oka |
| `preview.html` | **Tárgy galéria előnézet** — ikon + név + ár, kategória szűrővel (lásd lent) |
| `preview_data.json` | A galéria adatforrása (vnum / név / ár / kategória / ikon pozíció) |
| `icons/` | m2icondb.com sprite-ok (hivatalos + nem hivatalos) és CSS-ek — a galéria ezeket használja |
| `screenshots/` | A galéria vizuális QA screenshotjai (visual-agent ellenőrzés) |
| `build_icons.py` | Sprite CSS → ikon pozíciók kinyerése, `preview_data.json` generálás |
| `build_gallery.py` | `preview.html` generálás az adatokból |

## Tárgy galéria (preview.html)

A `preview.html` egy önálló, dark témájú galéria: mind a 186 tétel kártyán
**magyar név + angol név** (az eredeti koreai név tooltipben látható),
vnum, kategória, Yang ár és vásárlási hely — névre (magyar/angol) vagy
vnumra keresővel. Megnyitás:

```bash
cd premium-bolt && python3 -m http.server 8000
# böngésző: http://localhost:8000/preview.html
```

- A magyar/angol névtár a `names_hu_en.py`-ban van (vnum → (HU, EN)),
  208/208 tételre (a dedup a meglévő vnumok közül válogat, így minden
  megtartott tételnek van neve). Ahol a hivatalos fordítás bizonytalan
  (pl. 71084 재경비서), ott értelmes leíró név — a szerver saját lokálja az irányadó.
- **"Hol vehető" szekció**: mindkét bolt (NPC 9003 → 1. főváros / Map1,
  NPC 9010 → 2. főváros / Map2) térképvázlaton jelölve — a kellékkereskedő
  sárga gyűrűvel kiemelve, mellette a referencia NPC-k (fegyver/páncél, bank,
  átjáró). Minden kártyán ott a vásárlási hely is. A vázlat tájékoztató —
  a pontos spawn a szerver NPC konfigjában van.
- Nincs kategória-szűrő — csak névre/vnumra kereshető (a kérés szerint).
- Ikonok: **m2icondb.com** (Karbust) hivatalos sprite — a 186-ból **125** tételhez
  van ikon. Az ikonok **egyenként kivágott PNG-ként** (`icons/items/*.png`) vannak
  tárolva, és sima `<img>`-ként jelennek meg — ez minden böngészőben és
  file://-ból is megbízhatóan működik (a sprite CSS-technika nem vált be).
  A 61 hiányzóhoz "?" helyettesítő (nincs hivatalos ikon az adatbázisban;
  a hiányzók nagy része a kiszűrt duplikátum vnum volt — részletek:
  `DUPLIKATUMOK.md`. A játékban a kliens a saját packjaiból rajzolja az
  ikonokat, így ott ezek is megjelennek).
- A sprite CSS-ekre (`icons/icons-sprite-official.css`) csak az újrageneráláshoz
  van szükség (`build_icons.py`); a galéria futásához nem.
- Vizuális QA elkészült (visual-agent / gpt-5.6-luna, screenshotok a
  `screenshots/` mappában): ikonok, térkép, akcentusok, layout rendben —
  pixelesen is igazolva (a kivágott PNG megegyezik a böngészőben renderelttel).
- A sprite CSS/JS formátuma: az ikon-osztálynevek az **item vnumok** (pl.
  `.icon-28960` = metin kő), a pozíciókat csoportos CSS szabályok adják meg.
  Újragenerálás: `python3 build_icons.py && python3 build_gallery.py`.
- A nem hivatalos sprite (`icons/icons-sprite-unofficial.*`) UUID-kat használ
  vnum-leképezés nélkül — a 66 hiányzó tételhez így nem köthető be.

## Adatforrások

- A kliens proto: `Madocsa2/pack/root/20110915_ymir_item_proto`
  - Formátum: MIPX fejléc (20 bájt) + LZOObject (MCOZ, 16 bájt) + TEA-titkosított LZO1X blokk
  - TEA kulcs (2014-es, minden ilyen korú kliensnél ugyanaz): `[0x0002A4A1, 0x045415AA, 0x185A8BE7, 0x01AAD6AB]`
  - Rekord: 152 bájt; **`gold` = vendor eladási ár**, `buy` = bolti vételár
  - 5227 item; a mall tárgyak vnum tartománya: **70001–71136** (208 db)
- A mob proto (`936mob_proto`) **nem dekódolható** a jelenlegi eszközzel
  (eltérő LZO változat; Snappy/LZO1Y sem stimmel). A mobok gold dropja a
  **szerver mob táblájából** olvasandó — az árképzésnél becsléssel számoltunk.

## Gazdasági alap (miért ezek az árak)

Lvl 20–30, vanilla, **csak vendor eladási ár** (piac nélkül):

- Quest mat-ok (disznóorr, tigrisbőr, farkasbunda...): **300 yang/db** fixen (a protoból)
- Alacsony fegyverek eladási ára: 400–800 yang
- Mob gold: ~100–300/kill (becslés, szerver beállítás függő)
- **Becsült órabér: ~15–30 ezer yang**

Ársávok (lefelé kerekítve, a 186 tételre):

| Ársáv | Tipikus tartalom |
|---|---|
| 10–50k | poti/buff, átváltozás, küldetés |
| 50–200k | idézők (boss/metin/érc), upgrade anyag, EXP buff |
| 200–500k | hajfesték, skill könyv, reset iratok, talizmán |
| 500k–1M | lovak, köpenyek, gyűrűk, kesztyűk |
| 1–2M | prémium ékszerek, köpeny, névváltoztatás |

## Gyors újragenerálás

```bash
python3 price_mall.py                    # újragenerálja premium_shop.sql + premium_items.txt
python3 parse_proto.py Madocsa2/pack/root/20110915_ymir_item_proto dump   # teljes item dump
```

## Kulcsfontosságú figyelmeztetések

1. Az SQL **önmagában nem elég** — a szervernek vagy ugyanez a DB séma kell, vagy
   át kell írni a szerver shop-formátumára (`shop.txt` / script), és az NPC-t hozzá
   kell kötni a shophoz. Lásd `SZERVER_INTEGRACIO.md`.
2. A kliens a shopot szerver-pakettből kapja — **kliens oldalon semmi extra nem kell**
   a shopokhoz, csak a mall UI kikapcsolása történt meg.
3. A kliens módosítások csak **repack után** (`root.epk`) érvényesek.
4. **Biztonság:** a kliens mappájában lévő `credentials` fájlt és a
   `serverinfo.py`-ban található szerver IP-t/portokat soha ne töltsd fel
   sehová — ez a repo csak generikus, tárgyakkal kapcsolatos adatokat tartalmaz.
