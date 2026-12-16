# 50905922
**Perplexity přidala prohlížeč do Agent API**

Hacker News · gmays · 15. prosince 2026, 16:13 · 91 bodů / 57 komentářů · [diskuse](https://news.ycombinator.com/item?id=50905922)

Perplexity rozšířila své Agent API o funkci Browser, tedy možnost, aby její agent ovládal vlastní prohlížeč a sám procházel weby místo spoléhání na vyhledávací API. Firma to oznámila na svém blogu, kde ukazuje několik příkladů použití. Diskuze na Hacker News se ale rychle stočila k jiné otázce: co na tom vlastně Perplexity přináší nového.

První reakce jsou skeptické. „Claude, OpenAI, T3 code, hell even my startups harness can do the same thing already," napsal uživatel frabjoused a naznačil, že stejnou věc už dnes zvládne leckdo. Podobně to vidí nanomader, který váhá mezi tímto řešením a „computer use" od Codexu, a osobně dává přednost druhému, protože běží v jeho vlastním prohlížeči. Jiný komentující (dhruv3006) do diskuse vložil srovnávací čísla pro GPT-6.2 Sol (75,1 % za 0,60 dolaru na úkol) a OpenAI computer use (66,5 % za 0,49 dolaru) a ptá se po dalších benchmarcích.

Druhá linka kritiky míří na dopady na samotné weby. mritzmann poznamenal, že hned první příklad na stránce je důvod, proč je GitHub a další stránky neustále přetížené. spiderfarmer přidal, že kvůli tomu nelze věřit ani výkonnosti online reklam, a fg137 sucho dodal, že by stačilo použít API a získat stejná data rychleji a efektivněji.

Velký prostor dostalo téma CAPTCHA a přihlašování. aurareturn míní, že agentní prohlížeč do roka nepřežije, protože webů s ověřením rychle přibývá a modely se u nich zastaví. tasoeur oponuje zkušeností, že meta agent Muse v mobilní aplikaci hravě prošel třemi různými CAPTCHA za sebou, a unitedfirmware sází na lokální modely, které se dají doladit tak, aby ověření zvládaly. jasonriddle ale upozorňuje na praktičtější problém: pokud web agenta pustí, jak má bezpečně předat heslo nebo passkey a jednorázový kód? A proč by to vůbec dělaly, když jim agenti zatěžují stránky scrapingem. Alexander9 namítá, že na vlastním počítači s běžnou IP adresou narazíte na CAPTCHA jen zřídka a weby zůstanou dostupné.

Nejdelší vlákno se týká samotné Perplexity. cmiles8 se ptá, jakou hodnotu dnes firma ještě přináší — nevlastní vyhledávání, nedělá foundation modely, nemá hardware ani vlastní infrastrukturu a agentní prohlížení podle něj narazí na obranu webů proti cizím AI. 0gs shrnul otázku ještě stručněji: „kde je vlastně tržba?" mbesto přiznal, že Perplexity dřív používal jako jedno okno pro všechny špičkové modely, po kauze s ochranou soukromí už ne. wqtz si dokonce tipuje, kdo firmu koupí, a vsází na Databricks nebo Google, což by podle něj byla ironická PR událost vzhledem k dřívější nabídce Perplexity odkoupit Chrome.

Na okraj se objevil i stížnost na kvalitu lokalizace. TazeTSchnitzel píše, že všechny ukázkové widgety na stránce se mu automaticky přeložily do švédštiny a působí jako špatný strojový překlad, zatímco samotný text zůstal anglicky — u firmy, která je tak posedlá AI, to považuje za varovný signál. trollbridge se pak jen krátce optal, jak se to liší od pluginu omp browser.

Z diskuse zbývá dojem, že samotná funkce nikoho nepřekvapila — překvapivější je spíš otázka, jestli má Perplexity v době, kdy prohlížečové agenty nabízí každý, ještě nějakou výhodu.
