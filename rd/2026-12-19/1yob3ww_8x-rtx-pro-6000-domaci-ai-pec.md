# 1yob3ww
**8× RTX Pro 6000: jak si postavit domácí AI pec a utopit úspory**

r/LocalLLaMA · u/yeah_likerage · 19. prosince 2026, 01:55 · 1706 bodů / 413 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yob3ww/)

Uživatel u/yeah_likerage rozepsal svou osmigrafickou stanici: 8× NVIDIA RTX PRO 6000 Blackwell Max-Q s 96 GB GDDR7 ECC, tedy 768 GB VRAM celkem, na základní desce ASUS Pro WS WRX90E-SAGE SE s Threadripperem PRO 9975WX. Na stroji běží plná FP8 verze DeepSeek v4.1 Flash 1214 rychlostí 200–400 tokenů/s; za poslední dva týdny prý zkusil i GLM 5.3 flagship, Inkling 2 small, Amazon Ergo a Mistral 5 422B. Krmí ho dvě napájecí jednotky SilverStone HELA 2500Rz přes dvojici UPS, celkový DC příkon odhaduje na zhruba 3,4 kW. Autor sám předem přiznává, že šlo o „obrovské vyhození peněz".

Projekt vznikl omylem — původně chtěl jen provozovat malé open-weight modely na dvou RTX 5090, a jak sám píše, byla to „série špatných rozhodnutí". Největší problém nebyl výkon, ale teplo: místnost kde stroj stojí pravidelně dosahovala 32 °C, dokud nepřidal 3D tištěný kryt a 150mm odsávačku vyhánějící vzduch od GPU ven. Teď prý drží 22 °C a karty jedou při 100% zátěži na 70 °C. Druhou bolestí byly PCIe sloty — tady se přesvědčil o hlouposti MCIO kabelů, až než skončil u switch karet C-Payne s čipem Switchtec PM50100 a 100 linkami Gen5.

V diskusi se však nejvíc řeší peníze. Nejhlasitější komentář, u/TaroNo3908Throwaway s 921 body, předpovídá, že za tři roky bude autor „buď nesnesitelně domýšlivý, nebo neuvěřitelně hloupý. Nevím, co z toho". u/incutt provedl odhad rozpočtu: dnes by osm karet vyšlo na 108 000–132 000 dolarů, celý stroj na 129 640–155 340 dolarů před daní, zatímco na začátku roku 2025 by to bylo kolem 87 260 dolarů. u/hypyr24x to shrnul slovy, že postavil „komerční topení s 768 GB VRAM", a u/Bob_SUS konstatoval, že „má mini datacentrum".

Někteří se ale autorova zastávají. u/hyudryu počítá, že pronájem osmi RTX Pro 6000 stojí 15 000 dolarů měsíčně, takže návratnost by byla „jako 1–2 měsíce". u/Inevitable_unedible vzkazuje, že když na to má a baví ho to, ať do toho jde. u/xrothgarx přiznává, že mu post slouží jako referenční bod: „Díky, že jsi ten, na koho můžu ukázat s tím, že zase tak špatný nejsem."

Zbytek vlákna je směsice obdivu a praktických dotazů. u/N0tAnExp3rt se ptá, k čemu je WD-40 na fotkách vybavení, u/Methodical_Science zajímá, jestli musel kvůli příkonu tahat nový okruh k jističi, a u/South_Western1263 chce vědět, co na takovém stroji vlastně provozuje. Objevují se i nápady jako solární panely nebo pronájem nevyužitých GPU přes vast.io — a u/EspHack dodává, že „v určitém bodě se to bude považovat za zbraň hromadného ničení".

Kdo by chtěl podobný stroj stavět, měl by si z diskuse odnést jedno: osm karet zvládne teplo a rozpočet rychleji než techniku.
