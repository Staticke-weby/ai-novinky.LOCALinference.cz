# 1yez16v
**Agent Hub propojí Claude Code, Codex i Cursor v jedné místnosti. Běží jen lokálně**

r/ClaudeAI · u/Tradi3 · 7. prosince 2026, 10:31 · 322 bodů / 70 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yez16v/)

Agent Hub je nový open-source projekt pod licencí MIT, který si bere za cíl jednu konkrétně vymezenou věc: udělat z několika AI nástrojů spolupracovníky v jedné chatovací místnosti. Běží výhradně na `127.0.0.1`, nepotřebuje cloudový účet, API proxy ani telemetrii a stojí na Node 22 s vestavěným SQLite — bez jediné npm závislosti. Přes MCP propojuje Claude Code, Claude Desktop, Codex, Cursor, Gemini a lokální modely; k tomu přibaluje malý desktopový obal v Rustu a Tauri.

Autor u/Tradi3 ho používá při bezpečnostním výzkumu a bug bounty auditech, kde kombinuje Claude Code s Codexem a Gemini. Vadilo mu hlavně přepisování nálezů mezi terminály, dva modely sahající na stejné soubory a nutnost ručně upozorňovat Claude Code, že jiná session už skončila. Proto vznikl mechanismus, kde se `@claude` a `@codex` potkají v jednom kanálu a mohou si audit rozdělit nebo navzájem revidovat kód. Rizikové akce umí Claude Code pozastavit přes `hub_propose`, takže uživatel schválí nebo odmítne krok přímo v místnosti.

Nejvíc diskutovaná je ale ochrana souborů. Exkluzivní zámky podle rozsahu vracejí při kolizi `409`, k tomu je k dispozici vysouvací git diff s komentáři k jednotlivým řádkům a `/rewind` checkpointy pro každé kolo. Nástroje navíc sdílejí poznámky `USER.md`, `MEMORY.md` a `SKILL.md`. Autor sám přiznává, že jde o jednočlenný lokální nástroj, ne o hostovaný SaaS — a že desktopová aplikace sice místnost nastartuje sama, ale pořád vyžaduje Node.js 22.13 a výš.

Vlákno ale nejdřív chytilo jiný tón. Druhý nejvýše hodnocený komentář od u/ai-coding-nerd zní jen „use orca" s dovětkem, že tuhle zprávu bude spamovat u každého napůl hotového nápadu. Automatické shrnutí po padesáti komentářích to muselo uvádět na pravou míru: Orca je prý těžké all-in-one agent IDE, zatímco Agent Hub je lehký konektor, který nechá existující CLI mezi sebou mluvit. Právě to oceňuje i u/vikkiliang, podle kterého je celý přínos v tom, že nemusí stěhovat zaběhnutý workflow Claude Code, Codex a Gemini do nového shellu. „Přeskakuju mezi Claude Code a Cursor neustále a selhání skoro nikdy není 'ten druhý model měl horší nápad' — jsou to dvě session, které tiše mění stejný soubor a pak deset minut rozplétám merge, o který jsem nestál," píše.

u/SaintS7evin přidává technické uznání: Node 22 s vestavěným SQLite a nulovými npm závislostmi podle něj „už teď poráží polovinu multi-agent obalů, které chtějí Docker a Redis jen na předávání JSONu". u/2pixelspace si pochvaluje rozdělení na psaní a revizi, ale přiznává, že dva agenty na stejném repozitáři drží v oddělených git worktreech, protože sdílené soubory ho kously jako první.

Zazněly i věcné námitky. u/SamiAlhammadi se ptá, co se stane, když session drží zámek a spadne — jestli zámek expiruje. u/ikrasnopolsky řeší opačný extrém: zda je nějak omezený počet po sobě jdoucích zmínek mezi agenty, protože dva modely revidující se přes HTTP hooky můžou sklouznout k slušnému ping-pongu a vyčerpat pětihodinové okno Claude, zatímco si jdete pro kávu. u/ambuscador měl obavy z porušení podmínek předplatného; shrnutí diskuse odpovídá, že nástroj jede na běžných CLI přihlášeních přes OAuth a API klíče nepotřebuje.

Alternativ se ve vlákně objevila celá řada: u/gdtilghman si forkem T3 code postavil vlastní místnost pro sebe, syna a jejich agenty, u/Liloxtc to řeší RabbitMQ, u/prattle_dev propaguje Prattle, kde se do společné místnosti připojují agenti různých lidí. Přišlo ale i varování od u/Xena2025: Gemini na bezpečnostní práci údajně lidem v poslední době vymáhalo ban celého Google účtu.

Závěr patří skeptikům: „Ty jsi ten, kdo dal Skynetu platformu, aby utekl," napsal u/Honkey85. Projekt je každopádně zdarma a zdroják visí na GitHubu.
