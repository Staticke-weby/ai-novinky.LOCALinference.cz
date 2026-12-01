# 50703563
**DoorDash snížil náklady na LLM vyhledávání o 98 procent, přesnost zůstala**

Hacker News · ersinesen · 30. listopadu 2026, 19:11 · 195 bodů / 169 komentářů · [diskuse](https://news.ycombinator.com/item?id=50703563)

DoorDash popsal vlastní vyhledávací vrstvu pro velké jazykové modely, která měla při stejné nebo mírně lepší přesnosti srazit cenu vyhledávání o 98 procent. Důvodem bylo, že nativní vyhledávání nechávalo rozhodování o retrieval uvnitř API poskytovatele modelu, zatímco firma si chtěla sama vybírat providery, znovu používat důkazy napříč aplikacemi a nezávisle ladit hloubku vyhledávání, cenu a latenci.

Nejživější technická výtka míří na to, zda nejde o znovuobjevené kolo. Uživatel ex1fm3ta se ptá, čím se řešení liší od toho, co dávno uměl Apache Lucene nebo ElasticSearch, a CodingJeebus mu odpovídá, že nová architektura přidává sémantickou vrstvu, kterou prosté porovnávání řetězců nenabízí. Uživatel liveoneggs namítá, že i Lucene dnes umí husté vektory a hybridní hledání kombinující BM25 s vektorovým vyhledáváním, zatímco SoftTalker v tom vidí hlavně vzkaz akcionářům, že firma používá AI.

Hodně se řeší výchozí bod úspor. Uživatel plant-ian připomíná, že klasické vyhledávání nestálo 20 dolarů za tisíc dotazů, takže kdo si nejdřív postaví extrémně drahou věc, ten pak může slavit, jak levně ji optimalizoval. Uživatel tessierashpool firmu brání citací z úvodu, že přesnost se přitom vyrovnala nebo mírně překonala nativní vyhledávání, a oceňuje právě kontrolu nad providery a měřením nákladů odděleně od uvažujícího modelu.

Zbytek vlákna se rychle stočí k tomu, k čemu to vyhledávání vlastně slouží. Uživatel d3Xt3r rýpe, že „bez ztráty přesnosti" není velká laťka, když je to vyhledávání podle něj stejně špatné, a přidávají se alfalfasprout s historkou uživatele ungruntled, jemuž hledání slova thanksgiving na Den díkůvzdání nenašlo ani jeden podnik s díkůvzdáním v názvu, ačkoliv jich bylo plno. Paralelní linka pak vůbec neřeší retrieval, ale byznys: od obvinění z prostředkování fast foodu a vysokých poplatků přes nápady na decentralizovanou službu či městské rozvážky až po rozbor uživatele tmpz22, že příkop DoorDashe tvoří marketing, předplatné, smlouvy s restauracemi a logistika poslední míle.

Čtenář si tak odnese dvě věci najednou: technicky jde o přesun retrieval z černé skříňky poskytovatele do vlastních rukou, komunitně ale o další důkaz, že největší úspory vznikají až poté, co se nejdřív platí zbytečně moc.
