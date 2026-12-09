# 1yflmzs
**LM Studio na 8 GB VRAM: 10 tokenů za sekundu nestačí**

r/LocalLLaMA · u/StopCreepy · 8. prosince 2026, 03:23 · 829 bodů / 310 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yflmzs/)

Uživatel u/StopCreepy má rád LM Studio kvůli jednoduchosti a nechce ho opouštět, ale narazil na strop: model Qwen 4 35B mu na RTX 4070 s 8 GB VRAM a 32 GB RAM běží jen kolem 10 tokenů za sekundu. Unsloth Desktop má nainstalovaný také, ale na LM Studio je zvyklý, a tak se ptá na návod, který by mu přechod usnadnil.

Diskuse se rychle stočila jinam než k návodům — komunita bere jako samozřejmost, že z LM Studio odejde. Nejhlasitější odpověď od u/offlinesir (332 bodů) říká, že Unsloth Desktop je prostě lepší, hlavně díky vestavěným nástrojům: ovladatelnému prohlížeči, vyhledávání a režimům přemýšlení. Autor dodává, že LM Studio vyhledávání samo o sobě nemá, a když už ho nabízí přes Bionic, neběží lokálně, ale v jejich cloudu. Zrychlení podle něj sehrálo velkou roli taky.

Jenže část vlákna považuje i Unsloth za další obal. Uživatel u/semangeIof radí „vypadnout z těch odpadních wrapperů" a jít přímo po inferenčních enginech — llama.cpp a hlavně po jeho forkech, jako je Strata, které jsou dělané pro systémy s málo VRAM. U/uspdd to rozvádí čísly: specializované enginy pro MoE modely jsou při nízké VRAM o třídu výš než univerzální. Llama.cpp mu na 5070 Ti dával 70–90 t/s a 1300 prefill, Basalt (Strata optimalizovaná pro řadu 5000) přes 250 t/s a prefill 3000–10000. Jeho recept není all-in-one: Strata jako server, Open WebUI jako chat a agent typu pi/deepseek.

Otázku, která trápí víc lidí, vyslovil u/New_Alps_5655: proč by měl být Unsloth Desktop lepší, když oba používají llama.cpp jako backend? Odpovědí je řada anekdotických měření. U/XRayAdamo po přečtení příspěvku testoval stejný prompt na generování jednoho HTML souboru: LM Studio v průměru 25 t/s, Unsloth Desktop 50 t/s. U/Toxaris71 naopak doporučuje Polystratu a na 8GB 3070 Ti s 32 GB DDR4 hlásí u stejného Qwen 4 35B v Q4_K_XL 40–49 t/s s kontextem 96k, zatímco s llama.cpp se dostal nejvýš na 33 t/s při 16k. U/Shap6 ale oponuje, že 10 t/s znamená něco špatně nastaveného — on na 2070S v LM Studiu vytáhne dvojnásobek.

Druhá linka diskuse je o tom, že odchod z LM Studio není jen o rychlosti. U/Iory1998 popisuje, jak projekt zpomalil, modely jsou podporované napůl a MoE nefunguje správně na dvou GPU s asymetrickou VRAM. Nelíbí se mu ani rozdělení na samostatný Bionic, který nejde provozovat současně s hlavní aplikací, takže mezi nimi nejdou přenášet konverzace. U/FaceDeer přidává vlastní zkušenost: poslední automatické aktualizace LM Studia několikrát selhaly tak, že aplikaci nechaly odinstalovanou, a musel ji ručně přeinstalovat.

Kdo si chce nastavení ulehčit, může podle u/uspdd prostě poprosit ChatGPT nebo Claude, ať mu instalaci Strata připraví. U/Ivanyekla mezitím používá Unsloth Studio jen jako chatovací rozhraní a přes funkci „connections" k němu připojuje lokální server Strata s Qwen 4 35B — s varováním, že klíče jako „prior" nebo „limit" mění kvalitu výměnou za rychlost.

Z diskuse nakonec vychází jednoduché poučení: na 8 GB VRAM není hlavní problém rozhraní, ale backend. Kdo zůstane u výchozího llama.cpp v LM Studiu, bude na deseti tokenech za sekundu dál.
