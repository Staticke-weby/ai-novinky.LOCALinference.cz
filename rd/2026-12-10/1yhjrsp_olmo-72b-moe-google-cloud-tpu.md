# 1yhjrsp
**Další Olmo: 72,6B parametrů, 4,1B aktivních, trénink na 3072 TPU**

r/LocalLLaMA · u/TKGaming_11 · 10. prosince 2026, 15:17 · 1129 bodů / 223 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yhjrsp/)

Google Research na NeurIPS 2026 v Atlantě ukázal model se 72,6 miliardy celkových a 4,1 miliardy aktivních parametrů, který vznikl plně otevřeným tréninkem na 3 072 Cloud TPU. Za modelem stojí Ai2 ve spolupráci s Google Research a Google Cloud a přednáška na stánku nesla název „Beyond Open Weights: Training a fully-open 72B MoE Olmo“ s Maxem Sapem a Akshitou Bhagiou z Ai2. Nejde o novou Gemmu, ale o další generaci Olmo.

Potvrdil to přímo zástupce Ai2 v diskusi: model bude multimodální a plně otevřený, s každým tréninkovým checkpointem i trénovací datovou sadou ke stažení pro studium a fine-tuning. Víc podrobností Ai2 slibuje oznámit v novém roce, vydání se tak čeká začátkem roku 2027. Odkaz na firemní blog k oznámení přidal i oficiální účet Ai2.

Většina vlákna začíná omylem, který příspěvek sám naznačil otázkou „Potential new Gemma model?“. Nejvýše hodnocený komentář u/Kahvana to uzavírá věcně: „Ai2 je zmíněné, takže to trénovali na Google TPU. Nepředpokládám, že jde o Gemmu.“ u/Gohab2001 k tomu přidává obrázek s tím, že na novou Gemmu si lidé musí ještě chvíli počkat, a u/Cool-Chemical-5629 si představuje zvědavce, kteří přijdou k stánku nadšení z Gemmy, a odejdou s otázkou, kdy teda vyjde Gemma 5.

Reakce na velikost modelu jsou nadšené hlavně u lidí s malým hardwarem. Podle u/ps5cfw jde o ideální velikost pro majitele 64 GB RAM a 16 GB VRAM, případně i pro kombinaci 96 GB a 8 GB VRAM; u/starkruzr vidí rozumné nasazení na jednom Sparku ve vyšší kvantizaci a u/Balance- zase na čipech se 144 GB nebo na 95GB TPU v5p. u/a_beautiful_rhind je opatrnější a 4,1 miliardy aktivních parametrů mu „leze do cesty“, u/stoppableDissolution by uvítal víc aktivních vah, i když chápe, proč je jich tolik.

Nejzajímavější technický detail přinesl u/Fluxing_Capacitor, který byl u stánku: model kombinuje pozornost v poměru 7:1 mezi KDA a plnou pozorností, zvládá text i obraz a na základním modelu ukazuje benchmarky na Paretově hranici poměru výkonu a tréninkového výpočtu. Ai2 prý předvedlo „emergentní modularitu“ — experty pro určitý úkol se seskupují místo náhodného rozložení. Když odstranili 85 procent vah a nasadili desetimiliardovou podmnožinu, model si udržel 97 procent výkonu na MMLU, což naznačuje, že by šlo hostovat jen relevantní experty, třeba ty na kód.

Zbytek diskuse se motá kolem očekávání od otevřené vědy Ai2: u/idyetilpib doufá v konkurenceschopný model s poctivým open science přístupem, u/Thrumpwart by uvítal úspornější KV cache, která mu u Gemmy vadila, a u/dampflokfreund sní o pětiapůlmiliardové aktivní variantě s engramy, která by běžela všude. Ostatní se vracejí k jedné věci: kdo čekal novou Gemmu, ten si počká — a dostane mezitím nejotevřenější velký MoE od Ai2.
