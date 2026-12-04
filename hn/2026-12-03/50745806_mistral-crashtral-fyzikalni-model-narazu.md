# 50745806
**Mistral představil Crashtral: fyzikální model spočítá náraz auta v sekundách**

Hacker News · acossta · 3. 12. 2026, 15:02 · 152 bodů / 12 komentářů · [diskuse](https://news.ycombinator.com/item?id=50745806)

Mistral představil Crashtral, první fyzikální foundation model ze své řady Forged. Model v sekundách predikuje, jak se zdeformuje karoserie při čelním nárazu, a naučenou fyziku přenáší mezi různými vozidly. Trénoval se na 40 tisících plnohodnotných simulací nárazu osmi vozidel, největší verze má 1,5 miliardy parametrů a zvládá sítě s více než 20 miliony uzlů. Váhy mají vyjít open-source na Hugging Face v lednu 2027.

Podle firemního blogu jde o pokus přenést scaling laws z jazykových modelů do simulace nárazů. Model čte vůz jako několik tisíc tokenů — seskupuje síť do částí a záplat a každý svar či spoj reprezentuje samostatným tokenem, protože napočítání špatného spoje mění chování celé kabiny. Na jemnější síti, než jaké byly v trénovacím korpusu, potřeboval 18krát méně dat než model trénovaný od nuly. Mistral uvádí milimetrovou přesnost a na metrikách OLC, špičkovém zpomalení a změně rychlosti chybí o 14 až 23 % méně než nejlepší baseline. Stellantis model ověřuje na vlastních nárazových datech.

Diskuse ale začala skepsí. Uživatel constantcrying napsal, že je „extrémně nepřesvědčen": podobných dem už viděl mnoho, všechna vypadala slibně, ale žádné se nedostalo do skutečného inženýrského procesu. Připomněl, že kvalita predikce přirozeně klesá, čím dál se model dostane mimo trénovací distribuci — a že modely jsou nejlepší v předpovídání toho, co už znají.

S tím souhlasil rexskimmer: práce sama v dodatcích přiznává omezený rozsah a v nejlepším případě jde o další aproximační nástroj. Podle něj navíc FEA v rozvoji vozů většinou není úzkým hrdlem — i když výpočty trvají dny, čas zabírají jiná, jemnější inženýrská rozhodnutí, protože návrh musí obstát v reálném světě, který rovnice nepostihnou úplně.

Samostatnou linku otevřel alex7o, který chce vidět jediné srovnání: s BeamNG. constantcrying mu oponoval, že jde o nesmysl — BeamNG je hra, která musí běžet v reálném čase, žádné konečné prvky nepoužívá a deformaci jen „předstírá" hrubou sítí pružných tyčí, takže její výsledky jsou vůči plné FE simulaci nefyzikální a srovnání nemá smysl. lejeanvaljean naopak ocenil posun od dnů k sekundám a složil poklonu i tomu, kdo v Mistralu vymýšlí názvy modelů. buildbot dodal, že by model byla „extrémně zábavná věc do herního enginu", kdyby se někdy podařilo ho zprovoznit v reálném čase — a smodo hned doplnil předpověď: plugin do BeamNG napsaný vibe codingem za tři, dva, jedna.

Závěr čtenáře: technicky ambiciózní výsledek, u kterého komunita zatím nevěří, že překročí hranici působivého dema.
