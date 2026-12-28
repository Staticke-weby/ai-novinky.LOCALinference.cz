# 51070459
**Intel GPU D270: softwarově připravené pro vyvíjející se AI modely**

Hacker News · peter_d_sherman · 27. prosinec 2026, 05:46 · 143 bodů / 71 komentářů · [diskuse](https://news.ycombinator.com/item?id=51070459)

Intel v prosinci představil akcelerátor D270, známý i pod kódovým označením Crescent Island, který je od základu zaměřený na inferenci AI modelů. Karta nabízí až 480 GB paměti LPDDR5X, počítá se standardním PCIe provedením, vzduchovým chlazením a energetickým rámcem kolem 350 W, což z ní dělá kandidáta na nasazení do běžných datacenter i pracovních stanic. Referenční provedení má podle diskuse 160 GB paměti a propustnost 1,5 TB/s, varianta s 480 GB je prý určená jen pro vlastní desky partnerů.

Jádrem diskuse je cena a s ní spojené očekávání. Uživatel cogman10 srovnává: 64 GB DDR5 dnes stojí kolem tisíce dolarů, takže by kartu tipoval na zhruba 8 tisíc. wmf odhaduje 15 tisíc dolarů za 160GB verzi a 25 tisíc za 480GB. dabinat přišel s konkrétnějším číslem: 160GB varianta bude na čínském trhu za 8–11 tisíc dolarů, na Západě pravděpodobně víc. bestouff to shrnul slovy, že 480 GB LPDDR5X není malý výkon a pokud karta předvede dobrá čísla, může být „vážným soupeřem".

Druhou velkou otázkou je software. KronisLV napsal, že v ideálním světě by si jako vývojář koupil jednu kartu levněji než M5 Ultra, strčil ji do pracovní stanice nebo homelabu a roky běžel na všech modelech třídy Flash – jenže „softwarový stack je velký otazník, Apple bude nejspíš mnohem zralejší". thepasch to bere s nadhledem: dnes se podle něj dají koupit agentní roje z cloudu za dvacet dolarů, nechat je připravit prostředí a pak přejít na vlastní hardware.

PaulKeeble z videí vypočítal, že Deepseek v4.1 zvládl 7 tisíc tokenů za 19,7 sekundy, tedy 364 tokenů za sekundu, a usoudil, že by karta musela mít propustnost přes 5,8 TB/s, aby jí celý model vešel do paměti. jauntywundrkind jeho odhad rázně korigoval: se 1280bitovou sběrnicí LPDDR5 na 9,4 GT/s vychází realisticky zhruba 1,5 TB/s, ani 3 TB/s není podle něj správně.

Nelíbí se ani způsob měření. Petrosinella kritizuje zvyk uvádět čísla pro kvantované modely bez plné přesnosti, načež NitpickLawyer oponuje, že dnešní modely vznikají rovnou v mxfp4 nebo mxfp8 a trénují se v QAT/QAD, takže plná přesnost by v nasazení stejně nebyla realistická. Jiní si postěžovali na „4x/16x zrychlení" v propagačních videích, ze kterých se prý nedá udělat představu o skutečné rychlosti.

Otazník visí i nad samotným číslem D270 – kvůli záměně s dávnými Atom procesory N270 a D2700 – a nad budoucností intelovské GPU divize, která se prý pokusila sama sebe zlikvidovat. Část vlákna se proto stáčí k technickým úvahám: socketové GPU jako u procesorů, vlastní paměťové moduly nebo CXL místo PCIe. Kdo chtěl věštit z akcií, dostal jen vtip: akcie jdou nahoru, akcie jdou dolů, vsaďte si.
