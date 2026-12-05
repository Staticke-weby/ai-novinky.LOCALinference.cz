# 50757204
**Budoucnost softwaru je open source. Kód už není bottleneck**

Hacker News · bexxmodd · 4. prosince 2026, 07:34 · 202 bodů / 164 komentářů · [diskuse](https://news.ycombinator.com/item?id=50757204)

Autor blogu bexx.io popisuje, jak před rokem chtěl z nudy napsat Kubernetes Gateway API controller v Rustu — tehdy existoval jediný konformní a byl to projekt na zelené louce. Když se k nápadu vrátil, našel desítky open-source projektů, které dělají totéž. Z toho vyvozuje tezi, že s vyspělými open-source základy a AI-asistovaným kódováním se marginální cena replikace softwaru blíží nule, a proto už skrývání zdrojáku nechrání před konkurencí, jen před vlastními uživateli. Open source podle něj není ideologie, ale distribuční a důvěryhodnostní strategie: kód se stává kanálem akvizice, pojistkou proti zániku dodavatele a decentralizovanou R&D laboratoří.

Text rozlišuje tři věci, které se často hází do jednoho pytle — free-to-try proprietární software, source-available a skutečně komunitně spravovaný open source. První kategorii odmítá jako cenovou strategii, ne open source. Hodnota se podle něj přesouvá na provozní excelenci, spolehlivost ve velkém, architektonický vkus a schopnost projekt udržet při životě i po konci hype cyklu.

První námitka v diskusi přišla hned: uživatel syshyk namítl, že kód vlastně nikdy nebottleneck nebyl — u firem je to spíš všechno kolem něj. nooksdotplace doplnil, že teze platí jen ve světě, kde je frontier inteligence levná a dostupná všem; dnes pořád existuje „čas a nezanedbatelný náklad v tokenech“ na reprodukci softwaru. lecodexai k tomu dodal, že ani open source dnes nechrání dílo před přivlastněním, protože AI software během minut dekompiluje a přeloží pod novým jménem.

Druhá linka útoku míří na „open source“ jako nálepku. cowlevel si stěžuje, že lidé nahrají věc na GitHub, plácnou na ni licenci a říkají tomu open source — což je skvělé pro trénovací data OpenAI, ale pokud se na kód nikdo nikdy nepodívá, je open source jen technicky. notarobot123 posouvá tezi dál: skutečná budoucnost není komunitní open source, ale source-available, protože ten lépe snese ekonomiku levné výroby a potřebu koherentního vedení.

Nejzajímavější spor se vede o to, jestli je komoditizace kódu osvobození, nebo zkáza. darccio nesouhlasí, že by se ze špatného UX dala odvodit i škálovací rozhodnutí: jednoduchý proprietární software replikovat jde, vysoce komplexní přežije bez otevírání zdrojáku ještě dlouho. qalmakka ale oponuje, že právě proto ekonomika navrhování nového softwaru přestává fungovat — zavřený průmysl bude žít ve strachu, že je od zhroucení business modelu dělí jeden průlom.

Skeptičtější tón přinesl mkozlows, který popsal, jak mu Claude napsal nástroj na rozmístění zarámovaných obrazů podle skutečných fotek a rozměrů — použili ho jednou a zahodili. „Kdyby to bylo v éře Webu 2.0, možná bych z toho udělal bokovku,“ píše. Z toho odvozuje, že otevřít takový kód nemá smysl: nikdo cizí implementaci od „randos“ používat nebude, když si ji jeho agent napíše za dvacet minut. tormeh to shrnul úsporněji — software je teď jako vzduch, důležitý, ale bezcenný — a předpovídá i ústup gitu, protože proč verze kódu, který lze kdykoli vygenerovat znovu.

Proti tomu stojí tábor „osobního softwaru“. PUSH_AX tvrdí, že budoucnost je software hyperoptimalizovaný pro jednoho člověka a jeho rodinu, rfgplk v tom vidí Jevonsův paradox a miliardy řádků kódu, které bude muset každá firma napsat znovu od nuly. phatfish ale namítá, že i vlastní verze je ongoing projekt, a tipuje konsolidaci kolem důvěryhodných open-source základů typu Jellyfin, ke kterým si agent přidá niche funkci na míru.

Kdo si z toho odnese co: kód přestává být vzácný, ale důvěra, distribuce a schopnost projekt udržet jsou vzácnější než kdy dřív.
