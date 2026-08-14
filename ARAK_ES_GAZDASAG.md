# Árképzés és gazdaság — módszertan és források

## Az alapelv

A szerveren nincs játékos piac, ezért **minden bevétel a vendor eladási árból
származik**. A shop árakat ahhoz méreteztük, hogy lvl 20–30 között hány óra
farm egy-egy tétel. A konkrét árak a kliens **saját item_proto-jából** kinyert
valós eladási árakon alapulnak — nem tippek.

## Tények a kliens protójából (20110915_ymir_item_proto, 5227 item)

| Item | `gold` (vendor eladási ár) | `buy` (bolti vételár) |
|---|---|---|
| Quest mat-ok (type=5: disznóorr, tigrisbőr, farkasbunda, pókláb, kígyóbőr, ...) | **mind 300** | 500–36 000 |
| 장검 (hosszú kard) +0 | 400 | 400 |
| 월도 +0 | 600 | 600 |
| 세검 +0 | 800 | 800 |
| 낭아도 +0 | 3 000 | 3 000 |
| Ezüstérc / bányászott nyersanyag | 1 000 | 50 |
| Piros poti (közepes) | 96 | 90 |
| Kék poti (közepes) | 288 | 360 |
| 은괴 (50 000 yang rúd) | 50 500 | 250 000 |
| Mall tárgyak (70001–71136) | többnyire 0 | változó |

Következtetés: piac nélkül egy quest-mat **300-ért** adható el, tehát az órabér
jóval alacsonyabb, mint piaci áras szervereken.

## Becsült órabér lvl 20–30 (csak vendor ár)

| Forrás | Érték/óra | Megjegyzés |
|---|---|---|
| Mob gold drop | ~6–20k | ~100–300/kill, 30–50% esély, ~200 kill/óra — **becslés**, a szerver mob táblájából pontosítható |
| Quest mat-ok | ~6–9k | 20–30 db × 300 |
| Fegyver/páncél drop | ~1–3k | 1–3 db × 400–800 |
| **Összesen** | **~15–30k** | |

A pontos mob gold a szerver `mob_proto`/mob táblájában van (a kliens `936mob_proto`
más tömörítést használ, nem dekódoltuk — a `parse_proto.py` erre alkalmatlan).

## Ársávok (lefelé kerekítve) és farmidők

| Ársáv | Példák | Farmidő (@20k/h) |
|---|---|---|
| 10–50k | poti, buff, átváltozás, küldetés | 0,5–2,5 óra |
| 100k | idézők, upgrade anyag, sárkányvérek | ~5 óra |
| 200–300k | EXP buff (축복의 구슬, 불경), hajfesték, skill könyv | 10–15 óra |
| 500k | reset iratok, nyelvgyűrű, talizmán, 재경비서 | ~1 hét (napi 3–4 óra) |
| 800k | fekete ló, köpenyek | 1–1,5 hét |
| 1–1,5M | ékszerek, gyűrűk, kesztyűk | 1–2 hét |
| 2M | prémium (köpeny, holdgyűrű, névváltoztatás) | késői cél |

Elv: a **fogyasztási cikkek legyenek olcsók** (napi szinten vehetők), a
**jelmezek/ékszerek a pénznyelők**, a drága tárgyak késői célok.

## A 186 mall item kategória-összesítője (dedup után)

| Kategória | db | Átlagár |
|---|---|---|
| boss summon | 15 | 150k |
| hair dye | 8 | 300k |
| mount ticket | 9 | 1M |
| skill book | 8 | 325k |
| dragon stat | 7 | 100k |
| transformation | 2 | 50k |
| reset scroll | 6 | 500k |
| rare skill book (재경비서/재가비서) | 4 | 500k |
| black horse (30–180 nap) | 4 | 1,18M |
| language ring (7–30 nap) | 3 | 533k |
| stat herb | 4 | 30k |
| ... | ... | ... |

A teljes lista: `premium_items.txt`. Az árképző szabályok: `price_mall.py` tetején.

## Kutatási források (firecrawl, 2026-08)

Az órabér-becsléshez és a gazdasági kérdésekhez:

- Metin2 Yang farming & economy guide (gamemarket.gg) — alacsony szintű bevételi források, metin farm
- Metin2 – How to make Yang (coinlooting.com) — Map1 farm (lvl 15), up-item lista, dupla drop
- "How to fill your pockets with yang" (Steam guide, peachica) — horgászat 30+, bányászat 30+, metin vadászat lvl 35 Map2
- r/Metin2 "Yang making in early lvls" — cor-ring árak 750k–1.2M (piaci viszonyítás)
- metin2.dev "Proto Unpacker" (Owsap) — a proto formátum (MIPX/MCOZ/TEA/LZO/Snappy, 2014-es kulcsok) dokumentációja
- christian-roggia/metin2-myclient-system-editing — `item_proto.cpp` (Load/Save formátum, TEA kulcs, LZO)

Figyelmeztetés: a webes források órabér-számai (500k–2M/óra lvl 45+) **piaci
áras** szerverekre vonatkoznak — ez a szerver piac nélküli, ezért csak
struktúrában használtuk őket.
