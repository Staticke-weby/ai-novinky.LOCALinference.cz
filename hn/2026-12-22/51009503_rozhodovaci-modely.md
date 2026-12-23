# 51009503
**Proč si vlastní rozhodovací model natrénujete snadno**

Hacker News · joshsny · 22. prosince 2026, 17:53 · 169 bodů / 38 komentářů · [diskuse](https://news.ycombinator.com/item?id=51009503)

Rozhodovací modely neboli „decision models" vracejí místo volného textu strukturovaný výběr z nabídnutých možností i s pravděpodobností každé z nich. Na OpenRouteru už podle článku tvoří 21 procent všech požadavků, přestože první takový model Jev přišel teprve před 13 týdny. Firma Gradiated si pak jako experiment natrénovala vlastní model linden-1 na základě Gemma 4 31B a podle textu po jednom dni tréninku překonal Jev.

Text vysvětluje, jak se z běžného chatovacího modelu stane rozhodovací: model nejdřív zpracuje vstup (prefill), ale místo generování textu rovnou skončí. Místo slov se pak vyberou jen tokeny odpovídající písmenům A, B, C a jejich pravděpodobnosti se přeškálují na jedničku. Ilustruje to otázkou „Máme postavit Uber na psy?" — Gemma odpoví 171 tokeny vtipné úvahy o řidičských průkazech a veverkách, linden-1 vrátí JSON s pravděpodobnostmi a nulou výstupních tokenů. Pro specializovaný model stačí zmrazit základ a přidat trénovatelnou hlavu; autor doporučuje pár set až tisíc označených příkladů.

Sám joshsny v diskusi shrnul, že rozhodovací model je jen honosný název pro klasifikátor: „nezabere mnoho parametrů, zato ale potřebuje dobrá data." Přiznal, že mu vlastní používání Jevu v produkci nefungovalo, a proto si trénoval vlastní. Když se biggestriverman zeptal, jestli finetuning nad prostým LLM něco přinesl, dcastm podotkl, že rozhodovací modely jsou „zero-shot klasifikátory, což je užitečné, když nemáte moc dat ani času."

Nejvíc čtenářů zajímalo, odkud se bere těch 21 procent. themaxdavitt odhaduje, že se snadno strkají do „if-ových" míst ve vysokofrekvenční logice, kde chatování s proudem tokenů zvládne násobně nižší počet úloh za sekundu. NitpickLawyer dodává, že jde o rychlého generalistu, který dá „jakžtakž přesnou a jakžtakž kalibrovanou odpověď" na fuzzy otázky. writeslowly takový přístup používá ve hře a oceňuje, že nemusí data strukturovat pro rozhodovací strom; unreal6 jím zase uklízí osobní e-mailovou schránku, prý možná nerozvážně.

Největší výhrady měl rahimnathwani: otázka o Uberu na psy je prý špatný příklad — takové modely mají dělat objektivní dílčí odhady („bude to blokovat regulace?", „bude problém s platbami?"), ze kterých se skládá rozhodnutí. Autor charcarr přiznal, že šlo spíš o komediální volbu ilustrující, jak se prompt mění v decision. articulatepang vytkl, že text neřeší kalibraci pravděpodobností (což je prý hlavní přidaná hodnota Jevu) a že prostý křížový entropický trénink kalibraci spíš rozbije, což se dá spravit jedním parametrem teploty podle Guo et al. 2017. Zbývá otázka hedgehog: proč speciální model, když stačí modelu říct, ať odpoví jedním tokenem, a přečíst logprobs.

O základech mají komentující jasno: dpweb hlásí, že Gemma 4 31B je nejsilnější základ, stačí lehká LoRA a kalibrovaný výběr písmen a „dostanete se blízko nejlepším s minimem tréninku", a MoE modely u nich naopak zaostávají. grantpitt přidává stejnou zkušenost. kawin_e oznámil dataset SWE-Decision, senko shrnul vlastní testy Jevu, Haiku, Luny, Gemmy, D3, Qwenu i BERTu: finetuning vyhrává, pokud je dat dost a nejsou špinavá. A jak dodal gkbrk, Typesafe začalo s otevřeným modelem, aby překonalo problém s daty — s provozními daty je teď může sbírat a trénovat i od nuly.

Z diskuse plyne jednoduchá bilance: kategorie se rodí, ale vyhrává v ní spíš stará klasifikační kázeň než nová generace.
