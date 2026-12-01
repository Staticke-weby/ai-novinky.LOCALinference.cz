# 50701110
**Software, který si sám čte signály a opravuje se. Lidé jsou prý jen „masoví proxy“**

Hacker News · tmach32 · 30. listopadu 2026, 16:33 · 82 bodů / 87 komentářů · [diskuse](https://news.ycombinator.com/item?id=50701110)

Agentní nástroje dnes napíšou většinu kódu, nasadí aplikaci a zapojí její observabilitu dřív, než vychladne káva, jenže signály z produkce se k nim vracejí jen ručně přes člověka. Autor textu Boris Tane tomu říká meat proxy: člověk přenáší data z dashboardu do agenta, ačkoliv by spolu oba stroje mohly mluvit přímo. Jeho vizí je aplikace, která si sama čte logy, metriky a tickety, rozhodne, co změnit, změnu nasadí a ověří výsledek.

Podle článku konektory a MCP tenhle přenos jen zrychlují, dokud rozhodnutí zůstává na člověku, a podobně automatizace typu „při každém alertu z Honeycomb vyšetři příčinu“ vidí jen to, na co už někdo předem napsal alert. Software proto přirovnává k neuronové síti, kde agenti zvládli dopředný průchod a chybí zpětná propagace, a rolí lidí se má stát definování fitness funkcí – přesné zadání toho, co znamená „lepší“ pro inženýry, produkt, design i podporu.

Největší spor vyvolalo slovo „nevyhnutelné“ v titulku. Uživatel humblefly namítá, že nevyhnutelná je jen smrt, všechno ostatní je naše volba a otázka zní, zda to máme dovolit. MattDamonSpace odpovídá, že „necháme je to postavit“ zní povýšeně, když svět stejně neuhlídáte, a Nevermark dodává, že stejně jako evoluce je to prakticky statistická jistota, protože návrh je o řády rychlejší než mutace.

Praktičtější linka řeší, co by to znamenalo pro provoz. Threetonesun vyhlíží konec pohotovostí, kdy umělá inteligence sama uvidí chyby, diagnostikuje je a nasadí opravu, případně rollback, a MattDamonSpace souhlasí, že právě tahle část se opravdu automatizuje. Proti tomu kidq330 varuje, že jako uživatel si na rozhraní zvyká a aplikace měnící se z rozmaru každý den by ho jen frustrovala, a layer8 dodává, že přesnější je říkat „samo-měnící“ software, protože zda jde o zlepšení, posoudí až člověk.

Třetí proud diskuse tvoří zkušenosti a náklady. Grahamlee popisuje pokus, kdy jazykový model zachytával výjimky v interpretované aplikaci, opravoval zdroják a operaci zkoušel znovu, což fungovalo, ale naráželo na soukromí při posílání proměnných do cloudu a na rozjíždění instalací uživatelů různými směry. Vcryan a bob1029 tvrdí, že jim to s dobrou verifikací už dnes běží a člověk zůstává v roli toho, kdo rozhodne, kdy je zlepšení dost dobré k nasazení, zatímco utopiah připomíná, že šipky v diagramech nic nestojí, ale každá optimalizace v reálu ano.

Z diskuse tak zůstává obraz lákavé smyčky, kterou zatím brzdí definice cíle, stabilita pro uživatele a cena neustálého přepisování.
