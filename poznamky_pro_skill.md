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
