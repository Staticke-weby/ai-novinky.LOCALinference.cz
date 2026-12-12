# 1yikyur
**Casual Exo2Ego udělá z jediného záběru zvenčí first-person video**

r/StableDiffusion · u/MLShih · 11. prosince 2026, 21:03 · 500 bodů / 39 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yikyur/)

Jeden z autorů představil Casual Exo2Ego, model, který z běžného third-person klipu vyrobí záběr z pohledu člověka ve scéně. Systém nejdřív odhadne, kde běžec stojí a kam se dívá — v ukázce to znázorňuje tyrkysový frustum a žlutá šipka — a z této informace pak generuje first-person video pomocí modelu MiniMax H3. Funguje to i ve chvíli, kdy se kamera, která běžce natáčí, sama pohybuje; autoři ukazují parkour a další příklady. Kód, váhy modelu, lokální demo i paper jsou veřejně dostupné.

Celý balíček je vlastně jen oznámení s odkazy — web s dalšími ukázkami, GitHub s quick startem a Hugging Face s váhami. Externí článek se načetl jen částečně, takže technické detaily z něj v diskusi nezazněly.

Nejvýš hodnocený komentář od u/FrozenFirebat jde rovnou k věci: „Víme, k čemu je to užitečné. Giggity." Hned ale přidává vážnější nápad — vyrenderovat scénu zvlášť pro každé oko a dostat VR efekt. u/PuckElectra má konkrétní plán: chce zkusit slavný zápas Muhammada Aliho s Georgem Foremanem z roku 1974, „Rumble in the Jungle". u/klop2031 zase přemýšlí, co by říkala kniha, kdyby model dostal video někoho, kdo si čte.

Praktická část vlákna se točí kolem hardwaru a ComfyUI. u/me0here se ptá, jestli existují ComfyUI workflows a jestli to není mimo dosah spotřebitelských GPU; stejnou otázku opakují u/jeff_coleman, u/Karumisha i u/Radiant-Photograph46. u/the_bollo upozorňuje, že to vypadá jako Linux-only, takže je potřeba WSL. u/kamilr641 chce vědět něco zásadního: volá lokální demo MiniMax H3 na backendu, nebo se first-person view opravdu generuje na vlastní kartě? Odpověď by podle něj rozhodla, jestli je potřeba účet a klíč, nebo to běží plně offline — v balíčku ale nezazněla.

Zajímavý je i pokus u/Striking-Long-2960, který celou pipeline na svém stroji neutáhne, ale dokázal „zfalšovat" první frame — a výsledek prý vypadá „trippy". u/Critical_Concert_689 přiznává, že mu hlava nebere, jak ego-pohled obsahuje informace z budoucnosti exo-pohledu a jak se plní daty, která v původním záběru vůbec nejsou, a ptá se, jestli se předkonvertovává každý frame. u/rookan by zajímalo, kolik GPU hodin trénink stál a jestli to zvládne jeden člověk za pár tisíc dolarů na pronajatých kartách.

Zbytek vlákna je směs nadšení a vtipů — od „Okay wtf that's just nuts" po u/Netsuko, kterého fascinuje, jak rychle se to celé vyvíjí, a konstatování, že jsme už za hranicí toho, čemu by ve sci-fi filmu nevěřil.

[Zpět na index](00-index.md)
