# 50717029
**Claude má pětiminutovou cache, GPT třicetiminutovou. Na pauzách to stojí peníze**

Hacker News · danvdb · 1. prosince 2026, 17:27 · 359 bodů / 161 komentářů · [diskuse](https://news.ycombinator.com/item?id=50717029)

Třicet dní provozu coding agentů ukázalo, jak drahé jsou pauzy na kávu. Z celkového účtu za Claude padlo 23,1 % na obnovu prompt cache, která expirovala, zatímco vývojář byl pryč, u modelů GPT to bylo jen 9,3 %. Rozdíl přitom nedělá ceník, ale časovač: Claude drží cache ve výchozím nastavení pět minut, GPT-6.1 Sol třicet minut.

Odkazovaný rozbor firmy Requesty to dokládá na extrémním příkladu: osmiminutová pauza u 210tisícového kontextu Opus 5.5 promění čtení cache za 0,04 USD na zápis za 1,05 USD. V pásmu pauz mezi pěti a třiceti minutami tak Claude ztrácí 15,2 % účtu, GPT jen 0,8 %. Jako řešení autoři testovali delší hodinovou cache za dvojnásobek ceny zápisu i chytré udržování session v teple, zkrácení pauz a vědomou volbu delšího TTL.

Nejživější linka diskuse se točí kolem samotného článku. Uživatel refulgentis ho shrnuje do tří vět a stěžuje si, že uměle psané texty jsou vyčerpávající zdlouhavostí a tváří se vědecky, ačkoli pointa je prostá: kdo si u Claude odskočí na déle než pět minut, platí znovu za celou cache. Uživatel cespare přitakává, že umělý původ poznal už z formulace titulku, a uživatel vikramkr nabízí ještě úspornější verzi o zásahu do peněženky po každé delší prodlevě.

Druhá linka řeší, koho se to vlastně týká. Uživatel bensyverson se ptá, zda Claude Code neběží na hodinové cache, a uživatelé extr a qwertox vysvětlují rozdíl mezi předplatným a API: hlavní agent na předplatném má hodinu, jeho subagenti většinou pět minut, zatímco API jede celé na pěti minutách. Uživatel viccis to poznává z praxe, když střídal čtyři nebo pět chatů a u každého hlídal pětiminutové okno, jinak každá odpověď cache znovu stavěla.

Zbytek vlákna hledá únikové cesty. Uživatel julianlam připomíná lokální modely, u nichž lze key-value cache dokonce uložit na disk a po restartu ji nahrát bez plného přepočtu kontextu. Uživatel theanonymousone se ptá, kde se délka cache u jednotlivých providerů vůbec dá najít, a dostává odpověď, že ji málokdo publikuje spolehlivě a nejlepší je změřit si ji z vlastní fakturace. Praktický tip přidává uživatel superjan: pustit agenty ve virtuálním stroji s vlastní větví, aby nečekali na schválení a šli snadno restartovat.

Kdo platí API za dlouhé coding session, měl by si do rozpočtu připsat i čas strávený čtením diffů.
