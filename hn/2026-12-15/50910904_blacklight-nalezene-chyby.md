# 50910904
**Blacklight odhalil datové anomálie v článku, ústav přiznal chyby**

Hacker News · nradov · 15. prosinec 2026, 22:21 · 85 bodů / 24 komentářů · [diskuse](https://news.ycombinator.com/item?id=50910904)

David Baker z Institutu pro design proteinů Washingtonské univerzity 12. prosince 2026 přiznal, že má „vážné obavy" z datových abnormalit v jednom z jejich článků. Jde o elektronovou mikroskopii velikostních distribucí částic a data konfokální fluorescenční intenzity. Vedení ústavu uvedlo, že případ důkladně vyšetřuje a po dokončení vyšetřování vydá podrobnou zprávu o tom, jak k chybám došlo.

O dva dny později ústav upřesnil, že zkoumá, jak se do publikace dostaly hodnoty vygenerované v knihovně NumPy. Pro obrázek 2D byly ručně přeměřeny velikostní distribuce jednotlivých designů nanočástic ze 67 mikrografů a anotované snímky byly zveřejněny k nezávislému ověření a analýze. Zvláštní vyšetřování fluorescenčních dat běží podle ústavu v laboratoři spolupracovníků. Baker ve svém prohlášení poděkoval projektu Blacklight za odhalení problémů a omluvil se čtenářům i časopisu.

Diskuse na Hacker News začala shrnutím, které má sílu celého tématu. Uživatel bayarearefugee napsal, že „unavilo" už AI, která našla nový významný matematický důkaz, a že teď přišlo „AI našla špatná nebo zfalšovaná data ve výzkumném článku". Na to PessimalDecimal odpověděl jedinou větou: „Můžeme jen doufat!" A oceňování přístupu přišlo hned vzápětí — jsw97 poznamenal, že takhle mají reagovat zodpovědní výzkumníci, a že by to rád viděl u všech, které Blacklight vytáhl na světlo. arthur5005 odhadl, že odpověď bude jako vždy v lidské omylnosti.

Většina komentujících si to technicky přebrala sama. Uživatel avs733, který viděl spoustu analytického kódu, sází na to, že šlo o neúmyslnou chybu nebo přepis při vývoji: skript volá datový soubor pokaždé, ale jednou se stalo, že se omylem přepsal, nebo zapomněl přeznačit soubor z testovacího na reálný. V laboratořích podle něj panuje mnohem menší kultura oddělení „produkčních" dat a unavení a přetížení studenti časem udělají chybu. buildbot přidal konkrétní scénář: skript na tvorbu grafu měl testovací režim, který fungoval ještě předtím, než byla data hotová, a někdo potom přidal přepínač —real-data, ale ručním parsováním argumentů nebo přes globální objekt matplotlib se obě sady dat překryly.

Objevil se i kontext. Uživatel exmadscientist napsal, že Bakerova skupina má zvlášť špatnou pověst v tom, jak zachází se studenty, i když nikdy neslyšel o skutečném pochybení. remywang si posteskl, že ten člověk má „50+ postdoktorandů a 50+ studentů", a Metacelsus odpověděl, že si vsadí, že minimálně jeden z nich právě strávil 48 hodin v kuse anotováním snímků. peterabbitcook pak zavedl řeč na ekonomy, kteří si navzájem kontrolují práci: stačí sdílet surová data a notebook v Jupyteru, bonus za verzovací systém, mínus za excelovské tabulky. Problém podle něj je, že spousta článků publikuje tvrzení „X" bez surových dat. zeroCalories to obrátil: „V podstatě těm akademikům říkáte, ať se vzdají svého příkopu."

Nakonec nbulka dodal odkaz na data o článcích, kde se objevila data generovaná generátorem náhodných čísel, a přidal hádanku pro spisovatele: všechny ty výsledky prý snad budou skutečné statistiky GUE, a ne falešná náhodná data. „Je tady borgesovská povídka pro nějakého začínajícího autora."

Z celé diskuse zůstává hlavní dojem ten, který popsal jsw97: zatímco u některých případů z Blacklightu lidé čekají na jasné vysvětlení, tady se dostalo přiznání, omluvy i hned zveřejněných náhradních dat.
