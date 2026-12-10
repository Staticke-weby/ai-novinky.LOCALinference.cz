# 1ygi0q2
**Geiru uzly propojí Motion Context s vlastní ComfyUI sadou**

r/StableDiffusion · u/roychodraws · 9. prosinec 2026, 06:05 · 408 bodů / 83 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1ygi0q2/)

Roychodraws vydal uzel Geiru Motion Context Adapter. Ten sám zavolá všechny uzly z jeho sady, takže je uživatel nemusí ručně zapojovat do workflow, a zároveň překládá informace z Motion Context do podoby, které jeho nody rozumí — obě sady sice dělají podobné věci, ale fungují jinak. Kód je na GitHubu v repozitáři roycho87/geiru_context_suite, vysvětlení k použití začíná ve videu ve 2:20. Post je označený jako Resource Update.

Smyslem uzlu je zbavit uživatele volby mezi dvěma balíčky. Kdo pracuje s Nikolovou sadou, nemusí podle autora nic měnit — vezme jen specialitu, kterou si Roycho zvolil (degradation protection), a aplikuje ji na workflow, které už má postavené. Do budoucna mají oba autoři vylepšení předávat přes tento uzel oběma směry. Poděkování za swap workflow patří LucianoCirino a jeho repozitáři h3-side-by-side-chain.

Diskusi ale stejně jako obvykle odnesl humor. Nejvýše hodnocený komentář od u/Admirable_Snake paroduje projev Donalda Trumpa: „StableDiffusion mods — tremendous mods, some of the best mods. Some of them are watching this post right now. Very powerful people. They could remove this post, but they won't. They're too smart for that." Navazuje historkou o lidech, kteří k němu přicházejí se slzami v očích, že takovou moderaci ještě neviděli, a uzavírá, že nikdo nemaže posty lépe.

Druhá linka se týká samotného videa. u/etupa vzkazuje, že hloupé vtipy jsou přesně to, co svět potřebuje, a děkuje za otevřenost — jen dodává: „give TSC his GPU back D:<". Na stejném principu stojí i u/Rheumi, který se ptá, jestli existuje návod k instalaci a použití, který není „distracting", a u/bonobomaster si pod videem všiml něčeho jiného než má: „I know, I'm supposed to look at her rack but dude... you have to do something about those pterodactyl elbows! :D". Zmatení kolem videa potvrzuje i u/LaziestSnorlax: „Yes, this is just as distracting but not as distracting. I still learned nothing."

Věcná část vlákna je překvapivě krátká. u/GlenGlenDrach se ptá, jestli stačí uzel vložit do libovolného multiclip workflow a on „magicky" opraví, co je potřeba — sám přiznává, že mu sada připadá nad jeho chápání, a neví, jestli musí použít původní a velmi složitý workflow z videa. Odpověď v podstatě nabízí u/MastMaithun, který dosud degradation protection dělal ručně: „I was literally doing this by shoving all the nodes into a subgraph and then calling it degradation protection lol. Glad there is a single node now." u/Goldie_Wilson_ se zase ptá, jestli jsou pohyby ve videích opravdu generované, nebo jde o character swap hotového videa, a u/Netsuko hlásí, že na Roycho workflow staví vlastní snadno použitelný celek a přidává k němu uzel pro paper Probabilistic Transformers for Generative Models.

Pro kohokoli, kdo Roycho sadu dosud obcházel kvůli složitosti, je tedy novinkou hlavně to, že odpadá ruční propojování: jeden uzel má stačit na to, aby si stávající workflow ponechal a přidal k němu jen ochranu proti degradaci.
