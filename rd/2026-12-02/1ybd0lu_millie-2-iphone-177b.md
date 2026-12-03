# 1ybd0lu
**177B model na iPhonu: 10 tokenů za sekundu s milionovým kontextem**

r/LocalLLM · u/vacuumdecay0 · 2. prosince 2026, 23:39 · 220 bodů / 66 komentářů · [diskuse](https://www.reddit.com/r/LocalLLM/comments/1ybd0lu/)

Vývojář upravil model Qwen 3.8 Flash Next se 177 miliardami parametrů tak, aby běžel přímo na iPhonu 18 Pro. Jeho Millie 2 zvládne s krátkým promptem 14 tokenů za sekundu a při kontextu milion tokenů si drží 10 tokenů za sekundu. Ve videu odpovídá na otázku k dokumentu FDA s využitím pasáže staré více než 900 tisíc tokenů a v testu WebArena Lite na telefonu splnila 45 ze 70 úkolů, zatímco rodičovský model na serveru dal 43.

Triky jsou dva: streamování expertů a streamování attention dat, díky nimž může většina vah a attention dat zůstat v úložišti. Model znovu využívá to, co už je v paměti RAM, a zbytek načítá s předstihem tak, aby se čekání schovalo za výpočet. Autor zveřejnil váhy i kód s návodem v runtime repozitáři a metodu popsal v práci na arXivu.

Komunitu nejvíc zaujala praktická otázka, k čemu je takový obr v telefonu dobrý. Podle u/myreala na mobilu člověk nebude dělat agentní kódování, ale na odpovědi a chat je 10 tokenů za sekundu docela slušná rychlost a větší model přinese hlavně víc vlastních znalostí. u/no1nu to označil za skvělou věc a nadhodil, že by model s napojením na nativní funkce iOS mohl nahradit Siri, u/DJ_Mixto zase ocenil kreativitu celého postupu.

Proti tomu stojí představa menšího a rychlejšího pomocníka. u/batmanButthole píše, že by raději viděl zhruba 30miliardový model s kvantizací Q4, který dává 50 tokenů za sekundu v pořádném harnessu s nástroji uvnitř iOS aplikace. Podobným směrem míří i u/StartupTim, který by uvítal verzi pro iPhony i Android. u/MeetRepulsive6447 se diví, jak se tak velký model vůbec vejde do paměti telefonu, když by přetekl i jednobitový.

Kolem kvantizace se rozjela i vtipná linka. u/onebyamsey se ptá, jestli to není nějaká Q0,5, a sám si odpovídá, že jde o Q3 a ternární kvantizaci. Další přidávají nadsázky jako Q0,00003 nebo IQ00001XXXXS. Na okraji se ozývá skepse: u/borgan_70 píše prosté volám bluf a u/codepoet82 tvrdí, že rekvantizaci zvládne každý za den dva. Nejobyčejnější dotaz ale patří u/diddlysquidler: jak je na tom výdrž baterie.

Tak obří kontext v kapse zatím vypadá jako ukázka toho, že paměť telefonu přestává být tvrdou zdí a mění se v úložiště, ze kterého se chytře streamuje.
