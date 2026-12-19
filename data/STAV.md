# Stav rodokmenu a pravidla práce

Tento soubor je vstupní bod. Po každém restartu (nová konverzace, zkrácený kontext) ho Claude čte jako první,
pak konec `research_log.md` a sekci „Rozpracováno“.

## Pro koho
- Rodokmen je pro dvě děti uživatelky (sourozenci – mají stejné předky). Výchozí osoba (č. 1): jedno z dětí,
  druhé dítě v `SIDE` jako sourozenec (k=1). Č. 1 = Tereza Nováková (* 2018), sourozenec David (* 2022);
  rodiče č. 2 Michal Novák (* 1983 Jičín), č. 3 Irena Janoušková (* 1987 Praha).
- Kdo s Claudem pracuje: rodič obou dětí, začátečník v genealogii i technice; česky, stručně.
- Ukládání: cloudové sezení (/home/user/Rodokmen, dočasné). GitHub nejde (uživatelka nemá práva) – zálohovat jako ZIP
  do /home/user a poslat uživatelce (SendUserFile) na konci každého sezení / po větším nálezu.

## Kde co je
| Soubor | Obsah |
|---|---|
| `data/osoby.py` | Přímí předci podle Kekulého čísla + rody, boční příbuzní, otevřené otázky, hypotézy. |
| `data/zaznamy.json` | Každý použitý zápis z matriky (klíč = název obrázku). |
| `data/svazky.json` | Matriční svazky (archiv, signatura, odkaz). |
| `data/prepisy.json` | Přepis originálu a český překlad každého zápisu. |
| `data/zvyrazneni.json` | Rámečky – které místo výřezu čteme. |
| `data/research_log.md` | Deník VŠECH hledání, i neúspěšných. |
| `data/udaje_od_rodiny.md` | Co řekla rodina, rodinné dokumenty. |
| `data/zajimavosti.md`, `data/pribeh.md` | Texty na web. |
| `data/archivni_dotazy.md` | Co by šlo zjistit jen v archivu. |
| `data/mista.json`, `data/dokumenty.json`, `data/web.json` | Mapa, rodinné fotky a dokumenty, nastavení webu. |
| `vyrezy/`, `zdroje/` | Výřezy zápisů pro web (1800 px) a v plném rozlišení. |
| `dokumenty/` | Rodinné dokumenty a fotky od uživatele (originály). |
| `pracovni/` | Pracovní soubory (stažené stránky, kontrolní obrázky) – nejdou na web. |
| `web/` | Rodinný web. `cd web && npm run nahled` (data + sestavení + náhled); po změně dat stačí `npm run data && npm run build`. |

## Pravidla
1. Než něco ohlásím jako nové, prohledám `osoby.py`, `zaznamy.json` a `research_log.md` (jméno, místo, rok).
2. Údaj je „doloženo“ (doc) jen tehdy, když jsem ho přečetl přímo na snímku. Čtení od pomocníků ověřím sám.
3. Každé hledání (i neúspěšné) zapíšu do `research_log.md`.
4. Nejistá čtení označím (?) – nic nedomýšlím.
5. Ke každému novému zápisu: výřez (`tools/vyrez.py`), rámeček (`tools/ramecek.py`) a přepis s překladem.
6. Po změně dat spustím `python3 -I tools/kontrola.py`.

## Rozpracováno (aktualizovat průběžně)
- **19. 12. 2026 odpoledne – projekt přesunut na počítač Ireny (Windows), složka Dokumenty\RODO\Rodokmen.**
  Python 3.12 nainstalován (pravidla v CLAUDE.md). Node a ImageMagick chybí (potřebují práva správce → IT) –
  bez nich nejde web ani výřezy (`vyrez.py`). eBadatelnu čtu ve vestavěném prohlížeči: snímek se načte celý,
  výřezy si zobrazuji přes canvas (JS) a čtu ze snímku obrazovky; vyhledávání (menu) nefunguje (jQuery z http CDN blokováno).
- **Janouškovi/Zita (priorita):** čs. církev Kostelní Lhota: O 8/1934–6/1940 bez Josefa × Zity (deník 31);
  Z 5/1944–7/1947 bez Zity (deník 34, 35). STOPA: Alžběta Janoušková * 25. 1. 1915 K. Lhota 140, rodiče František
  Janoušek × Alžběta Sedláčková (× 1905), sňatek 15. 8. 1937 s Josefem Čmugrem (deník 32) – možná sestra Josefa.
  Irena: Janouškovi „byli evangelíci“; Zita zemřela, když bylo Zdeňkovi 5–6 let (jiné roky nehledat), pracovala asi
  v azbestové továrně (místo nezjištěno – web nic nenašel); sestra Zdeňka Vlasta * 1939. Prošlé bez Zity: čs. Z 11/1943–1949
  (deník 34, 35, 37), ev. Pečky Z 1919–1949 jen rejstřík (deník 36). Úmrtí nejspíš jinde (nemocnice, místo továrny). Další:
  oddací kniha čs. 16125 sn. 1–30 (1928 – 8/1934). Dříve plánováno: **evangelická kniha zemřelých
  Pečky** (id neznám – najít vyhledáním podle lokality, ideálně Irena ve svém prohlížeči a pošle odkaz), ev. Pečky N
  (Zdeněk 1940?), civilní matriky okresu Poděbrady. Karbanovi až po Zitě.
- Příběh Fagošů (rod 14) uložen do `data/pribeh.md` a nastaven ve `web.json` → `pribeh` (19. 12. 2026, schválila Irena).
  Odkazy na osoby podle pravidla adres z `export_web.py` – po `npm run data` zkontrolovat hlášky nefunkčních odkazů.
  Rozvod Rudolfa a datum narození Dagmar v příběhu záměrně nejsou (jen se souhlasem Dagmar). Otevřené: proč Fiľakovo.
- Fagošovi/Karbanovi: civilní sňatek 22. 5. 1948 nalezen (deník 9) → 28–31 doloženy. Křest Rudolfa 1910 nalezen
  (deník 13, MZA kn. 4273 sn. 46, snímky obrazovky od Ireny – MZA v cloudu vrací 426) → 56–59. Sňatek Josefa × Terezie
  22. 10. 1895 nalezen (deník 14, MZA kn. 4277 sn. 12) → Fagošové pocházejí z Jarcové u Val. Meziříčí (= ZA Opava,
  čte Irena sama). Křest Josefa 1866 nalezen (deník 16, ZAO VM I 13 sn. 128) → 112–113. Další: sňatek Martin Fagoš × Anna Kubejová
  (před 1866, fara Val. Meziříčí, ZAO – čte Irena); křest Terezie 6. 12. 1871 Lutonina
  (MZA kn. 4272, id 4084, N 1840–1880). Karbanovi: sňatek Jan Karban × Anna Viklarinová (?) (Veltruby index K po 1925,
  sn. 17; čtení příjmení ověřit). Místa na mapu: mista.py potřebuje nominatim.openstreetmap.org (síť nepovoluje).
  CITLIVÉ: Rudolf rozvedený 4/1948, Dagmar * 12/1948 – na web jen se souhlasem.
- Fáze 1 – rozhovor s rodinou: 15 osob. 8–15 nikdo nežije; u 12–15 roky a místa (odhad), u 8–11 (Jičínsko) roky chybí.
  Archivy: Kostelní Lhota, Velký Osek → SOA Praha (eBadatelna, jen prohlížeč); Lutonina → MZA Brno (jen prohlížeč);
  Jičínsko → SOA Zámrsk (ARON, nástroj). Síť: povoleny ebadatelna.soapraha.cz, www.mza.cz, aron.vychodoceskearchivy.cz (19. 12. 2026).
  Prohlížeč: pracovni/pw/prohlizec.js (Playwright na pozadí, jQuery z pracovni/pw/lib, CDN je zablokované),
  příkazy pracovni/pw/pp.sh, snímek eBadatelny pracovni/pw/snimek.sh <matrikaId> <snímek> (10 s pauza, ukládá do mezipaměti).
- Fáze 2 – Janouškovi: řk. Kostelní Lhota O 11/1934–6/1940 a Z 1944–1945 bez Janouška/Zity (deník 2–5). Irena: rodina „asi z církve bratrské“; ev. Pečky O 1919–1944 rejstřík bez Janouška (deník 6). Další: knihy
  čs. církve Kostelní Lhota (O čs 03 = 16125, Z čs 04 = 16126); stopa: František Janoušek × Alžběta Sedláčková 1905 (index O).
