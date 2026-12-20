# 50962553
**Show HN: ML News je Hacker News pro strojové učení**

Hacker News · FailMore · 19. prosinec 2026, 08:25 · 33 bodů / 26 komentářů · [diskuse](https://news.ycombinator.com/item?id=50962553)

Autor, který se právě učí strojové učení, postavil mlnews.fyi — denně aktualizovaný agregátor, který vyhledává zajímavé ML papery, názorové i výukové články, videa na YouTube a podcasty. Kromě samotného feedu nabízí dashboard s žebříčky evalů, jejich historií a ukázkami toho, co vlastně hodnotí, a také přehled nejnovějšího provozu a výdajů OpenRouteru. Agenti navíc ke každému paperu vytvářejí zjednodušené vizuální vysvětlivky na SmallDocs, aby z nich bylo něco pochopitelné i pro neexperty.

Ukázková vysvětlivka vznikla k paperu „Words as Coordinates: Replacing Sparse Autoencoders with Counterfactual Lexical Bases“, který je bez znalosti posttréninku a evaluace těžko čitelný. V diskusi ale hlavní linku tvořila kritika vzhledu. Uživatel solumos napsal, že na Hacker News vidí nad zlomem deset titulů, zatímco na mlnews.fyi je kolem příspěvků tolik dalšího UI, že se mu vejde jeden jediný. FailMore se zeptal, jestli to platí na desktopu, nebo na mobilu.

Ostřejší byl rsrsrs86: obrazovka je prý příliš přeplněná, UI působí jako „slop“ a navíc tam jsou reklamy. Připomněl starší DataTau, klon Hacker News pro data science a ML. Autor uznal, že první verze měla rozhraní velmi blízko HN, ale chtěl ho udělat méně otravným a trochu svěžejším; reklamy jsou podle něj jen propagací jeho dalších projektů a chápe, že nemusejí být vítané. Krapp k tomu poznamenal, že „Hacker News pro X“ byly vždy hlavně jednoduchá textová fóra nebo SPA a že o skutečném Arc Foru už se ani nedá mluvit, protože HN prý běží na Common Lispu.

Podobně to viděl theappsecguy, podle něhož projekt vypadá, jako by byl „slopped“ za jedno odpoledne. mjburgess rovnou postnul prompt pro AI model s žádostí o UI/UX audit: sjednotit vizuální hierarchii pomocí barvy, velikosti písma, plochy a tvarů místo rámečků a snížit nepořádek. FailMore odpověděl, že to zkusí, a wilkystyle přidal názor, že nejlepším rozhraním pro tento typ webu je hckrnews.com.

Věcné a pochvalné hlasy ale také zazněly. ToprakKarasu ocenil vysvětlivky SmallDocs a zeptal se, jak autor zajistí, aby zůstaly věrné paperu — nejtěžší prý je zabránit modelu v přidávání věcí, které ve zdroji nejsou. FailMore vysvětlil, že agentům říká, aby raději zdroj „podsekli“: pokud čtenář odejde s jednou myšlenkou, i kdyby to byla jen část paperu, a vejde se to do několika slov, je to cenné. Kuyawa dodal, že „slop“ kritiku by autor neměl řešit, protože AI a frontier tech zprávy jsou potřeba bez ohledu na prezentaci, a stránku si uložil. ceasesurthinko našel chybu: při stránkování se ztrácí parametr tabu a z podcastů se vrátí k výchozímu přehledu — autor obratem odpověděl, že je opraveno.

Diskuse se stočila i na alternativy. lostmsu zmínil mlnews.online, který je prý jen podmnožinou HN s ML papery a veškeré komentování a hlasování nechává na Hacker News. ahofmann pro změnu představil vlastní filtr hntools, který naopak AI články z HN vyhazuje, protože tam hledá nástroje pro každodenní použití — jenže krapp ve vlákně pod ním upozornil, že mu to nefunguje a AI příspěvků vidí pořád dost.

Z mlnews.fyi si tak čtenář odnese hlavně poučení, že obsah lze dodat během dne a ve velkém, ale první dojem dělá rozhraní — a to se u projektu zatím setkalo s výtkou „slopped“ webu dřív než s pochvalou samotného agregátoru.
