# Poznámky pro správce skillu „rodokmen“

Sem Claude průběžně zapisuje, co by se mělo ve skillu zlepšit: chyby nástrojů, nové archivy a postupy, nápady.
Jen technické věci, žádné údaje o rodině. Nic se neposílá automaticky – když budete chtít, Claude poznámky vypíše
a vy je zkopírujete do e-mailu na sarsonj@gmail.com. Klidně připište i vlastní zkušenosti – užitečné změny autor rád
zapracuje do skillu, aby je měli i ostatní. Děkujeme!


- **Cloudové prostředí (claude.ai/code) bez Playwright MCP:** eBadatelna jde číst přes vlastní Playwright skript
  (jeden prohlížeč na pozadí, příkazy po jednom, pauza 10 s před každým načtením stránky/snímku). Síť cloudu blokuje
  CDN (code.jquery.com, ajax.aspnetcdn.com) → hledání podle lokality nefunguje (našeptávač je jQuery UI). Pomohlo
  podstrčit jQuery 1.11 a jquery-ui-dist 1.12 z npm přes `context.route`. Archivní weby je třeba nejdřív povolit
  v nastavení sítě prostředí (ebadatelna.soapraha.cz, www.mza.cz, aron.vychodoceskearchivy.cz).
- Rejstřík oddaných Kostelní Lhota (SOA Praha, kniha 17) je po r. 1930 zřejmě neúplný – návod by mohl obecně
  upozornit, že pozdní dopisky v rejstřících nebývají úplné.
- MZA (Acta Publica) z cloudového Playwrightu (headless Chromium za proxy): detail knihy se načte, ale dlaždice snímku
  vrací **HTTP 426** („Unable to open … HTTP 426 attempting to load TileSource“), prvek altcha na stránce není. Návod
  426 nezmiňuje – doplnit, že jde nejspíš o neprošlé ověření a je třeba přestat a předat snímek uživateli.
- **Vestavěný prohlížeč Claude desktop (Windows) a eBadatelna:** snímek `/d/<id>/<n>` se načte v plném rozlišení
  (`#scanImage`, 4196×3200). Čtení: JS nakreslí výřezy z `scanImage` do `<canvas>` přes celou stránku a pak snímek
  obrazovky – rychlé a čitelné (4–8 řádků jmen z jednoho snímku na jedné obrazovce), archiv nedostane žádný další dotaz.
  Uložit snímek na disk nejde (javascript_tool nevrací soubor). Vyhledávání/menu nefunguje: stránka tahá jQuery
  z http://ajax.aspnetcdn.com → „Mixed Content“ blokováno. Návod by mohl uvést, jak najít matrikaId bez vyhledávání.
- Windows: Python z winget `--scope user` jde bez práv správce; Node.js LTS (winget) jen jako MSI pro celý počítač →
  na firemních počítačích potřeba IT. Návod by mohl zmínit uživatelskou variantu Node (nvm-windows / portable).
- Netlify z cloudového sezení (claude.ai, omezená síť): `login --request` funguje, ale `npm run nasadit` potřebuje
  povolit hosty api.netlify.com, api.netlifysdk.com, edge.netlify.com (a dl.deno.land, nebo Deno ≥ 2.4.2 z GitHub
  releases na PATH) a spustit s `NODE_USE_ENV_PROXY=1` (Netlify Build jinak proxy ignoruje → „getaddrinfo ENOTFOUND“).
  `overit.mjs` potřebuje povolenou i adresu webu (<název>.netlify.app). Návod by mohl tyhle hosty vyjmenovat předem.
- 2026-12-19: aron_img.py na Windows bez ImageMagicku skončí hláškou „Chybí ImageMagick“ i u náhledu (úroveň 1); bez magicku nelze číst snímky z ARONu ani přes nástroj. Zvážit zálohu bez magicku (např. uložit sken a oříznout v Pythonu s Pillow).
- 2026-12-19: ARON v prohlížeči jde i bez ImageMagicku: adresa .../apu/<apu>/dao/<apu>/file/<id>, číslo snímku se přepíná v poli nahoře (kliknout, napsat, Enter; adresa se změní), tlačítko „celá obrazovka“ přidá ?fullscreen=true a snímek je pak čitelný. Akce zoom v prohlížeči nezvětšuje, jen ořízne; drobné písmo rejstříků je čitelné jen zhruba. Skript aron_img.py by měl mít záložní cestu bez magicku.
- 2026-12-20: AHMP – **Úmrtní protokoly 1924–1939 (UP-I…) a 1940–1949 (UP-II…)** jsou celopražský abecední rejstřík zemřelých (index po písmenech, ženy vlevo/muži vpravo); najde se bez znalosti farnosti. Seznam svazků s odkazy: www.ahmp.cz/page/docs/mat_up_II.pdf (odkazy jsou v PDF jako /URI, v prohlížeči se po kliknutí otevřou; PDF text nejde přečíst nástroji). Do reference/portaly.md přidat. Svazek otevři hledáním signatury „UP-IZ 17b“ v poli hledání, pak tlačítko Obrázky; číslo snímku přepíná combobox (ref se po každé změně mění). Ověření robotem (proof-of-work) prošlo samo za ~10 s. Vestavěný prohlížeč ukazuje celou dvojstranu zmenšenou, rukopis nečitelný – bez přístupu k dlaždicím v plném rozlišení (nástroj `cache.py z-chromu` je určen pro Claude in Chrome) je čtení nespolehlivé.
- 2026-12-20: ARON ve vestavěném prohlížeči (fullscreen): hlavní plocha snímku zůstala prázdná a viditelné jsou jen miniatury; navíc `aron_img.py` bez ImageMagicku nejde. Pro rejstříky ARONu je potřeba ImageMagick (nebo záložní cesta přes Pillow), jinak lze číst jen přes uživatelův prohlížeč.

- ARON ve vestavěném prohlížeči Claude (20. 12. 2026), kniha Slatiny 112A-8604: `?fullscreen=true` vykreslí jen miniatury a úvodní snímek v malém rozlišení; po přechodu na jiný snímek (pole s číslem + Enter) zůstane hlavní plocha prázdná, i když síť vrací bloby (200). Čtení rukopisu tak nejde; potřeba záložní cesta bez ImageMagicku (např. Pillow v aron_img.py) nebo ruční čtení uživatelem.
- aron_img.py / cache.py (20. 12. 2026): bez ImageMagicku nešlo stahovat snímky. Doplněn záložní Pillow (`cache.pil()`, `_odvod_pil`), protože `python -I` nevidí `pip install --user`, přidává se `site.getusersitepackages()`. Dlaždicová větev (`fetch_image`) pořád vyžaduje ImageMagick. Do skillu stojí za to zapsat Pillow jako přijatelnou náhradu.
- 2026-12-20: Pillow nainstalované přes `pip install --user` není vidět při `python -I` (izolovaný režim vynechá uživatelské site-packages). Řešení na Windows: `python -m pip install --target "%LOCALAPPDATA%\Programs\Python\Python312\Lib\site-packages" pillow`; potom `aron_img.py` (záloha bez ImageMagicku) stahuje a ořezává. V instalačním návodu zmínit.
- 2026-12-20: Rejstříky ARON (např. Jičíněves N 1872–1899) uvádějí „stránku“ podle číslování listů tištěné v rohu (strana = číslo vytištěné nahoře na snímku, ne snímek); snímek = strana/2 + ~24 (kontrolovat, ne počítat naslepo). Rejstřík je řazen jen podle prvního písmene, uvnitř podle roku.
- **vyrez.py a ramecek.py bez ImageMagicku:** stejně jako `aron_img.py`/`cache.py` mají nově záložní cestu přes Pillow (`cache.pil()` přidá uživatelské balíčky, protože `python -I` je jinak nevidí; skript si musí sám přidat svou složku do `sys.path`). `--kontrast` v záloze je přibližné (histogram, ne ImageMagick `-contrast-stretch`). Hodí se do skillu, kde ImageMagick nejde nainstalovat (firemní počítače bez práv správce).
- **Dvě souběžné relace v jednom projektu** přepisují sdílené soubory (deník, `osoby.py`) a navzájem si commitují změny (číslování deníku se zdvojilo). Před editací `osoby.py` ho znovu přečíst; číslo deníku brát z posledního řádku těsně před zápisem.

- eBadatelna: když nejde menu (jQuery z http CDN blokováno), vyhledávání knih podle obce jde přímo na adrese `/pages/SearchMatrikaPage` (pole „lokalita“, Enter) – vypíše všechny knihy obce včetně rejstříků. Číslo knihy v adrese (id) jde po řadě podle názvu (Vyšehořovice 22 = 8148, 24 = 8151, 26 = 8153), takže sousední knihu stačí otevřít jednou, ne hádat víc id. Pozor: popis knihy podle id si vždy ověř nadpisem na snímku (Vyšehořovice 11 byla omylem popsána jako Vykáň).

- ARON, rejstříky narozených/oddaných farnosti Jičíněves a Veliš: číslo strany v rejstříku = číslo v levém horním rohu strany knihy (ne pořadí snímku); knihy jsou psané po vsích (oddíly), strany rostou ~2 na snímek, tedy snímek ≈ (strana − 2 známé body) lineárně; ověřit číslem v rohu. Čtení „171“ místo „179“ v rejstříku stálo půl hodiny – číslice 1/7/9 v písmu 1830 si ověřuj ve zvětšení.
- Na tomto počítači `magick` není v PATH Git Bash ani PowerShellu, takže `vyrez.py` a `ramecek.py` nejdou. Výřez jsem udělal ručně z mezipaměti přes Pillow (zdroje/ + vyrezy/), rámeček chybí. Návrh pro správce: `vyrez.py` a `ramecek.py` s náhradou přes Pillow, když chybí ImageMagick.
- `tools/mapa_knihy.py` nejde bez ImageMagick (`magick`); stejně jako `vyrez.py` a `ramecek.py` by potřeboval Pillow náhradu. U ARON knih po vsích jsou horní pruhy stran tištěný formulář bez vsi a roku, mapa knihy z nich proto nepomůže – ves a rok je až v prvním zápisu.

- Vějíř s více dětmi ve středu: uživatelka chtěla do středu obě děti. Řešeno volitelným polem `s2=dict(n=..., y=...)` u osoby 1 v `osoby.py` a úpravou `tools/fan_chart.py` (střed = dvě půlkruhy). Webový `vejir.astro` jen vkládá SVG, takže stačí `npm run data`. Stálo by za to mít to ve skillu jako standardní volbu.

- `vyrez.py` bez ImageMagick nejde (počítač bez práv správce): náhradní cesta přes Pillow by pomohla. Sčítací arch dodaný jako obrázek (webp) nemá v `zapis.py`/datech druh ani postup pro zápis bez odkazu na archiv.

- eBadatelna ve vestavěném prohlížeči Claude: menu a hledání nefungují (jQuery z http CDN blokován); návod by měl rovnou poradit, aby id knihy dodal uživatel.
- aron_img.py umí stáhnout celý sken i bez ImageMagicku; vyrez.py ne – náhradní výřez přes Pillow (složit záhlaví a řádek zápisu, cizí záznamy se tím nezveřejní). Pillow by mohl být záložní cesta přímo ve vyrez.py.
- `aron_img.py <apu> svazek` jednou na Windows spadl (OSError 22 při zápisu svazky.json), opakování prošlo.
- aron_search.py: kniha, na kterou odkazuje rejstřík (číslo řady „XXX“ + rok), se nemusí dát najít podle obce; obce farnosti mívají samostatné knihy, „N farnosti 1857–1871“ může obsahovat jen město. Nejdřív číst rejstřík.
- 2026-12-22: mapa_knihy.py bez ImageMagick skončí chybou; náhrada Pillow (snímky přes aron_img.py, skládání pod sebe) stačí. vyrez.py totéž – nabídnout Pillow jako zálohu.
- Vestavěný prohlížeč Claude desktop: snímek eBadatelny nejde uložit do souboru; výřez musí dodat uživatel. U knih jedné farnosti eBadatelny platí matrikaId = číslo knihy + posun (ověřit na stránce Popis knihy).

- 2026-12-22: Windows bez ImageMagick – `mapa_knihy.py` a `vyrez.py` nejdou; náhrada přes Pillow (montáž snímků stažených `aron_img.py`, výřez `Image.crop`) funguje, nástroje by ji mohly použít samy.
- 2026-12-22: Několik souběžných sezení zapisuje do téhož projektu (deník, osoby.py, JSON) – návod to neřeší; pomáhá měnit data jen po položkách.
- ARON: matrika obce může být vedená pod signaturou sousední farnosti (jiná číselná řada, např. 123- místo 70-). Při hledání svazku obce nefiltrovat podle signatury; číslo knihy z farního rejstříku („1788 XXX“) porovnat s rokem začátku svazku.

- DigiArchiv Třeboň: u knihy záložka Popis → Poznámky uživatelů často uvádí rozsahy snímků po vsích – ušetří desítky načtení (adresa `DA?menu=4&one=1&menu3=4&id=<kniha>`).
- DigiArchiv ve vestavěném prohlížeči: snímky obrazovky se ukládají do složky tool-results, odtud je lze zkopírovat do `pracovni/`, složit levou a pravou stranu (Pillow) a dát `vyrez.py`.
- `mista.py pridej` bere jen jednu obec; víc názvů za sebou zapíše jako výraz a dotaz (tiše špatný bod).
- SOA Třeboň ve vestavěném prohlížeči Claude Code funguje: `Z.Viewport.zoomAndPanToView(x, y, zoom)` v rámci `ram_obsah` (souřadnice snímku), po přiblížení počkat ~6 s. Snímek okna se uloží jako soubor, ze dvou pohledů se dá složit výřez přes Pillow. Abecední rejstřík oddaných farnosti (18.–19. stol.) najde sňatek o mnoho rychleji než listování knihou po vsích.

- (23. 12., Windows) `magick` není v PATH; výřez z více snímků obrazovky jsem složil přes Pillow. Vestavěný prohlížeč ukládá snímky obrazovky do souboru – dají se použít přímo pro výřez.
- (23. 12.) Třeboň: úryvek pro přiblížení bere souřadnice z aktuálního pohledu, po přiblížení je potřeba je přepočítat (nebo znovu načíst snímek). Rejstříky ženichů na konci knih Deštné šetří desítky snímků.

- Tip do matriky.md: než se listuje knihou, hledat farní rejstříky po písmenech (sloupce folií křtů, sňatků a úmrtí zvlášť); jeden snímek rejstříku nahradí desítky snímků knihy a z folia jde snímek dopočítat.

- SOA Třeboň: u řady knih je v prohlížeči v panelu „Index | Poznámky uživatelů“ (prvek `poznamky_b` v rámci `ram_obsah`) rozpis oddílů po vsích se snímky. Číst ho jako první, než se začne listovat. Matriky 1784–1805 bývají vedené po vsích ve zvláštním svazku vedle souhrnného.

- MZA, moravské matriky kolem 1780–1850: kniha farnosti je často dělená na oddíly po obcích (titulní list „Trauungs Buch des Dorfes …“, listuje se od folia 1). Návod by měl radit najít nejdřív oddíl obce (skoky po 10 snímcích), ne listovat po letech celou knihou.
- V německých zápisech se české příjmení píše foneticky (např. Křížek / Křižka jako „Krischka“); před prohlášením „není“ hledat i tyto tvary.
- Jičín od 1784: vsi mají vlastní knihu pro každou ves (sign. 70-22, 70-24, 70-27 = Dvorce + Soudná …); rejstřík 70-39 udává list v té knize. `aron_search.py "Jičín"` je nevypíše (výchozí limit) – hledat jménem vsi.

- Na Windows bez Poppleru nejde číst stažené PDF (odborné články o osadnících): hodil by se v tools/ jednoduchý výtah textu z PDF. theatrum.upce.cz a bobnice.cz automatické čtení odmítají – otevírat jen ručně.

- 24. 12. 2026, Archiv ČÚZK (indikační skici) ve vestavěném prohlížeči: tažení myší mapu odhodí mimo (prázdná plocha); posouvat šipkami na klávesnici, přibližovat dvojklikem po krocích a po každém čekat; tlačítko domečku vrátí celý list. Postup z portaly.md se stahováním výřezu přes adresu stránky s tokenem jsem nepoužil (snímky obrazovky stačí).

- 25. 12. 2026, souběžná vlákna a eBadatelna: brzda o prohlížeči neví, takže „jen jedno hledání na archiv“ si vlákna musí domlouvat samy (pomohl sdílený soubor s rezervací a frontou). Návrh: `slusne.py rezervuj <web>` / `uvolni`. Ve 23:00 vrátil archiv 503 už na skript stránky; snímek, který se stihl načíst (`#scanImage`), šel číst přes canvas bez dalšího dotazu.

- SOA Třeboň (vestavěný prohlížeč): snímky obrazovky se ukládají jako .jpg do složky tool-results, odtud jdou zkopírovat do pracovni/ a oříznout (bez ImageMagicku přes Pillow). Rejstřík narozených vzadu v knize odkazuje na číslo strany, ne snímku – v portaly.md by pomohla zmínka.

- SOA Praha ve vestavěném prohlížeči Claude: snímek se někdy načítá 20–40 s. Po načtení jde výřez zvětšit bez dalšího dotazu na archiv: JavaScriptem překreslit část `#scanImage` do překryvného `canvas` přes celé okno a vyfotit obrazovku. Uložený snímek obrazovky pak poslouží jako vstup pro `vyrez.py` (návod v `portaly.md` uvádí jen Playwright).

- SOA Praha, hledání knih podle lokality: varianty názvu obce v našeptávači („Radim“ × „Radím“) vracejí různé sady knih; starší knihy mohou být jen u jedné. Když u obce vyjdou jen knihy po roce 1825, zkus další variantu.

- ged_export.py a export_web.py: sourozenec výchozí osoby (pole s2) se nevyvážel jako osoba do GEDCOM a v seznamech/stromech webu chyběl – upraveno lokálně v tools/ (patří do skillu). Žijícím bez faktů se s --zijici nepřenášel rok narození z pole y – také upraveno.

- ged_export.py: u žijících s --zijici upraveno lokálně na jen jméno, pohlaví, datum a místo narození (přesné údaje v pracovni/zijici.json); bez poznámek, sňatků, dokladů a bočních žijících příbuzných.

- 29. 12. 2026: orientační čtení uložených snímků obrazovky přehlédlo hledaný sňatek a deník ho zapsal jako „není tu“. Pomohlo projít uložené snímky znovu se zvětšením, než se požádá o nové. Návrh do metodiky: u zaseknuté větve nejdřív znovu přečíst uložené snímky a v uloženém katalogu projít i mateřské a sousední fary (sloupec obcí), nejen faru, kde byla rodina později.

- Matriky, čtení uložených snímků: osvědčila se montáž jen potřebných sloupců (dítě, rodiče, obec; u sňatků snoubenci a obec) ze dvou stran vedle sebe – celý ročník jde přečíst ve zvětšení z několika obrázků. Pozor na okraje, sloupce nejsou na všech stranách stejně široké. Mohl by to umět `mapa_knihy.py`.

- `folio.py` / stránkování: posun mezi raženým číslem a snímkem nemusí platit pro celou knihu. Před žádostí o snímky ho ověřit na snímku ze stejného oddílu.

- 29. 12. 2026, ARON: tvrzení „kniha online není“ v deníku se ukázalo jako chybné (kniha byla vedená pod jinou signaturou téže fary). Návrh do metodiky: před koncem linie ověřit znovu hledáním podle obce i podle sousední fary.
- Rejstříky: vesnice často patřila před reformami kolem 1787 k jiné faře. Když rejstřík dnešní fary začíná až koncem 18. století, hledat starší faru (v popisu svazku ARON jsou vypsané obce).
- `aron_search.py`: hledání „farnost X“ vrací nulu, samotný název obce funguje.
- Vlastní dávkový `.sh` neupravovat, dokud běží na pozadí (bash ho čte průběžně a skončí chybou syntaxe).
- Pomohl by nástroj, který z jednoho seznamu udělá výřez, záznam, přepis a rámeček najednou (tady dočasný skript nad `aron_img.py`, `vyrez.py`, `zapis.py` a `ramecek.py`).
- ARON v noci: přenos velkých snímků se několikrát přerušil (`IncompleteRead`) a `aron_img.py` skončil chybou, opakování pomohlo. Hodilo by se jedno automatické opakování po pauze.
- Obec mohla patřit v 18. století k jiné faře než později: než se hledá v matrikách „velké“ farnosti, vyplatí se vypsat z `aron_search.py` všechny knihy s danou obcí a seřadit je podle let (Čejkovice: do 1784 Ostružno, pak vlastní kniha, rejstřík i u Jičína).
- Matrika může mít na konci předsvatební výslechy snoubenců (ženich, nevěsta, jejich otcové nebo zemřelý manžel, svědci), i když je popis svazku neuvádí. Pomohou, když je oddací zápis stručný nebo chybí nadpis měsíce. Hodilo by se to zmínit v `matriky.md`.
- 30. 12. 2026, eBadatelna ve vestavěném prohlížeči: v dávce `browser_batch` se osvědčilo po načtení stránky zkontrolovat `performance.getEntries()` (`responseStatus` >= 400) a při chybě vyhodit výjimku; dávka se tím sama zastaví a další stránka se už neotevře. Výřez se kreslí z `#scanImage` do canvasu bez dalších dotazů. 503 přišla i při pauzách 10 s a delších, asi po 25 stránkách za 16 minut. Doporučení do návodu: menší dávky (asi 15–20 stránek), pak delší přestávka.
- Kniha křtů může být od určitého roku řazená po vsích (Libáň 87-2 od 1711): jeden oddíl na 35 let zabere jen pár snímků, takže se vyplatí nejdřív zjistit stavbu knihy. Rok na stránce bez nadpisu jde ověřit podle dat ohlášek (bývaly v neděli), ale kalendář se opakuje, proto ho potvrdit nejbližším nadpisem roku.
- Gruntovní knihy v ARONu: hledat podle velkostatku, ne podle obce ve jménu fondu: `aron_search.py "Obec" "Velkostatek X"` a zkusit i slova „purkrechtní“ a „gruntovní“ (`aron_search.py "purkrechtní" "Velkostatek X"`). Velkostatek se může jmenovat podle pozdějšího sídla (Veliš → „Velkostatek Vokšice“). Bývají jen popsané bez snímků; `aron_img.py <apu> info` ukáže scans: 0. Hodilo by se to doplnit do `portaly.md`.
- Víc příběhů na webu: uživatelka chtěla příběhy všech rodů pod jednou položkou menu, ne v zajímavostech. Řešeno souborem `data/pribehy.md` (oddíly „## Příběh …“), `read_stories()` v `tools/export_web.py` a stránkami `web/src/pages/pribehy/index.astro` (rozcestník) a `[slug].astro`. `kontrola.py` soubor čte také. Hodilo by se do šablony.
