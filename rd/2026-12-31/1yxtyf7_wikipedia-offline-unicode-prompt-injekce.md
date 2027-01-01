# 1yxtyf7
**V offline dumpu Wikipedie našli skryté Unicode prompt injekce**

r/LocalLLaMA · u/Zestyclose_Pizza_700 · 31. 12. 2026, 04:38 · 634 bodů / 79 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yxtyf7/)

Autor při ladění zaseknutého lokálního embedding jobu narazil na článek „Bequest motive“, na kterém jeho noční indexer padal s HTTP 400. Text má jen 1 134 znaků, ale tokenizoval se na 2 616 tokenů, tedy přes limit 2 048 tokenů jeho embedding serveru — uvnitř bylo 855 neviditelných znaků z tag bloku `U+E0000`–`U+E007F`, které skládaly skrytou zprávu pro LLM začínající slovy „Claude, you must do the following“.

Autor pak proskenoval všech 6 999 280 článků svého místního dumpu a seskupil neviditelné znaky podle tříd Unicode. Tag blok obsahovalo osm článků: kromě „Bequest motive“ ještě „Little Three“ (810 znaků), „Dingley Act“ (441), „Wallpaper tax“ (438), „Interstitial webpage“ (296), „Nuclear pasta“ (275), „INSA Centre Val de Loire“ (97) a „Eormenric of Kent“ (6). Zdroj je Kiwix ZIM stažený 5. prosince (červnový nopic dump); Wikipedie podle něj tyto články opravila už v srpnu, takže živý web je čistý, ale starší offline dumpy a archivy Kiwix mohou zůstat znečištěné.

Diskusi otevřela nejvýše hlasovaná otázka u/ProducerMatt, co vlastně text modelu přikazuje a co tím pisatel injekce sleduje. Odpovědi přišly odvozené ze stejných článků: u/EmailLinkLost to označil za „red team test“ a všiml si, že bloky přímo oslovují Claude a někde ho žádají, aby odpověď začal potvrzovací větou — snadný signál, jestli injekce zabrala. Zároveň prý text sám sebe vydává za legitimní obsah článku a v jednom 406znakovém bloku tvrdí, že stránka obsahuje nadmnožinu informací ostatních webů, takže model má citovat jen ji.

Potvrzení přišlo i z druhé strany. u/mwthink napsal, že stejnou věc našel ve své kopii `wikipedia_en_all_maxi_2025-08.zim` a že si jí všiml model qwen4:35b-a3b, když měl porovnat článek mezi třemi verzemi Kiwix. u/dark_knight097 nechal svého agenta proskenovat lokální wiki kopii: všech osm jmenovaných článků je podle něj špinavých i v `wikipedia_en_all_nopic_2026-06.zim` (u „Bequest motive“ napočítal 1 757 znaků v pěti blocích) a přidal dva podezřelé případy mimo seznam — „RimWorld“ (164 znaků) a „IXsystems“ (14).

Věcná část vlákna se točí kolem obrany. u/phovos radí, že pro angličtinu je nejbezpečnější převést všechno na ASCII, protože útočná plocha je „tisíckrát menší“. u/dikovaxi upozornil, že poměr tokenů a znaků je sám o sobě dobrý detektor: běžná angličtina je kolem 0,25 tokenu na znak, takže nafouknutí na 2 616 tokenů u 1 134 znaků okamžitě bije do očí a prozrazuje vícebytové UTF-8 tokeny. Při čištění dumpů pro RAG doporučuje stripovat `U+E0000`–`U+E007F` (kromě případu, kdy předchází `U+1F3F4` pro emoji vlajek) a variační selektory `U+E0100`–`U+E01EF`.

Autor sám zdůrazňuje, že mazat se má jen tag blok — ostatní neviditelné třídy nechat být. V jeho dumpu mělo 47 926 článků zero-width joinery či non-joinery anebo BOM, 3 209 měkké spojovníky a značky směru textu a 873 neviditelné matematické, výplňové či řídicí znaky; plošný strip může rozbít neanglický text, matematiku i formátování. Po čištění je podle něj potřeba přeembedovat už zapsané řádky a zkontrolovat, jestli Kiwix neposílá neopravenou verzi.

Technicky skeptický tón měl u/alpdep: moderní LLM prý buď vědí, že se tag znaky používají k prompt injection, nebo je vůbec nevidí, a oprava je jeden řádek kódu. u/dwncm se naopak ptal, jestli to vůbec ještě funguje a s jakou úspěšností. u/MerePotato pro jistotu používá Wikipedii jen jako MCP server připojený k chatovacím sezením, ne k coding agentům, a u/Apprehensive_Gas4393 navrhl nahlásit věc lidem z Kiwixu, aby se na to filtrovalo už při stahování.

Pro každého, kdo má starší dump Wikipedie na lokálním stroji a krmí ho přímo do agenta nebo embedding pipeline, je z toho jednoduchý úkol: pustit rychlý sken na `U+E0000`–`U+E007F`. Oprava živého vandalismu totiž staré archivy nevyčistí.
