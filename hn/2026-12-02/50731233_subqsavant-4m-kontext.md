# 50731233
**SubQSavant slibuje 4M kontextové okno, komunita je skeptická**

Hacker News · sunbum · 2. prosince 2026, 17:21 · 54 bodů / 15 komentářů · [diskuse](https://news.ycombinator.com/item?id=50731233)

Společnost SubQ představila model Savant s deklarovaným kontextovým oknem o velikosti čtyř milionů tokenů. Má zrychlit a zlevnit rychlé iterace v agentních prostředích, což na Hacker News okamžitě narazilo na otázku, zda je tak obrovská kapacita skutečně použitelná v praxi.

Odkaz míří na firemní web SubQ, který Savant ukazuje i hlasem zákazníka. Zakladatel a šéf Pen.dev Tom Krcha tam říká, že Savant nasadili právě kvůli rychlosti a ceně při rychlém navrhování v agentním designovém plátně.

Diskuse začíná nedůvěrou smíšenou se zvědavostí. Uživatel _fw píše, že to zní až příliš dobře na to, aby to byla pravda, protože benchmarky vypadají skvěle a cena není šílená, a ptá se, v čem je háček. Uživatel AyishikD namítá, že dlouhé okno ještě neznamená, že ho model umí využít naplno, a dokládá to vlastním pokusem se 190 otázkami nad jednou konverzací: v plném kontextu měl model zhruba 80 správných a 12 chybných odpovědí ze sta, zatímco s relevantním úryvkem o 550 tocích dosáhl 71 správných a jen 3 chybných, a každá otázka přitom v plném režimu stála asi 35 tisíc tokenů. Ptá se, zda někdo Savant podrobil podobné zkoušce. Do toho uživatel Incipient sní o dni, kdy přijde model na úrovni inteligence Sonnet 5.5, jehož velké okno bude opravdu držet, protože dnes je práce nad zhruba třemi sty tisíci tokeny vratká.

Praktické zkoušky z vlákna zatím slibům nepomáhají. Na otázku uživatele derac, zda model projde testem dojmu, odpovídá uživatel freakynit popisem čtení malého repozitáře v nástroji pi harness: zatímco konkurenční dsf-4.1-1017 by to v maximálním režimu zvládl za méně než pět minut, Savant se po čtyřiceti minutách stále točil a začal hlásit odpovědi useknuté před dokončením, ačkoliv využil jen 2,7 % kapacity. Uživatel proto píše o podezřelém dojmu a pochybuje o serióznosti firmy. Podobně uživatel mlmonkey hlásí, že web je přetížený a jeho testovací dotaz přes Curl jen visí, a uživatel nmitchko dodává, že se dříve hlásil jako firemní zájemce a nikdo mu neodpověděl, takže by firma měla spojit síly s větším poskytovatelem infrastruktury, pokud její čísla sedí.

Nejtvrdší výtky míří do minulosti firmy. Uživatel timshel2 připomíná dřívější tvrzení, že SubQ vyřešilo kvadratickou složitost attention, po němž následovalo téměř úplné ticho, a je přesvědčený, že firma prodává jen líbivý marketing kolem řídké attention, jejíž nevýhody se měsíce snaží laděním učinit snesitelnějšími. Uživatel vercas doplňuje, že před půl rokem firma mluvila dokonce o dvanáctimilionovém okně, a kdyby technologie fungovala podle slibů, už by se na ni hrnuly nabídky na převzetí. Obecnou pochybnost shrnují uživatelé skeledrew a k0morebi otázkami, jak velká je vlastně ta chytrá zóna a jak lze předem poznat, které vztahy mezi tokeny budou důležité, aniž by to zúžilo univerzálnost modelu.

Dokud nepřijde důvěryhodná nezávislá recenze, po níž volá uživatel thriving_earthw, zůstává Savant pro komunitu spíše slibem, který musí projít praktickým testem.

[Zpět na index](00-index.md)
