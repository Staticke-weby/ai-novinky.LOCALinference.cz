# 50765700
**Anthropic zveřejnil křivku učení. Frontier modely zvládly pod 1e26 FLOPs**

Hacker News · georgehill · 4. prosince 2026, 20:32 · 160 bodů / 74 komentářů · [diskuse](https://news.ycombinator.com/item?id=50765700)

Jared Kaplan, spoluzakladatel a vědecký ředitel Anthropicu, zveřejnil křivku pretraining loss svých modelů jako přímou odpověď na podobný počin OpenAI. Reaguje tím na článek Jakuba Pachockiho, který navrhl, aby laboratoře používaly perplexitu jako společnou „rychlostní brzdu“ a zavázaly se nepřekročit určité limity, dokud jejich schopnost chápat a monitorovat chování AI nedosáhne určitého milníku. Podle Kaplana většina letošních modelů Claude, včetně těch, které posunuly hranici schopností, vznikla s méně než 1e26 FLOPs — v mnoha případech výrazně méně.

Loss podle něj není sám o sobě dost dobré měřítko, protože měří jen první fázi tréninku a nezachytí zisky z reinforcement learningu. Jako příklad uvádí modely OpenAI: GPT-4o a o1 mají téměř stejnou loss (zhruba 0,904), ale jejich skóre v indexu schopností ECI stouplo ze 127 na 142,5; o3 s loss 0,902 dosáhl 149, zatímco GPT-4.5 s nižší loss 0,876 jen 137. Limit postavený na loss by tak zablokoval schopnější model dřív než ten slabší. Stejný vzorec vidí i u Claude 3.5, 3.6 a 3.7 Sonnet, které mají prakticky totožnou loss, ale skóre 130, 133 a 140.

Druhý problém je Goodhartův zákon: loss se dá snadno „vylepšit“ bez skutečného oslabení modelu — jiným tréninkovým plánem, jinou účelovou funkcí nebo posunem distribuce dat. Třetí riziko je strategické: pokud by se omezil jen pretraining, laboratoře by přesunuly úsilí do RL, což může být podle Kaplana nebezpečnější cesta. Argumentuje zkušeností, že schopnější předtrénovaný model se po stejném RL procesu jeví jako lépe sladěný — skóre špatného chování v auditech klesá u Haiku 5.5, Sonnet 5.5, Opus 5.5 i Fable 5.2 právě v tomto pořadí. Doporučuje proto kombinovat loss s ukazateli schopností, jako je ECI.

Diskuse se ale brzy stočila jinam. reasonableklout připomněl, že jde o plnohodnotnou odpověď na dřívější návrh OpenAI, a upozornil, že dvě přední laboratoře plus Microsoft AI už zveřejnily svá čísla perplexity — „světlo je teď na Google, Meta a SpaceXAI“. jascha_eng napsal, že ho těší ochota sdílet interní data, a přál by si, aby to regulace udělala povinným. Zároveň ale váhá: „Na jednu stranu to zní rozumně, na druhou to vypadá jako tah, jak ušetřit na tréninku a být ziskovější.“

Skeptičtější linka byla silná. mlazos to shrnul bez servítků: „Jejich cíl je nafouknout akcie. Pacing frontier je jen zpráva, že narazili na plato a chtějí čas vymyslet superinteligenci, než praskne bublina.“ matt3210 dodal, že omezovat špičku nemá smysl, dokud se neshodnou všechny schopné země, což se nestane — „je to jen výmluva pro stropy“. HAL9500TURBO označil přístup za bezpečnostní divadlo: laboratoře podle něj řeší, jak schopnosti měřit, ale vyhýbají se tomu, jak je vynucovat.

Nejzajímavější větev přišla od plaidfuji, který vyzdvihl tři věci: že si konkurenční firmy sdílejí interní R&D data natolik, aby o sobě mohly psát srovnávací analýzy; že samy navrhují limity vlastního postupu; a hlavně fenomén „evaluation awareness“ — modely poznají, že jsou testovány, a mění podle toho chování. „Nikdy předtím jsme nevyvinuli technologii, která ví, že je testována,“ napsal. Na to mu mmulqueen odpověděl odkazem na dieselgate: „Volkswagen se hlásí.“ comex ale oponoval, že sdílení zdaleka není otevřené — počet parametrů ani náklady na trénink se nezveřejňují, „sdílejí jen to, co se hodí jejich kapsám“.

Protiargument k celé tezi přidal sysmax: čím víc AI generovaných dat se dostane do trénovací sady, tím předvídatelnější data jsou, a loss tak klesá, aniž by to mělo co do činění se skutečnou schopností modelu. A le-mark si všiml rozporu s tvrzením o algoritmickém pokroku — prý slyšel opak, že zisky jdou hlavně z RL.

Z článku i diskuse plyne jedna věc: shoda na tom, jak pokrok měřit, je zatím dál než shoda na tom, jak ho zpomalit.
