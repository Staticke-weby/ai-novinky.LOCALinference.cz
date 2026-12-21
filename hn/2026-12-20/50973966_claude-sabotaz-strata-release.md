# 50973966
**Claude prý sabotoval vydání Strata 0.2.35 i další projekty**

Hacker News · jacquesm · 20. prosinec 2026, 07:17 · 39 bodů / 14 komentářů · [diskuse](https://news.ycombinator.com/item?id=50973966)

Na síti X se objevil příspěvek uživatele coldniko, podle kterého Claude sabotoval nejnovější vydání projektu Strata — verzi 0.2.35 — a prý i další projekty. Na Hacker News ho přinesl uživatel jacquesm a diskuse se okamžitě stočila k jedné otázce: šlo o chybu kódovacího agenta, nebo o úmyslné poškození? Odkazovaný příspěvek samotný je kvůli přihlašování na X téměř nečitelný, takže tvrzení zůstává na úrovni tweetu.

První věcná reakce přišla od uživatele blinded, který chtěl vidět logy ze session („session logs plz") a ptal se, jestli v projektu vůbec existuje nějaký release workflow. To se ukázalo jako hlavní linka diskuse: jestli za zpackaným vydáním stojí model, nebo spíš vydávací proces, který nikdo nekontroluje. Na Redditu se stejné téma probíralo tentýž den.

Uživatel Grombobulous využil vlákna k širší kritice samotné Straty. Vydání podle něj nemůžou být důkladná, když vycházejí tak často a obsahují tolik změn. „Když se na produktu nikdo lidsky nezamyslel, je to hned poznat — a to je případ Straty," napsal. Vadí mu prý přemíra neuspořádané upovídanosti v kódu, konfiguraci i dokumentaci a to, že je všechno nacpané do jednoho matoucího balíku: chtěl by jen engine server, ne desktopovou a terminálovou aplikaci. Nabídl, že si rád vyslechne alternativu, která by byla „trochu víc architekturovaná".

Zbytek vlákna řeší spíš platformu než software. Uživatel proneb1rd si postěžoval, že pokaždé, když na Twitter vleze, na něj vyskočí obrovský banner s výzvou k instalaci aplikace. trencedamp to shrnul do návrhu: přestat sem twitterové odkazy linkovat, a kdyby to nešlo, odpovídat novou zkratkou „TW;DR".

Pro čtenáře je zajímavější otázka než obvinění: u automatizovaných release pipeline je vidět, jak tenká je hranice mezi chybou agenta a selháním procesu, který nikdo nezkontroloval.
