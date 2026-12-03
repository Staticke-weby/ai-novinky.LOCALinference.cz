# 50733838
**Truss: programovací jazyk navržený pro software psaný agenty**

Hacker News · sram1337 · 2. prosince 2026, 19:51 · 112 bodů / 80 komentářů · [diskuse](https://news.ycombinator.com/item?id=50733838)

Bret Taylor představil Truss, prototyp open-source jazyka, který počítá s tím, že kód už nepíše člověk rukou, ale generují ho AI agenti. Místo pohodlí při psaní proto optimalizuje pro lidskou verifikaci a je ochotný utratit tokeny navíc při tvorbě, aby výsledný software byl spolehlivější, bezpečnější a rychlejší. Taylor věří, že většinu softwaru napsaného před érou AI bude potřeba přepsat, protože je nedokonalý, nezabezpečený a pomalý.

Základní jednotkou jazyka je kontrakt, který popisuje datové struktury a funkce včetně toho, co vracejí, do jaké paměti sahají a jaký stav mění. Konkrétní implementace, takzvaní provideři, musí ke kódu přiložit i důkaz, že kontrakt splňují, a překladač z těchto dílčích důkazů skládá záruku správnosti celého programu bez nutnosti vše ověřovat znovu. Ukázky ve standardní knihovně sahají od řazení přes SHA-256 a kontrolní součet CRC-32 až po parsování HTTP odpovědí a rozbalování ZIPu, Rust je podle autora v tomto směru jen malým krokem vpřed.

Právě předpoklad, že agenti budou umět v úplně novém jazyce dobře tvořit, vyvolal největší spor. grahamlee namítá, že žádný model na Trussu netrénoval, a agentům by prý víc pomohly kontrakty v zavedených jazycích jako Ada, Eiffel nebo Java s vynucováním pravidel. capv a alexanderabakah souhlasí, že jazyk musí mít model v takzvaném mozku, tedy v neuronové síti natrénované na spoustě ukázek, a samotnými pokyny v promptu se efektivity nedosáhne.

Opačný tábor tuhle skepsi odmítá jako překonanou. rfgplk tvrdí, že špičkové modely se novou syntaxi naučí překvapivě snadno, když dostanou popis gramatiky, a spankalee to dokládá vlastní zkušeností s jazykem Zena, kde Claude a Gemini stačí zhruba třístovková nápověda. latentsea dodává, že pokud se směr ukáže jako slibný, laboratoře ho do modelů snadno dostanou syntetickými daty, brightball připomíná podobný pokus naučit Claudea jazyk Pony a jatora označuje přesvědčení o nutnosti tréninku za vyloženě mylné.

Vedle toho se řeší, zda byl nový jazyk vůbec nutný. abeppu vyčítá projektu, že kromě Rustu nezmiňuje existující ověřitelné jazyky jako F*, Dafny, Idris nebo Verus, které kladou na autora podobně vysoké nároky, jež by nyní mohli převzít agenti. miffy900 si všímá, že klíčová slova requires a ensures si Truss očividně vypůjčil právě z Dafny, a přes Eiffel se tak vrací ke starší tradici kontraktů. Odlehčení přinesly slovní hříčky kolem jména, které starším unixářům připomíná nástroj na trasování systémových volání, i rýpnutí rahena, že repozitář s více než 660 tisíci řádky Rustu ve dvou dnech a osmi commitech budí dojem, že lidským dílem je tu hlavně humbuk.

Z Trussu se tak zatím spíš než hotový nástroj stává pozvánka k debatě, jaké platformy potřebujeme pro dobu, kdy programy píší agenti a lidé je hlavně kontrolují.

[Zpět na index](00-index.md)
