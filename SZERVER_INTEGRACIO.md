# Szerver oldali integráció — lépésről lépésre (agent útmutató)

Ez a dokumentum azt írja le, hogyan köthető be a `premium_shop.sql` a
szerverbe. **A szerver forrása NEM ebben a repóban van** — a saját szerver
forráskódjában kell dolgozni; ez a repo csak a kliens oldalt és a generált
árakat tartalmazza. Az alábbi lépésekhez hozzáférés kell a szerver forráshoz.

## 0. Előfeltétel: a szerver shop-rendszerének felderítése

Mielőtt bármit beillesztenél, **tudd meg, hogyan tölti a szerver a shopokat**.
Keresd a szerver forrásában (sorrendben):

1. **DB táblák**: `shop`, `shop_item`, `mall`, `shopid` — SQL séma / `*.sql` fájlok
2. **Konfig fájlok**: `shop.txt`, `shop_*.txt`, `npc_shop`, `guild_shop` — tipikus formátumok lentebb
3. **Scriptelt shopok**: `npc.open_shop(...)` hívások (a NEMESIS spec is ezt használja — ha scriptelt, akkor az SQL teljesen felesleges, a shop scriptekbe kell a lista)

Ehhez egy meglévő shop konfigja (5–10 sor) a legjobb referencia — abból azonnal
látszik a formátum.

### Tipikus `shop.txt` formátumok (a 105-ös Ymir forrásokban)

1. formátum — shop-id alapú:
```
; shop_id npc_vnum
1 9003
; item_vnum count price
71084 1 500000
70048 1 2000000
```

2. formátum — fejléc nélküli, soronként:
```
9003
71084:1:500000
70048:1:2000000
```

3. DB-alapú (a `premium_shop.sql` ezt a sémát feltételezi):
```sql
shop(shop_id, npc_vnum, name)
shop_item(shop_id, item_id, price, position, count)
```

## 1. Az árak beillesztése

- **DB-alapú szerver**: a `premium_shop.sql` közvetlenül futtatható, HA a tábla
  nevek/oszlopok egyeznek. Ha nem, a fájl tetején lévő `CREATE TABLE` mutatja a
  feltételezett sémát — ahhoz igazítsd az INSERT-eket (pl. `vnum` vs `item_id`).
- **Fájl-alapú szerver**: a `premium_items.txt` (vnum + ár) átvihető a szerver
  shop fájlformátumára. A `price_mall.py` szabályait/kiírását erre a formátumra
  átírva újragenerálható a teljes lista.
- **Scriptelt szerver**: generálj belőle `open_shop` hívásokat (lásd 3. pont).

## 2. Az NPC hozzákötése a shophoz

A `shop_id` önmagában nem elég: az NPC-nek tudnia kell, melyik shopot nyissa.

- DB alapú: a `shop.npc_vnum` mező (9003 / 9010) vagy külön NPC→shop kapcsoló tábla.
- Fájl alapú: a shop fájlban az NPC vnum mellett kell szerepelnie.
- Scriptelt: az NPC scriptje hívja az `open_shop`-ot.

A kliens `npclist.txt` szerint: **9003 = goods** (kellékkereskedő, 1. főváros),
**9010 = goods_02** (2. főváros). A harmadik főváros NPC-je nincs a listában —
ha kell, ott új NPC vagy a meglévő kellékkereskedő vnuma a szerveren.

## 3. Scriptelt shop esetén (NEMESIS `npc.open_shop`)

Ha a szerver scriptelt shopot használ, az SQL helyett ez kell (példa):
```
npc.open_shop("premium", {
    71084: 500000,
    70048: 2000000,
    ...
})
```
A `premium_items.txt` sorai közvetlenül átalakíthatók ilyen listává.

## 4. A sárkányérme/mall kikapcsolása szerver oldalon

A kliens UI-t már kikapcsoltuk, de a **szervernek nem szabad** többé:

- mall item paketteket küldeni (keresd: `mall`, `mall_item`, `MALL` a szerverben)
- másodlagos érmét (dragon coin) kezelni (keresd: `SECONDARY`, `secondary_coin`,
  `cash`, `won`, `point` — a `localeinfo.py` `NumberToSecondaryCoinString`
  függvényei erre utalnak kliens oldalon)
- `/click_mall`, `item_mall`, `mall` parancsokat fogadni

## 5. Tesztelés

1. Szerver újraindítás a shop konfiggal.
2. Bejelentkezés, a 9003/9010 NPC megnyitása → a shop fülön megjelennek a tárgyak Yang árakkal.
3. Vásárlás teszt (van-e elég pénz, kapja-e a tárgyat).
4. A kliens `syserr.txt` / `ErrorLog.txt` ellenőrzése a `Madocsa2/` mappában
   (hibaüzenetek — pl. hiányzó item vnum, rossz pakett).

## 6. Árak módosítása később

Egyetlen paranccsal léptethetők (DB):
```sql
UPDATE shop_item SET price = price * 2 WHERE shop_id IN (1,2);   -- drágább
UPDATE shop_item SET price = price / 2 WHERE shop_id IN (1,2);   -- olcsóbb
```
Vagy a `price_mall.py` szabályainak módosítása + újrafuttatás.

## Ismert hiányosságok / nyitott kérdések

- A mobok pontos gold dropja nem ismert (a kliens mob protóját nem dekódoltuk) —
  ha a teszt alapján az órabér nagyon más, az ársávokat arányosan léptetni kell.
- A harmadik főváros NPC vnuma a szerveren ellenőrizendő.
- A `premium_shop.sql` sémája feltételezés — a szerver tényleges sémájához igazítandó.
