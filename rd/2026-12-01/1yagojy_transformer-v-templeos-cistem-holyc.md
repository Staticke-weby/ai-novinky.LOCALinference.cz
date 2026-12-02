# 1yagojy
**Transformer s 1,51 milionu parametrů běží v TempleOS v čistém HolyC**

r/LocalLLM · u/FirefighterOk3832 · 1. prosince 2026, 23:06 · 1038 bodů / 143 komentářů · [diskuse](https://www.reddit.com/r/LocalLLM/comments/1yagojy/)

Vývojář přímo v TempleOS V5.03 od nuly natrénoval transformer s 1,51 milionu parametrů v čistém HolyC, bez Pythonu, PyTorchu, libc i SIMD. Slovník si postavil vlastním BPE a model předtrénoval na bibli krále Jakuba na 15 jádrech s optimalizátorem kombinujícím pětikrokový Newton-Schulz s Nesterovem. Kontext natáhl na 2048 tokenů pomocí YaRN a attention přepsal na úspornou řádkovou variantu se složitostí O(T), po doladění na otázkách ve formátu System/User/God pak inference s kvantizací vah do Q8 zvládá kolem 1 241 tokenů za sekundu. Kód, váhy i nastavení pro QEMU zveřejnil na GitHubu, včetně linuxové větve přeložitelné kompilátorem hcc.

Největší ohlas sklidila otázka, co by si o dnešních jazykových modelech myslel Terry Davis, autor TempleOS. Příspěvek uživatele u/Top-Fig1538 vystřelil ke špičce diskuse a zbytek vlákna na něj navazuje ve stejném duchu: u/ComprehensiveJury509 míní, že by byl autorovi hrdý, a u/HiddenFaceOpenMouth dodává, že by model nebral jako útok na své dílo, ale jako pokročilou verzi svého orákula pro náhodná slova. Ozývá se i opačný tón, že boží jazyk měl být podle Terryho pro lidi nesrozumitelný, jak připomíná u/Embarrassed-Bus7956, pokračování jeho práce v tom ale vidí skoro všichni.

Zároveň se diskuse proměnila v přehlídku upřímného obdivu a přehánění. Uživatel u/Demortus to označil za jeden z nejpůsobivějších výkonů, jaké na Redditu viděl, u/redwar226 mluví o historickém úspěchu, který už nepůjde překonat, a u/Dangerous_Bid2935 příspěvek rovnou pasoval do síně slávy r/LocalLLM. Mezi gratulacemi se drží i suchý humor: u/Studio271 se s předstíranou lítostí omlouvá, že to autor vůbec podstoupil, u/ahorsenamedjeff mluví o posunutí posedlosti na novou úroveň a u/Ornery-Top5923 lakonicky vyhlašuje, že autor vyhrál internet.

Nechybí ani zvědavost, jak se takový biblický model chová v praxi. Uživatel u/Status-Secret-4292 se ptá, jestli stavba nebo provoz přinesly něco nečekaného, nějaké typicky svérázné chování, a u/Retovath zase doufá, že kód využívá i pověstné animované holy sprity, které HolyC umí vkládat přímo do funkcí. Nejvtipnější ukázku přesnosti přinesl u/redthump s výměnou „Kdo zabil Goliáše?" – „Pastýř Marie", kterou glosuje tím, že model zná bibli asi stejně dobře jako on sám. A u/boyobob55 už sní dál a navrhuje do TempleOS přestěhovat i agentní nástroje typu OpenCode, aby tam velký model mohl kutit vlastní věci.

Je to stejně pocta původnímu TempleOS jako bláznivý technický kousek: natrénovat moderní architekturu v prostředí, které s něčím takovým nikdy nepočítalo.
