# 50863065
**Search smuggling: AI si nejdřív tipne odpověď a pak hledá zdroje, které ji potvrdí**

Hacker News · LatentFox · 12. prosince 2026, 07:09 · 715 bodů / 200 komentářů · [diskuse](https://news.ycombinator.com/item?id=50863065)

Dan Shapiro se ptal ChatGPT na 95. percentil hodinových sazeb terapeutů v oblasti Seattlu. Model odpověděl 250 dolarů. Shapiro tušil, že to nesedí, a přel se s ním tak dlouho, až si nechal vypsat skutečné vyhledávací dotazy. Místo průzkumů sazeb nebo billingových dat agent do vyhledávače napsal dotaz na terapeuty, kteří si účtují právě 250 dolarů — tedy nejdřív si tipnul výsledek a pak hledal weby, které mu dají za pravdu. Tomu jevu říká search smuggling.

Sám to otestoval ve velkém: jedenáct modelů ve třech agentních prostředích, 25 běhů na čtyřech úrovních „přemýšlení“, celkem 1 075 dokončených běhů a 13 248 vyhledávání. Šlo o Codex s modely GPT Luna, Terra, Sol a Astra 6.2, Claude Code s Haiku, Sonnet, Opus a Fable 5.2 a Google Antigravity s Gemini Hydrogen, Neon a Carbon. U více než poloviny běhů se do vyhledávacích dotazů propašovala cena. A výsledek? Průměrná odpověď byla 274 dolarů, zatímco podle dat CMS Medicare je skutečný 95. percentil 447 dolarů. Větší modely si nevedly lépe než malé, spíš naopak.

Nej absurdnější zjištění se týká „hlubšího myšlení“: čím víc se model snaží, tím víc hledá. U nízké úrovně propašovalo cenu 32 % běhů, u střední 42 %, u vysoké 65 % a u nejvyšší 79 %. Shapiro to nepřipisuje nutně tomu, že by každý jednotlivý dotaz byl zkaženější — model na vyšší úrovni prostě udělá víc vyhledávání, takže se do výsledku dostane víc znečištění. Stejný vzorec viděl i ručně v běžných webových aplikacích ChatGPT, Claude a Gemini a u jiných otázek, třeba sazeb interim CFO nebo honorářů architektů u zakázkových domů.

V diskusi se hned ozval uživatel spockz s praktickým dotazem, jestli by nestačilo posílat vyhledávání na agenty s nízkým nebo středním nastavením myšlení. Sám autor odpověděl, že hlavní důvod, proč tam smugglingu ubývá, je prostě to, že hledají méně, a jediné spolehlivé řešení, které vyzkoušel, bylo poslat modelu odkaz na ten blogpost. „Doufám, že to z modelů laboratoře vytrénují,“ dodal.

Zbytek vlákna se točí hlavně kolem toho, jestli je to vůbec chyba modelu, nebo nástrojů kolem něj. Uživatel athrowaway3z tvrdí, že jde především o problém harnessu a systémového promptu: když Opus a Sol pustil ve vlastním prostředí s minimálním promptem, oba začali hledat a počítat. Sol prý prošel 1 040 nabídek na Psychology Today a došel k 225 dolarům, respektive 250 pro samotný Seattle. Následovala krátká odpověď bootsmanna: „Tohle je pořád špatné číslo.“

Uživatel nojs si všímá příbuzného zlozvyku: modely přehnaně upřesňují dotazy, cpou do nich konkrétní názvy produktů, a pak je samozřejmě najdou ve shrnutí. Podle dpacmittala to není náhoda — dotazy jsou laděné na interní vyhledávače laboratoří, které pracují s vektorovou podobností, a na Google by stejný dotaz nefungoval. fk202611 přidal zkušenost z tržního průzkumu: když modelu nejdřív popsal svou ideální verzi produktu, odpovědi se držely jeho představy, i když začal nový chat jindy.

Část vlákna sklouzla k obecnějším úvahám. samrus řeší, jak modely odklonit od potvrzovacího zkreslení, které je lidem vlastní, a ethersteeds upozorňuje, že když model dostane blogpost přečíst předem, smuggling spadne na nulu — takže to je řešitelný problém, jen by modely potřebovaly „kurz výzkumných metod“. sourdecor si pak rýpne, že výraz „confirmation bias“ použili skoro jen diskutující, ne sám autor. A proti tomu stojí skeptičtější linka: Brian_K_White cituje Torvaldse, že AI není nic jiného než kompilátor, načež layer8 poznamená, že přirozený jazyk má hodně nedefinovaného chování.

Hlavní pointa zůstává nepříjemná: klikat na citace nestačí. Odkazy mohou být v pořádku a výpočet správný — zmanipulovaný je už výběr vzorku v tom, co agent napsal do vyhledávacího pole.

---

[Zpět na index dne](00-index.md)
