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
- **22. 12. 2026 – Alois Neumann (22) a jeho předci (deník 398–400):** doložen křest 1899 i sňatek 28. 11. 1936 v Jičíně; nové osoby 88–91, 178, 182; 44, 45 doc. Přepisy a výřezy hotové (Pillow). Sňatek Alois × Anna Čapková 26. 5. 1896 přečten (deník 401). Křest Aloise st. 1865 potvrzen rejstříkem, kniha se zápisem („1788 XXX“, str. 288) na ARONu nenalezena (deník 402–403, archivni_dotazy). **Další:** dotaz do SOA Zámrsk na knihu „1788 XXX“; křest Anny * 2. 9. 1868 Liberec (SOA Litoměřice); první sňatek Ludmily s Václavem Vohánkou.
- **22. 12. 2026 – Misařovi (osoby 23, 46, 47; deník 397):** sčítání 1921 Polička, Horní Předměstí čp. 36 → Ludmila * 27. 6. 1899 Čáslav, rodiče Josef * 1873 Čáslav a Anna * 1872 Malčín, 5 sourozenců (v `SIDE`). **Chybí odkaz na snímek** (zeptat se). **Anna nalezena v rejstříku** (deník 398): Mišičková * 5. 11. 1872 Malčín čp. 9, rodiče Josef a Josefa (94, 95, `prob` – den nesedí se sčítáním). Kniha křtů Malčína od 1868 (IX) na ARONu nenalezena (farní úřad / matriční úřad / SOA Zámrsk). **Stopa k Josefovi (94):** kniha 3039 (Malčín 1838–1867, online) – Josef * 28. 6. 1846 čp. 19 (index II, str. 42), Antonín × Magdalena čp. 9 (dcera Kateřina 1867). **Sňatek Josef × Anna v Čáslavi nenalezen** (deník 401–402: řk. 4651 sn. 342–373 orientačně, civilní 10492 sn. 5–8). **Další:** křest Ludmily 1899 v Čáslavi (id knihy narozených od uživatelky; může mít přípis o sňatku rodičů); případně 4651 sn. 325–341 a 374–386, ev. 8380, sňatky fary Lučice (nevěstina farnost); sňatek Ludmila × Alois Neumann – viz řádek o Neumannech.
- **22. 12. 2026 – SOUROZENCI PO GENERACÍCH (Irena řekla postupně; deník 396):** hotovo generace 1–3 (Ondřej Novák * 1987; Irena jedináček; Zdenek: sestry Vlasta Cermanová * 1939 a Milena Čompolyová + její dcery Zita Šulcová a Renáta Kryžická; Josef Novák: bratr Miloslav †; Dagmar: bratr Rudolf a sestra Irena * 14. 2., † asi 11–12 let – zdravotní údaje jen v udaje_od_rodiny.md). **Generace 4 (8–15):** Josef Janoušek (12) – sourozenci František * 1906 a Marie * 1908 z rejstříku K. Lhota 16 (+ Alžběta Zita 1915). **Zbývá:** Fagošové/Rudolf (14) – sourozenci v MZA Jasenná N 4273 (id 14854, rejstřík sn. 106–133), MZA jen přes snímky od Ireny; Karbanovi/Miroslava (15) – Velký Osek, narozená 1926, sourozenci po 1926 online nejsou; Kadeřábkovi/Zita (13) – Hořátev-ev 10 (1899–1908) bez rejstříku, 1. manželka Josefa Anna Husová († 1898, možné děti z 1. manželství); Jičínsko (8–11) po 1899 online není → zeptat se rodiny (Miloslav: František * 1914/15 znám; Marie Komárková, Vratislav, Vlasta Neumannová – jména a roky). Generace 5+ ze křtů rodičů.
- **21. 12. 2026 – Kubejové/Javorkové z Juřinky (osoby 57, 114, 115, 228, 230; deník 383–385):** z fotek od Ireny (ZA Opava, fara Valašské Meziříčí) doloženo: **sňatek Jiří Kubej × Anna Javorková 2. 7. 1820** (O Juřinka VM I 37, str. 7; ženich 35, nevěsta 28 let, otec nevěsty Johann Jaworek, domkař; ženichův otec Johann Kubej, domkař) a křty dcer **Maria 4/1821** a **Anna 22. 6. 1824** (N Juřinka VM I 25, str. 23 a 27). Jan Javorek * 1774 Choryně (MyHeritage) to není (deník 385). **Čísla snímků jsou odvozená ze stránkování, neověřená** – Irena je doplní. **Rozpor:** Anně Kubejové (57) je při sňatku 1848 25 let (→ 1822/23), podle křtu 1824 23 let (ISSUES). **Další:** křest Anny Javorkové (* asi 1792) a Jiřího Kubeje (* asi 1785) – knihy narozených Juřinky před 1800 (N VM I 25 začíná 1800, tedy jiná kniha/farnost, snad Valašské Meziříčí starší); sňatek Johann Jaworek × ?; ověřit měsíc křtu 1824. Na tomto počítači chybí ImageMagick – výřezy jsem udělala Pillow (`vyrez.py` nejde), rámečky `ramecek.py` fungují.
- **21. 12. 2026 – SŇATEK KAREL × JULIE NALEZEN (deník 362):** čs. církev Jičín O 7787 sn. 35, č. 94, 16. 10. 1921; Julie * 2. 7. 1892 Roškopov, dcera † Josefa Ludvíka (dělník, Pecka čp. 20) a Josefy roz. Šenové (?) z Jestřabí čp. 42 (osoby 21 doc, 42, 43). **Další:** sňatek Ludvík × Šenová (asi 1880–1891, Jilemnicko/Roškopov), křest Josefy Šenové (Jestřabí, ARON Jilemnice), úmrtí Josefa Ludvíka (Pecka). Starší text níže o „nehledat dál bez místa sňatku“ je tím překonán.
- **21. 12. 2026 (večer) – Františka Ondřejová (41):** křest nalezen – Dírná N 1848–1882 (kniha 3154), **oddíl Třebějice je až od snímku 148** (1853–1882; předtím jen ves Dírná), **snímek 148: * 30. 4. 1854 Střebějice čp. 3**, kmotři Pavlíkovi; prarodiče Vavřinec Ondřej × Marie Malák (164, 165), Jan Pavlík × Anna Jáš? (166, 167). Sčítání 1869 (id 631039, 3 snímky na dům; čp. 3 = sn. 7–9) potvrdilo rok. Zbývá: sňatek Vojtěch × Františka (před 9. 10. 1881; není v Dírná O 3158 sn. 165–171 ani Deštná O 3135 sn. 233–239), křest Marie Čarhounové, Kateřina (163). Deník 375–376.
- **21. 12. 2026 (večer) – Maryškové: stav hledání (deník 331–372).** Doloženo matrikou: Karel (20) → Vojtěch Maryška × Františka Ondřejová (40, 41) → Tomáš Maryška × Marie Čarhounová (80, 81; sňatek 3. 3. 1851) a František Ondřej × Anna Pavlíková (82, 83; Střebějice čp. 3 × Závsí čp. 13); jména 160–163. Karel pochází z Vícemil u Chotěmic (farnost Deštná, SOA Třeboň). **Otevřené:** sňatek Vojtěch × Františka (před 9. 10. 1881; není v Dírná O 3158 sn. 165–171 [v knize chybí 1878–1881], ani v Deštná O 3135 sn. 233–239); křest Františky (* asi 1850–1855, Střebějice čp. 3) – **kniha narozených Dírná 3153 (1825–1874) je členěná po vesnicích**: Závsí od sn. 134 (1830), Višňová asi sn. 168–200 (sn. 195 = 1850), oddíl před Závsím [název nečitelný, asi Zářičí] sn. ~?–133 (sn. 120 = 1846, sn. 128 = 1850), Lžín na konci (sn. ~225); **oddíl Střebějice (Třebějice) nalezen v knize 3153: sn. 84 = 1849, 85 = 1849–50, 86 = 1850, 87 = 1850–51, 88 = 1851, 89 = 1851–52, 90 = 1852, 91 = 1852–53, 92 = 1853; Dírná sama sn. 2–~55 (sn. 2 = 1826, 50 = 1846), oddíl před Závsím sn. ~56–133; Františka Ondřejová v sn. 84–92 při 25% zvětšení nenalezena (čteno orientačně, ne s dokladem); **sn. 82–83 = 1848–49 a 93 (1853–54) také bez ní; oddíl Třebějice v 3153 KONČÍ na sn. 93 (rok 1854), sn. 94 = titulní strana oddílu Zářičí (1830); zápisy Třebějic po 1854 tedy hledat jinde (kniha 3154 Dírná 5 od sn. ~43, nebo 3155 = Dírná 6 1882–1902 je až pozdější); hledat spíš podle jména otce (František Ondřej), v 1850 nemusel bydlet v čp. 3**; kniha 3154 (1848–1882) je jen vesnice Dírná (zbytečně čtena sn. 17–20, 25, 36–42); sčítání 1869 Třebějice jako zkratka. Karel × Julie: sňatek nenalezen (Stará Paka 1915–1924 ne; Karlův přípis o výstupu z církve je z Jičína 1921). Rozpor Tomáš/František u Vojtěchova otce v ISSUES.
- **21. 12. 2026 – Maryškové/Neumannovi (Lenka, osoba 5):** od Lenky + rodinného PDF „Rod Maryška“ (2025) doplněny osoby 20–23, 40–47 (jen jména), 80–81 (st. fam, bez pramenů; deník 328–329). Rozpor: Vlasta * Sedličky × Jičín (ISSUES). **Další krok:** křest Julie 1892 v ARONu nenalezen (deník 330: Roškopov N po 1876 online chybí, kniha 113-6222 je jen ves Stará Paka); sňatek Karel × Julie v O 113-9429 (apu 9c58710d-07e0-4814-b438-6ef1e7732ffe): prošlé sn. 91–120 = 1/1915–6/1924 bez nálezu (deník 331–332, 341); nehledat dál bez místa sňatku od rodiny. **Čapkovi (Anna 45 × Marie 19):** Jan Čapek * 25. 5. 1860 Veliš a Anna * 20. 6. 1867 Veliš jsou doložení sourozenci (deník 338–340, hypotéza rod 11); nedoloženo, že Anna je manželka Aloise Neumanna (44) a že Marie Čapková (19) je Janova dcera; MyHeritage nic nenašel. **Semilsko (22. 12. 2026, deník 342):** index narozených Smrčí 8577, písmeno M, čteno jen orientačně – Maryško/Mariško ve farnosti žijí (Klokoč, Loučky, Vesec, Hamštejn), Karel * 29. 1. 1892 tam není; Ignáca (Smrčí čp. 9) nehledat dál bez rodinné stopy. **Průlom (22. 12. 2026, deník 344–345): „Vicemil“ = Vícemily u Chotěmic (okr. Tábor);** Vojtěch Maryška * 1856 Světce (okr. Pelhřimov/Kamenice n. Lipou), podle sčítání 1900/1910 (MyHeritage, jen index) bydlel v Chotěmicích s dětmi vč. Karla. Maryškové z Roškopova/Smrčí tedy s Karlem pravděpodobně nesouvisejí (hypotéza rod 10 oslabena). **Křest Karla * 29. 1. 1892 NALEZEN (23. 12. 2026, deník 350):** matrika Deštná (okr. Tábor) N 1885–1898, Vícemily čp. 14; otec Vojtěch Maryška (syn Tomáše Maryšky ze Světců čp. 9 a Marie Čarhounové z Červené Lhoty čp. 19), matka Františka Ondřejová (dcera Františka Ondřeje a Anny Pavlíkové); okrajový přípis z Jičína 1921 → osoby 20, 40, 41, 80–83 st. doc (rodiče Vojtěcha z PDF Josef × Josefa Srnová NESEDÍ). Hypotéza rod 10 (Roškopov) odpadá. **Křest Vojtěcha * 18. 4. 1856 Světce čp. 9 NALEZEN (deník 355):** rodiče Tomáš Maryška × Marie Čarhounová, prarodiče Bartoloměj Maryška × Marie Klátilová a Vojtěch Čarhoun × Kateřina (osoby 160–163). **Další:** sňatek Vojtěch × Ondřejová (nenalezen, asi farnost nevěsty/Soběslavsko; kniha Deštná O 1850–1881 = id 3135, N 1872–1885 = 3130), sňatek Tomáš × Marie Čarhounová, ověřit čp. 8/9 u křtu Tomáše 1823 (Deštná O 1850–1881 / 1882–1891), sňatek Karel × Julie (od rodiny/Jičínsko), Julie Ludvíková (křest Roškopov po 1876 online chybí). **Stopa Roškopov čp. 50 byla omyl** (Mašek, deník 333); skutečná stopa: Ignác Maryška (syn Františka ze Smrčí čp. 9, Semily) × Kateřina Krejčí, Roškopov čp. 35 († ona 4. 9. 1885; děti František * 1857, Josef * 1859; rejstřík narozených 113-3425 prošlý sn. 100–108 = 1858–1877, jiný Maryška tam není; Vojtěch (40) se tam nenarodil) – ověřit rodiny: křty/sňatky Maryšků v Roškopově před 1877 (113-3437 N 1853–1876, O 113-3449 1837–1899) a případné vazby na Vojtěcha Maryšku (40), jinak matriční úřad Nová Paka; dříve plánované:, křest Karla Maryšky * 29. 1. 1892 „Vicemil“ (v ARONu není – místo ověřit u Lenky/bratra, možná Vícemilice na Moravě → MZA); Tužín (fara Tužín, ARON 137) kvůli úmrtím 1958/1972 (málo užitečné, mladší 30 let nejsou online). Ověřit od Lenky: místa sňatků, kde se Karel a Julie brali.
- **21. 12. 2026 – Komárkové / Čapkovi (osoby 18, 19, 37):** NALEZEN SŇATEK 11. 11. 1923 Jičín (čs. církev, ARON 7787 sn. 130, str. 68, č. 128): **Josef Komárek** * 17. 12. 1897 Žitětín čp. 43 (matka Bohumila Komárková ze Žitětína čp. 35, otec neuveden), Labouň čp. 31 × **Marie Čapková** * 7. 6. 1903 Liběšice čp. 45 (rodiče Jan Čapek, domkář, a Marie Dědková), Labouň čp. 27. Osoby 18, 19 jsou `prob` (chybí přímý doklad, že jde o rodiče Marie 9: rodný zápis 1929 / jejich oddací list), 37 doc. Dřívější kandidát Josef * 1889 Kostelec (× Marie Hájková 1919) vyřazen, jeho data jsou v data/vyrazeno_komarek_1889.md (nenahrazovat osobu 18, dokud se neprokáže příbuzenství). **Další krok:** křest Josefa 1897 a Bohumily Komárkové (index Slatin do 1879, 112A-3378, oddíl K Žitětín), její sňatek/děti; sourozenci Marie Čapkové: Jan * 1901 (sňatek 1. 7. 1923, sn. 113), Václav * 1908, Růžena * 1912; deník 342–345.
- **20. 12. 2026 – Novákové/Maryškové z Jičínska:** z rodného listu (1958) a oddacího listu (1982) doplněny osoby 8–11 a nové 16–19
  (Miloslav Novák * 1920 Dolany, Marie Komárková * 1929 Žitětín, Vratislav Maryška * 1922, Vlasta Neumannová * 1937). Další krok:
  matriky Dolan/Jičíněvsi (SOA Zámrsk, ARON): křest Miloslava 1920 (jen do 1925 online? ověřit lhůtu 100 let → až 2020 ano) a
  sňatek Miloslav × Marie po 1951; předci Václav Novák × Růžena Rabasová, Josef Komárek × Marie Čapková. Rodiče Vratislava a Vlasty zatím neznámí.
- **20. 12. 2026 – Dagmar (č. 7), hloubka předků (vlákno „Dagmar“):** Karbanové: křest Matěje Karbana (120) nalezen – * 4. 4. 1827 Velký Osek
  (Veltruby 06 = 13488, sn. 54, deník D1–D2); rodiče 240 Josef Karban (syn Jana Karbana, chalupníka z Oseka čp. ?) × 241 Alžběta Šimonová
  (dcera Václava Šimona (?) z Hradiště čp. 10); nové osoby 480–483 (Jan Karban, Alžběta Vrkotová (?) z Ovčár, Václav Šimon (?), Dorota z Dobřejovic (?)).
  **Další krok:** sňatek Josef Karban × Alžběta Šimonová (před 5/1819, nejspíš 1810–1818; Veltruby 05 = 13489 sn. 64–68 Osek,
  Veltruby 07 = 13487 sn. 26–28 Hradišťko; už prošlé v D3–D4), pak křest Josefa (asi 1790–1795, N 1788–1812 v 13489, rejstřík 1784–1817 jiná kniha).
  Další hluboké větve Dagmar: Viktorin/Zmátlo/Beneš/Horáček (Veletov, kniha N Konárovice 6754–6756, hotovo jen orientačně, deník 123–124),
  Fagoš (Jarcová, ZAO – čte Irena; nejhlouběji Jiří Fagoš před 1759), Grospič (Chleby 05, deník 121). eBadatelnu čtu sama ve vestavěném prohlížeči
  (JS funkce show(x0,y0,x1,y1) kreslí výřez snímku do canvasu).
- **19. 12. 2026 – web zveřejněn na Netlify: https://novakovi-rodokmen.netlify.app** (tým irena-novakova, web novakovi-rodokmen,
  ochrana týmu vypnutá, přihlášení rodinnou otázkou ověřeno). Nasazeno z cloudu (Node je tam); další nasazení jen na pokyn
  (asi 20 za měsíc zdarma). Rozvod Rudolfa na webu schválila Irena. Na webu chybí výřezy u 15 zápisů (chyběl ImageMagick).
- **19. 12. 2026 odpoledne – projekt přesunut na počítač Ireny (Windows), složka Dokumenty\RODO\Rodokmen.**
  Python 3.12 nainstalován (pravidla v CLAUDE.md). Node a ImageMagick chybí (potřebují práva správce → IT) –
  bez nich nejde web ani výřezy (`vyrez.py`). eBadatelnu čtu ve vestavěném prohlížeči: snímek se načte celý,
  výřezy si zobrazuji přes canvas (JS) a čtu ze snímku obrazovky; vyhledávání (menu) nefunguje (jQuery z http CDN blokováno).
- **Janouškovi – předci Josefa (12), stav 19. 12. 2026 večer:** Josef * 1. 3. 1912 K. Lhota 140 (rejstřík; Irena
  potvrdila, že je otec Zdenka). Doloženo: 24 František Janoušek * 5. 10. 1872 Naháč 15 (fara Vranov, okr. Benešov),
  nemanželský, otec neuveden, † 6. 6. 1953 K. Lhota 140 (deník 51); × 10. 10. 1905 (deník 48) 25 Alžběta Sedláčková
  * 27. 8. 1885 K. L. 91 (deník 50); 50 František Sedláček × 10. 2. 1873 51 Kateřina Žďárová (deník 53); rodiče
  100 Václav Sedláček (K. L. 91) × 101 Marie Voknerová (?) z Hořátve 15; 102 Jan Žďára (K. L. 72) × 103 Anna Marečková
  ze Škrámníku (dcera kováře Josefa M.); 49 Marie Janoušková, rodiče 98 Jan Janoušek (Naháč 18) × 99 Barbora Flamichová
  (?) z „Kocerad“ = nejspíš Chocerady. Pověst o císaři v zajímavostech; nemanželství schváleno na web.
  **Další kroky (knihy fary Kostelní Lhota mají id 7008–7020, seznam v deníku 53):** křest Františka Sedláčka asi 1843
  a Kateřiny Žďárové asi 1852 → rejstřík N 1835–1853 = Kostelní Lhota 09 (7012), pak kniha N (id zjistit, 7013 začíná
  asi 1848?); křest Marie Janouškové (asi 1840–1855) → knihy Vranova před 1860 (id neznám, Vranov 07 = 7578);
  sňatek Jana Janouška × Barbory Flamichové. Hořátev a Škrámník patří možná k jiné faře (ověřit).
- **Zita (13) – PRŮLOM 20. 12. 2026 (křestní list Zdenka, deník 202):** Zita se narodila v **Kostelní Lhotě čp. 173**, byla evangelička
  (ČCE, sbor **Hořátev** – proto „pocházela z Hořátve“); rodiče **Josef Kadeřábek** (obchodník, K. L. čp. 211) a **Anna Karbanová**
  (Choťánky? čp. 28). Straky a „Jaroslav“ jsou mimo. Zdenek * 17. 5. 1940 K. L. čp. 211, 1949 podmíněně pokřtěn u sv. Tomáše Praha III.
  Evangelické knihy N/Z/O po 1908 online nejsou → další krok: farní úřad ČCE Hořátev / matriční úřad (koncept `pracovni/zadost_o_vypis_snatek_janousek.md`,
  neodesláno; Irena rozhodne). Online lze zkusit jen rodiče Zity před 1908 (Hořátev-ev 09/10, bez rejstříku – hledat až po zjištění roku sňatku).
- **Zita (13) – 20. 12. 2026 nová stopa:** Josef se odstěhoval do Prahy (kdy – neví se). Všechny místní knihy 1944–1949 Zitu nemají → úmrtí
  nejspíš mimo Kostelní Lhotu (Praha nebo sanatorium). Čeká na odpovědi Ireny (adresa/čtvrť v Praze, rok stěhování, kde se narodil Zdenek;
  souhlas s čtením AHMP v prohlížeči). Viz archivni_dotazy.md. **Pokrok:** našel jsem celopražský rejstřík zemřelých 1940–1949
  (AHMP, svazek UP-IZ 17b Ja–Jem, snímky ~72–79, deník 170) – farnost není potřeba; chybí jen čitelné čtení levých (ženských)
  stran u „Janoušková“ (viz poznámka v deníku). Další krok: číst ve větším rozlišení nebo to udělá Irena v Chromu. Malá Strana/Holešovice
  zatím nezkoušeny (rejstřík je dělá zbytečnými, pokud je úmrtí v Praze). Starší shrnutí níže:
- **Zita (13) – sňatek rodičů nalezen 20. 12. 2026 (deník 211):** Josef Kadeřábek (26, * 10. 8. 1868 Chotutice čp. 70 u Kolína, vdovec, domkář v Kostelní Lhotě čp. 64) × Anna Karbanová (27, * 26. 1. 1873 Choťánky čp. 28), Libice-ev 10 sn. 35, 1898 – Karbanové (54, 55, 108 doloženo) i Annin původ jsou tím potvrzeni; nové 52/53 (rodiče Josefa z Chotutic). **Další krok:** Zitin křest (Hořátev-ev 10, pokud 1899–1908, bez rejstříku) a Josefův křest 1868 (Chotutice u Kolína).
- **Zita (13) – odloženo:** nenalezena úmrtí 1944–1949 (řk., čs., ev. Pečky po stránkách, Sadská, Zvěřínek), sňatek
  s Josefem (řk. K. L. a Sadská, čs. 1934–1940, civ. Poděbrady 7–8/1935; Poděbrady-oú 07 online není), narození
  v K. L. 1910–1914 (rejstřík). Irena: evangelíci, továrna ve Zvěřínku, Vlasta * 1939. Potřeba rodinné doklady
  nebo matriční úřad (archivni_dotazy.md). Karbanovi po Janouškách.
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
