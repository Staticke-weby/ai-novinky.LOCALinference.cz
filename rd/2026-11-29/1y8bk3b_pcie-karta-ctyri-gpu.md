# 1y8bk3b
**PCIe karta promění jeden slot na čtyři GPU pro lokální AI**

r/LocalLLaMA · u/PhantomWolf83 · 29. listopadu 2026, 11:25 · 491 bodů / 116 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1y8bk3b/)

Stavba domácí stanice pro lokální modely nemusí znamenat drahou serverovou desku. Karta LR-LINK LRSV9500-4I slibuje, že z jediného slotu PCIe 5.0 x16 udělá čtyři přípojky pro grafické karty, a míří právě na nadšence, kteří chtějí poskládat více grafických pamětí do jedné skříně.

Technicky stojí na přepínači Broadcom PEX89048 se 48 linkami a latencí 115 nanosekund, ze kterých jde 16 linek do počítače a zbytek do čtyř konektorů MCIO. Výrobce uvádí tři režimy: čtyři grafiky v PCIe 5.0 x8, dvě grafiky v PCIe 5.0 x16, nebo osm NVMe disků v režimu x4. Každé připojení x8 má teoreticky kolem 32 GB/s v každém směru, tedy jako plné PCIe 4.0 x16, všechna zařízení se ale dělí o společný upstream kolem 64 GB/s. Odkazovaný článek proto kartu doporučuje hlavně tam, kde model leží ve VRAM a inference tolik nekomunikuje, zatímco u tréninku a náročnějšího tensorového paralelismu čeká úzké hrdlo. Dodává, že přepínač neumí obejít driverová omezení přímé komunikace P2P na spotřebitelských kartách a že oficiální obchod kartu uvádí za 1 129 dolarů.

Diskuse se nejvíc točila kolem peněz. Nejvýše hodnocený vtip u/miniocz přiznává, že jeho problém není nedostatek slotů, ale nedostatek peněz na grafiky za současné ceny. Na to navazuje u/DutchDevil, u/TQ_GPU i u/FloranceMeCheneCoder s povzdechem nad cenovkou, a u/UnitedRevenue1882 počítá, že za ty peníze už člověk koupí desku Threadripper Pro nebo Epyc a karty zapojí nativně. Podobně u/alex-gee láká použitý WRX80 se 120 linkami a levnější starší Threadrippery.

Druhá velká linka řeší, zda je karta vůbec potřeba. u/gigaflops_ připomíná, že běžné spotřebitelské desky a procesory často neumí štěpit x16 na víc než dvě x8, a právě tady má přepínač výhodu proti pasivním rozdvojkám, protože si linky rozděluje sám. Zkušení stavitelé ale krčí rameny: u/cibernox píše, že stejnou věc už měsíce provozuje v generaci 4.0, jen levněji, u/__JockY__ odkazuje na léta provozované přepínače od C-Payne a u/Whahine ukazuje vlastní čtveřici RTX 5070 Ti na starších přepínačích PLX 88096. u/Neosteve pak přihazuje tipy na levnější PCIe 4.0 a 3.0 karty a odkaz na vlastní stavbu s pěti GPU z jednoho slotu.

Třetí proud řeší fyziku a detaily. u/Raynesha-Rollston upozorňuje, že dělení slotu je ta snadná část, bolestí je rozmístění čtyř karet, napájení a stabilita signálu na prodlužkách při rychlostech páté generace. u/SexyAlienHotTubWater zase krotí titulek, že karta z jednoho x16 spojení neudělá čtyřnásobek propustnosti, jen čtyři pomalejší x8 porty sdílející stejný přívod. Zajímavý protipól přidává u/SphereSprite, že právě nízká latence přepínače proti průchodu deskou může pomáhat tensorovému paralelismu, kde nejde jen o hrubou propustnost.

Pro někoho, kdo má běžnou desku a chce čtyři karty v jednom stroji, je to lákavá zkratka, pro ostatní drahá oklika k platformě s pořádnými linkami.
