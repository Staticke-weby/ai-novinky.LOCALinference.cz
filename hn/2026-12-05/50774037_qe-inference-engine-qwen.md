# 50774037
**Qe: vlastní CPU inference engine pro Qwen3.8-Flash-Next**

Hacker News · haschka · 5. 12. 2026, 15:41 · 30 bodů / 10 komentářů · [diskuse](https://news.ycombinator.com/item?id=50774037)

Projekt Qe je inference engine postavený pro jediný model, Qwen3.8-Flash-Next, a ručně vyladěný pro jediný stroj: Intel Core Ultra 7 265 se 128 GB DDR5 a bez GPU. Není to fork llama.cpp ani obal nad ním — GGUF reader, kvantované kernely, router pro MoE, attention indexer, draft head, vision tower i OpenAI-kompatibilní HTTP server jsou v repozitáři napsané v čistém C17. Engine linkuje jen libpthread, libm a libdl.

Naměřená čísla slibují zhruba dvojnásobek proti llama.cpp na stejném checkpointu a stejném hostiteli: prompt ingestion 87–93 tok/s proti 51 tok/s (1,7–1,8×), greedy generování 15,3–15,6 tok/s proti 7,65 tok/s (2,0×) a ještě 14,5 tok/s při 128 tisících tokenech kontextu. Zpracování fotky 640×480 trvá 1,0 s místo 2,1 s, u velkého 5760×2160 screenshotu je rozdíl jen 69 proti 77 sekundám. Zrychlení podle autora nepochází z chytřejších obecných kernelů, ale z toho, že kód byl psán proti měřením konkrétního stroje: čip má osm rychlých P-core a dvanáct pomalých E-core, takže práce se už nedělí na stejné díly, ale rozdává z atomického čítače, a rychlé jádro prostě ujde víc řádků.

V diskusi autor upřesnil, jak projekt vznikl: Qwen3.8-Flash-Next běžící lokálně dostal za úkol napsat inference engine sám pro sebe, a dostal se až tak daleko, že na jeho stroji porazil llama.cpp. Zbytek pak vznikával ve spolupráci s Claudem, s jediným cílem — nejrychlejší engine pro tenhle konkrétní počítač.

Reakce jsou převážně uznale technické. Uživatel Root_Access píše, že by si s tím rád pohrál, ale nejdřív by to musel rozchodit na svém GB10 s ARM a CUDA: „Stavím věci od nuly a neuznávám závislosti ani prostředníky, takže mám z tvého buildu respekt.“ Sám sobě pak odpovídá pointou, že když člověk začne od základů a postaví jen to, co potřebuje, takovéhle výsledky má dostávat pokaždé.

Uživatel pcthrowaway přidal poloviční vtip: „Možná by na to měl kouknout i Gemini nebo Kimi, protože Claude má pověst, že LLM projekty sabotuje.“ Hned to zmírnil poznámkou, že evidentně moc nezabránil, ale druhý názor by prý stál za to. Většina vlákna se ale od Qe odklonila k modelům samotným — omucuarcu popisuje, že na investorskou analýzu firem podle 27bodového checklistu používá Qwen 3.6 35B jako nejbližší kvalitu k Sonnetu 5.5, zatímco u Qwen 3.8 a 4.0 vidí „výsledky rozházené všude možně“ a pomalejší běh. mycall na to navrhuje nechat několik lokálních modelů navzájem známkovat analýzu a iterovat, dokud se skóre neustálí.

Zajímavější než samotné benchmarky je tak možná metodika: každé rozhodnutí o rychlosti má vlastní měřicí nástroj a každá volba, která mohla ubrat kvalitu, je přepínač změřený proti tomu, co nahradila.
