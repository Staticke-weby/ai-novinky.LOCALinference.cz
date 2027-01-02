# 1yz7a8g
**Claude Code potřebuje režim „jdu se sprchovat“, říká uživatel**

r/ClaudeAI · u/TitanLabAG · 1. leden 2027, 23:55 · 262 bodů / 80 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yz7a8g/)

Uživatel Claude Code přišel s nápadem na funkci, po které podle něj volá praxe: než odejdete od počítače,
agent by se měl zeptat na všechno, co bude během dalších 30 minut potřebovat vědět. Architektonická
rozhodnutí, závislosti, oprávnění — prostě všechno. Důvod je osobní: vrátit se po 45 minutách a zjistit,
že Claude 44 minut trpělivě čeká na potvrzení vytvoření složky, je podle autora „opravdu ničivý zážitek“.
Na konec přidal ještě prosbu o režim „jdu spát“, i když tolik netlačí — Anthropic má prý teď řešit Fable 5.6.

Komunita se ale v podstatě shodla, že žádný nový režim není potřeba, stačí mluvit. Nejhlasitější odpověď
(u/daniel) popisuje, že to dělá běžně před spaním nebo do sprchy: oznámí agentovi, že odchází, zeptá se,
jestli má všechno, a nechá ho pracovat až do cíle. „Většinou si cíl ani nemusím nastavovat explicitně,
poslední dobou to nějak jde samo,“ píše. u/vonseggernc dodává, že stačí říct „jdu se sprchovat“ a k tomu
přidat instrukci: když se zasekne nebo bude potřebovat vstup, ať úkol přeskočí, nebo rozhodne tak, jak
by rozhodl on sám podle kontextu — a hlavně ať si vede seznam všech rozhodnutí, která za něj udělala,
aby je ráno zkontroloval.

Několik lidí navrhuje z toho udělat opakovatelný nástroj. u/Nervous_Tangerine279 radí, ať si uživatel
nechá od Claude udělat skill: „Už víš, co chceš, a skill z toho prostě udělá znovupoužitelný prompt.“
u/Forexcalibur ukazuje hotovou formulaci, kterou používá: „Brzy jdu spát. Chci, abys do konce úkolu
postupoval autonomně a bez mě. Jsou nějaká rozhodnutí, která je potřeba udělat?“ u/Peach_Muffin se
ptá, jestli to není přesně účel plan mode — schválíte plán a Claude jede. u/JuandaReich zase rovnou
říká, že je pryč dlouho, ať agent pokračuje s plnou autorizací, a po návratu chce krátké shrnutí, co
hotovo, co čeká a co mu zbývá poskytnout.

Výhrady míří hlavně na oprávnění. u/---OMNI--- popisuje noční zážitek: řekl Claude, ať práci dokončí
a pak vypne PC, a agent zůstal celou noc viset na jednom potvrzení. Zajímavější návrh přidává u/Wezabis2:
problém je, že Claude nedokáže oprávnění vyjmenovat předem jako otázky. Místo režimu „pryč“ by chtěl
předem schválený „obal“ pro session — třeba vytváření složek a spouštění testů v repu — a pravidlo, že
cokoli mimo něj se jen poznamená a neruší celý běh. Po návratu by pak člověk místo mrtvé session na
prvním banalitním dotazu četl krátký log rozhodnutí.

Zbytek vlákna je mix postupů a úšklebků. u/Noordertouw varuje, ať agentovi neříkáte, že jdete spát,
pokud nechcete, aby vám začal bez vyzvání pouštět uspávací hudbu. u/kagato87 si nejdřív s modelem
vyjasní zadání na Opusu a pak pověří Sonnet orchestrátor, aby to drtil dál — s tím, že podřízeným
agentům se pak nikdy nevyplatí dávat vyšší model, „nebo to sežere tokeny jako o závod“. u/_Mission2Civilize_
provozuje „Owl Hours“: ChatGPT, Claude nebo Grok přes noc odpovídá za něj, rozděluje úkoly, komunikuje
přes GitHub PR a hlídá zbývající tokeny. A u/nft420nft420 to vyřešil po svém — jeho Claude běží na domácím
serveru a na telefon mu chodí notifikace k rychlému odsouhlasení, i když je právě ve sprše.

Pointa diskuse je celkem jasná: na „postoj pryč“ není potřeba nový přepínač, stačí dvě věty. Kdo do
Claude pustí smysluplné zadání a reuse promptu „jsem pryč, rozhoduj sám“, získá ráno hotový kus práce.
Kdo zapomene, může čekat na schválení složky půl hodiny.
