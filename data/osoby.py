# Přímí předci podle Kekulého čísel: 1 = výchozí osoba (ten, pro koho rodokmen děláme),
# otec osoby n má číslo 2n, matka 2n+1. Tedy 2 = otec, 3 = matka, 4–7 prarodiče, 8–15 pradědečci a prababičky…
#
# Každá osoba:  číslo: dict(n="Jméno Příjmení", y="1850–1910", st="doc", f=[...], r=[...], note="...")
#   n    jméno; ženy rodným příjmením („Anna Dvořáková“), u nejistého čtení otazník („Marie Špalková (?)“)
#   y    roky života pro přehledy: "* 1931" (žije / úmrtí neznámé), "1850–1910", "asi 1720–1785", "1680 – před 1740"
#   st   stav doložení:  doc  = doloženo matrikou (čteno přímo ze snímku)
#                        prob = pravděpodobné (shoda údajů, ale ne přímý doklad)
#                        fam  = údaj od rodiny / z rodinného dokumentu
#                        mh   = jen z cizího rodokmenu na internetu (MyHeritage, Geni…) – neověřeno
#                        unk  = neznámé (jen místo v rodokmenu)
#   f    fakta jako krátké věty: "* 12. 3. 1873 Hořice čp. 477", "kovář", "× 28. 1. 1897 Hořice, Anna Stejskalová", "† 14. 5. 1902"
#        (* narození, × sňatek, † úmrtí – podle těchto značek web pozná sňatky a místa pro mapu;
#        doplněk za místem vždy za čárkou: "× datum místo, partner", "† datum místo, příčina: cholera")
#   r    klíče zápisů z data/zaznamy.json, které osobu dokládají
#   note poznámka: proč je údaj nejistý, rozpory, odkud se vzal
#   sex  jen u osoby 1: "M" nebo "F" (u ostatních plyne z čísla)
# Žijící lidé: jen jméno a rok narození (soukromí), note="Žijící – údaje jen základní."
# Neznámý otec nemanželského dítěte: dict(n="otec neuveden", st="unk", f=[], note="…")

P = {
    1: dict(n="Tereza Nováková", y="* 2018", st="fam", sex="F", f=[], note="Žijící – údaje jen základní."),
    2: dict(n="Michal Novák", y="* 1983", st="fam", f=[], note="Žijící – údaje jen základní. Podle matky dětí narozen v Jičíně."),
    3: dict(n="Irena Janoušková", y="* 1987", st="fam", f=[], note="Žijící – údaje jen základní. Provdaná Nováková, podle vlastních slov narozena v Praze."),
    4: dict(n="Josef Novák", y="* 1958", st="fam", f=[], note="Žijící – údaje jen základní. Místo narození nejisté – asi Jičín nebo okolí."),
    5: dict(n="Lenka Maryšková", y="* 1962", st="fam", f=[], note="Žijící – údaje jen základní. Provdaná Nováková, nyní Čermáková. Místo narození nejisté – asi Jičín nebo okolí."),
    6: dict(n="Zdeněk Janoušek", y="1940–2016", st="fam", f=["* 17. 5. 1940 Kostelní Lhota (?)", "† 23. 12. 2016"], note="Údaje od dcery Ireny. Místo narození nejisté – „asi Kostelní Lhota (u Poděbrad)“; pak žil v Praze. Místo úmrtí a hrobu: zatím neznámé."),
    7: dict(n="Dagmar Fagošová", y="* 1948", st="fam", f=[], note="Žijící – údaje jen základní. Podle dcery Ireny narozena ve Fiľakově (Slovensko), pak žila ve Velkém Oseku. Provdaná Janoušková."),
    8: dict(n="Miloslav Novák", y="?", st="fam", f=[], note="Od Ireny. „Asi od Jičína.“ Už nežije; roky zatím neznámé."),
    9: dict(n="Marie Komárková (?)", y="?", st="fam", f=[], note="Od Ireny. Provdaná Nováková; rodné příjmení Komárková nejisté („asi“). Už nežije. „Asi od Jičína.“"),
    10: dict(n="Vratislav Maryška", y="?", st="fam", f=[], note="Od Ireny. Už nežije; roky a místo zatím neznámé (Lenka asi z Jičínska)."),
    11: dict(n="Vlasta Najmanová (?)", y="?", st="fam", f=[], note="Od Ireny. Provdaná Maryšková; rodné příjmení Najmanová nejisté („asi“). Už nežije."),
    12: dict(n="Josef Janoušek", y="1912 – asi 1952", st="prob", f=["* 1. 3. 1912 Kostelní Lhota čp. 140", "† asi 1952"], note="Narození z řk. rejstříku narozených Kostelní Lhota 16 (sn. 25: „Janoušek Josef m. s. Františka a Alžběty K. L. č. 140“, 1. března 1912, matrika IV DK fol. 132) – samotná matrika narozených po 1891 není online, proto zatím jen pravděpodobné; Irena potvrdila, že je to otec Zdeňka. Rok úmrtí asi 1952 od vnučky Ireny. Děti Vlasta * 1939 a Zdeněk * 1940. Rodina byla podle Ireny evangelická."),
    24: dict(n="František Janoušek", y="1872–1953", st="doc", f=["* 5. 10. 1872 Naháč čp. 15 (fara Vranov, okr. Benešov), pokřtěn 6. 10. 1872", "čeledín v Kostelní Lhotě čp. 52 (1905)", "× 10. 10. 1905 Kostelní Lhota, Alžběta Sedláčková", "dělník v Kostelní Lhotě čp. 140 (1912–1937)", "1921 přestoupil do církve československé", "† 6. 6. 1953 Kostelní Lhota čp. 140"], r=["kostelni_lhota_snatek_frantisek_janousek_1905", "vranov_krest_frantisek_janousek_1872", "kostelni_lhota_snatek_alzbeta_janouskova_1937"], note="Narození z křestního zápisu ve Vranově 1872 (dům čp. 15; oddací zápis 1905 uvádí čp. 18), sňatek z oddacího zápisu 1905, přestup 1921 a úmrtí 1953 z poznámek na okraji křestního zápisu. Nemanželský syn Marie Janouškové z Naháče; otec v křestním zápisu neuveden. Otcem Josefa (* 1912) podle rejstříku narozených, otcem Alžběty (* 1915) podle jejího oddacího zápisu 1937."),
    25: dict(n="Alžběta Sedláčková", y="* 1885", st="doc", f=["* 27. 8. 1885 Kostelní Lhota čp. 91, pokřtěna 30. 8. 1885", "× 10. 10. 1905 Kostelní Lhota, František Janoušek", "1921 přestoupila do církve československé"], r=["kostelni_lhota_snatek_frantisek_janousek_1905", "kostelni_lhota_krest_alzbeta_sedlackova_1885", "kostelni_lhota_snatek_alzbeta_janouskova_1937"], note="Narození z křestního zápisu 1885, sňatek z oddacího zápisu 1905 (nezletilá, otec dal svolení). Přestup do čs. církve 2. 5. 1921 z razítka v křestní matrice. Sourozenci podle rejstříku: Jan 1874, Josef 1876, Marie 1878, Jan 1880, Karolina 1881, Anna 1883, Františka 1887."),
    48: dict(n="otec neuveden", y="?", st="unk", f=[], note="František Janoušek (* 1872) byl nemanželský syn Marie Janouškové; otec neuveden v oddacím zápisu 1905 ani v křestním zápisu 1872 (Vranov), bez pozdější poznámky o uznání otcovství. Rodinná pověst o císaři Františku Josefovi I. viz zajímavosti. Dříve psáno: křestní zápis v Naháči může mít víc (dodatečné uznání otcovství)."),
    49: dict(n="Marie Janoušková", y="* 1844", st="doc", f=["* 27. 3. 1844 Naháč čp. 12 (fara Vranov), pokřtěna týž den", "1872 svobodná matka syna Františka, Naháč"], r=["kostelni_lhota_snatek_frantisek_janousek_1905", "vranov_krest_frantisek_janousek_1872", "vranov_krest_marie_janouskova_1844"], note="Matka Františka Janouška; dcera Jana Janouška, domkáře z Naháče (1844 čp. 12, 1905 uváděno čp. 18), a Barbory roz. Flamichové (?) z Kocerad (?). Ztotožnění: v rejstříku Vranova 1844–1860 je to jediná Marie z Naháče s rodiči Janem a Barborou; ostatní Marie Janouškové jsou z Údolnice (otec František)."),
    50: dict(n="František Sedláček", y="?", st="doc", f=["* asi 1843/1844 (podle věku při sňatku)", "voják c. k. pěšího pluku č. 36 (1873)", "× 10. 2. 1873 Kostelní Lhota, Kateřina Žďárová", "zedník a domkář v Kostelní Lhotě čp. 91 (1873–1905)"], r=["kostelni_lhota_snatek_frantisek_janousek_1905", "kostelni_lhota_krest_alzbeta_sedlackova_1885", "kostelni_lhota_snatek_frantisek_sedlacek_1873"], note="Otec Alžběty; 1905 dal nezletilé dceři svolení ke sňatku a podepsal se."),
    51: dict(n="Kateřina Žďárová", y="? – před 1905", st="doc", f=["z Kostelní Lhoty čp. 72", "* asi 1852 (podle věku při sňatku)", "× 10. 2. 1873 Kostelní Lhota, František Sedláček", "† před 10. 10. 1905"], r=["kostelni_lhota_snatek_frantisek_janousek_1905", "kostelni_lhota_krest_alzbeta_sedlackova_1885", "kostelni_lhota_snatek_frantisek_sedlacek_1873"], note="Matka Alžběty; dcera Jana Žďáry, domkáře v Kostelní Lhotě čp. 72, a Anny roz. Marečkové ze Škrámníku (příjmení potvrzeno křestním zápisem dcery 1885)."),
    100: dict(n="Václav Sedláček", y="?", st="doc", f=["domkář v Kostelní Lhotě čp. 91"], r=["kostelni_lhota_krest_alzbeta_sedlackova_1885", "kostelni_lhota_snatek_frantisek_sedlacek_1873"], note="Otec Františka Sedláčka; z křestního zápisu vnučky Alžběty 1885."),
    101: dict(n="Marie Voknerová (?)", y="?", st="doc", f=["z Hořátve čp. 15"], r=["kostelni_lhota_krest_alzbeta_sedlackova_1885", "kostelni_lhota_snatek_frantisek_sedlacek_1873"], note="Manželka Václava Sedláčka; rodné příjmení čteno nejistě („Voknerovy“?)."),
    102: dict(n="Jan Žďára", y="?", st="doc", f=["domkář v Kostelní Lhotě čp. 72"], r=["kostelni_lhota_krest_alzbeta_sedlackova_1885", "kostelni_lhota_snatek_frantisek_sedlacek_1873"], note="Otec Kateřiny Sedláčkové; z křestního zápisu vnučky Alžběty 1885."),
    103: dict(n="Anna Marečková", y="?", st="doc", f=["ze Škrámníku čp. 10 (hejtmanství Český Brod)", "dcera kováře Josefa Marečka ze Škrámníku († před 1873)"], r=["kostelni_lhota_krest_alzbeta_sedlackova_1885", "kostelni_lhota_snatek_frantisek_sedlacek_1873"], note="Manželka Jana Žďáry; z křestního zápisu vnučky Alžběty 1885."),
    98: dict(n="Jan Janoušek", y="* asi 1815", st="doc", f=["* asi 1815 (28 let při sňatku)", "× 14. 11. 1843 Chocerady, Barbora Flamichová", "domkář v Naháči čp. 12 (1844), čp. 18 (1905)"], r=["kostelni_lhota_snatek_frantisek_janousek_1905", "vranov_krest_frantisek_janousek_1872", "vranov_krest_marie_janouskova_1844", "chocerady_snatek_jan_janousek_1843"], note="Děd Františka Janouška z matčiny strany; z oddacího zápisu vnuka 1905."),
    196: dict(n="Josef Janoušek", y="?", st="doc", f=["domkář v Naháči čp. 18 (1843), panství Komorní Hrádek"], r=["vranov_krest_marie_janouskova_1844", "chocerady_snatek_jan_janousek_1843"], note="Otec Jana Janouška; z křestního zápisu vnučky Marie 1844."),
    197: dict(n="Anna Kopatová (?)", y="?", st="doc", f=[], r=["vranov_krest_marie_janouskova_1844", "chocerady_snatek_jan_janousek_1843"], note="Manželka Josefa Janouška; příjmení a původ čteny nejistě (křest vnučky Marie 1844)."),
    198: dict(n="Jan Flamich", y="?", st="doc", f=["mistr (řemeslo nečteno) v Chocerad (Kocerady) čp. 39"], r=["vranov_krest_marie_janouskova_1844", "chocerady_snatek_jan_janousek_1843"], note="Otec Barbory; z oddacího zápisu dcery 1843 (Chocerady) a křtu vnučky Marie 1844."),
    199: dict(n="Anna Kšínková (?)", y="?", st="doc", f=["z Komorního Hrádku čp. 13"], r=["chocerady_snatek_jan_janousek_1843"], note="Manželka Jana Flamicha; rodné příjmení čteno nejistě (oddací zápis dcery 1843). Křest syna Jana 28. 8. 1814 Chocerady čp. 39 (Chocerady 04, sn. 3) ji uvádí jako dceru Antonína Kšínky (?) z Hrádku – stopa, zápis zatím nezapsán."),
    99: dict(n="Barbora Flamichová", y="* asi 1815", st="doc", f=["* asi 1815 Chocerady čp. 39 (28 let při sňatku)", "× 14. 11. 1843 Chocerady, Jan Janoušek"], r=["kostelni_lhota_snatek_frantisek_janousek_1905", "vranov_krest_frantisek_janousek_1872", "vranov_krest_marie_janouskova_1844", "chocerady_snatek_jan_janousek_1843"], note="Manželka Jana Janouška; dcera Jana Flamicha z Chocerad (dříve Kocerady) čp. 39 a Anny roz. Kšínkové (?) z Komorního Hrádku. Příjmení Flamichová doloženo oddacím zápisem 1843."),
    13: dict(n="Zita Kadeřábková", y="asi 1914–1945", st="fam", f=["* asi 1914 Kostelní Lhota", "† asi 1945"], note="Od vnučky Ireny; roky odhadem („asi“). Provdaná Janoušková."),
    14: dict(n="Rudolf Fagoš", y="1910 – asi 1982", st="doc", f=["* 28. 1. 1910 Lutonina, pokřtěn týž den (farnost Jasenná)", "1. × 7. 12. 1931 Vizovice, Marie Zachová (?)", "pracoval v továrně (předák?), bydlel ve Velkém Oseku", "2. × 22. 5. 1948 Kolín, Miroslava Karbanová (civilní sňatek; ženich rozvedený)", "† asi 1982"], r=["kolin_snatek_rudolf_fagos_1948", "jasenna_krest_rudolf_fagos_1910"], note="Narození doloženo křestním zápisem (Jasenná 1910) i oddacím zápisem 1948. První sňatek 1931 z poznámky v křestní matrice, příjmení nevěsty čteno nejistě. Úmrtí asi 1982 jen od vnučky Ireny. První manželství rozloučeno krajským soudem v Praze 4/1948. Dcera Dagmar * 1948 Fiľakovo (Slovensko)."),
    15: dict(n="Miroslava Karbanová", y="1926–2009", st="doc", f=["* 19. 3. 1926 Velký Osek", "úřednice", "× 22. 5. 1948 Kolín, Rudolf Fagoš (civilní sňatek)", "† 2009"], r=["kolin_snatek_rudolf_fagos_1948"], note="Narození a rodiče doloženy oddacím zápisem 1948 (ne křtem). Úmrtí 2009 od vnučky Ireny."),
    28: dict(n="Josef Fagoš", y="1866 – před 1948", st="doc", f=["* 25. 2. 1866 Jarcová čp. 9", "polír tesařský v Jarcové (1895)", "× 22. 10. 1895 Jasenná, Terezie Křížková", "tesař v Lutonině (1910)", "† před 22. 5. 1948"], r=["jarcova_krest_josef_fagos_1866", "jasenna_snatek_josef_fagos_1895", "jasenna_krest_rudolf_fagos_1910", "kolin_snatek_rudolf_fagos_1948"], note="Otec Rudolfa. Pocházel z Jarcové u Valašského Meziříčí (rodný list vydala fara ve Val. Meziříčí), za ženou se přestěhoval do Lutoniny. Ohlášky i ve Vizovicích – tam možná pracoval. V křestním zápisu syna je datum sňatku psáno 12. 10., oddací matrika má 22. 10. 1895."),
    29: dict(n="Terezie Křížková", y="1871 – před 1948", st="doc", f=["* 6. 12. 1871 Lutonina", "× 22. 10. 1895 Jasenná, Josef Fagoš", "† před 22. 5. 1948"], r=["jasenna_snatek_josef_fagos_1895", "jasenna_krest_rudolf_fagos_1910", "kolin_snatek_rudolf_fagos_1948"], note="Matka Rudolfa Fagoše; z Lutoniny čp. 54. Při sňatku nezletilá (23 let), otec dal svolení. Matka jí zemřela před rokem 1895."),
    30: dict(n="Jan Karban", y="?", st="doc", f=["krejčí ve Velkém Oseku čp. 272 (1948)"], r=["kolin_snatek_rudolf_fagos_1948"], note="Otec Miroslavy; jména rodičů potvrdila i Irena (Jan a Anna Karbanovi)."),
    31: dict(n="Anna Viklarinová (?)", y="?", st="doc", f=["Velký Osek čp. 272 (1948)"], r=["kolin_snatek_rudolf_fagos_1948"], note="Matka Miroslavy; rodné příjmení v oddacím zápisu 1948 „Anna r. Viklarinová“ – čtení nejisté (háček nad koncem slova, snad Viklařinová?). Ověřit v oddacím zápisu rodičů."),
    56: dict(n="Martin Fagoš", y="asi 1815 – před 1895", st="doc", f=["* asi 1815 (Jarcová?)", "× 7. 3. 1848 Juřinka, Anna Kubejová", "domkař v Jarcové čp. 9", "† před 22. 10. 1895"], r=["jurinka_snatek_martin_fagos_1848", "jarcova_krest_josef_fagos_1866", "jasenna_snatek_josef_fagos_1895", "jasenna_krest_rudolf_fagos_1910"], note="Otec Josefa Fagoše; syn Jana (?) Fagoše, domkaře v Jarcové. Při synově sňatku 1895 už nežil."),
    57: dict(n="Anna Kubejová", y="asi 1823 – ?", st="doc", f=["* asi 1823 Juřinka (?)", "× 7. 3. 1848 Juřinka, Martin Fagoš"], r=["jurinka_snatek_martin_fagos_1848", "jarcova_krest_josef_fagos_1866", "jasenna_snatek_josef_fagos_1895", "jasenna_krest_rudolf_fagos_1910"], note="Matka Josefa Fagoše; dcera Jiřího Kubeje, domkaře na Juřince."),
    58: dict(n="Jan Křížek", y="?", st="doc", f=["čtvrtník v Lutonině (1895)", "domkař v Lutonině (1910)"], r=["jasenna_snatek_josef_fagos_1895", "jasenna_krest_rudolf_fagos_1910"], note="Otec Terezie Fagošové; 1895 dal nezletilé dceři svolení ke sňatku."),
    59: dict(n="Terezie Koldová", y="? – před 1895", st="doc", f=["z Lutoniny", "† před 22. 10. 1895"], r=["jasenna_snatek_josef_fagos_1895", "jasenna_krest_rudolf_fagos_1910"], note="Matka Terezie Fagošové; dcera Pavla Koldy, rolníka v Lutonině. Při dceřině sňatku 1895 už nežila."),
    112: dict(n="Jan Fagoš", y="1784 – před 1848", st="doc", f=["* 23. 6. 1784 Jarcová čp. 8", "× 25. 2. 1811 Jarcová, Marianna Juříčková (?)", "domkař v Jarcové", "† před 7. 3. 1848"], r=["jarcova_krest_jan_fagos_1784", "jarcova_snatek_jan_fagos_1811", "jurinka_snatek_martin_fagos_1848", "jarcova_krest_josef_fagos_1866"], note="Otec Martina Fagoše; z křestního zápisu vnuka Josefa 1866 (německy „Johann Fagosch“)."),
    113: dict(n="Marianna Juříčková (?)", y="asi 1785 – ?", st="doc", f=["* asi 1785 (Jarcová?)", "× 25. 2. 1811 Jarcová, Jan Fagoš"], r=["jarcova_snatek_jan_fagos_1811", "jurinka_snatek_martin_fagos_1848", "jarcova_krest_josef_fagos_1866"], note="Matka Martina Fagoše; v oddacím zápisu syna 1848 „Mariana nach + Joseph Juřiček … in Jarcowa“ (příjmení čteno nejistě)."),
    224: dict(n="Martin Fagoš", y="1759 – ?", st="doc", f=["* 6. 12. 1759 Jarcová (křest; ztotožnění pravděpodobné)", "× 7. 11. 1780 Jarcová, Marina Juříčková", "podruh (1784), zahradník (Gärtler, 1787–1789) v Jarcové čp. 8"], r=["jarcova_krest_martin_fagos_1759", "jarcova_snatek_martin_fagos_1780", "jarcova_krest_jan_fagos_1784", "jarcova_snatek_jan_fagos_1811"], note="Syn † Jiřího Fagoše, chalupníka v Jarcové. Děti v Jarcové čp. 8: Jan * 23. 6. 1784, Marina * 14. 1. 1787, Rosina * 25. 1. 1789 (N VM I 5, sn. 405, 409, 411)."),
    225: dict(n="Marina Juříčková", y="?", st="doc", f=["× 7. 11. 1780 Jarcová, Martin Fagoš"], r=["jarcova_snatek_martin_fagos_1780", "jarcova_krest_jan_fagos_1784"], note="Dcera † Jiřího Juříčka, podruha v Jarcové. V křtech dětí 1787 a 1789 jsem dřív četla rodné příjmení jako „Ledrnová (?)“ – oddací zápis 1780 má jasně Juříčková, tomu věřím víc. Pozor: syn Jan si 1811 vzal také Juříčkovou (Mariannu) – možná příbuznou. Kandidát na její křest: 21. 3. 1758 Marina, dcera Jiřího Juřenky (?) a Alžběty z Jarcové (VM I 4, sn. 258) – neověřeno."),
    448: dict(n="Jiří Fagoš", y="? – před 1780", st="doc", f=["chalupník (casarius) v Jarcové", "† před 7. 11. 1780"], r=["jarcova_snatek_martin_fagos_1780", "jarcova_krest_martin_fagos_1759"], note="Otec Martina Fagoše; z oddacího zápisu syna 1780 (latinsky „Georgius Fagosch“). Nejspíš týž Jiří Fagoš z Jarcové, kterému se s manželkou Kateřinou (Catharina) 6. 3. 1757 narodila dvojčata Josef a Rosina (VM I 4, sn. 253; kmotři Martin Šimčík, mlynář pod Jarcovou, a Rosina). Martinův křest 6. 12. 1759 (VM I 4, sn. 266) uvádí rodiče Jiří Fagoš a Kateřina z Jarcové, se stejnými kmotry (Šimčíkovi)."),
    449: dict(n="Kateřina", y="? – ?", st="prob", f=["manželka Jiřího Fagoše v Jarcové; děti dvojčata Josef a Rosina * 6. 3. 1757, Martin * 6. 12. 1759"], r=["jarcova_krest_martin_fagos_1759"], note="Rodné příjmení neznámé (křestní zápisy ho neuvádějí). Matkou Martina Fagoše oddaného 1780 je pravděpodobně – stejné jméno otce, obec a kmotři."),
    450: dict(n="Jiří Juříček", y="? – před 1780", st="doc", f=["podruh (inquilinus) v Jarcové", "† před 7. 11. 1780"], r=["jarcova_snatek_martin_fagos_1780"], note="Otec Mariny Juříčkové; z oddacího zápisu dcery 1780."),
    226: dict(n="Martin Juříček (?)", y="?", st="doc", f=["tesař (?) v Jarcové (1811)"], r=["jarcova_snatek_jan_fagos_1811", "jurinka_snatek_martin_fagos_1848"], note="Otec Marianny Fagošové. Oddací zápis dcery 1811 ho uvádí jako Martina Juříčka (tesaře?), oddací zápis vnuka 1848 jako Josefa Juříčka – současný zápis 1811 má větší váhu."),
    115: dict(n="Anna Javorková (?)", y="?", st="doc", f=["z Juřinky"], r=["jurinka_snatek_martin_fagos_1848", "jarcova_krest_josef_fagos_1866"], note="Manželka Jiřího Kubeje, matka Anny Fagošové; v oddacím zápisu dcery 1848 „Anna nach + Johann Jaworek, Häusler in Juřinka“ (příjmení čteno nejistě)."),
    230: dict(n="Jan Javorek (?)", y="? – před 1848", st="doc", f=["domkař v Juřince", "† před 7. 3. 1848"], r=["jurinka_snatek_martin_fagos_1848"], note="Otec Anny Kubejové st.; z oddacího zápisu vnučky Anny 1848."),
    114: dict(n="Jiří Kubej", y="? – před 1848", st="doc", f=["domkař na Juřince", "† před 7. 3. 1848"], r=["jurinka_snatek_martin_fagos_1848", "jarcova_krest_josef_fagos_1866", "jasenna_snatek_josef_fagos_1895"], note="Otec Anny Fagošové; z oddacího zápisu vnuka Josefa 1895."),
    118: dict(n="Pavel Kolda", y="?", st="doc", f=["rolník v Lutonině"], r=["jasenna_krest_rudolf_fagos_1910"], note="Otec Terezie Křížkové; z křestního zápisu pravnuka Rudolfa 1910."),
}

# Rody = osm větví podle pradědečků a prababiček (čísla 8–15). Doplňte, jakmile je znáte:
# 8: ("Novákové", "Jedna věta, kdo to byli a odkud – ukáže se na webu u rodu."),
LINES = {
    8: ("Novákové", "Rod otce dětí, podle rodiny z okolí Jičína."),
    9: ("Komárkovi", "Rod Marie Novákové (rodné příjmení zatím nejisté), podle rodiny z okolí Jičína."),
    10: ("Maryškové", "Rod Lenky, babičky dětí, zřejmě z Jičínska."),
    11: ("Najmanovi", "Rod Vlasty Maryškové (rodné příjmení zatím nejisté)."),
    12: ("Janouškové", "Rod dědečka Zdeňka z Kostelní Lhoty u Poděbrad."),
    13: ("Kadeřábkovi", "Rod Zity Janouškové, také z Kostelní Lhoty."),
    14: ("Fagošové", "Rod babičky Dagmar; pradědeček Rudolf pocházel z Lutoniny u Vizovic na Moravě, Dagmar se narodila ve Fiľakově na Slovensku."),
    15: ("Karbanovi", "Rod Miroslavy Fagošové z Velkého Oseku u Kolína."),
}

# Příbuzní mimo přímou linii (sourozenci, strýcové…): k = číslo předka, ke kterému patří.
# dict(k=16, n="Josef Novák (1865–1920)", t="Bratr Jana. Kovář v …", r=["klic_zapisu"])
SIDE = [
    dict(k=1, n="David Novák (* 2022)", t="Bratr Terezy. Žijící – údaje jen základní."),
    dict(k=12, n="Alžběta Zita Janoušková (* 1915)", t="Sestra Josefa. * 25. 1. 1915 Kostelní Lhota čp. 140 (rejstřík narozených), tovární dělnice, × 15. 8. 1937 Kostelní Lhota (čs. církev) Josef Čmugr z Nymburka.", r=["kostelni_lhota_snatek_alzbeta_janouskova_1937"]),
]

# Rozpory a otevřené otázky (na web do „Co hledáme“) jako dvojice (otázka, odpověď). Odpověď začněte
# „Vyřešeno: …“ (na webu se skryje), „Hypotéza: …“ nebo „Otevřené: …“. Jde na web – nic citlivého.
# ("Kdy se narodil Jan Novák?", "Otevřené: rodina říká 1850, v Holicích 1848–1852 nenalezen.")
ISSUES = [
]

# Hypotézy o původu rodu nad rámec doložené linie (zobrazí se na stránce rodu):
# dict(rod=8, nadpis="Hypotéza: Novákové z Lhoty", text="…", polozky=[("Jan Novák", "kmotr 1681…")], zaznamy=["klic"])
HYPOTEZY = [
]

# Předek v rodokmenu vícekrát (příbuzní rodiče): {alias: hlavní číslo}, např. {350: 140}
SAME = {}
