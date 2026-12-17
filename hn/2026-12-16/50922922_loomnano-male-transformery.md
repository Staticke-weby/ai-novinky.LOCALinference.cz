# 50922922
**LoomNano: tři malé transformery, které lze trénovat od nuly**

Hacker News · kfrancesco1 · 16. prosince 2026, 18:40 · 91 bodů / 10 komentářů · [diskuse](https://news.ycombinator.com/item?id=50922922)

LoomNano je open-source sada tří malých transformerů s architekturou Llama, které jejich autor trénoval od nuly zcela lokálně na jedné RTX 3060 Ti. Nejmenší model má jen 98 112 parametrů a zvládne třídit osm číslic nebo sčítat a odčítat dvě čtyřciferná čísla — a běží offline přímo v prohlížeči bez připojení k internetu. Zbylé dva, LoomNano-1M a LoomNano-10M, se učí předpovídat text ze Sherlocka Holmese znak po znaku.

Projekt je podle autora hlavně vzdělávací a „skleněná krabice“: první deset povídek ze sbírky Dobrodružství Sherlocka Holmese šlo do tréninku, jedenáctá pomohla vybrat checkpoint a dvanáctá, „The Copper Beeches“, zůstala vyhrazená na testování. Trénink 1M modelu trval zhruba 44 sekund, desetimilionový zabral pod tři minuty. Menší model zvládl 114 597 z 114 597 testovacích promptů včetně toho, kdy přestat generovat. Při tréninku na stejných dávkách se ale transformer nechává předhonit — na odložené Holmesově povídce o kousek zvítězil GRU srovnatelné velikosti (1,585 proti 1,628 BPC).

Diskuse na Hacker News se ale rozeběhla hlavně kolem smyslu celého projektu. Uživatel lp92 se zeptal, proč na třídění čísel potřebujeme model, když se dá napsat několik řádků kódu. Dostalo se mu jasné odpovědi: jde o vzdělávací model a nikdo netvrdí, že by člověk měl třídit osm číslic pomocí jazykového modelu. Jiný komentující dodal, že pointa je zábava — a zajímalo by ho, jestli by se stejný kód na třídění čísel mohl začít učit předpovídat anglický text, kdyby dostal dost příkladů.

Největší výtku autorovi napsal uživatel dofm: když chce, aby lidé s projektem komunikovali, musí se s nimi nejdřív začít bavit jako s lidmi, a prvním krokem je pečlivěji napsaný README. Ostatní reakce byly spíš zvědavé, než kritické. Uživatel JimmyBuckets se zajímal o koordinaci více agentů — jestli by se z malých modelů dalo složit něco jako mravenčí kolonie — a jiný diskutující přisvědčil myšlence, že samotné LLM na skutečnou AGI zřejmě nesáhnou.

Vedle hlavního repozitáře zaujal komentujícího jménem staub autorův další projekt s názvem consensus-interact. Kdo si chce LoomNano vyzkoušet, stačí stáhnout ZIP (42 MB), otevřít index.html a zadat řetězec 40138491 — na výstupu by mělo být setříděné 01134489.
