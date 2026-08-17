# Szerver oldali integráció — prémium bolt (Yang-alapú)

A dokumentum leírja, hogyan kell bekapcsolni a 186 tételes prémium boltot a szerveren.
**Ez a stock old-metin2 szerverre vonatkozik** (`git.old-metin2.com/metin2/server`).

---

## 0. Áttekintés

A prémium bolt két NPC-n jelenik meg (9003 / 9010), 3-3 füllel.
**FIGYELEM: fülenként max 40 tétel** (`SHOP_HOST_ITEM_MAX_NUM = 40`)!

| NPC | Fül | Név | db |
|---|---|---|---|
| 9003 (1. főváros) | 1 | Kellék / Poti | 20 |
| | 2 | Buff / EXP | 35 |
| | 3 | Skill / Könyv | 33 |
| 9010 (2. főváros) | 1 | Idéző / Küldetés | 38 |
| | 2 | Ékszer / Kiegészítő | 33 |
| | 3 | Haj / Ló / Egyéb | 27 |

Minden tétel **Yang-ban** fizethető (nincs sárkányérme).

---

## 1. shop_table_ex.txt létrehozása

A szerver `data/` mappájába kell tenni a `shop_table_ex.txt` fájlt.
Ez a fájl határozza meg, melyik NPC milyen boltot nyit, és milyen tételeket árul.

### Formátum

```
Group shopnpc
{
    npc     group
    9003    kellek_buff
    9003    skill_fejlodes
    9003    premium_divat
    9010    kellek_buff
    9010    skill_fejlodes
    9010    premium_divat
}

Group kellek_buff
{
    cointype    Gold
    name        Kellék / Buff
    sort        None

    Group items
    {
        vnum    count   price
        70007   1       500000
        70008   1       100000
        ...
    }
}
```

### Figyelmeztetés

A `shop_table_ex.txt` **CShopEx-et** hoz létre. Ha a szerver már használ sima
`CShop`-ot ugyanahhoz az NPC-hez (pl. a 9003-as kellékkereskedőnek van sima
shopja is), akkor a szerver hibát dob:

```
"9003 cannot have both original shop and extended shop"
```

**Megoldás:** távolítsd el a 9003/9010-es sima shop bejegyzéseket a szerver
adatbázisából (vagy a `shop` / `shop_item` táblákból), mielőtt a
`shop_table_ex.txt`-et betöltöd.

### A teljes fájl

A `shop_table_ex.txt` tartalmát a generátor készíti (`python3 price_mall.py`),
vagy kézzel is összeállítható. A formátum:

```
Group shopnpc
{
    npc     group
    9003    kellek_poti
    9003    buff_exp
    9003    skill_konyv
    9010    summons
    9010    ekszer_kiegeszito
    9010    haj_lo_egyeb
}

Group kellek_poti
{
    cointype    Gold
    name        Kellék / Poti
    sort        None

    Group items
    {
        vnum    count   price
        70007   1       500000
        70008   1       100000
        ...
    }
}
```

A generált fájl: `shop_table_ex.txt` (a repo gyökerében).
Másold a szerver `data/` mappájába.

---

## 2. Alternatíva: SQL alapú shop (ha a szerver ezt használja)

Ha a szerver nem fájl-alapú, hanem SQL alapú shop rendszert használ (`shop` /
`shop_item` táblák), akkor a `premium_shop.sql` futtatható:

```sql
-- Ellenőrizd, hogy a séma egyezik-e a szerveredével!
-- A `premium_shop.sql` tetején lévő CREATE TABLE mutatja a feltételezett sémát.

-- Ha a tábla nevek/oszlopok eltérnek, az INSERT-eket át kell írni.

-- Fontos: ez a séma CShopEx-et használ (3 fül NPC-nként).
-- Ha a szerver sima CShop-ot használ, akkor a position oszlopot
-- át kell gondolni (nincs tab támogatás).
```

---

## 3. NPC elhelyezés a térképen

A 9003/9010-es NPC-k már a fővárosokban vannak (lásd `metin2_map_a1/npc.txt`).
Ha új NPC-ket szeretnél (pl. külön bolt kategóriánként), új NPC vnumokat kell
használni.

### Elérhető merchant modellek

| Vnum | Név | Megjegyzés |
|---|---|---|
| 20010 | peddler | Utazó kereskedő — jó választás prémium bolthoz |
| 20022 | young_merchant | Fiatal kereskedő — szabad modell |
| 20042 | peddler | Utazó kereskedő (másik variáns) |

### Új NPC hozzáadása a térképhez

A `gamefiles/data/map/metin2_map_a1/npc.txt` fájlba (1. főváros):

```
// Prémium bolt (új NPC)
m	680	565	0	0	0	8	1m	100	1	20010
```

Formátum: `type	cx	cy	sx	sy	z	dir	time	percent	count	vnum`

- `m` = mob/NPC
- `cx, cy` = pozíció (térkép koordináta)
- `z` = magasság (0 = alapértelmezett)
- `dir` = irány (0-7, 8 = alapértelmezett)
- `count` = darabszám (1 = egyetlen NPC)
- `vnum` = NPC vnum (20010 = peddler)

### Új NPC shop konfigja

Ha új NPC-t adsz hozzá (pl. 20010), a `shop_table_ex.txt`-be kell adni:

```
Group shopnpc
{
    npc     group
    20010   premium_tab1
    20010   premium_tab2
    20010   premium_tab3
}

Group premium_tab1
{
    cointype    Gold
    name        Kellék / Buff
    sort        None
    Group items
    {
        vnum    count   price
        70007   1       500000
        ...
    }
}
```

---

## 4. A sárkányérme rendszer

A stock old-metin2 szerverben a `CShopEx` (bővített shop) kódja benne van, de
**alapból NEM aktív** — csak akkor töltődik be, ha van `shop_table_ex.txt`.
A mi konfigunk `cointype: Gold`-ot használ, tehát csak Yang-ot kezel.

Ha a szerveren van `shop_table_ex.txt` sárkányérmés fülekkel (`cointype: SecondaryCoin`),
azokat át kell írni `Gold`-ra.

---

## 5. Tesztelés

1. **Szerver újraindítás** a `shop_table_ex.txt` betöltése után.
2. **Bejelentkezés**, a 9003-as (vagy új NPC) megnyitása.
3. **3 fül** jelenik meg: Kellék / Buff, Skill / Fejlődés, Prémium / Divat.
4. **Vásárlás teszt**: van-e elég Yang, kapja-e a tárgyat.
5. **Hibaellenőrzés**: a szerver logokban `ShopEx` / `Shop` hibaüzenetek.
6. **Kliens ellenőrzés**: `syserr.txt` / `ErrorLog.txt` a `Madocsa2/` mappában.

---

## 6. Ismert kérdések

- **9003/9010 sima shopja**: ha a szervernek már van sima shopja ezekhez
  az NPC-khez (pl. alap kellékek), azt el kell távolítani, mielőtt a
  `shop_table_ex.txt`-et betöltöd. Különben a szerver hibát dob.
- **SHOP_HOST_ITEM_MAX_NUM = 40**: fülenként max 40 tétel. A jelenlegi
  elosztás minden fülben ≤40 (20/35/33/38/33/27).
- **Új NPC modellek**: ha nem a meglévő 9003/9010-at használod, új NPC
  vnumokhoz a kliensben is kell a modellfájl (`.m2`). A 20010/20022 modellek
  már benne vannak a kliensben.

---

## 7. Következő lépések

1. Döntsd el: 9003/9010 (CShopEx, 3 fül) vagy új NPC-k?
2. Ha 9003/9010: távolítsd el a sima shop bejegyzéseket.
3. Hozd létre a `shop_table_ex.txt`-et a `data/` mappában.
4. Indítsd újra a szervert.
5. Teszteld a boltot.
