# 50905672
**Tato váha nepřináší radost: mazání vah jako levnější fine-tuning LLM**

Hacker News · hasheddan · 15. prosinec 2026, 15:54 · 120 bodů / 17 komentářů · [diskuse](https://news.ycombinator.com/item?id=50905672)

Ian Barber ve svém blogu rozebírá práci Deletion Tuning (arXiv 2611.10866, Lu et al.), podle které se dá model efektivně doladit tím, že se část vah prostě vynuluje. Konkrétně jde o gate matice v gated linear unit aktivacích — větví, která u moderních transformerů rozhoduje, kolik z hodnoty projde dál. Maska zabírá méně než 0,05 % vah modelu, je tedy menší než LoRA adaptér, a přitom model při tréninku méně zapomíná dřívější schopnosti.

Barber upozorňuje na dvě věci, které nejsou na první pohled zřejmé. Za prvé, mazání neznamená jen vypínání: některé váhy jsou záporné, takže jejich smazání bránu spíš otevře než zavře. Za druhé, podobné výsledky nejsou novinka — autoři citují starší práci z vision modelů i z BERTovských jazykových modelů, kde maskování vah stačilo k tomu, aby se vyrovnalo plnému fine-tuningu. Nové je podle Barbera hlavně to, jak řídká ta maska je.

Sám to vyzkoušel a doladil Liquid LFM3-1.7B, aby hrál Wordle: základní model neuhádl nic, deletion tuning dosáhl 81 %, FFT 69 % a LoRA 68 %, i když s poznámkou, že šlo o pár seedů. Při doporučených learning ratech všechny tři metody zůstaly do jednoho bodu od základního modelu na benchmarku; při vyšším learning rate se z FFT stala „wordle-only mašina“, deletion dopadl jen o málo lépe a LoRA držela nejlíp. Jeho maska měla zhruba 4 MB, tedy řádově jako rank 1 LoRA, a byla méně řídká než v původním RL nastavení.

Nejzajímavější postřeh ale přišel ze dvou běhů s různými seedy — dosáhly stejného skóre, ale sdílely jen kolem 6 % smazaných vah. „Zdá se, že záleží na tom, kde ztenčujete, ale už ne tolik, které konkrétní váhy dostanou Marie Kondo treatment,“ píše Barber.

Diskuse na HN se brzy stočila od konkrétní techniky k obecnějšímu pohledu na obor. Uživatel oofbey autorovi vytkl, že „opomíjí nejpoužívanější gated aktivaci, tedy SwiGLU“ — na což howunfortunate reagoval, že čtenář nedojel do konce, protože SwiGLU je v poznámce pod čarou: „Swish není shora omezený, takže gate branch škáluje i hodnotu.“

Většího ohlasu se pak dostalo komentáři ripeho, podle kterého jsou lidé stavějící LLM „méně jako vědci a víc jako šamani“ — ladí tohle a ono, modely fungují, když je dost výkonu, a jejich tvůrci vlastně moc nevědí, proč. Jako podporu cituje skeptického prof. Rodneyho Brookse. losvedir jeho dojem přirovnal k raným chemikům: „Netvrdil bych, že je to jako šamani, ale spíš jako první chemikové, co míchají, ždímají a zahřívají věci a sledují, co se stane.“ ACCount39 dodal, že v aplikovaném ML vždy rozhoduje srovnání s vynechanou složkou, ne teorie, protože „ablation je to, co řekne pravdu“, a fastball vypíchnul, že rozdíl mezi šamanem a vědcem je hlavně v tom, jak reaguje na důkazy.

Nakonec se do toho vložil i IAmNotACellist s kratším vtipkem o tom, že deletion tuning dělá celý život konzumací alkoholu a stárnutím: „konečně mám důkaz, že existuje nenulová šance, že mě to udělá chytřejším.“ A protože je článek o mazání, nezapomeňte, že „spark joy“ je odkaz na knihu Marie Kondo o vyhazování věcí, které radost nepřinášejí.
