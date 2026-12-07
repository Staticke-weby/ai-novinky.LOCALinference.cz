# 1yelnyp
**Amazon začal blokovat Claude. Agent narazil na bot detekci**

r/ClaudeAI · u/Pocro_ · 6. prosinec 2026, 22:46 · 247 bodů / 69 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yelnyp/)

Claude odmítá pracovat s Amazonem. Uživatel u/Pocro_ chtěl jen porovnat dva produkty — neobjednával, potřeboval zkontrolovat dva inzeráty a srovnat je s dalším nabídkou stejného zboží, o které mluvil dřív v konverzaci. Model mu to zamítl v běžném chatu i v režimu Duet s tím, že Amazon blokuje jeho prohlížeč. Přiložený snímek obrazovky ukazuje odmítnutý požadavek; autorův komentář k tomu byl jediný: „Divoké.“

Komunita se neshoduje na tom, kdo přesně blokuje koho. u/burritocmdr narazil na stejný problém a podle jeho zkušenosti Claude tvrdí, že blokuje jeho vlastní rozšíření. Automatický souhrn vlákna po padesáti komentářích ale přidává konkrétnější stopu: v `robots.txt` Amazonu má být uživatelský agent Claude explicitně odmítnutý a Anthropic se na rozdíl od některých jiných firem rozhodl to respektovat. Proto Claude slušně odmítá, i když by technicky mohl.

Hlavní vysvětlení je peněžní. Nejvýše hodnocený komentář u/xondk píše, že ho to nepřekvapuje: „dovedu si představit, kolik provozu AI agenti navíc způsobují — provozu, který neumí zpeněžit stejně jako lidský.“ u/Acid_Viking je konkrétnější: agenti obcházejí sponzorované nabídky, takže Amazonu krájí příjmy z reklamy, a firma chce, aby lidé používali Alexu, ne cizího agenta, který může doporučit jiný obchod.

Diskuse se rychle stočila k ironii celé situace. u/Broken_By_Default napsal, že je úsměvné, jak AI firmy — Amazon nevyjímaje — blokují ostatní AI, přestože samy nejdřív stáhly celý internet na tréninková data. u/The_Tech_Director si stěžuje, že jim prodali agenta, který zvládne všechno, a pak každý uzavře svého agenta na vlastní web. u/CyberiaCalling to shrnul do předpovědi: brzy bude člověk předplácet tolik AI služeb jako dnes streamovacích — na nákup na Amazonu tu jejich, na shrnutí Gmailu zase Google.

Návody na obchvat přišly záhy. u/Indubioproreo_Dx doporučuje nainstalovat do Docker kontejneru openclaw, Chrome, Puppeteer, Playwright a instanci SearXNG — pak má AI „superschopnosti“ ovládat prohlížeč jako člověk. u/Tough_Percentage_707 posílá snímek, jak mu Playwright MCP s Claude Code funguje, u/GaBeRockKing radí nechat si napsat skript, který stahuje stránky přes curl s nenápadnými hlavičkami a dostatečně pomalým, náhodným tempem. u/ReasonableRegular325 přiznává, že jeho crawlery přebírají existující prohlížeč s předpřipravenými záložkami, ale po dobu běhu plně ovládnou počítač.

Zazněla i kritika samotného Amazonu. u/GaBeRockKing míní, že je plný zavádějících reklam, fake recenzí a levného čínského zboží s nesrozumitelnými popisy — doprava a vracení zboží prý zůstávají špičkové, ale vyplatí se hledat jinde a na Amazon chodit až pro finální nákup. u/Enough_Chart_7317 to zkrátil: „Prostě nenakupujte na webu plném levného odpadu.“ A u/BlueOlivePie dodal, že on tedy Amazon blokuje už roky — přes uBlock Origin.

Pro čtenáře z toho plyne jednoduché poučení: čím víc práce AI agenti zvládnou, tím tvrději je budou weby zavírat za dveře — a obcházet to bude stát stále víc úsilí.
