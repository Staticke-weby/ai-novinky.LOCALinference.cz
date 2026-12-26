# 51052794
**Jev 1.16: TypeSafe AI sází na dlouhodobou podporu a nudný provoz**

Hacker News · solatic · 25. prosince 2026, 20:15 · 154 bodů / 86 komentářů · [diskuse](https://news.ycombinator.com/item?id=51052794)

TypeSafe AI vydalo model Jev 1.16 a spolu s ním poprvé označilo verzi za „LTSafe" — tedy model určený k dlouhodobému zabudování do produkčního softwaru. LTSafe modely mají slibovat 12měsíční deprekační lhůtu a garantovanou životnost; jev-1.16.0 dostal rovnou 24 měsíců a do konce roku 2026 na něj firma nabízí 50% slevu. Stejný příspěvek přináší i věci okolo: až 100 pracovních prostorů na organizaci s vlastními limity, HIPAA a SSO pro enterprise, a příslib, že od půlky ledna 2027 poběží hlavní endpoint i v EU a APAC. Starší modely 1.13 a 1.14 mají dostat deprekační oznámení během příštího měsíce.

Blog k tomu začíná otevřenou výstrahou: neobsahuje benchmarky, dema ani přehnaný marketing a je „nudnější než běžná vydání AI modelů, a to záměrně". Firma to zdůvodňuje tím, že fragmentace inference fleetu je drahá a že běžný zvyk rychlých deprecací u LLM je v produkčním softwaru neobvyklý. Model 1.15 zůstal interní, protože se podle FAQ nevyplatilo fleet dál dělit.

Nejvýše zdvižený komentář patří uživateli V__, který na disclaimer zareagoval slovy, že je „smutné, jak je to osvěžující". gr_norm přidává, že když lidé u moci zůstanou při zemi a drží se vědy, čte se to lépe. Rychle se ale objevila i kritika: jjice píše, že nezveřejnit nic vypadá, jako by šlo o slabé vydání, a celé vystupování TypeSafe mu přijde jako „my nejsme jako ti ostatní" — i když jim drží palce. theanonymousone lakonicky dodává: „Ceny by byly fajn."

JacobAsmuth přišel s ostrou pointou: stejně „osvěžující" by mu prý bylo, kdyby automobilka neuvedla spotřebu svého nového modelu, a přidal odkaz na Artificial Analysis s tvrzením, že model je slabý. alasr to čte jako pokračování starších narážek na Doomers.AI: „Tentokrát to není doom marketing, tentokrát je to náš vlastní marketingový tým."

Pak se diskuse stočila k tomu, k čemu jsou vlastně „decision modely" dobré. Surdaf-nuvdo7 se ptá, jestli s nimi lze něco dělat v běžném životě; k__ odpovídá, že toho moc není, „snad jen rozhodovat tikety". redsymbol vidí jejich místo v evaluech jako automatizovaných testech s LLM soudcem, berdon v klasifikačních promptech, které nahradí reasoning tokeny. RALaBarge posílá přepisy konverzací po malých kusech do Jevu, aby zjistil, jestli v nich není otázka — funguje to díky odezvě pod 200 ms. alexis2b jimi třídí PDF s finančními podmínkami, speedyStuff_ hledá UI elementy podle popisu, joewhale kategorizuje transakce v dumplingmoney.com a alin23 to shrnuje jako „velmi chytrý switch-case". preommr by je rád využíval, ale při započtení cache mu cena nepřijde konkurenceschopná.

