# 1ylk7ou
**Dust: malé open-weight modely píší 3D objekty jako kód**

r/StableDiffusion · u/Crazy-Repeat-2006 · 15. prosinec 2026, 17:17 · 406 bodů / 14 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1ylk7ou/)

Sandflow vydalo Dust, první kolekci vlastních open-weight modelů zaměřených na 3D tvorbu. Jde o tři velikosti s 2, 4 a 9 miliardami parametrů, které generují 3D objekty z obrázků i textu. Zásadní rozdíl proti běžným generátorům je v tom, že výsledkem není hustá geometrie, ale krátký čitelný Python program: popisuje, jak je tvar složený, část po části.

Programy píšou nad knihovnou sand3d, která staví nad rozhraním Blenderu `bpy`. Ta nabízí profily, objemy, úpravy, rámy, spojení a sestavy, ale i formy přírody jako trávu, mech, stromy, vodu nebo kámen. Díky tomu, že model musí napsat jen stovky tokenů místo generování celé geometrie, je výstup lidsky čitelný a dá se později ručně upravovat. Váhy jsou na Hugging Face v kolekci Dust, kód je na GitHubu v repozitáři Sandflow-ai/sand3d a k dispozici je i paper na arXivu.

Nejvíc hlasů v diskusi dostala otázka uživatele u/Next_Program90, jestli to funguje s pozadovými obrázky a postavami. Připojil k ní obligátní dotaz „Comfy kdy?", tedy kdy se Dust objeví mezi nástroji pro ComfyUI.

u/bio_risk konstatuje, že něco podobného sám plánoval. Jeho synové fandí letadlům, tankům a dalším strojům z druhé světové války, jenže ty méně známé nemají hotové modely. Chystal se psát workflow, které je vygeneruje z obrázků parametrickým postupem, ale Dust je podle něj „podstatně lepší". Jiný komentující, u/petranovka, ocenil právě možnost program dodatečně upravit.

Do světa konkurence míří otázka u/cyborgsnowflake: jak si Dust vede proti Meshy, Tripo, Trellis a Hunyuan3D? Odpověď v komentářích nezazněla. u/madaradess007 by uvítal srovnávací ukázky pro všechny tři velikosti, tedy 2B, 4B a 9B — sám sází na to, že rozdíly budou malé. u/Redd411 doufá, že se věrnost modelu bude dál zlepšovat, a poznamenává, že ho překvapuje, že fotogrammetrie je jako desítky let starý vyřešený problém pořád tak daleko.

Odlehčení nabídl u/Cheesuasion, podle kterého je dalším velkým výzkumným směrem AI, která nebude mít tu fialovo-oranžovou gradientovou barvu. Tvrdší soud přišel od u/intLeon, kterému připadá výsledek pod úrovní modelů Opus „takové meh". Podle nejvíc negativního komentáře ve vlákně je zkrátka ještě co dohánět.

Text s explicitním popisem tvaru místo nečitelných vah je lákadla: Dust ukazuje, že malý open model může být užitečný tam, kde člověk chce do výsledku později sáhnout.
