# Kliens oldali módosítások — a mall UI kikapcsolása

Mindhárom módosítás a `Madocsa2/pack/root/` mappában történt (a kliens script
fája, amit `root.epk`-be repackolnak). **A repack nélkül a futó kliensen nem
érvényesülnek.**

## 1. `constinfo.py` — 2. sor

```python
IN_GAME_SHOP_ENABLE = 1   →   IN_GAME_SHOP_ENABLE = 0
```

Ez kikapcsolja:
- a `mall` parancsot (`game.py` `__InGameShop_Show` → `WebWindow` nyitás),
- a `WebWindow` locale script betöltését (`uiweb.py`).

## 2. `uiinventory.py` — 22. sor

```python
ITEM_MALL_BUTTON_ENABLE = True   →   ITEM_MALL_BUTTON_ENABLE = False
```

Ez eltünteti a MallButton gombot a táskaablakból. Mellékhatás: a táska
`InventoryWindow.py`-t a locale változat helyett az alap `UIScript/`-ból tölti
(kétféle layout létezik a stock kliensben — ez a kapcsoló pont ezt választja).
A `GetChild2("MallButton")` hívás None-t ad vissza, az `if self.mallButton:`
guard miatt biztonságos.

## 3. `game.py` — `__ItemMall_Open` (1996. sor körül)

```python
def __ItemMall_Open(self):
    self.interface.OpenItemMall();     →     if constInfo.IN_GAME_SHOP_ENABLE:
                                                 self.interface.OpenItemMall();
```

A szerver `item_mall` parancsa ezután nem nyitja meg a (halott koreai URL-t
mutató) `MallPageDialog`-ot.

## Mi maradt, és miért nem baj

- A `MallPageDialog` (uishop.py) a `metin2.co.kr/08_mall/...` halott URL-re mutat —
  amúgy is használhatatlan.
- A `safebox.MallWindow` (mall tárhely) kódja benne maradt — a szerver oldali
  mall pakettek kikapcsolása után nem jelenik meg.
- A másodlagos érme formázása (`localeinfo.NumberToSecondaryCoinString`)
  benne maradt — ártalmatlan, ha semmi nem használja.

## Repack

A repack a Metin2 `PackTool`-lal történik, a `makepackscript_onlyrootnopython.txt`
meghajtóval (a tool nincs ebben a repóban). A kliens a scripteket a packból
olvassa, a diszkről nem.

## Visszaállítás

A három sor visszaírása (`1`/`True`/eredeti `__ItemMall_Open`) — nincs más hatás.
