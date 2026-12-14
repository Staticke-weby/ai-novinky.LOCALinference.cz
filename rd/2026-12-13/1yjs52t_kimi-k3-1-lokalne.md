# 1yjs52t
**Kimi K3.1 doma bez limitů: 51 tokenů za sekundu na vlastním železe**

r/LocalLLM · u/ciprianveg · 13. prosinec 2026, 11:41 · 352 bodů / 87 komentářů · [diskuse](https://www.reddit.com/r/LocalLLM/comments/1yjs52t/)

Uživatel ciprianveg ukázal plnou verzi Kimi K3.1 běžící lokálně, bez cloudového stropu a bez filtrování, při rychlosti kolem 51 tokenů za sekundu. Na přiložené fotografii je strojovna s velkým clusterem akcelerátorů — v diskusi se mluví o šestnácti DGX Sparks propojených dohromady. Příspěvek s 352 body a 87 komentáři zapadá do vlny zájmu o čínské open-weight modely, které se dají provozovat mimo API.

První reakce komunity ale nebyla o modelu, nýbrž o penězích. Nejvýše hodnocený komentář od u/InternationalRoom278 navrhuje dát modelu prompt „jak můžu dostat zpátky své náklady?". u/Standard_Alloy si všiml, že na pořádnou klávesnici a myš už nezbylo, a u/LateralEntry se ptá, jestli se dívá na hardware za milion dolarů. u/0rand to shrnul kysele: „Pěkné zapojení, pokud to vaše práce opravdu potřebuje. Hádám, že jste jaderný fyzik nebo lamač šifer a přidaná hodnota je enormní. Nebo je to jen barva vašeho Bugatti."

Věcnější linka se točí kolem ceny a propustnosti. u/Holiday_Point_603 počítá, že při nejnižších cenách stál jeden Spark kolem 2 000 €, takže 32 tisíc za celý cluster „není zas tak špatné" — a dodává, že se vždy bál nízké šířky pásma, ale vývoj s engram tables by to v dalších generacích mohl obejít. u/alphapussycat nabízí levnější cestu: server s několika terabajty DDR5 v šestnáctikanálovém zapojení přes dva počítače, který by měl brát i méně energie. u/Dazzling_Welcome_719 má dva Sparky po zhruba 7 000 dolarech a sám přiznává, že už řeší, jestli to stálo za to.

Na kvalitu modelu přišla řada. u/DigitalguyCH píše, že Kimi 3.1 testoval přes placené API a je „mnohem, mnohem výš než QFN, GLM 5.3 a Deepseek flash a velmi blízko Claude" — a že takovou úroveň lokálního AI ještě nikdo nezažil. u/Unable-Character6435 přidává střízlivější pohled: K3 je „ďábelsky chytrá", ale kdo si zvykne na 200 tokenů za sekundu, už se nevrátí. Jeho prognóza na rok 2027 zní: frontier model na plánování, lokální model na necenzurované provedení.

Technické detaily ale v příspěvku chybí a část vlákna se po nich ptá. u/finkonstein chce vědět, jaké kvantizace a jaký stack autor používá, jestli nasadil MTP a jaké kontextové okno, kolik souběžných uživatelů se do čísel vejde. u/Life_is_important nabízí jiný trik: nechat GPT Astra orchestrovat Qwen 4 35BA3 a dosáhnout kvality blízko Astry bez plýtvání drahými tokeny — stejný pokus s Kimi by podle něj mohl dát přes 300 tokenů za sekundu.

Z diskuse tak zůstává hlavně otázka, komu se takový stroj vyplatí. u/GTHell to vystihl nejstručněji: „Limit je váš bankovní účet."
