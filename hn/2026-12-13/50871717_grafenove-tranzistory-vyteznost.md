# 50871717
**Grafenové tranzistory mají 99,86% výtěžnost na pilotním waferu**

Hacker News · gmays · 13. prosince 2026, 02:03 · 142 bodů / 21 komentářů · [diskuse](https://news.ycombinator.com/item?id=50871717)

Firma S-Transistors oznámila 99,86% výtěžnost na 150mm pilotním waferu grafenových Josephsonových FET (JoFET). Z 2 178 vyrobených součástek prošlo kontrolou při pokojové teplotě 2 175. Tranzistory vznikají v CMOS kompatibilním výrobním postupu a ladí se běžným gate napětím na úrovni CMOS, což je předpoklad pro jejich zapojení do kryogenních řídicích obvodů.

Smysl JoFETů je sedět přímo v kryogenních stupních dilution refrigerátoru a zajišťovat nízkoenergetické spínání, multiplexing a směrování signálů pro supravodivé a spinové qubitové procesory. Právě tím by odpadlo husté koaxiální kabelové vedení, které dnes omezuje škálování qubitů v jedné chladicí jednotce. Uvedená výtěžnost je ale z měření při pokojové teplotě, ne z milikelvinové supravodivé charakterizace — uniformita na úrovni celého waferu je každopádně základní výrobní podmínkou pro komerční kryogenní řídicí obvody. Firma výsledky představí 9. prosince 2026 na workshopu JQUEST 3 o nových materiálech pro kvantové technologie na univerzitě v Jyväskylä.

Diskuse na Hacker News začala nedorozuměním. Uživatel Veliladon si přečetl „150nm“ místo 150mm a poznamenal, že takovou výtěžnost by člověk u „grafenového ekvivalentu kamene a dláta“ čekal. Hned ho opravili ziofill i coherentpony: 150 mm je průměr celého waferu, tedy 15 cm. jminnl k tomu dodal, že podstatný je skok nahoru, ne absolutní číslo, a že součástky jsou mnohem větší než 150 nm.

kingstnap se pustil do počítání: kdyby byl wafer opravdu osázený jen 2 178 tranzistory, vycházelo by na jeden 8,1 mm², což je „velikost velkého písmene ve dvanáctibodovém fontu“ a zjevně nesmysl. Podle firemního paperu se gate length pohybuje typicky mezi 300 a 500 nm, přičemž teplotní charakterizace proběhla na součástce s kratším přechodem o délce 50 nm.

Věcná část vlákna se točí kolem toho, jestli je takové číslo vůbec použitelné. ycui7 napsal, že 99,85% výtěžnost na tranzistor pro integrovaný obvod nestačí a potřebná je úroveň kolem 99,9999999 %, ovšem s dodatkem, že na taková čísla míří spíš velcí hráči a od malé laboratoře je nikdo nečeká. alex7o namítl, že pro rané testování malých čipů to bohatě stačí, protože většina analogových obvodů nemá tisíce tranzistorů, ale spíš 19, 50 nebo 100. ACCount39 to zarámoval přirovnáním: jsme ve fázi „umíme vyrobit 74xx a 555“, ale ne „68000 a 8086“ — a pro deklarovanou aplikaci kryogenních řídicích obvodů jsou právě obvody s nízkým počtem tranzistorů smysluplný pokrok. hinkley ještě nadhodil, jestli tak vysoká výtěžnost musí platit i pro chipletové uspořádání.

Nechybí ani tradiční skepse. AtlasBarfed připomněl okřídlené „grafen umí všechno, jen ne odejít z laboratoře“ s tím, že jakmile je technologie mimo lab, je to revoluce. reader9274 položil otázku, co je větší podfuk — grafen, nebo kvantové počítače, a bob1029 vrátil diskusi k textu doslovnou citací odstavce o 2 175 použitelných součástkách z 2 178.

Pro čtenáře je podstatné, že waferová uniformita u grafenu přestává být laboratorní kuriozitou — pořád ale chybí potvrzení, že součástky fungují tam, kde mají: v milikelvinovém prostředí.
