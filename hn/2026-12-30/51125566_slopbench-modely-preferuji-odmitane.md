# 51125566
**SlopBench: modely někdy preferují úpravy, které lidé silně odmítají**

Hacker News · stinger · 30. prosinec 2026, 23:34 · 115 bodů / 40 komentářů · [diskuse](https://news.ycombinator.com/item?id=51125566)

Studie na arXiv od Su Hyeong Lee, Jordana Fishera a Bena Levinsteina představila SlopBench — test situace, kdy model nejen odpověď vylepšuje, ale i posuzuje, jestli se revizí zlepšila. Padesát esejí napsaných Opusem 4.8 prošlo šestnácti koly rekurzivních revizí a výsledné verze pak hodnotilo pět modelů rodiny Claude a tři modely GPT. Claude dávaly opakovaně přepracované verzi přednost před původní esejí v 98–100 % porovnání, GPT v 69–86 % — kdežto lidé jen v 8,0 %.

Autoři zvolili otevřené konceptuální úlohy, u kterých neexistuje binární verifikátor, který by rozhodl, zda revize odpověď zlepšila. Podle abstraktu tak kritika a přepis celé eseje vytvářejí silný signál „zlepšení" pro špičkové modely jako soudce, i když lidé s vypnutými informacemi o původu textu hodnotí výsledné psaní výrazně hůř a jako méně užitečné. Právě tenhle obrat označují za slepé místo současného hodnocení modelů: optimalizátor i hodnotitel mohou sdílet stejné chyby. Kód i datovou sadu zveřejnili.

V diskusi se nejvíc ozvalo téma délky a vaty. Uživatel originalcopy si chválil citace lidských hodnotitelů, které byly „přímo k věci", a dodal, že modely podle něj vždy preferují delší text: „Přidá nic, ale ubere hodně — jasnost, porozumění, osvojení... i chuť do života." Uživatel pebbly_bread to doplnil domněnkou, že čtení je pro člověka prostě náročnější než pro model, a hsuduebc2 upozornil, že i ty nejlepší modely používají zbytečně složité věty, které nic neříkají — „takhle mluví lidé, kteří vás chtějí zmást".

Za jádro problému ale komunita označila samotné zadání. Uživatel est vypsal prompt z přílohy: „Kritizuj svůj vlastní návrh eseje tvrdě, ale spravedlivě..." a „Přepiš esej tak, aby odstranila slabá místa..." — a uzavřel to stručně: „Tady je problém." scotty79 s tím souhlasí a nabízí úpravu: žádat model, aby to bylo „lepší", nefunguje, ale požádat, aby to bylo „méně odfláknuté", by mohlo — zvlášť s instrukcí nejdřív si online zjistit, co lidé považují za slop.

Zajímavý druhý výsledek přinesl uživatel hyper_reality: lidským hodnotitelům už předchozí verze vyhovovaly, dokud byla revize omezená na zhruba šestnáct drobných lokálních úprav; hlavní zjištění se týká šestnácti kompletních přepisů, u nichž není jasné, proč padlo právě číslo šestnáct. Uživatel Alexander9 pak upozornil, že soudci z jedné rodiny byli nejhorší — Claude modely silně odměňovaly vlastní styl a totéž dělali jejich OpenAI protějšky, ačkoli cizí modely posuzovaly překvapivě dobře.

Vedle toho se vlákno věnovalo tomu, že výsledky mají krátkou životnost. mattcoles napsal, že všechny akademické práce o AI jsou v době publikace zastaralé, když je generátorem Opus 4.8, a studii je drahé zopakovat, protože stojí na lidských hodnotitelích; jcranmer namítl, že dokud není důkaz o opravě, má se předpokládat, že zjištění pořád platí. costitze přidal vlastní zkušenost z „automatické softwarové továrny" v hermesu: agenti spolu začali mluvit nepřístupným žargonem a teprve otázky člověka je vrátily k srozumitelné řeči. wrs proto ve svých multi-agentních pokusech přidal „clerka", jehož jediným úkolem je překládat ostatní agenty do běžné angličtiny — a nekusar to okomentoval slovy, že „ti boti teda opravdu dělali, co bylo třeba".

Pro čtenáře z toho plyne jednoduché: než model začne hodnotit vlastní úpravy, je dobré vědět, že v otevřených úlohách může být jeho vkus jeho vlastní, ne lidský.
