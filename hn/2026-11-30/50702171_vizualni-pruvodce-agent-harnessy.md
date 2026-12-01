# 50702171
**Vizuální průvodce agenty: stejný model, čtyři úplně jiní asistenti**

Hacker News · mariuz · 30. listopadu 2026, 17:45 · 219 bodů / 39 komentářů · [diskuse](https://news.ycombinator.com/item?id=50702171)

Stejný jazykový model se v různých prostředích chová jako čtyři úplně jiní asistenti. Tvrdí to Maarten Grootendorst, který v průvodci rozebírá čtveřici harnessů Pi, OpenCode, Hermes a OpenClaw. Každý má přitom vlastní filozofii: Pi sází na minimalismus, OpenCode na sdílený server, Hermes na vracení dovedností do paměti a OpenClaw na desítky chatovacích kanálů.

Průvodce staví na edukativním harnessu TinyAgent, který autor napsal se spoluautorem ke knize o AI agentech. Jde o zhruba šest set řádků v Pythonu, na nichž ukazuje základní smyčku uvažuj, jednej a pozoruj, kterou pak používají i produkční systémy. Samotný model je v jeho pojetí jen bezstavový stroj na text, teprve harness z jeho tokenů dělá akce, drží sezení, volá nástroje a hlídá mantinely. K rozboru přikládá přes třicet vlastních vizualizací a pevné snapshoty verzí, aby šel celý experiment zopakovat i za rok.

Nejživší spor se vede právě o minimalismus Pi. Uživatel slopinthebag se diví, jak může být minimalistické jádro velké přes sto tisíc řádků, když chybí i docela běžné věci jako subagenti, a uživatel westoncb se přidává se stejnou otázkou. Uživatel 1broseidon to vysvětluje filozofií postav si vlastní harness bez stavby smyčky agenta: jádro je schválně malé, aby se na něm dalo stavět, důkazem je prý i OpenClaw, který na základu Pi vyrostl v obří automatizovaný rámec.

Na to navazuje druhá linka o schopnosti Pi přepisovat samo sebe. Uživatel PaulKeeble popisuje jako hlavní superschopnost to, že agent dostane návody a nástroje k úpravě vlastního harnessu, ať už zvenku, zevnitř, nebo na požádání. Právě úspornost promptu a nástrojů podle něj rozhoduje o ceně úkolu i šanci na úspěch, takže Pi nebývá u žádného modelu první, ale drží se ve špičce. Uživatel tabith dodává, že si Pi vybral pro dlouhoběžící chatovací systém právě kvůli obnovování sebe sama napříč sezeními, zatímco uživatel 2001zhaozhao namítá, že totéž dnes umí jakýkoli harness, když nástroje dodá MCP a agent si umí psát pluginy.

Zbytek vlákna řeší limity, které vizualizace nezachytí. Uživatel AyishikD se ptá, co si který harness počne se zastaralou pamětí, když model po změně zvyku dál trvá na staré verzi příběhu, třeba cestě do práce autobusem místo metra. Uživatel lvl256 by zase chtěl hlavně harness, po kterém ho nevyhodí z předplatného, na což přicházejí tipy na jiné nástroje i povzdech, že plně v souladu s podmínkami budou jen firemní řešení. Objevují se i prosba o zařazení Pydantic AI, poznámka, že Hermes se chová dost proměnlivě podle nastavení, a praktická odbočka k vestavěnému vývoji, kde je podle uživatele PaulKeeble nejlepší dát agentovi rovnou debugger a skutečný hardware místo emulace.

Z průvodce i diskuse tak vychází stejné ponaučení: o chování agenta nerozhoduje jen model, ale z velké části právě harness kolem něj.
