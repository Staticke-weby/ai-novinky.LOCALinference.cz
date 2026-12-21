# 50972876
**Nejlevnější uncenzurovaný DeepSeek V4.1 Flash: 812 tokenů za sekundu**

Hacker News · ethicsNotFound · 20. prosinec 2026, 03:44 · 469 bodů / 229 komentářů · [diskuse](https://news.ycombinator.com/item?id=50972876)

Služba Compute Cheap nabízí abliterovanou, tedy uncenzurovanou variantu modelu DeepSeek V4.1 Flash v nejnovějším vydání 1214 s kontextovým oknem milion tokenů. Poskytovatel láká na cenu 0,0938 dolaru za milion vstupních a 0,375 dolaru za milion výstupních tokenů, přičemž odhadovaná reálná cena díky typickému provozu klesá na 0,0094 dolaru za milion tokenů. Server navíc slibuje až 812 tokenů za sekundu a nulové logování.

Na stránce modelu firma vysvětluje metodiku: odhad vychází z běžného provozu modelu, kde 95,2 % vstupu tvoří cachovaná data za 0,003 dolaru za milion tokenů, tedy 3,2 % ceny nového vstupu. Compute Cheap se tak staví na první místo srovnávací tabulky uncenzurovaných poskytovatelů, kteří od 14. prosince často chtějí několikanásobně víc – Abliterator 0,026, Boundless 0,028, Nodecode 0,033 nebo Silk Compute 0,047 dolaru za milion tokenů v přepočtené reálné ceně.

Diskuze se brzy stočila k otázce, nakolik je tak levný provoz vůbec důvěryhodný. Uživatel reissbaker varuje, že mnoho levných „inferenčních" firem jen sbírá data a uniklé API klíče: Compute Cheap prý sám nic nepočítá, nulové logování slibuje pouze „na bráně" a skutečné požadavky obsluhují subdodavatelé, u kterých nic negarantuje. Podle něj ani Monero a anonymní účty nepomohou, když subdodavatel vidí v plaintextu každý soubor, který agent přečte.

Hned několik lidí upozornilo na minimální dobíjení 25 dolarů. Uživatel fcoury to shrnul pro ty, kdo si chtějí jenom zkusit, a npn dodal, že za deset dolarů by do testu šel, ale vyšší minimum podle něj znamená snazší rugpull. roseway4 si všiml chybějících podmínek a zásad ochrany soukromí a upozornil, že 800 tokenů za sekundu na B300 není levná ani triviální věc – „tady jsou asi produktem uživatelé". Uživatel _aavaa_ pak doplnil, že dokumenty na webu přece jen jsou, jen nejsou v patičce. londons_explore zůstal skeptický: u pochybného poskytovatele je jedno, co stojí v podmínkách, a obecně platí předpoklad, že vše, co jste sami nezašifrovali, může jednou skončit veřejně.

Na to reagoval piyh úvahou, že pokud někdo bude z clusterů compute.cheap vést kyberútok, dostane firma s nulovým logováním návštěvu zdvořilých pánů v oblecích. Ostatní ho mírní: Rodmine poznamenává, že útok jde přes počítač útočníka, ne přes servery poskytovatele, a teravor dodává, že LLM jsou jen násobení matic a tokeny typu „použití nástroje" až pak vykonává okolí. Uživatel sincerely se ptá, jestli abliterace nevede k halucinacím u zdánlivě nesouvisejících dotazů, a dodává, že by běžný model 4.1 Flash využil, dokud to jde. nullbio s ním souhlasí, že kvalita klesá, jen přesná míra je podle něj nejasná.

Zbytek vlákna se vrací nohama na zem. Jeden z uživatelů se ptal, jak si představit 812 tokenů za sekundu, a dostal odpověď: zhruba čtyři tokeny na slovo, tedy kolem 200 slov za sekundu, což je podle bitexplodera velmi rychlé a na běžné interaktivní použití až zbytečné. Jako alternativa zaznělo lokální řešení – dgellow doporučuje modely Qwen4, Gemma 4, Mistral 5 Nano a „Muse 1.5 Glimmer" na běžném hardwaru a cat_plus_plus odkazuje na svou kvantizaci DeepSeek V4.1 Flash pro 256 GB paměti.

Z diskuse plyne jednoduché poučení: cena a rychlost uncenzurovaného modelu vypadají lákavě, ale u nového a anonymního poskytovatele je rozumné počítat s tím, že zaplatíte nejen tokeny, ale i svou důvěru.
