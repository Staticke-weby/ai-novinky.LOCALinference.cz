# 1yd0j2j
**Anthropic: letošní frontier modely vyšly pod 1e26 FLOPs**

r/singularity · u/Electronic-Weekend66 · 4. prosince 2026, 22:53 · 406 bodů / 98 komentářů · [diskuse](https://www.reddit.com/r/singularity/comments/1yd0j2j/)

Hlavní vědecký ředitel Anthropicu Jared Kaplan zveřejnil výzkumný text s názvem Measuring capabilities, pacing the frontier, ve kterém tvrdí, že většina letošních frontier modelů Claude byla trénovaná s méně než 1e26 FLOPs — a v mnoha případech výrazně méně. Veřejné odhady jejich tréninkových běhů prý byly přehnané, protože hlavním motorem růstu schopností za poslední roky je algoritmický pokrok, ne jen surový výkon GPU clusterů.

Kaplan podle příspěvku dodává, že díky rychle rostoucí produktivitě AI výzkumu by laboratoř bez interních limitů mohla zůstat na frontieru, aniž by kdy potřebovala trénovat model nad 1e26 FLOPs. Compute přitom zůstává pravděpodobně nejdůležitějším zdrojem pro výzkum a experimenty obecně — hardware tedy pořád má váhu, jen ne v tom smyslu, že by pokrok bez neustále větších tréninků skončil.

Nejvýše hodnocený komentář to hned přeložil do důsledků: podle u/thatguywiththamoney to znamená, že většina pokroku přišla z algoritmických vylepšení a že k dosažení plného RSI nemusí být potřeba mnoho dalších datacenter. Na stejnou notu hraje u/AwarenessCautious219 — efektivní compute roste, aniž by musel růst ten fyzický, což byl dosud jeden z hlavních bottlenecků. u/YsoL8 to považuje za normální vývoj technologií: efektivita postupně snižuje nároky na zdroje při stejném výkonu, stejně jako v návrhu čipů, a dnes nejschopnější systémy budou za pár dekád běžet na obyčejných laptopech.

Skeptická linka je ale stejně silná. u/boy-detective si stěžuje, že by lidé neměli být líní a měli to číslo rovnou vypsat: „10 000 000 000 000 000 000 000 000“. u/Ill_Distribution8517 namítá, že formulace je tak vágní, že se nedá poznat, jak působivé to vlastně je — a nabízí vlastní teorii: co když Anthropic spálil peníze na obrovský model a ten pak jen distilloval do menších? „To by pravidlo ‚většina pod 1e26‘ splnilo taky.“ u/The_man_69420360 to uzavírá jasně: dokud nezveřejní skutečná čísla pro jednotlivé modely, je to „complete bullshit“.

Proti představě, že compute už není potřeba, se ohrazuje u/dipsbeneathlazers: agenti žerou tuny computu a víc výkonu je nutné na všechno včetně brute-force evoluce léků nebo 99,9% přesnosti kontextu. u/Ormusn2o hledá jiné vysvětlení, proč modely nerostly: podle něj šlo o nedostatek inference kvůli rostoucímu počtu uživatelů, ne o vítězství algoritmů, a větší modely se vrátí s produkcí Rubin čipů. Věcná otázka u/needcleverpseudonym míří na rozpor mezi „není potřeba víc než 1e26“ a závěrečnou větou o compute jako nejdůležitějším zdroji — Kaplan podle něj mluví o tréninku, ne o výzkumu jako celku.

Zbytek vlákna se pak točí kolem škálování v praxi. u/Whispering-Depths počítá, že datacenter SpaceX dává kolem 1e22 FLOPs za sekundu, tedy za zhruba dva týdny 1e28 operací — stokrát víc, než potřebuje jeden takový trénink. A u/DanGTG připomíná nepříjemný detail: třetina tokenů, které letos Anthropic vygeneroval, šla na interní použití.
