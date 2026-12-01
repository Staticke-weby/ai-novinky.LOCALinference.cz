# 50707490
**Šifrovaný Llama 3.1 8B běží přes homomorfní šifrování rychlostí 1,7 tokenu za sekundu**

Hacker News · solyin · 30. listopadu 2026, 23:27 · 97 bodů / 35 komentářů · [diskuse](https://news.ycombinator.com/item?id=50707490)

Belfort Labs předvádí Bel, cloudový Llama 3.1 8B počítaný v plně homomorfním šifrování, takže otázka zůstává zašifrovaná i během výpočtu na serveru. Propustnost se pohybuje kolem 1,7 až 2 tokenů za sekundu a firma to otevřeně označuje za výzkumné preview, nikoli za produkční nasazení.

Stránka projektu láká heslem, že se jí lze zeptat i na to, co by člověk cloudu nikdy neřekl, a jako příklady uvádí finance, laboratorní výsledky, incidenty nebo receptury z polovodičů. Šifrování má probíhat přímo na zařízení uživatele a ukázka zároveň varuje, aby do ní lidé neposílali skutečná citlivá data.

Největší část diskuse patří nedůvěře k ověřitelnosti. LoganDark píše, že nemůže ověřit, zda se skutečně používá plně homomorfní šifrování, protože firmu nikdo důvěryhodný neauditoval, a ještě děsivější je podle něj to, že nelze ověřit, jaký model na zašifrovaný dotaz ve skutečnosti odpovídá. TZubiri namítá, že by audit měl být možný právě na straně klienta, když odchází jen zašifrovaný vstup a vrací se zašifrovaný výstup, zatímco jbirnick upozorňuje na únik délky zprávy, ze které se prý při zlomyslném poskytovateli dá naučeným kódováním vytěžit překvapivě mnoho.

Druhá silná linka řeší, k čemu je to dobré proti lokálnímu běhu. kgeist tvrdí, že nejbezpečnější je spustit si model sám na vlastním zařízení, které dnes osmimiliardové modely zvládne mnohem rychleji než ukázkových pár tokenů za sekundu, a barabaka se ptá na praktický přínos, když šifrovaný cloud výkonem překoná i telefon. zshcoder a gr_norm souhlasí, že pokrok je vzrušující, ale zatím víc věří vlastním počítačům a čekají, že jednodušším nástrojem se nejdřív stanou právě lokální modely. jmort k tomu dodává kontext firmy: tým kolem osmnácti lidí si dal za cíl do roku 2029 efektivitou překonat lokálně hostované modely, což mu připadá jako typický příběh homomorfního šifrování, kdy si za tři řády vyšší cenu koupíte soukromí jen pro úzkou skupinu úloh.

Zbytek vlákna je směs technického optimismu a popichování. j2kun prozrazuje, že s Belfortem úzce spolupracují na překladačích pro homomorfní šifrování a těší se, až jejich postupy přetaví v optimalizační průchody, pcthrowaway zase přemýšlí, zda poskytovatelé jednou nepoužijí šifrované inference jako argument pro zákaz otevřených vah, když by mohli plnit bezpečnostní pravidla bez přístupu k datům uživatelů. Pobavilo i uživatelské rozhraní: několik lidí si stěžovalo na nucené pomalé čtení úvodu bez možnosti přeskočení, na což zástupce firmy odpověděl, že nucené čtení už odstranili.

Pro čtenáře z toho zbývá jednoduché ponaučení: šifrovaná inference velkého jazykového modelu už funguje jako demo, ale cesta k něčemu rychlejšímu a ověřitelnému než lokální běh je ještě dlouhá.
