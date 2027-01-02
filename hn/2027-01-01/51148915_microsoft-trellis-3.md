# 51148915
**Microsoft TRELLIS.3: generování 3D geometrie agenty**

Hacker News · lasajar · 1. leden 2027, 18:06 · 744 bodů / 243 komentářů · [diskuse](https://news.ycombinator.com/item?id=51148915)

Microsoft představil TRELLIS.3, model pro generování a úpravy 3D objektů po částech. Klíčový tah je oddělení tréninku od návrhu workflow: model se učí generovat geometrii v určené oblasti a až při inferenci se rozhoduje, co dál. Agent nebo tvůrce může výsledek prohlédnout, vybrat místo, které chce změnit, a nechat ho přegenerovat — každý výsledek se stává výchozím bodem pro další operaci. Stejný model tak zvládne celý tvar, lokální úpravy, doladění detailů i vytvoření samostatné části.

Autoři to popisují jako jeden problém: vygenerovat geometrii v zadané 3D oblasti podle sady podmínek. Mřížka se dělí na bloky 16³ voxelů, světle zelené bloky tvoří cílovou doménu Ω a určují, kam smí model zapisovat. Přidávají se tři volitelné podmínky — sémantické reference (obrázky, clay rendery, výřezy částí), prostorové vodítka (3D ukotvené vzory, mračna bodů) a geometrický kontext, tedy které sousední plochy mají pokračovat. Architekturu tvoří řídký Transformer s 3,88 miliardy parametrů, který pracuje přímo s polem posunu povrchu bez VAE, takže si jednotlivé kroky předávají výsledek beze ztráty. Web ukazuje i galerii 210 generování v rozlišení 2048³ a srovnání s TRELLIS.2, Pixal3D, Hi3D 1.0 a UltraShape.

První věc, která lidi v diskusi zarazila, je chybějící vydání vah. Uživatel rustyhancock se ptá, k čemu je síťová topologie bez předtrénovaných vah. Autor příspěvku lasajar odpovídá, že Microsoft váhy u TRELLIS obvykle zveřejňuje až po několika týdnech, jako tomu bylo u TRELLIS.2, a že prodleva je podle něj nějaké pravidlo jejich politiky „Responsible AI".

Věcná kritika přišla od uživatele dagmx: uznává, že jde o velký skok proti předchozím modelům, ale všímá si, že marketing tentokrát ukazuje spíš vícestupňové iterace než jednorázové výsledky. Vadí mu, že stránka neuvádí rozlišení voxelové mřížky u jednotlivých ukázek ani čas doladění, a stejně skoupý je prý i článek. „Výsledky jsou velmi působivé, ale ten marketingový úhel mi přijde trochu zavádějící," shrnul.

Druhá kritická linka se týká topologie. Uživatel mobiuscog se ptá, kde jsou wireframy — buď nejsou záměrně, protože je topologie hrubá a nevhodná k animaci, nebo je model zbytečně vysokopolygonální. embedding-shape s ním souhlasí: na všech obrázcích, vizualizacích i ve videu není jediný drátěný model. mewse-hn to zklidňuje vysvětlením, že model generuje 2048³ voxelové objekty, takže o polygony v pravém slova smyslu nejde, a Rapzid dodává, že retopologie a baking jsou pořád na svém místě a nástroje na automatickou topologii byly dobré už před érou AI.

Ideové vlákno pod titulkem se zvrhlo v předpovědi na rok 2030: podle uživatele echelon bude každý dělat hry, Roblox a uzavřené ekosystémy zmizí a trh se zaplaví obsahem podle stejného zákona rozdělení jako knihy nebo YouTube. Proti tomu se ohradil dagmx s tím, že Roblox táhne sociální zážitek a ne nástroje, a 8n4vidtmkvmk, že sólový vývojář nikdy nedá rozsah GTA 6, protože AI neví, co lidi baví.

Na okraj se řešil i název — host a titulek prý čtenáře jareklupinskiho zmátly natolik, že čekal starý DOS program, na což herodoturtle přidal „kdyby to aspoň bylo TRELLIS.BAS". A protože promo video na začátku stojí na Buddhovi s šesti prsty, ptal se patrickmcnamara, jestli je to vtip: easterncalculus to vysvětlil jako ukázku opravy spojených prstů iterativním průchodem a XenophileJKO přidal postřeh, že šest prstů u Buddhů není až tak neobvyklé.

Zbytek je o tom, že se 3D generování mění z jednorázovky na řemeslo: hodnotit se dá nejen první dojem, ale i to, kolik úprav si výsledek ještě vyžádá.
