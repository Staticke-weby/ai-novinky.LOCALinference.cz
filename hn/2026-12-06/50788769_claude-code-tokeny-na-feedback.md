# 50788769
**Claude Code spotřebovává vaše tokeny na přípravu zpětné vazby pro Anthropic**

Hacker News · bennydog224 · 6. prosinec 2026, 23:53 · 257 bodů / 66 komentářů · [diskuse](https://news.ycombinator.com/item?id=50788769)

Claude Code ve výchozím nastavení sám od sebe připravuje návrhy zpětné vazby pro Anthropic — a platí je tokeny z účtu uživatele. Upozornil na to vývojář vystupující jako game00dev s tím, že jde o nové chování v nedávném vydání nástroje a že se tak děje „zcela bez vyzvání". Jeho formulace „doslova jsme ten produkt" se ve vlákně stala hlavním argumentem těch, kdo v tom vidí neoprávněný přesun nákladů.

Podle dokumentace se nástroj SendFeedback nespouští jen po příkazu `/feedback`, ale automaticky ve čtyřech situacích: když opakovaně selhává nějaký nástroj nebo příkaz, když modelu nejde vyhovět, když uživatel upozorní na chybu nebo si jí model všimne sám. Vypnout se dá v `/config` volbou pro zpětnou vazbu psanou Claudem, odmítnutím nástroje v oprávněních, případně prostě tím, že se příkaz nepoužívá.

První námitka přišla hned: není to novinka. Uživatel CharlesW napsal, že Claude Code to dělá „už několik měsíců", sám to považoval za chytrý přírůstek a neměl žádný měřitelný dopad na spotřebu tokenů. Jiný komentující doplnil, že funkce přibyla v srpnu, a odkázal na stejnou dokumentaci. Tím se část vlákna přesunula od technického zjištění k otázce, proč to najednou vadí.

Odpověď byla rychlá: protože je to zapnuté předem. gcampos si nástroj zakázal se slovy, že „není moje práce pomáhat produktům Anthropicu, aby byly lepší", a zakladatel vlákna přiznal, že ho naštvalo právě výchozí nastavení — než zjistil, co se děje, stihly se vygenerovat dva návrhy. kristopolous to shrnul jako „pracovat zadarmo nebudu, dokud mi Anthropic nezaplatí, nechám to vypnuté". htrp přidal skeptičtější verzi: vypnout to jde, ale „vibe codovaná funkce se v příštím vydání vrátí pod jiným jménem".

Z toho se stalo největší téma diskuse — jestli je feedback nástroj, který nikdo lidsky nezkontroloval. r0m4n0 poznamenal, že to „vypadá přesně jako vibe codované řešení, které žádný člověk nereviewoval", SamInTheShell by se prý nedivil, kdyby takhle vznikala celá stránka. Zakladatel vlákna k tomu dodal, že je to zvláštní i proto, že permission checks automatického režimu tokeny nespotřebovávají — nejspíš běží na serveru a používají rozhodovací modely místo LLM.

Nejvážnější linka přišla od TZubiriho, který se místo ceny ptá na data: podmínky služby nejdřív tvrdily, že se na datech netrénuje, pak že jen bez souhlasu, pak se souhlas stal výchozím a nakonec se automaticky odesílá i zpětná vazba. „Kdybyste vedli IT oddělení firmy s duševním vlastnictvím za miliony, pustili byste Claude Code do organizace?" ptá se. Samotný nástroj se tím podle něj stává cestou, kterou může IP unikat. Ve druhém komentáři varuje, že „dá se to vypnout" je jen papírová útěcha: obrovsky konfigurovatelné nástroje mají spoustu neprůhledných přepínačů a člověk nikdy neví, jestli nová funkce nepřišla pod jiným názvem.

czk k tomu dodal praktický detail: vypnutí telemetrie rozbije i věci závislé na feature flags, jako je `/remote-control`, advisor nebo synchronizace skillů a pluginů, a Anthropic si při odeslání zpětné vazby může data držet neomezeně. ladberg přidal vlastní zkušenost s automatickým spouštěním příkazu `/dataviz`, které ho prý při každém běhu stojí desítky dolarů. Řešení podle zakladatele vlákna je pro firmy nasměrovat požadavky přímo na API přes AI gateway místo používání dodavatelského harnessu.

Zůstává otázka, komu vlastně tenhle obchod prospívá: funkce, která je zdarma pro dodavatele a placená pro uživatele, se dá vypnout — ale jen když o ní člověk ví dřív, než ji poprvé uvidí v účtu.
