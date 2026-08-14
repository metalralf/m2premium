# -*- coding: utf-8 -*-
"""Magyar targyleirasok a 186 premium-bolt tetelhez (vnum -> leiras).

Minden leiras azt mondja el, amit a jatekosnak tudnia kell:
 - mire valo a targy (hatas),
 - hogyan kell hasznalni (idd meg / jobbklikk / fuzd fel / vidd az NPC-hez),
 - meddig tart / mi tortenik hasznalat utan.
Ahol a pontos szam a szerver beallitasatol fugg (bónusz mértéke, atvaltozas
celja), ott ezt jelezzuk altalanos, de ertheto formaban.
"""

DESC = {
    # ================= fül 1: kellék / poti / buff =================
    70007: "Teleport gyűrű: használd, és a kiválasztott helyre repülsz. "
           "Gyors közlekedéshez a térképen, harcból menekülésre is jó.",
    70008: "Fehér zászló: helyezd ki a földre (táskádból húzd ki). "
           "Dekorációnak való, pl. terület jelölésére vagy eseményhez.",
    70009: "Kincsesláda: jobbklikkel nyisd ki — véletlenszerű nyersanyagot, "
           "aranyat vagy tárgyat kapsz belőle. Kockázat nélküli lottó.",
    70011: "Rangemelő bájital: idd meg, és előrelépsz a katonai rangban. "
           "Rang nélkül nem tudsz magasabb szintű dolgokat csinálni, ezért jó, "
           "ha korán megveszed.",
    70014: "Vérpirula: idd meg, és azonnal visszatölti az életerődet (HP). "
           "Harc közben életmentő, gyorsan újratölthető poti.",
    70015: "Pap ecsete: különleges ceremónia-ecset, felszentelési/felszólítási "
           "célra. Ritka kellék, gyűjteményi értéke is van.",
    70020: "Őszibarackvirág bor: idd meg, és ideiglenes bónuszt kapsz (buff). "
           "Harci bónusz, hosszabb összecsapás előtt érdemes meginni.",
    70024: "Áldás gömbje: használd, és ideiglenesen nő a kapott tapasztalat "
           "(EXP bónusz). Szintlépés előtt vagy farmoláshoz érdemes bekapcsolni.",
    70026: "Eltűnés tükre: használd, és rövid időre eltűnsz/láthatatlanná válsz. "
           "Meneküléshez, lesből támadáshoz vagy veszélyes zónák átlépéséhez.",
    70027: "Fegyvermester feljegyzése: vidd a fegyvermesterhez (NPC) — "
           "fegyverküldetéshez kell, teljesítésért fegyvert kapsz.",
    70035: "Örökkévaló vas: kovácsolási alapanyag. A kovácsnál fejlesztéshez, "
           "finomításhoz kell, más anyagokkal együtt használható.",
    70036: "Főtanítvány feljegyzése: vidd a kiképzőhöz (NPC) — képzési "
           "küldetéshez kell, teljesítésért jutalmat kapsz.",
    70052: "Bajelhárító talizmán: használd (jobbklikk), és ideiglenesen védett "
           "leszel a balszerencsétől (negatív események ellen).",
    70053: "Nagy szerencse talizmán: használd, és ideiglenesen nő a szerencséd "
           "(jobb drop esély, pozitívabb események).",
    70054: "Hármas csapás elleni talizmán: használd, és ideiglenesen védelmet "
           "kapsz a tűz, víz és szél jellegű csapások ellen.",
    70056: "Őszibarackvirág bor+: a sima bor erősebb változata. Igyad meg: "
           "nagyobb ideiglenes bónuszt ad (buff) harci helyzetekben.",
    70102: "Előőrs jelvény: fejre feltehető díszítés. Külsőt változtat, "
           "kiegészítő tárgy prémium megjelenéshez.",
    70103: "Buddhista szentírás: használd, és ideiglenesen nő a kapott "
           "tapasztalat (EXP bónusz). Farmoláshoz az egyik leghatékonyabb.",
    70251: "Piros gyógynövény: edd meg, és nő valamelyik tulajdonságod "
           "(stat). A négy szín más-más tulajdonságra hat.",
    70252: "Kék gyógynövény: edd meg, és nő valamelyik tulajdonságod (stat). "
           "A kék verzió jellemzően mást erősít, mint a többi szín.",
    70253: "Zöld gyógynövény: edd meg, és nő valamelyik tulajdonságod (stat).",
    70254: "Lila gyógynövény: edd meg, és nő valamelyik tulajdonságod (stat).",
    70301: "Páros gyűrű: fűzd fel a gyűrűujjadra. Párkapcsolati tárgy — "
           "a pároddal együtt használva jelzi a kapcsolatot, külön bónuszt ad.",
    70302: "Esküvői gyűrű: fűzd fel a gyűrűujjadra. Az esküvői rendszerhez "
           "kell — a házassági ceremóniánál használjátok.",
    71004: "Sárkányisten oltalma: használd, és ideiglenes védőbuffot kapsz. "
           "Nagyobb csaták, bossz-harcok előtt érdemes megnyomni.",
    71013: "Fesztivál petárda: használd, és tűzijátékot lő ki. "
           "Ünnepi hangulathoz, eseményeken való szórakozáshoz.",
    71014: "Gyorsaság bájital: idd meg, és ideiglenesen nő a támadási és/vagy "
           "mozgási sebességed. Farmoláshoz, gyors leölésekhez.",
    71018: "Élet pirula: idd meg, és azonnal visszatölti az életerődet (HP). "
           "Kompakt gyógyítás, harc közben is használható.",
    71019: "Szellem pirula: idd meg, és azonnal visszatölti a manádat (MP). "
           "Varázsló karaktereknek kihagyhatatlan.",
    71020: "Sárkányisten pirula: idd meg, és ideiglenesen megnőnek az "
           "erőd (támadás/életerő). Erős buff nehezebb célpontok előtt.",
    71021: "Harcisten áldása: használd, és ideiglenesen nő a támadóerőd. "
           "Ütős buff, bosszok és PvP előtt érdemes bekapcsolni.",
    71025: "Éjszakai ég köve: fejlesztési alapanyag. Felszerelés "
           "finomításához, készítéséhez kell a mestereknél.",
    71026: "Finom vas: kovácsolási alapanyag. Fegyverek/páncélok "
           "fejlesztéséhez kell a kovácsmesternél.",
    71027: "Sárkányisten élete: idd meg, és ideiglenesen nő a maximális "
           "életered (HP). Tartósabb harcokhoz.",
    71028: "Sárkányisten támadása: idd meg, és ideiglenesen nő a "
           "támadóerőd. DPS-növelő buff.",
    71029: "Sárkányisten intelligenciája: idd meg, és ideiglenesen nő az "
           "intelligenciád (varázserő, MP-hez is kapcsolódik).",
    71030: "Sárkányisten védelme: idd meg, és ideiglenesen nő a "
           "védelmed. Tankoláshoz, erős ellenfelek ellen.",
    71031: "Sárkányisten támogatása: idd meg, és ideiglenesen nőnek a "
           "támogató képességeid (gyógyítás, buff erősség).",
    71032: "Sárkányisten áldása: használd, és erős ideiglenes buffot kapsz "
           "(több tulajdonság egyszerre). Drága, de megéri nagy csatákra.",
    71034: "Gyorsaság bájital+: a sima gyorsaságbájital erősebb változata. "
           "Igyad meg: nagyobb sebességbónusz.",
    71044: "Kritikus könyve: használd, és megtanulod/fejleszted a kritikus "
           "csapás képességét (nagyobb eséllyel ütsz kritikusat).",
    71045: "Áthatolás könyve: használd, és megtanulod/fejleszted az "
           "áthatolás képességét (páncélon átütő sebzés).",
    71050: "Mozgássebesség bájital: idd meg, és ideiglenesen gyorsabban "
           "futsz. Utazáshoz, meneküléshez, farmoláshoz.",
    71056: "Kék sárkány lehelete: használd, és ideiglenes bónuszt kapsz. "
           "Sárkány-tematikájú buff, harci helyzetekben.",
    71092: "Átváltozás kézikönyv: használd, és megtanulod az átváltozás "
           "képességét (a gömbök használatához kell).",
    71093: "Átváltozás gömb: használd, és egy lény alakjába változol át. "
           "Az átváltozott formában más képességek/külső. A cél lény a "
           "szerveren van beállítva.",
    71094: "Bölcs tanítása: használd, és ideiglenes buffot kapsz. "
           "Általános erősítés, szinte bármikor jól jön.",
    71097: "Sárkányisten támadása+: a támadásnövelő erősebb változata. "
           "Igyad meg: nagyobb ideiglenes támadásbónusz.",
    71098: "Sárkányisten védelme+: a védelemnövelő erősebb változata. "
           "Igyad meg: nagyobb ideiglenes védelembónusz.",
    71101: "Fürgeség elixír: idd meg, és ideiglenesen nő a támadási "
           "sebességed. Gyorsabb ölésekhez, farmhoz.",
    71102: "Fürgeség elixír+: a támadási sebesség elixír erősebb változata. "
           "Igyad meg: nagyobb sebességnövekedés.",
    71107: "Égi barack: edd meg, és életerőt (HP) tölt vissza. "
           "Gyógyításra, kényelmes poti.",
    71109: "Foglalateltávolító irat: húzd a metin köves felszerelésedre, "
           "és kiveszed belőle a követ. A kő újra felhasználható lesz.",
    71110: "Kockacukor: edd meg — apró bónuszt ad. Ünnepi/poén tárgy, "
           "inkább szórakozásból veszik.",
    71111: "Lyukas zokni: poéntárgy. Nincs gyakorlati hatása, gyűjteménybe "
           "való vagy eladható.",
    71112: "Foglalateltávolító irat+: a kőeltávolító erősebb változata — "
           "magasabb szintű metin kövekhez is használható.",
    71113: "Gyémánt szútra: használd, és ideiglenesen nő a kapott "
           "tapasztalat (EXP bónusz). Az EXP-buffok közé tartozik.",
    71136: "Halloween cukorka: edd meg — apró bónuszt ad. Ünnepi "
           "szórakozáshoz, gyűjtögetéshez.",
    # ================= fül 2: skill / reset / szórás / küldetés =================
    70028: "Fegyvermester titkos könyve: használd, és megtanulsz egy "
           "fegyveres képességet (vagy fejleszted a meglévőt).",
    70031: "Igaz fegyver-titkos kézikönyv: használd, és fejlettebb fegyveres "
           "képességet tanulsz meg. A sima könyvek után jön.",
    70032: "Kétkezes kard titkos könyve: használd, és megtanulod a kétkezes "
           "kard képességét. Kétkezes fegyvert használóknak kötelező.",
    70033: "Egykezes kard titkos könyve: használd, és megtanulod az egykezes "
           "kard képességét. Egykezes fegyvereseknek való.",
    70034: "Tőr titkos könyve: használd, és megtanulod a tőr képességét. "
           "Tőrrel játszóknak (pl. ninja) szükséges.",
    70037: "Feledés könyve: használd, és a befektetett képességpontjaid "
           "visszakerülnek — újraoszthatod őket. Skill-újraosztás.",
    70039: "Éjszakai ég titkos könyve: használd, és megtanulod az éjszakai ég "
           "képességét (támadó/támogató képesség).",
    70055: "Felejtő könyv: használd, és a képességpontjaid visszakerülnek — "
           "újraoszthatod, más skillbe fektetheted.",
    70101: "Végzet könyve: használd, és megtanulod a végzet (sors) "
           "képességét. Különleges, sokszor döntő erejű skill.",
    71001: "Varázsige könyv: használd, és megtanulsz egy varázsigét "
           "(varázslatot). Varázsló karaktereknek való.",
    71002: "Feledés titkos könyve: használd, és a képességpontjaid "
           "visszakerülnek — újraoszthatod őket.",
    71003: "Skill újraosztó irat: használd, és az összes képességpontod "
           "visszakapod, újraoszthatod. Egyszeri használat, gondold át!",
    71015: "Tapasztalat gyűrűje: fűzd fel a gyűrűujjadra, és ideiglenesen "
           "nő a kapott tapasztalat (EXP bónusz). Szintlépéskor hasznos.",
    71017: "Szerencse aranyérme: használd, és ideiglenesen nő a drop esélyed "
           "(több tárgyat kapsz a szörnyektől).",
    71035: "Káprázat bájital: idd meg, és káprázatot keltesz — az ellenfelek "
           "összezavarodnak, nehezebben találnak el.",
    71036: "Medvetörzs-főnök idéző: használd, és megidézi a medvetörzs-"
           "főnököt a közeledbe. Öld le: EXP és értékes tárgyak a jutalom.",
    71037: "Szektavezér idéző: használd, és megidézi a szektavezért. "
           "Bossz-küldetéshez, ritka nyereményekhez.",
    71038: "Pókkirálynő idéző: használd, és megidézi a pókkirálynőt. "
           "Öld le a nyereményért (EXP, tárgyak).",
    71039: "Óriás sivatagi teknős idéző: használd, és megidézi az óriás "
           "sivatagi teknőst. Lassú, de erős bossz.",
    71040: "Lángkirály idéző: használd, és megidézi a lángkirályt. "
           "Tűz alapú bossz, figyelj a védelmedre.",
    71041: "Kilencfarkú róka idéző: használd, és megidézi a kilencfarkú "
           "rókát (gumiho). Értékes bossz-nyeremény.",
    71042: "Halott szellem király idéző: használd, és megidézi a halott "
           "szellem királyt. Erős bossz, csapattal érdemes.",
    71043: "Sárga tigris szellem idéző: használd, és megidézi a sárga tigris "
           "szellemet. Bossz-harc nyereményért.",
    71047: "Társas idő: használd, és nő a barátság/párkapcsolati pontod. "
           "A pároddal vagy barátaiddal töltött időt jelképezi.",
    71048: "Fantom titkos kézikönyv: használd, és megtanulod a fantom "
           "(szellem) képességet. Különleges skill-könyv.",
    71049: "Selyem csomag: nyisd ki, és selyem alapanyagot kapsz. "
           "Készítéshez, questhez kell.",
    71051: "Igaz újratöltő könyv: használd, és a képességpontjaid "
           "visszakapod, újraoszthatod. A sima újraosztó fejlettebb változata.",
    71052: "Igaz újrafelszerelési könyv: használd, és a képességpontjaid "
           "visszakapod, újraoszthatod.",
    71054: "Birodalomváltó irat: használd, és átléphetsz egy másik "
           "birodalomba (a karaktered és tárgyaid megmaradnak). Egyszeri, "
           "jól gondold meg!",
    71055: "Névváltoztató irat: használd, és megváltoztathatod a "
           "karaktered nevét. Egyszeri használat.",
    71057: "Kövesedett fa-ér idéző: használd, és egy kövesedett fa-ér "
           "jelenik meg — bányászd ki a nyersanyagot.",
    71058: "Rézér idéző: használd, és rézér jelenik meg. Bányászathoz, "
           "réznyersanyag gyűjtéséhez.",
    71059: "Ezüstér idéző: használd, és ezüstér jelenik meg. "
           "Bányászathoz, ezüst nyersanyaghoz.",
    71060: "Aranyér idéző: használd, és aranyér jelenik meg. "
           "Bányászathoz, arany nyersanyaghoz — értékes!",
    71061: "Jádeér idéző: használd, és jádeér jelenik meg. "
           "Bányászathoz, jáde nyersanyaghoz.",
    71062: "Ébenér idéző: használd, és ébenér jelenik meg. "
           "Bányászathoz, ében nyersanyaghoz.",
    71063: "Kagylótelep idéző: használd, és kagylótelep jelenik meg — "
           "gyűjtsd be a kagylókat (gyöngy nyersanyag).",
    71064: "Platinaér idéző: használd, és platinaér jelenik meg. "
           "Bányászathoz, ritka platinához.",
    71065: "Kristályér idéző: használd, és kristályér jelenik meg. "
           "Bányászathoz, kristály nyersanyaghoz.",
    71066: "Ametisztér idéző: használd, és ametisztér jelenik meg. "
           "Bányászathoz, ametiszt nyersanyaghoz.",
    71067: "Ég könnye-ér idéző: használd, és 'ég könnye' ér jelenik meg. "
           "Bányászathoz, ritka nyersanyaghoz.",
    71068: "Mandarin kacsa tolla: küldetési nyersanyag — a páros "
           "(szerelem/harmónia) ékszerek küldetéséhez kell.",
    71080: "Alacsony fokú Metin-kő idéző: használd, és egy alacsony szintű "
           "Metin-kő jelenik meg. Zúzd össze: EXP és tárgyak.",
    71081: "Közepes fokú Metin-kő idéző: használd, és egy közepes szintű "
           "Metin-kő jelenik meg. Jobb nyeremény, mint az alacsony.",
    71082: "Magas fokú Metin-kő idéző: használd, és egy magas szintű "
           "Metin-kő jelenik meg. A legjobb nyereményeket adja.",
    71083: "Különleges képességkönyv (Gongcseok): használd, és megtanulod "
           "a Gongcseok képességet. Ritka skill-könyv.",
    71084: "Újraosztási könyv: használd, és a képességpontjaid visszakapod — "
           "máshogy oszthatod el őket. Skill-újraosztáshoz.",
    71085: "Újraosztási könyv: használd, és a tulajdonságpontjaid visszakapod "
           "(STR/HP/INT/DEX újraosztása).",
    71086: "Szintlépő küldetés (20-29): használd 20-29-es szinten, és a "
           "küldetés teljesítésével azonnal szintet lépsz. Gyors szintelés!",
    71087: "Szintlépő küldetés (30-39): használd 30-39-es szinten, és a "
           "küldetés teljesítésével azonnal szintet lépsz.",
    71088: "Küldetési irat (kezdő): használd, és egy kezdő szintű küldetést "
           "indít — teljesítéséért jutalmat kapsz.",
    71089: "Küldetési irat (középhaladó): használd, és egy középhaladó "
           "küldetést indít — jobb jutalomért.",
    71090: "Küldetési irat (haladó): használd, és egy haladó küldetést "
           "indít — a legjobb jutalmakat adja.",
    71091: "Hirdetőtábla csomag: használd, és üzenetet hirdethetsz ki a "
           "játékosoknak (hirdetőtábla).",
    71095: "Átjáró igazolvány: használd, és beléphetsz az engedélyhez kötött "
           "területre (határátkelés). Időre szól.",
    71096: "Átjáró jelvény: használd, és hosszabb időre belépést kapsz az "
           "engedélyhez kötött területre.",
    71099: "Céhpecsét: a céh alapításához/fejlesztéséhez kell. Vidd a "
           "céhmesterhez, ha céhet alapítanál.",
    71100: "Katonai rang újraosztó irat: használd, és a katonai rangod "
           "előzményei törlődnek, újra oszthatod be a rangodat.",
    71103: "Életerő újraosztó irat: használd, és a HP-ba fektetett "
           "tulajdonságpontjaid visszakapod — máshova teheted.",
    71104: "Intelligencia újraosztó irat: használd, és az INT-be fektetett "
           "pontjaid visszakapod.",
    71105: "Erő újraosztó irat: használd, és a STR-be fektetett pontjaid "
           "visszakapod.",
    71106: "Ügyesség újraosztó irat: használd, és a DEX-be fektetett "
           "pontjaid visszakapod.",
    71122: "Vízi sárkányterem belépő: használd, és beléphetsz a vízi "
           "sárkány dungeonba. A végén a vízi sárkány, jó nyereményekkel.",
    71123: "Vízi sárkány pikkelye: nyersanyag — a vízi sárkányos "
           "felszerelések/questek készítéséhez kell.",
    71129: "Vízi sárkány karma: nyersanyag — a vízi sárkányos "
           "felszerelések/questek készítéséhez kell.",
    # ================= fül 3: prémium / divat / ékszer / ló =================
    70001: "Istennő baba: felvehető prémium kiegészítő/jelmez elem. "
           "Megjelenést változtat; a pontos bónusz a szerveren van beállítva.",
    70004: "Szorgalom érdemrendje: felvehető kitüntetés. Prémium tárgy, "
           "inkább presztízsből veszik.",
    70010: "Raktárhasználati jegy: használd, és ideiglenesen hozzáférsz a "
           "raktáradhoz (távolabbról is).",
    70012: "Istennő könnye: prémium nyersanyag/küldetési tárgy. "
           "Különleges készítésekhez és questekhez kell.",
    70013: "Óriás istennő könnye: az istennő könnye erősebb változata. "
           "Ritkább nyersanyag, értékesebb készítésekhez.",
    70016: "Indián baba: felvehető prémium kiegészítő/jelmez elem. "
           "Külsőt változtat; a bónusz a szerveren van beállítva.",
    70017: "Indián karkötő: felvehető karkötő (csukló). Prémium ékszer, "
           "viseléskor bónuszt ad.",
    70018: "Főnix fülbevaló: felvehető fülbevaló (fül slot). Prémium ékszer, "
           "viseléskor bónuszt ad.",
    70019: "Gazdagok nyaklánca: felvehető nyaklánc (nyak slot). Prémium "
           "ékszer, viseléskor bónuszt ad.",
    70021: "Uralkodó jelvénye: felvehető prémium jelvény. Presztízstárgy, "
           "megjelenéshez és bónuszhoz.",
    70022: "Medveszellem szíve: prémium nyersanyag — erős kiegészítők "
           "készítéséhez/fejlesztéséhez kell.",
    70023: "Bölcs botja: felvehető kellék (varázslóknak). Prémium tárgy, "
           "viseléskor bónuszt ad.",
    70025: "Tér-idő gyűrű: felvehető gyűrű (gyűrű slot). Prémium ékszer, "
           "viseléskor bónuszt ad.",
    70029: "Vörös toll: prémium dekorációs tárgy. Külsőt változtat, "
           "nincs komoly játékhatása.",
    70030: "Vörös monokli: felvehető szemüveg (szem slot). Jelmezkiegészítő, "
           "prémium megjelenéshez.",
    70038: "Bátorság köpenye: felvehető köpeny (köpeny slot). Prémium "
           "köpeny, viseléskor bónuszt ad.",
    70040: "Medveszellem elszántsága: felvehető prémium kiegészítő. "
           "Erőt adó tárgy, viseléskor bónuszt ad.",
    70041: "Vas arhat ökle: felvehető prémium kiegészítő. Viseléskor "
           "bónuszt ad, harci jellegű tárgy.",
    70042: "Démon tövise: felvehető prémium kiegészítő. Viseléskor "
           "bónuszt ad (támadó jellegű).",
    70044: "Sötét isten karma: felvehető prémium kiegészítő (kéz/karom). "
           "Viseléskor bónuszt ad.",
    70047: "Nyelvgyűrű (minta): felveszed, és rövid ideig minden nyelvet "
           "értesz. Próbaverzió — a teljes változatot érdemes megvenni.",
    70048: "Remete köpenye: felvehető jelmezköpeny. Prémium megjelenés, "
           "viseléskor bónuszt ad.",
    70049: "Szerencsegyűrű: fűzd fel, és nő a drop esélyed — több tárgyat "
           "kapsz a szörnyektől. Farmoláshoz az egyik legjobb.",
    70050: "Előd király jelvénye: felvehető prémium jelvény. Presztízs és "
           "bónusz, királyi megjelenéshez.",
    70051: "Előd király kesztyűje: felvehető kesztyű (kéz slot). Prémium "
           "kiegészítő, viseléskor bónuszt ad.",
    70201: "Hajszíntelenítő: használd, és a hajszíned visszaáll az "
           "alapra. Festés előtt/után hasznos.",
    70207: "Színtelenítő festék: használd, és eltávolítod a hajadról a "
           "korábbi festést.",
    70208: "Barna hajfesték: használd, és a hajszíned barnára változik. "
           "Megjelenés testreszabásához.",
    71005: "Nyelvgyűrű (7 nap): fűzd fel, és 7 napig minden idegen nyelvet "
           "megértesz. Más birodalmú játékosokkal való beszélgetéshez.",
    71006: "Nyelvgyűrű (15 nap): fűzd fel, és 15 napig minden idegen nyelvet "
           "megértesz. Hosszabb távra jobb vétel.",
    71007: "Nyelvgyűrű (30 nap): fűzd fel, és 30 napig minden idegen nyelvet "
           "megértesz. A legjobb ár/érték arány.",
    71008: "Havi gyűrű: fűzd fel, és havi bónuszt ad (pl. EXP vagy "
           "tulajdonság növelés). Hosszú távú befektetés.",
    71009: "Raktárbővítő jegy: használd, és véglegesen nő a raktárad "
           "mérete (több hely a cuccaidnak).",
    71010: "Harmadik kéz: felvehető prémium kiegészítő. Viseléskor "
           "bónuszt ad (több kéz = több mindent csinálsz).",
    71011: "Szenvedély álarca (30 nap): felvehető maszk (maszk slot), "
           "30 napig aktív. Prémium megjelenés + bónusz.",
    71012: "Hat út: felvehető prémium tárgy — szerencsét hoz, viseléskor "
           "bónuszt ad.",
    71016: "Tolvaj kesztyűje: felvehető kesztyű (kéz slot). Viseléskor "
           "bónuszt ad (lopás/szerszám jellegű képesség).",
    71033: "Szenvedély álarca (15 nap): felvehető maszk (maszk slot), "
           "15 napig aktív. Prémium megjelenés + bónusz.",
    71069: "Harmónia fülbevaló: felvehető fülbevaló. Páros ékszer — a "
           "pároddal együtt viselve adja a bónuszát.",
    71070: "Szerelem karkötő: felvehető karkötő (csukló). Páros ékszer, "
           "a párkapcsolati rendszerhez kapcsolódik.",
    71071: "Szerelem fülbevaló: felvehető fülbevaló. Páros ékszer, "
           "párkapcsolati bónusszal.",
    71072: "Harmónia karkötő: felvehető karkötő (csukló). Páros ékszer, "
           "a pároddal együtt viselve ad bónuszt.",
    71073: "Szerelem nyaklánc: felvehető nyaklánc (nyak slot). Páros "
           "ékszer, párkapcsolati bónusszal.",
    71074: "Harmónia nyaklánc: felvehető nyaklánc (nyak slot). Páros "
           "ékszer, a pároddal együtt viselve ad bónuszt.",
    71075: "Fehér hajfesték: használd, és a hajszíned fehérre változik. "
           "Megjelenés testreszabásához.",
    71076: "Arany hajfesték: használd, és a hajszíned aranyra változik. "
           "Ritkán látott, mutatós szín.",
    71077: "Piros hajfesték: használd, és a hajszíned pirosra változik. "
           "Feltűnő megjelenéshez.",
    71078: "Barna hajfesték: használd, és a hajszíned barnára változik. "
           "Természetes, visszafogott szín.",
    71079: "Fekete hajfesték: használd, és a hajszíned feketére változik. "
           "Klasszikus, elegáns szín.",
    71115: "Vadkan hátasjegy: használd, és vadkan hátast kapsz — "
           "gyorsabban közlekedsz. Hátasod a táskádban van.",
    71117: "Hegyi kutya hátasjegy: használd, és hegyi kutya hátast kapsz. "
           "Gyors közlekedéshez, hátas hívásával ülhetsz rá.",
    71119: "Tűztigris hátasjegy: használd, és tűztigris hátast kapsz. "
           "Mutatósebb hátas, gyorsabb mozgás.",
    71121: "Oroszlánkirály hátasjegy: használd, és oroszlánkirály hátast "
           "kapsz. Erőt sugárzó prémium hátas.",
    71124: "Fehér oroszlán hátasjegy: használd, és fehér oroszlán hátast "
           "kapsz. Ritka, fehér színű prémium hátas.",
    71125: "Fekete vadkan hátasjegy: használd, és fekete vadkan hátast "
           "kapsz. A vadkan ritka, fekete változata.",
    71126: "Fekete kutya hátasjegy: használd, és fekete kutya hátast kapsz. "
           "Ritka színű hátas.",
    71127: "Fekete tigris hátasjegy: használd, és fekete tigris hátast "
           "kapsz. Mutatós, ritka hátas.",
    71128: "Fekete oroszlán hátasjegy: használd, és fekete oroszlán hátast "
           "kapsz. A legmenőbb színű hátasok egyike.",
    71131: "Fekete ló idézőjegy (30 nap): használd, és 30 napra megkapod a "
           "fekete lovat hátasként — gyors, megbízható hátas.",
    71132: "Fekete ló idézőjegy (60 nap): használd, és 60 napra megkapod a "
           "fekete lovat hátasként.",
    71133: "Fekete ló idézőjegy (120 nap): használd, és 120 napra megkapod a "
           "fekete lovat hátasként. Hosszú távon a legjobb vétel.",
    71134: "Fekete ló idézőjegy (180 nap): használd, és 180 napra megkapod a "
           "fekete lovat hátasként. Fél év közlekedés egy vételből.",
    71135: "Félhold gyűrű: felvehető gyűrű (gyűrű slot). Prémium ékszer, "
           "erős bónusszal — a legdrágább gyűrűk egyike.",
}

# kategoria-alapu tartalek (ha egy vnum kimaradna a felso listabol)
CATEGORY_FALLBACK = {
    "buff poti": "Igyad meg: ideiglenes bónuszt kapsz (buff). Harci helyzetekben használd.",
    "speed poti": "Igyad meg: ideiglenesen nő a sebességed.",
    "att-speed poti": "Igyad meg: ideiglenesen nő a támadási sebességed.",
    "stat herb": "Edd meg: nő valamelyik tulajdonságod (stat).",
    "life pill": "Igyad meg: visszatölti az életerődet (HP).",
    "mind pill": "Igyad meg: visszatölti a manádat (MP).",
    "dragon pill": "Igyad meg: ideiglenes sárkányisten-bónuszt kapsz.",
    "dragon stat": "Igyad meg: ideiglenesen nő egy tulajdonságod.",
    "dragon buff": "Használd: ideiglenes sárkányisten-buffot kapsz.",
    "EXP buff": "Használd: ideiglenesen nő a kapott tapasztalat (EXP).",
    "EXP ring": "Fűzd fel: ideiglenesen nő a kapott tapasztalat (EXP).",
    "hair dye": "Használd: megváltoztatja a hajszínedet.",
    "skill book": "Használd: megtanulsz egy képességet (vagy fejleszted).",
    "rare skill book": "Használd: különleges képességet tanulsz / pontokat oszthatsz újra.",
    "forget book": "Használd: a képességpontjaid visszakapod, újraoszthatod.",
    "reset scroll": "Használd: a megjelölt tulajdonság/képesség pontjait újraoszthatod.",
    "boss summon": "Használd: megidézi a bosszt a közeledbe — öld le a nyereményért.",
    "mine-vein summon": "Használd: ércbánya jelenik meg — bányászd ki.",
    "metin summon": "Használd: Metin-kő jelenik meg — zúzd össze a nyereményért.",
    "clams summon": "Használd: kagylótelep jelenik meg — gyűjtsd be.",
    "mount ticket": "Használd: hátast kapsz — gyorsabban közlekedsz.",
    "black horse": "Használd: fekete lovat kapsz hátasként, időre szólóan.",
    "transformation": "Használd: átváltozol egy lény alakjába.",
    "cape": "Felveszed: prémium köpeny, viseléskor bónuszt ad.",
    "cloak costume": "Felveszed: prémium jelmezköpeny, viseléskor bónuszt ad.",
    "mask": "Felveszed: maszk, prémium megjelenés + bónusz.",
    "language ring": "Fűzd fel: ideiglenesen minden nyelvet értesz.",
    "type0-default": "Prémium/kellék tárgy — a pontos hatás a szerveren van beállítva.",
    "type3-default": "Használati tárgy — használd (jobbklikk) a hatásáért.",
    "type6-default": "Különleges tárgy — alapanyagként vagy használati tárgyként működik.",
    "type16-default": "Prémium (mall) tárgy — a pontos hatás a szerveren van beállítva.",
    "type18-default": "Erőforrás tárgy — készítéshez/questhez kell.",
}
