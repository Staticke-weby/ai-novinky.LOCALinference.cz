# 51050198
**Grug Brained AI-Developer: průvodce kódováním s LLM**

Hacker News · st_goliath · 25. prosince 2026, 15:59 · 73 bodů / 14 komentářů · [diskuse](https://news.ycombinator.com/item?id=51050198)

Neficiální dodatek k manifestu Grug Brained Developer sepsal letos v létě Josh Warwick jako „průvodce pro přeživší" éry, kdy roboti pomáhají s kódem — a dost špatně. Text varuje, že LLM jsou pro démona komplexity nový nejlepší kamarád: dřív junior napsal 100 řádků špatného kódu za týden, dnes vygeneruje 10 000 řádků za den. Autor přiznává, že modely jsou užitečné na syntaxi, boilerplate, testy nebo vysvětlení cizího kódu, ale nejlíp fungují, když už člověk odpověď zná.

Hlavní pastí je „problém 70 %": model rychle dodá sedmdesát procent řešení, ale posledních třicet zabere víc času než napsat všechno sám. Vygenerovaný kód vypadá správně — autentizace zapomene na expiraci tokenu během requestu, dotaz nepočítá s deseti miliony řádků, komponenta je dokonalá, dokud ji nezobrazí mobil. K tomu autor přidává „morovou ránu mutací": místo kopírování z internetu vzniká 47 mírně odlišných verzí téže funkce a každou je nutné udržovat.

Rada zní: brát model jako nadšeného stážistu, který přečetl všechny programátorské knihy, ale nikdy neprogramoval. Malé kousky místo celé aplikace, každý řádek přečíst, každou funkci otestovat a nechat model vysvětlit vlastní postup — při obhajobě často sám objeví chybu. Warwick vypočítává i „paradox důvěry": v roce 2023 věřilo výstupům AI 43 % vývojářů, v roce 2024 už 33 %, přitom používání vzrostlo ze 70 % na 76 % a v roce 2025 na 84 %.

Diskuse ale nebyla vstřícná. Uživatel MOARDONGZPLZ napsal, že jde o „AI slop, opičení se po mistrovském díle, bez autorizace" a že autor by měl dostat uhlí do punčochy. Podle rdksu je text tak zoufale zastaralý, že to samo svědčí o výbušném roce 2026. dachris přitakává s výhradou: předpoklady stále platí, jen méně drasticky — agenti pořád tlačí ke komplexitě a ochotně přidají 10 000 řádků, ale sami od sebe kód mazat nechtějí.

RomanKornev hledá širší vzorec: většina promptovacích technik od roku 2024 přestane být relevantní dřív, než se stihne ujmout — „když o ní slyšíš, už je zastaralá". Vydržela prý jen sykofancie. morcus připomíná, že frontier modely ze srpna 2025 byly možná horší než dnešní „haiku" verze. djrockstar1 si z autorova zákazu LLM na optimalizaci výkonu dělá vtip: modely prý zvládnou důkaz abc conjectury, ale nedokážou zrychlit funkci.

Legend2440 rozporuje bod o kontextu: „více kontextu je lepší, dokud nedojde okno" a volání neexistujících funkcí se dnes už moc neděje — queenkjuul vrací úderem, že překvapivě „pořád dost na to, aby to štvalo". dartharva se ptá, co by Grug řekl ke spec-driven developmentu, když je oblíbeným jazykem čím dál častěji markdown.

Nejdelší vzkaz napsal serhei v grugovském stylu: vibecode šaman napíše specifikaci, spálí tokeny a program jakoby funguje — než přestane. Šaman pošle LLM ladit, chvíli to jde, pak se model zasekne: „LLM spraví jednu chybu a udělá dvě". Program se zahodí a vygeneruje nový, protože je prý levný — ten nebude fungovat zase jinak.
