# 50713966
**Squashfs v linuxovém kernelu řeší „AI chyby“. Údržbu komplikuje i slepá důvěra v model**

Hacker News · gpi · 1. prosince 2026, 13:13 · 217 bodů / 183 komentářů · [diskuse](https://news.ycombinator.com/item?id=50713966)

Správce souborového systému Squashfs Phillip Lougher rozeslal třiadvacetidílnou sadu záplat, kterou sám popisuje jako reakci na nedávnou záplavu hlášení generovaných umělou inteligencí. Opravy mají zpřísnit kontroly metadat a vyčistit kód, mimo jiné důsledně odmítat výplň mezi tabulkami nebo podezřele velké komprimované bloky, aby se v obraze nedala schovat škodlivá data.

Do vlákna vstoupil Andrew Morton s tím, že sadu prohnal Claudem Fable, který na rozdíl od běžného chatbota umí v sandboxu kernely překládat a pouštět ve virtuálních strojích. Většinu jeho výhrad označil za volitelné, jeden přešlap v patchi 08/23 ale za hodný opravy: ladicí výpis v squashfs_lookup sahá na neinicializovaný inode místo na adresář a při zapnutém dynamickém ladění končí pádem při prohledávání mimo cache. Lougher chybu přiznal a slíbil snadnou opravu, zároveň ale vybuchl, že vyčerpávající hledání chyb bez kontextu a vhledu plodí protiřečící si připomínky a žene údržbu do nekonečných nemožných cyklů, odmítl Mortonovo další spravování Squashfs a stěžoval si na čtyřtýdenní šikanu s kopií na LKML a Phoronix.

Část diskuse se Loughera zastává právě kvůli únavě z automatizovaných recenzí. Uživatel DonaldPShimoda píše, že při pohledu na celý kontext a opakované návrhy je frustrace pochopitelná, a mnohem škodlivější je podle něj nárok autorů automatických hlášení, že když našli chybu, má být správce vděčný. Podobně uživatel mpalmer mluví o asymetrii dnešního review: najít chybu je snadné, zvlášť když umělá inteligence chrlí výtky i k nevymahatelným otázkám vkusu, zatímco obhajoba stojí čas a energii.

Druhá linka se točí kolem takzvané kmenové znalosti. Uživatel sheepscreek vysvětluje cyklus, na který si Lougher stěžuje: model nezná patnáct let nepsané historie projektu, jede podle příručky, někdo to musí vrátit zpět a další člověk to s umělou inteligencí zase „opraví“. Uživatel driverdan na to odpovídá, že právě tehdy je čas znalost zapsat, protože stejnou chybu jako model udělá i člověk, a uživatel perching_aix dodává, že agenti na rozdíl od lidí dokumentaci skutečně čtou.

Zbytek vlákna řeší, proč se چنین ostré výměny točí právě kolem kernelu. Úvodní otázka zněla, zda agresivitu normalizoval šéf projektu, a uživatelé insanitybit a acdha kývají na Linuse a kulturu, kde se dominance prokazovala strohostí. Uživatel okl to vidí jako střet pocitu vlastnictví autora, který do kódu vložil roky zadarmo, s očekáváním okolí, že každá oprava se posoudí podle zásluh, uživatel killerstorm zase jako daň za rigor projektu, na němž nepřímo závisí miliardy lidí. Na okraj uživatel justinsaccount poznamenává, že kopie pro Phoronix Lougherově kauze nepomáhá, a uživatel fodkodrasz připomíná větu, která výbuch spustila: „jen pro zlost jsem to prohnal Claudem“.

Z příběhu tak zůstává hlavně otázka, kdo má platit cenu za levné hledání chyb, když ověřování a vysvětlování stále leží na správcích.
