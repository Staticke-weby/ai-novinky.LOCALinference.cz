# 1ytqi81
**Patina: open-source textury a meshe bez difuzních modelů, řízené Claudem**

r/ClaudeAI · u/Kim2091 · 26. prosince 2026, 04:07 · 469 bodů / 20 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1ytqi81/)

Autor pod přezdívkou Kim2091 vydal Patinu, bezplatnou open-source sadu nástrojů postavenou s Claude Code
na tvorbu PBR textur a meshí pro hry a mody — bez difuzního generování. Místo generování pixelů vzniká
každá textura procedurálně z krátkých, čitelných receptů `.pat`, do kterých může umělec kdykoli sáhnout
rukou nebo je s Claude vyvíjet společně. Vedle textur umí nástroj i detailní modely a rekvizity, opět
z kódu, který si lze upravit.

Součástí balíčku jsou `CLAUDE.md`, jednostránkový průvodce `patina guide` a volitelný MCP server, takže
Claude Code zvládne celý cyklus sám: napíše recept, spustí `patina sheet` nebo `patina look`, vizuálně
zkontroluje osvětlený render i všechny PBR mapy po boku referenční textury a podle toho iteruje. Živé
GUI v prohlížeči umožňuje tahat posuvníky (zapisují zpět do receptu) i kliknout na materiál a nechat
poznámku, kterou Claude přes `patina look` uvidí. Výsledky jdou až do 8K a bez švů, exportují se do PNG,
DDS, glTF, hotových modů pro RTX Remix a souborů Substance Designer (`.sbs`). Licence je Apache 2.0,
vytvořené materiály patří autorovi díla i pro komerční projekty. Dvacet materiálů na ukázkách vznikl
sám s autorovým vedením a kontrolou; funguje to zatím testovaně na Linuxu, macOS kvůli Vulkanu ne.

Nejvýše hodnocený komentář má uživatel u/Zapwizard, který díky nástroji za pár minut a s několika
referenčními obrázky proměnil své provizorní textury v něco detailnějšího a přiložil srovnání. Proti
tvrzení, že jde jen o další slop pro „remastery", autor v příspěvku přímo vystupuje: procedurální
přístup podle něj drží kontrolu v rukou umělce, a proto ho vytvořil, i když k AI na textury není
nakloněný.

u/6GoesInto8 vnímá projekt jako dobrý příklad pro lidi, kteří podceňují dopad AI — aplikace je
přímá a model pak zůstane mimo výslednou práci. Přidává i pozorování, že modely trénované na
biologii a materiálových vědách mají představu o elektronových mikroskopech a věcech, jako jsou
složené oči hmyzu.

Praktickou rovinu nejlíp popsal u/kiloru_ever: vracení osvětleného renderu a „špendlíků" z plátna přes
`patina look` spolu s hlášením chyb z `patina check` na jeden průchod je přesně to, co většině agentních
nastavení chybí, protože požádat model o surové shader nody v Blenderu končívá tiše rozbitými sockety
nebo šedou koulí. Ocenil také export do `.sbs` místo zamčení v proprietárním formátu a zeptal se, jestli
je v plánu MoltenVK.

u/CatsArePeople2- napsal, že nástroj testoval přes noc a ráno ho označil za „gamechanger", který
nahradil profesionální PBR textury v jeho workflow — po tom, co mu předchozí verze modelů nestačily.
u/StevenJ95 se ptal, jestli autor dělá projekt Burnout 3, protože se mu ukázky líbily. Ne všichni
jsou nadšení: u/JustFinishedBSG se ptal, proč něco takového dělat místo psaní kódu pro Blender nebo
Material Designer, a u/unoriginal_npc sháněl zkušenosti od těch, kdo už si to vyzkoušeli.

Patině se dá věřit proto, že neprodává nový model, ale nástroj s čitelnými zdroji — kdo čte `.pat`
soubory, může kdykoli pochopit i změnit, co AI navrhla.
