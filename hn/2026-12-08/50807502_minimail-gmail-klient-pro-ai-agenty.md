# 50807502
**Minimail: e-mailový klient pro člověka i AI agenty**

Hacker News · nick_wolf · 8. prosince 2026, 13:47 · 38 bodů / 14 komentářů · [diskuse](https://news.ycombinator.com/item?id=50807502)

Autor si postěžoval, že ho aplikace Spark přemlouvala k AI funkcím, a tak si napsal vlastní poštovní klient. Minimail je minimalistický, klávesnicí ovládaný Gmail klient, který sype všechny účty do jednoho inboxu — `⌘ k` hledá příkazy podle jména, `x` označí vlákna k archivaci nebo odložení a `z` vrátí poslední změnu. Maily se otevírají jako plain text, obrázky odesílatele zůstávají nevyloženy, takže odesílatel nepozná, že jste zprávu otevřeli, a odběr newsletteru zrušíte jedním klikem. Aplikace běží na Macu bez serveru, účtu a analytiky, data zůstávají v `~/.minimail`, licence je MIT.

Shrnutí, návrhy odpovědí (`⌘ j`) a štítky jdou přes lokální `claude -p`, takže není potřeba API klíč — stačí se jednou přihlásit v Claude. V nastavení › agents se navíc dá povolit, aby Claude Code, Codex a další MCP klienti poštu hledali, četli a odesílali, nebo aby nechávali koncepty ke schválení. Google aplikace žádá jen o jediné oprávnění, `gmail.modify`. Vyzkoušet to jde bez připojení čehokoli: `bun install && bun run demo` spustí vymyšlenou poštu na localhostu.

Chvála v diskusi míří na hromadné odhlašování. „Odhlašování z marketingových mailů napříč všemi účty je zdaleka nejlepší funkce," píše gokulakrishnanj a kongil na tom staví další požadavek: filtr a automatizaci, která by odhlásila každý marketingový mail. flowerlad by zase ocenil odpovídání přes vlastní doménu — tu Gmail umožňuje, ale Google ji od ledna ruší — a markdown v těle zprávy s převodem do HTML až při odeslání.

Hned několik lidí řeší, proč je aplikace jen pro Gmail. „Nechápu, proč jen Gmail. Nepřišlo by jednodušší podporovat SMTP/IMAP?" ptá se pjerem. conception odpovídá, že Gmail IMAP jen emuluje a místo složek používá štítky, takže logika by se musela učit obojí. t0mas88 dodává, že sám hledá self-hosted webmail pro Gmail, který by uměl odesílat přes cizí SMTP, protože Google tuhle možnost ruší. Opakovaně se v threadu objevuje odkaz na marcoapp.io jako protiklad s plnou podporou IMAP.

Nejostřejší námitka přišla k agentům. „Proč bych chtěl, aby mi Claude, Codex nebo AI agenti četli maily? Jakože jsme se vzdali jakéhokoli soukromí," napsal xyst. s1ncere se ptá na chystaný zákaz používání Gmail API s AI agenty, na což Quarrel reaguje, že se zákaz týká jen přímého přístupu — „proto chceš skutečný e-mailový klient, IMAP nezmizí".

Věcně nejzajímavější dotaz zůstal bez odpovědi. arun-choudhary se ptá, jak autor řeší prompt injection na straně MCP: shrnutí a štítky běží přes všechno, co do inboxu přijde, a agenti navíc můžou maily posílat — jestli se dá režim „jen koncepty" vynutit pro jednotlivého klienta, nebo záleží na agentovi. jimmydoe si mezitím posteskl, že on potřebuje hlavně lepší mobilní klient bez měsíčního poplatku; autor sám v postu přiznává, že lokální běh mobil nepodporuje.

Kdo čeká hotový produkt pro všechny, bude zklamaný. Kdo chce kostru, na které si poštu přizpůsobí vlastnímu Claude nebo Codexu, dostane přesně to — včetně otevřených otázek kolem bezpečnosti agentů.
