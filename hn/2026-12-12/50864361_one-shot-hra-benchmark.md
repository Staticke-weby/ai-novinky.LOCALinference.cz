# 50864361
**Patnáct minut a jeden prompt: autor navrhuje měřit modely tvorbou her**

Hacker News · armcat · 12. prosince 2026, 11:19 · 35 bodů / 23 komentářů · [diskuse](https://news.ycombinator.com/item?id=50864361)

Když vyšla Astra 6.3, autor se rozhodl ji vyzkoušet na něčem, co má rád: na 2D pixel-art hře. Zadal jediný prompt, žádné doplňující dotazy, a za 15 minut s vysokým reasoning úsilím vznikla hratelná hra Wickfall — bez dalších dovedností, bez závislostí, bez předpřipravených a bez generovaných assetů. Vše včetně grafiky a zvuků je čistě procedurální. Inspirací mu byl Emberwick od Shikhara, který vznikl s Fable 5.2, fal MCP a jedním dnem práce.

Z toho odvodil navrhovaná pravidla benchmarku: omezený rozpočet času (například 15 minut), výhradně procedurální obsah, tedy žádný imagegen ani hotové assety, jediný prompt bez follow-upů, žádné externí knihovny a žádné skills či MCP kromě nástrojů, které model potřebuje k testování hry — ty lze držet pevně a dopředu specifikovat. Nakonec má existovat jednoduchá evaluační metrika, třeba „jak daleko je výsledek od hry na úrovni velkého studia“. Autor to považuje za cestu, jak se vyhnout benchmaxxingu, a dodává, že procedurální generování médií ušlo za posledních šest měsíců dlouhou cestu.

Ne všichni jsou nadšení. Uživatel deemen8 napsal, že nečeká, že by test mapoval nějaký skutečný pracovní postup lidí, kteří model používají produktivně: „Je to hra, ale nemá co říct ani přinést světu. Nezajímá mě, že model umí one-shotnout klon bezva hry. Zajímá mě, že je to užitečný a sladěný spolupracovník.“ flohofwoe to vidí podobně a přirovnává výsledek k „kouzelnickému triku“: podle něj test hlavně ukazuje, jaké hry skončily v trénovacích datech, a připomíná, že 2D arkádovku one-shotly bez potíží už starší verze Opusu, jen s jinak vypadající grafikou. Obtížné podle něj začíná až s posouváním stylu mimo mainstreamový mix — a hlavně u organického 3D, kde je „velký sráz“.

Odpůrci benchmarku ale nejsou jednotní a část vlákna ho brání. ndriscoll píše, že modely používá na malé vzdělávací hry pro děti a že umělecká hodnota ho nezajímá. WithinReason rýpe do věčné kritiky benchmarků: „Nic nepřekoná SVG pelikána jako benchmark skutečného pracovního postupu.“ A sebazooka tvrdí, že podobný test už postavil pro šest typů her v projektu arcay.ai, akorát s maximálním reasoningem a v nativním CLI každého modelu — s tím, že Opus 5.5 zatím vede s devíti hodinami zaznamenaného času hraní.

Když se objevila námitka, že 2D plošinovky jsou mechanicky triviální, krapp oponoval, že udělat plošinovku zábavnou a s fyzikou laděnou na míru hře je obtížné: „Mario vypadá snadno, ale je to mistrovská lekce affordance a progrese.“ Podle něj jsme se posunuli za hranici, kdy AI zvládá základní mechaniky, ale „naprosto selhává v designu, a nevím, proč to nikdo nebere jako platnou metriku úspěchu“. deadbabe pak přišel s vlastní tezí: hry nemá smysl generovat napřímo, ale nechat AI postavit ekosystém nástrojů a knobů, kterými se hra deterministicky sestaví — tam se pak dá vložit lidský vkus. Praktické výhrady měl i andai: líbila se mu procedurální grafika, ale vadilo, že hra má jen jednu úroveň a zvuk při sbírání předmětů zní jako příchozí SMS. Autor odpověděl, že šlo o patnáct minut bez jakéhokoli polishování, a dodal: „Přejít z nuly na tohle za 15 minut je šílené.“

Zajímavé je, že nejtvrdší spor není o to, jestli je hra dobrá, ale co vlastně benchmark měří — jestli schopnost modelu, nebo jen složení trénovacích dat.

---

[Zpět na index dne](00-index.md)
