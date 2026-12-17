# 1ymgwos
**QuasiRay: Astra a Gemini Neon zrychlily ray tracing pomocí Gaussovy aproximace**

r/singularity · u/heisdancingdancing · 16. prosince 2026, 19:32 · 451 bodů / 66 komentářů · [diskuse](https://www.reddit.com/r/singularity/comments/1ymgwos/)

Projekt QuasiRay staví real-time generalizovanou aproximaci ray tracingu na Gaussově rozdělení — místo klasického výpočtu po paprscích pracuje s aproximací světla jako s gaussovskými objemy. Na ukázce se podílely GPT-6.3 Astra a Gemini Neon a výsledky ze snímků ovoce vypadají na první pohled jako klasické path tracingové rendery. Kód je dostupný open-source v repozitáři jordan-gibbs/QuasiRay a autor v diskusi přidal i živé demo na quasiray.pages.dev.

Právě zkouška dema v komentářích dominuje. Nejvýše hodnocený příspěvek patří uživateli u/Fast-Satisfaction482, který po vyzkoušení napsal, že to vypadá „ohromujícím způsobem dobře“. Podobně reagují i další: u/SparseSpartan mluví o tom, že je to „opravdu působivé“ a ať autor pokračuje, u/vasinl dodává, že to „vypadá tak realisticky“. Někdo si ale stěžuje na technické mouchy — u/dergachoff hlásí, že v prohlížeči Zen (Firefox) běží jen statický náhled a na iPhonu u/Reddit_User_Original demo nejede vůbec.

Diskuse se rychle stočila k otázce, co je na tom vlastně nového. u/injectitpussy se ptá „anglicky pro ty tupější“, proč to vůbec souvisí se singularitou, a u/chuck_the_plant jde ještě dál: nástroje prý jen reprodukovaly známé metody, tak co je na tom nového — „jdi domů, bote“. Věcnější námitku vznáší u/Rhkellz, který srovnává přístup s radiance cascades a ptá se na spotřebu paměti a dynamické scény: doba na snímek podle něj zatím nevypadá dost rychlá vedle ReSTIR a realtime path tracingu, aby ospravedlnila případnou vysokou cenu za uložení dat, problémy s přesností, flickeringem a kvantizací.

Zbytek vlákna řeší praktické detaily. u/hiddensonyvaio se ptá, jestli by Gaussian splatting mohl nahradit klasické polygonální renderování ve hrách, u/guy_with_no_reddit chce vědět, jestli je vstupem mesh, nebo splat soubor, a u/AndrewH73333, zda je světlo zapečené, nebo by se přizpůsobilo v reálném čase, kdyby se ovoce pohnulo — odpovědi na tyhle otázky v balíčku nezazněly. u/Oriuke shrnuje přání komunity do jedné věty: potřebujeme AI ray tracing pro hry bez ztráty výkonu. A u/Tkins přidává zkušenost s kombinací modelů: Astra 6.3 namíchaná s Neon je prý „šíleně silná“.

QuasiRay tedy není průlom, který by komunitu přesvědčil na první pohled, ale demo je natolik působivé, že se většina sporu točí kolem toho, jestli jde o skutečně novou metodu, nebo jen o dobře odprezentovanou kombinaci známých technik.
