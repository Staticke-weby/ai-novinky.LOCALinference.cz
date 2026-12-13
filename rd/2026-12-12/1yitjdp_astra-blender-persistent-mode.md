# 1yitjdp
**Blender a persistent mode: z jedné fotky draka vznikla celá scéna**

r/ChatGPT · u/Delicious-Shower8401 · 12. prosinec 2026, 03:54 · 1415 bodů / 153 komentářů · [diskuse](https://www.reddit.com/r/ChatGPT/comments/1yitjdp/)

Astra 6.3 dostala v Blenderu za úkol rekonstruovat celý záběr z jediného referenčního obrázku a autor testu to nechal celé na ní v takzvaném Persistent Mode. Přes open-source Hermes Agent připojil model k Blender MCP, službě Meshy AI na generování 3D a k obrázkovým generátorům jako Nano Banana 3. Z fotky červeného draka s bohatým povrchovým detailem vznikla scéna, kterou by autor bral jako výchozí bod pro sochařinu nebo přípravu detailního 3D tisku.

Postup byl podle něj překvapivě samostatný: Astra nejdřív vytvořila čistý obrázek draka na neutrálním pozadí, sama dogenerovala chybějící pohledy a ty poslala do Meshy 7.5 v režimu Ultra 4K. Geometrie si prý zachovala množství jemných detailů. Následně model vyčistil mesh, poskládal scénu, osadil lucerny a světla, doladil kameru a hloubku ostrosti a vygeneroval si i vlastní HDRI mapu okolí — to autora zaskočilo nejvíc. Stejně tak stínování dopadlo blízko předloze.

Zajímavý je i výsledek optimalizace renderu. S původním nastavením trval klip v Cycles na RTX 5080 tři hodiny, po zásahu Astry hodinu, a to bez viditelného poklesu kvality. Celý běh spotřeboval zhruba 50 procent pětihodinového limitu na plánu Max.

Diskuse se ale brzy stočila k otázce, kdo vlastně odvedl práci. Nejhlasitější námitka patří u/__O_o_______, který se ptá, kolik stojí Meshy, protože ta podle něj dělá skutečnou těžinu a Astra jen připravuje podklady. Podobně u/Demien19 reaguje na výčet nástrojů: „jaký má pak Astra smysl, když bylo všechno vygenerované jinde?“ A u/soulo222 to shrnuje stručně: „Většinu práce udělalo Meshy, to není tak působivé.“ u/dantemp dodává, že Meshy a Tripo zvládají slušné 3D modely už nějakou dobu, a probudí se, až model vytesá sochu od nuly.

Proti tomu stojí zkušenosti z praxe. u/3WordPosts píše, že za jediný večer převedl všechny firemní technické výkresy na plné 3D modely — přes sto assetů, křížově ověřených s reálnými fotkami, včetně kloubů a explodovaných pohledů pro zákazníky. „Blender dovednosti jsou fakt působivé,“ uzavírá. u/Adventurous_Intern_1 má podobný dojem: „moje pipeline šla z nuly na god mode, Astra je až moc dobrá a zároveň děsivá.“

Do třetice přišla skeptičtější linka k charakteru modelů obecně. u/slakmehl míní, že nové modely jsou úžasné v technickém, řemeslném uvažování, ale zoufale špatné v opravdové kreativitě — první prý roste bez omezení, druhé zůstává v očistci. Objevily se i poznámky k přístupu: u/ISSAvenger má plán Pro 200 a pořád jen 6.2, u/NigeriaBoi420 připomíná, že autor je na Maxu, a u/DEMIG0DX předpovídá, že za týden bude model zase „na nic“, protože čerstvě vydané verze bývají nejlepší.

Navazující příspěvek 1yjcx6j pak ukazuje vánoční 3D web, který v persistent mode spotřeboval 20 procent týdenního limitu předplatného Pro — a vlákno se shoduje, že jsme u něčeho, co vypadá jako milník.
