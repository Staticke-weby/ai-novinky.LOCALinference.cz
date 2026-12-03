# 1yaqe44
**Looped DeepSeek-V4.1: 35M adapter zlepšil 552B model**

r/LocalLLaMA · u/EvolvingDior · 2. prosince 2026, 06:34 · 417 bodů / 79 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yaqe44/)

Zmrazený 552miliardový MoE model DeepSeek-V4.1-Flash-1017 dostal miniaturní posilu: 35milionový adaptér, tedy pouhých 0,006 procenta parametrů, rozprostřený přes dvanáct středních vrstev. Trénink proběhl na jediné grafice za méně než 50 dolarů, a přesnost na LiveCodeBench v6 přesto údajně vyskočila ze 75,8 na 84,8 procenta.

Odkazovaný článek vysvětluje, proč se smyčka navíc vyplatí: běh se 12 opakovanými vrstvami sice stojí 52 průchodů vrstvami na token místo 40, ale uvažování se zkrátí ze 16 979 na 12 436 tokenů, takže celkový počet průchodů na odpověď klesne asi o pět procent a paměť pro KV cache o 27 procent. Stejný adaptér s kontrastním dekódováním má navíc na MacBooku vrátit silně komprimovaný 1,75bitový běh z 57,6 procenta zpět na úroveň cloudu, tedy 75,8 procenta, a dlouhé důkazy vyřešit bez narážení do limitu.

Diskuse je nadšená a nejvíc hlasů sbírá prosté konstatování, že je teď smyčkové všechno. Věcně to shrnul u/Happy_Guitar3521, podle něhož by to mohlo potvrdit, že smyčkové transformery fungují i na už natrénovaných špičkových modelech. Na to navázal u/FinBenton otázkou, která vystihuje údiv vlákna: že by dodatečný 70MB adaptér udělal model výrazně lepším a zároveň rychlejším, protože prostě méně přemýšlí.

Zároveň se ozvali skeptici. u/drooolingidiot upozornil, že bez kontrolního běhu, kde by se model doučil bez smyčkování, není jasné, zda zlepšení dělá smyčka, nebo jen dodatečné učení na podobných datech, jako je test. Podobně u/bakawolf123 se ptal, na čem přesně se těch 300 kroků trénovalo a jestli adaptér necílí jen na Python. A u/norenEnmotalen hlásí vlastní zkušenost, že smyčkový Qwen ani DeepSeek na jeho hodnocení v kódu a přesných číselných úlohách lépe nedopadly, u/cgs019283 zase píše o lepším kódu za cenu o pětinu pomalejšího dekódování a ztráty jazykových schopností mimo kód.

Třetí linka řeší lokální provoz. u/aarong691 se ptá, zda smyčková verze na Macu žere víc paměti, nebo jen víc výpočtů na token, u/SkepticalHoopsML chce znát rychlost v tokenech za sekundu a spotřebu paměti na konkrétním hardwaru. u/Federal_Signature708 naproti tomu slaví samotnou vidinu, že by se 552miliardové MoE vešlo na jeden Mac Studio a nebyla z něj nesouvislá kaše. Praktický dovětek přidali u/tautality s nápadem zabudovat volbu smyčkových vrstev přímo do inferenčních enginů a u/winky9827, který jako běžný uživatel prosí o srozumitelný návod, jak to rozjet na stávajících nástrojích.

Z malého adaptéru se tak stává velká otázka, jestli se špičkové modely budou vylepšovat opakováním vlastních vrstev místo přetrénování celých vah.
