# 51141956
**Levné modely překonávají Opus 5.5 v kódování**

Hacker News · sexy_seedbox · 1. leden 2027, 03:27 · 66 bodů / 10 komentářů · [diskuse](https://news.ycombinator.com/item?id=51141956)

Nezisková laboratoř PathGuided vydala preprint, podle něhož tři levné modely překonaly Claude Opus 5.5 na sadě 28 kódovacích úloh. DeepSeek V4.1 Flash od oficiálního poskytovatele skočil z 77,4 % na 97,6 %, Muse Ember 1.1 z 67,9 % na 94,0 % a Mistral 5 Flash z 79,8 % na 94,0 %, zatímco Opus 5.5 měl bez pomoci 92,9 % (78/84) a scénář s průvodcem u něj autoři vůbec nenaměřili. Průměrný posun přes všech sedm tras činí +18,5 procentního bodu.

Zásah nebyl v modelu, ale v obalu kolem něj: tenká běhová vrstva `@pathguided/pi-modulator` rozšiřuje open-source agenta Pi o deklarativní JSON profily. Místo dlouhého úvodního promptu přidává nápovědy až ve chvíli, kdy se něco pokazí — přerušený zápis souboru, záplatování souboru shellem místo editoru, zelené testy bez prohlédnutého diffu — a na konci nechá model po novém self-review opravit vlastní práci. Váhy se netrénovaly a větší model se nevolal. Většina běhů (80,9 %, u oficiálního DeepSeek 66 z 84) skončila právě tímto sebehodnocením a omezenou opravou, takže studie měří celý řetěz, ne jen prostřední nápovědy.

Diskuse se točí kolem toho, čemu vlastně vítězství věřit. howunfortunate míní, že chybějící sloupec pro Opus s průvodcem dělá výsledek bezcenným: „Je to hodně podobné záměrnému benchmaxxingu — vyladit se na validační sadě a pak slavit vítězství nad modelem trénovaným normálně." Espressosaurus dodává, že hodně by záleželo i na tom, kdyby Opus dostal stejný harness v Claude Code nebo v jeho rozšíření pro VS Code.

Aurornis je nejostřejší: text působí jako vygenerovaný AI a klidně mohl být i celý experiment. Vadí mu, že 28 úloh je privátních, tedy nepřezkoumatelných, a že Opus je na 93 % prakticky nasycený — „při tom tempu je benchmark nasycený a rozdíly ztrácejí smysl". Poukazuje i na podivnou poznámku, že cena a čas u DeepSeeku a Emberu pocházejí z jiného, samostatného kola. Jeho verdikt: „Vytvořit si vlastní malý benchmark, držet ho v soukromí a pak vyhlásit vítězství — to mi pozornost nezíská."

Proti tomu stojí spwa4, kterému přijde pozoruhodné, že „jsme rok 2027 ukončili s tím, že modely s otevřenými váhami mají v podstatě polovinu nabídky Anthropicu, v inteligenci i ceně; Haiku jsou překonané úplně". Připomenul ale, že pro vlády, banky nebo kyberbezpečnost cena často nerozhoduje a přístup Anthropicu k firemním interním věcem si vyšší cenu ospravedlní sám. devmor k tomu přidává zkušenost z posledních měsíců: DeepSeek 4.1 s revizními kontrolami od Google Hydrogen mu přijde srovnatelně užitečný jako Opus 5.5, a to za zlomek ceny.

Objevují se i otázky, proč je referencí právě verze 5.5, když je venku 5.6, a proč v seznamu chybí Sonnet a Haiku (RomanKornev). ricardobeat na to reaguje zkušeností, že 5.5 je lepší než 5.6, protože „neodmítá ani nesabotuje půlku úkolů". tonyhart7 se ptá, co je vlastně Guided Pi a proč by se stejný postup nedal použít na Opus. Na to částečně odpovídá projekt sám: v malém případu s SQL:2011 temporal tables v PostgreSQL 17 dával harness i na 28 z 28 kontrol, s Opusem se to ale ve studii nezkoušelo.

Z čtení zbývá rozdělení dvou věcí: že levné modely s průvodcem dokážou dohnat dražší konkurenci, je podložené čísly, ale dokud zůstane sada úloh soukromá a Opus nedostane stejný obal, zůstává to slibný signál, ne prokázané vítězství.
