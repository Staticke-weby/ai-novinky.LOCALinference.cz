# 51120884
**Jak fungují LLM: vizuální a intuitivní průvodce od Jonathana Huanga**

Hacker News · jonathanhuang · 30. prosinec 2026, 17:38 · 874 bodů / 189 komentářů · [diskuse](https://news.ycombinator.com/item?id=51120884)

Jonathan Huang publikoval interaktivní průvodce, který krok za krokem vysvětluje, jak velké jazykové modely předpovídají další token. Začíná jednoduchým bigramovým modelem — tabulkou, kde řádek udává pravděpodobnosti dalšího slova — a ilustruje jej na větě „The capital of France is" s dvanácti tokeny ve slovníku. Ukazuje, že takový model pořád dává u „is" 50 % Paříži bez ohledu na to, jestli je řeč o Francii nebo Německu, a že rozšiřování kontextu vede k exponenciálnímu růstu tabulky (při pěti slovech už 20 736 řádků).

Průvodce pak přechází k transformerům a předvádí, jak se z tokenů stávají čísla: tokenizace na ID, embeddingy jako body ve vícerozměrném prostoru, vrstvy s attention a MLP, reziduální proud, rotační poziční embeddingy (RoPE), kauzální maskování a softmax. Všechno je provázené animovanými maticemi a kódem, který běží vedle výkladu. Závěr patří výpočtu pravděpodobnosti dalšího tokenu a ukázce generování v reálném čase.

Diskuse se ale sehrála hlavně kolem formy. Uživatel NullHypothesist napsal, že je to „krásně sestavené" a přeje si, aby takto vypadaly učebnice matematiky, které měl ve škole. Proti tomu se ozval barrenko: učebnice mají být suché, s hromadou cvičení a řešení, a obrázek ať si člověk složí v hlavě sám. z3c0 ocenil moment, kdy při scrollování kód řádek po řádku běží a matice se vedle něj mění — to mu prý vyrazilo „wow". priorartfilms dodal, že poslední generace modelů takové explainery umí samy vygenerovat na přání: stačí prý napsat „vygeneruj mi dynamickou webovou stránku, která tohle téma vizuálně vysvětlí".

Jako inspiraci pro ještě přístupnější formát přidal nhatcher odkaz na spreadsheets-are-all-you-need.ai, kde se tytéž principy dají projít v tabulkovém procesoru. jbaber to považuje za „mimořádně dobrý pedagogický nápad", protože Excel je to nejtechničtější, co je člověk mimo obor ochotný použít — a když se do něj koncept přeloží, dá se vysvětlit komukoli.

Největší jádro kritiky se nevěnovalo obsahu, ale čitelnosti: text mimo aktuální odstavec je světle šedý na bílém. jacquesm to nazval „absolutně strašnou stránkou" a mcswell popsal, že musí kurzorem vjíždět do každého odstavce, aby ho vůbec přečetl. steveklabnik bránil autorský záměr — šedý je jen to, co není momentálně v ohnisku, a diagramy se mění podle odstavce, takže text a obrázek zůstávají v synchronu. animal_spirits by uvítal možnost tlumení vypnout, uhohherewegoaga hlásí na mobilu rozbité animace překrývající text a Wool2662 to samé na Android Firefoxu.

Připomínky k obsahu byly jen dvě. andretti1977 se zastavil u vrstvy transformerů a ptal se, jak se volí velikost embeddingu a jak se počítá vztah mezi dimenzemi; skydhash odpověděl, že dimenze odpovídá tomu, kolik druhů vztahů chce člověk modelovat, vztahy se vyladí trénováním z náhodných hodnot a jde o „obrovské množství jednoduché matematiky". liuliu pak poznamenal, že rada opakovat instrukci na konci promptu už podle něj neplatí v době reasoning modelů, protože jejich uvažovací tokeny fungují jako globální záchytný bod; Trasmatta dodal, že spousta lidí se k modelům pořád chová jako v roce 2023 a z „prompt engineeringu" se stala pověrčivost.

Vedle toho se ve vlákně rozeběhla i stará debata o Čínském pokoji: MattCruikshank se ptal, jestli silná AI není jen slabá AI s většími modely a víc trénováním. steveklabnik to zkratkovitě zařadil pod „bitter lesson" a několik dalších účastníků napsalo, že celému myšlenkovému experimentu nikdy nerozumělo.

Kdo to čte, odnese si hlavně to, že o jazykových modelech jde mluvit bez rovnic — a že od tabulky pravděpodobností k attention vede krátká cesta.
