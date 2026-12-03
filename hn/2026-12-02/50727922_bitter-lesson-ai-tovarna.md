# 50727922
**Bitter lesson pohltil vaši AI továrnu. Workflow zastarávají s každým modelem**

Hacker News · adtovkat · 2. prosince 2026, 12:52 · 356 bodů / 276 komentářů · [diskuse](https://news.ycombinator.com/item?id=50727922)

Každé workflow, které si kolem umělé inteligence postavíte, příští model pohřbí. S touto tezí přišel na svém blogu Stanislav Zmiev a shrnuje ji odkazem na slavnou bitter lesson: místo lidských znalostí a pravidel nakonec vždy vyhraje větší a chytřejší model. Mezi mrtvé vzory řadí prompt engineering, harness engineering i takzvané software factories, na kterých lidé lpí ještě měsíce poté, co přestaly dávat smysl.

Jako důkaz cituje pokusy, v nichž holý agent bez dodatečných instrukcí porazil vyladěné skilly při implementaci Zstd, nucení do test-driven vývoje výkon zhoršilo a jednoduchý mini-swe-agent se na DeepSWE vyrovnal Claude Code i Codex CLI. Podobnou stopu smrti kreslí i pro jednotlivé modely: reasoning v o1 pohřbil few-shot a chain-of-thought, Sonnet 3.5 přinesl vibe coding, Opus 4 s Claude Code udělal z agentního kódování víkendovou hračku a GPT-5.4 se podle něj obešlo bez plan modu, spec-driven vývoje i Ralph smyček. Řešení je proto prosté: psát stručné výzvy a méně svazovat model složitými recepty, protože sepsaná pravidla nedokážou předvídat každou situaci.

Největší ohlas měla věta, kterou autor asi nečekal. Na okraj poznamenal, že Gemini je příliš daleko od špičky, aby stálo za řeč, a právě na tom se diskuse zasekla. CharlieDigital oponuje, že Neon 4 je pro něj fantastický a lepší než Opus 5.5 i Sol 6.2, další přidávají, že článek z konce října je v čase umělé inteligence pravěk starý měsíc a půl. Jak trefně shrnuje lxgr, ironie tím vlastně posiluje hlavní tezi: zastarává nejen workflow, ale i článek o něm.

Jádro teze přitom řada lidí potvrzuje z vlastní praxe. robbomacrae připomíná svůj benchmark agentních skillů, kde některé pomohou, ale za obrovskou cenu tokenů a času, a zmiňuje, že Anthropic problém potichu přiznalo, když do Claude Code přidalo auditní režim hledající instrukce, které starším modelům pomáhaly a novým škodí. mmillin proto radí investovat jen do toho, co podporují harnessy poskytovatelů frontier modelů, a na vlastní továrny skoro nesahat. barrenko dodává, že modely požírají harness i proto, že ho trénují – všechny triky, jak lépe ovládat Claudea, nakonec skončí v trénovacích datech, a spicyusername uzavírá, že výchozí harnessy jsou prostě to, na čem poskytovatelé modely testují a ladí.

Nejostřejší spor se vede o recenzní workflow, kdy levný model píše a drahý jen rozhoduje. graboid tvrdí, že mu recenzenti u Opusu pravidelně chytají chyby, které už v první iteraci být neměly, a víc utraceného přemýšlení prostě dává lepší řešení. glenngillen na to odpovídá zpovědí z druhé strany: poslední týdny rozebírá vlastní software factory a zjišťuje, že levné modely sice hezky poslouchají přesné instrukce, ale frontier modely se od nich odchylují – a jejich svéhlavá rozhodnutí bývají často skutečně dobrými návrhy. Podobné je to s plánováním: Macha si stěžuje, že mu model po upřesňujících otázkách bez dovolení uteče a propálí tokeny na špatnou věc, zatímco gmueckl radí Qwenu prostě důrazně zakázat začínat bez svolení.

Poučení pro čtenáře je tak schizofrenní: vlastní vychytávky si pište, ale počítejte s tím, že je za půl roku smažete.

[Zpět na index](00-index.md)
