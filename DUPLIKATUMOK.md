# Duplikátum-elemzés — prémium bolt tárgylista (70001–71136)

## Összegzés

A 208 tételes listából **22 vnum kikerült** (igazi duplikátumok), így **186 tétel**
maradt. A `price_mall.py`-t kiegészítettük deduplikációs leképezéssel, időtartam-alapú
árazással és 3 fülre bontott SQL-lel — a `premium_shop.sql`, `premium_items.txt`,
`preview_data.json` és `preview.html` mind újra lett generálva.

Az elemzés a kliens `20110915_ymir_item_proto`-jából készült: minden rekord 152 bájt,
**byte-szintű összehasonlítással** (vnum nélkül) + normalizált név alapján. A
107. offszeten lévő 4 bájtos érték a **lejárati időt** tartalmazza (nyelvgyűrű/maszk:
másodperc, fekete ló: nap).

## 1. Igazi duplikátumok — ugyanaz a tárgy, 2+ vnum alatt (1 marad)

| Tárgy (koreai) | Eldobva | Megtartva | Miért az marad |
|---|---|---|---|
| 眞·재가비서 (skill könyv) | 70045 | **71051** | 71051 a mall-sorozat (flag 0x8180) |
| 眞·재경비서 (skill könyv) | 70046 | **71052** | mall-sorozat + a galériában van ikonja |
| 경험의 반지 (EXP ring) | 70005 | **71015** | 71015 USE (t3) = rendes használati útvonal |
| 도둑의 장갑 (tolvajkesztyű) | 70043 | **71016** | USE (t3) változat |
| 도화주+ (buff poti) | 71108 | **70056** | 70056 az erősebb (1000 vs 800) |
| 둔갑구 (átváltozás) | 70104–70107 | **71093** | a 4 régi rekord **byte-azonos** (lásd alább) |
| 염색약 ×5 (hajfesték) | 70202–70206 | **71075–71079** | 702xx régi shop-verzió, 710xx a mall-verzió |
| 용기의 망토 (bátorság köpeny) | 70057 | **70038** | teljesen azonos rekord |
| 육도 | 70003 | **71012** | 71xxx mall-sorozat |
| 제3의 손 (harmadik kéz) | 70002 | **71010** | mall-sorozat |

Megjegyzés a **둔갑구**-hoz: a 70104/70105/70106/70107 négy rekord bájt szinten
**teljesen azonos** (csak a vnum más) — ez a lista egyetlen "tiszta" duplikátumcsoportja.
A kliens tooltipje csak a 70103–70106 tartományt kezeli átváltozó tárgyként
(`uitooltip.py` `__IsPolymorphItem`), és az átváltozás célja a socketben lenne — ami a
proto szerint üres. **Szerveren tesztelni kell, hogy a megtartott 71093 tényleg
átváltoztat-e**; ha nem, akkor a szerver a 70104–70107 valamelyikét várja, és akkor
azt kell a shopban tartani (egyet a négy közül).

## 2. Időtartam-variánsok — NEM duplikátumok, maradnak (ár skálázva)

Ugyanaz a tárgy, más lejárattal. A korábbi generálás mindegyiket ugyanannyiért adta —
ez hiba volt, az új árak a lejárathoz igazodnak.

| Tárgy | vnum | Lejárat | Új ár |
|---|---|---|---|
| 언어반지 (nyelvgyűrű) | ~~70006~~ | 60 mp (selejt — kikerült) | — |
| | 71005 | 7 nap | 300.000 |
| | 71006 | 15 nap | 500.000 |
| | 71007 | 30 nap | 800.000 |
| 열정의 가면 (szenvedélymaszk) | 71033 | 15 nap | 600.000 |
| | 71011 | 30 nap | 1.000.000 |
| 흑마소환권 (fekete ló) | 71131 | 30 nap | 600.000 |
| | 71132 | 60 nap | 900.000 |
| | 71133 | 120 nap | 1.400.000 |
| | 71134 | 180 nap | 1.800.000 |

A lejárati értékek a proto 107. offszetéről jönnek (nyelvgyűrű/maszk: 604800 = 7 nap,
1296000 = 15 nap, 2592000 = 30 nap; fekete ló: 30/60/120/180). Ha a szerveren a
lejárat ettől eltérő, az árakat arányosan lehet igazítani.

## 3. Lóbérlet típusvariánsok — t18 vs t16 (1 marad)

| Tárgy | Eldobva (t18, nincs lejárat) | Megtartva (t16 st2, 120) |
|---|---|---|
| 저신이용권 | 71114 | **71115** |
| 산견신이용권 | 71116 | **71117** |
| 투지범이용권 | 71118 | **71119** |
| 사자왕이용권 | 71120 | **71121** |

A t18-as változat értéke 0 (nincs időtartama), a t16 st2-es 120 — a t16 a működő
(modernebb) útvonal, azt tartottuk meg. A fehér/fekete változatok (백사자 71124,
흑저신 71125, ...) értéke 600 — ezek külön (drágább) termékek, a listában maradnak,
de a 600-as érték miatt az áruk felülvizsgálandó (a doc írásakor 1.000.000).

## 4. Miért nincs kép egyes kártyákon?

- A galéria ikonjait az **m2icondb.com sprite adatbázisa** adja; a 208-ból ott 66 vnum
  nem szerepelt → "?" kártya. Ebből **21 a duplikátum-csoportok tagja volt** (jellemzően
  a megtartandó mall-változat párja), tehát a hiányzó képek nagy része éppen a duplikátum
  vnumokra esett.
- Dedup után 186 tétel maradt, ebből **125-nek van ikonja, 61-nek nincs** a galériában.
- **A játékban ettől még mindegyik tárgynak lesz ikonja**: a kliens a saját packjaiból
  (`ETC.epk` / `locale_hu.epk` ikon mappáiból) rajzolja az ikonokat a vnum alapján, és
  ezek mind stock mall-itemek — a packban ott a képük. A galéria "?" csak a külső
  adatforrás hiányossága. (A szerverre kötés után egy gyors szemrevételezés a boltban
  megerősíti.)

## 5. Kereskedő kérdés — hova kerüljenek a tárgyak?

**Rövid válasz: nincs köztük fegyver vagy páncél, ezért a "fegyver a fegyveresnél,
páncél a páncélosnál" felosztás nem alkalmazható — és külön prémium boltot érdemes
nekik csinálni, nem a meglévő NPC-kbe keverni.**

- A lista típuseloszlása a protoból (t1 = fegyver, t2 = páncél **egy sem**):
  t0 (20), t3 use (75), t5 (4), t6 (9), t16 mall (49), t18 (22), t19 (5), t22 (2), t23 (22).
  A "fegyvernek" tűnő tételek (pl. 현인의 지팡이 = bölcsbot) is prémium/kellék jellegűek.
- A meglévő fegyver- és páncélkereskedők (9001/9002, 9007/9008) normál áron, vendor
  árképzéssel működnek — a prémium tételek (100k–2M yang) oda keverve összezavarná a
  boltot. **Külön prémium bolt NPC + külön fülök a helyes megoldás.**
- **Kliens korlátok** (`uishop.py`): NPC-nként max **3 fül** (2 középső vagy 3 kis fül),
  fülönként `shop.SHOP_SLOT_COUNT` slot (a C++ modul konstansa, jellemzően 50–100). A
  generált SQL **3 fülre** bontja a 186 tételt (58 / 65 / 63), pozíció = fül·100 + slot.
- Ha a szerver **nem fülözi** a shopot (sima lista, max ~100 tétel/NPC), akkor a 186
  tételt **2–3 NPC-re kell osztani** — ez is megoldható, lásd alább.
- **Igen, lehet új kereskedő NPC-t tenni a meglévők mellé.** A shop tartalma a
  szerverről jön (pakett), a kliens oldalán semmi extra kell: új NPC vnum a szerver
  NPC-táblájába + NPC→shop kötés (DB-ben `shop.npc_vnum`, vagy scriptelt
  `npc.open_shop(...)`). Ugyanaz a goods-NPC modell használható, mint a 9003/9010.
- A 3. fővárosnak nincs goods NPC-je a kliens `npclist.txt`-jében (9013+) — ha a
  szerveren létezik ilyen, oda is felvehető ugyanez a shop.

### Javasolt kötés

| NPC | Hely | Tartalom |
|---|---|---|
| 9003 (goods) | 1. főváros | Prémium bolt — 3 fül: 1) kellék/poti/buff, 2) skill/reset/szórás, 3) prémium/divat/ékszer/ló |
| 9010 (goods_02) | 2. főváros | Ugyanaz |
| (új NPC-k) | 1–2. főváros, a prémium NPC mellé | Ha a szerver nem fülöz: 2–3 külön prémium NPC kategóriánként |

## 6. Szerveren tesztelendő

1. A megtartott vnumok szerepelnek-e a **szerver item-táblájában** (a kliens proto és a
   szerver proto közötti eltérés a leggyakoribb gond).
2. **둔갑구 (71093)** átváltoztat-e; ha nem, a szerver által várt vnumra cserélni.
3. A t16-os (mall) tételek jobbklikkre használhatók-e a játékban (többségük igen; a
   szerver `UseItem` kezelésétől függ).
4. Lóbérletek (71115/71117/71119/71121 + fehér/fekete) és nyelvgyűrűk lejárata működik-e.
5. A 3 fül megjelenik-e a boltban (ha nem, fülönként 100 alatti tételszámnál is
   ellenőrizni a szerver fül-kezelését).
