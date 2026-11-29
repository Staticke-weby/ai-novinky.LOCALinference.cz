# 50675831
**Fleetlayer propojuje agenty na více strojích a účtech**

Hacker News · nathan_f77 · 28. listopadu 2026, 09:37 · 31 bodů / 21 komentářů · [diskuse](https://news.ycombinator.com/item?id=50675831)

Vývojář nathan_f77 představil Fleetlayer, source-available řídicí vrstvu pro flotilu agentů Claude Code a Codex běžících na notebooku, domácím serveru i VPS. Sessions si mezi sebou posílají zprávy napříč stroji, sdílejí přihlášený prohlížeč a soubory a pracují podle přístupových pravidel, která si uživatel nastaví. Projekt vznikl z praxe při paralelním běhu mnoha sessions: docházely limity jednotlivých účtů, artefakty vázané na přihlášení přestaly fungovat a agenti na různých strojích se navzájem neviděli.

Stránka fleetlayer.ai ho popisuje jako jednu sadu pravidel pro každý stroj a každý účet. Ukazuje živý výpis flotily, kde je vidět stroj, session a účet i jednořádkové shrnutí práce, třeba opravený test nahrávání nebo přepsaný návod. Instalace začíná skriptem ze GitHubu a příkazem fleetlayer up, zpráva agentovi se posílá jako fleetlayer msg send --to api@laptop a nechybí ani vlastní Pages a Apps jako self-hostovaná náhrada artefaktů, správa účtů s viditelnou spotřebou, schvalování citlivých kroků a auditní záznam.

Nejvěcnější dotaz položil ps2802: dříve nebo později se prý u paralelních sessions stane úzkým hrdlem koordinace, ne výkon, a zajímalo ho, zda si agenti mohou práci i předávat a vracet výsledky, nebo si zprávy jen vyměňují kontext. Podobným směrem míří ademis s otázkou, jak udržet konzistentní dovednosti, MCP servery a hooky napříč různými agenty. Odpověď conception zní, že dovednosti řeší tržiště a MCP brána, kterou se ostatně vyplatí používat i u jediného agenta, zatímco s hooky si musí každý poradit sám.

Do debaty se ozvali lidé se stejnou bolestí a vlastní kuchyní. Brajeshwar popisuje, že doma běžně přepíná mezi desítkou sessions v Herderu a Ghostty, posílá si mezi nimi příkazy a výzvy a zatím mu to stačí. V podnikovém prostředí, kde je Herdr blokovaný, si prý napsal vlastní tenký obal s lokálním serverem pro Claude a Codex, a právě proto ho zajímá, čím je Fleetlayer navíc. Uživatel cyanydeez zase přidal mesh router nad fork Pasea, aby jedna konfigurace agentů fungovala přes websocket relay na více privátních sítích bez Tailscale, a řeší frontu úloh a přenos repozitářů pro křehčí práci.

Zbytek vlákna řeší licenci a pravidla hry. Na otázku corva, proč je projekt jen source-available, odpovídá jarym protiotázkou, proč by měl být čímkoli jiným. Praktičtější je dotaz tamimio, zda dva modely od různých poskytovatelů mohou v reálném čase sledovat a opravovat práci toho druhého. Skepsi vnáší MisterKent dotazem, kde v podmínkách autor vidí, že je provoz více předplatných tímto způsobem vůbec povolený, a siva7 dodává, že projekt funkčně nahrazuje podnikové funkce na spotřebitelských tarifech, což se Anthropicu kvůli cenám API nejspíš líbit nebude.

Pro toho, kdo provozuje jednoho agenta na jednom stroji, je to zatím zbytečnost — a právě tak to říká i samotný web Fleetlayeru.
