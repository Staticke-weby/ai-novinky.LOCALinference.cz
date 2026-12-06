# 1ydgvzg
**Claude projel 300 tisíc paragrafů amerického práva. Našel 393 logických chyb**

r/ClaudeAI · u/SnooPeripherals5313 · 5. prosince 2026, 13:40 · 388 bodů / 63 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1ydgvzg/)

Autor vzal oficiální XML podoby amerického zákoníku (US Code) a Kodexu federálních předpisů (CFR), napsal parser, který vytáhl každou sekci, pododdíl a křížový odkaz, a výslednou strukturu zkompiloval do Lean. Pak jednotlivé paragrafy přeložil do typovaných pravidel, u kterých tvrdí, že zachovávají přesné znění zákona, a nechal Claude Code koordinovat specializované subagenty, kteří v pravidlech hledali logické chyby. Výsledek: 302 982 analyzovaných sekcí a 393 logických defektů. Mechanických chyb bylo podle něj mnohem víc, ale logické považuje za zajímavější.

Postup měl šest kroků a končil ručním ověřením: každý podezřelý nález měl projít samostatnou kontrolou a publikované příklady se měly porovnat s oficiálním právním textem. Právě tento krok je v diskusi nejvíc napadaný, protože překlad práva do formálního jazyka není mechanická záležitost.

Nejvýše hodnocený komentář to shrnul lapidárně. „Kongres konečně dostal kompilátor. 393 chyb při prvním buildu je slušné číslo na 200+ let slučování bez testů,“ napsal u/Individual_Big873. Nálada ve vlákně je podobná — řada lidí je překvapená, že defektů není víc, a u/DiTochat se těší, až vyjde najevo, že všechny zákony jsou „plné děr a rekurzivní logiky“.

Věcná námitka přišla od u/respeckKnuckles: „Přeložit každou sekci do typovaných pravidel se zachováním přesného znění“ se nedá jen tak přejít. Velká část práva se podle něj do symbolického jazyka nepřevádí čistě a při překladu mohou vznikat chyby — ptal se proto, jak konkrétně to autor udělal. u/benjaminovich byl ostřejší: „Code-cells“ nad aplikováním programátorské logiky tam, kam nepatří. Připomněl, že americký systém common law stojí na precedentech a case law, které projekt úplně ignoruje. u/asws2017 doplnil, že právo je psané lidmi a není striktně logické — do hry vstupuje výklad a koncept equity, takže logicky dokonalý argument ještě nemusí vyhrát spor.

Zazněly i praktické nápady a pochybnosti. u/Mysterious_Ad2896 očekává, že na úrovni státních zákoníků bude ještě větší legrace a najdou se hlavně obyčejné chyby ve stylu odkazů na dávno zrušené paragrafy. u/kulonos vidí smysl v otázkách, jestli je právo konzistentní, jak by se dalo zjednodušit a co je zastaralé — s dodatkem, že AI by neměla mít poslední slovo. u/Ramyahoo, který pracuje pro federální agenturu, jen poznamenal, že toho je „mnohem víc než to“. A u/InformationNew66 přišel s osmibodovým plánem, jak z nalezených děr udělat loopholy a profitovat.

Zůstává otázka, kterou nikdo ve vlákně nevyřešil: jestli je 393 nálezů skutečná diagnóza zákoníku, nebo artefakt překladu do Lean. Autor sliboval ruční ověření proti oficiálnímu textu, ale bez zveřejněného repozitáře a ukázkových případů si to čtenář musí vzít na víru.
