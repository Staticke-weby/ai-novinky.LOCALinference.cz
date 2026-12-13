# 50865101
**No Slop UI: skill, který učí Claude Code a Codex nedělat ošklivá rozhraní**

Hacker News · LeoStehlik · 12. prosince 2026, 13:34 · 146 bodů / 105 komentářů · [diskuse](https://news.ycombinator.com/item?id=50865101)

Leo Stehlik vydal No Slop UI, bezplatný skill pro Claude Code, Codex a další agenty postavené na skills.sh. Vzniklo to z jeho vlastní únavy: agenti mu opakovaně vraceli funkční, ale nepřehledné obrazovky, a on jim pořád dokola psal stejnou kritiku. „V podstatě jsem outsourcoval svoje otravování,“ shrnuje to na stránce projektu. Skill je jeden soubor `SKILL.md` s pravidly a kontrolním seznamem pro revizi hotové obrazovky; instaluje se přes `npx skills add` a vyžaduje Node.js 22.20 a novější.

Ukázka na stránce pracuje s frontou osmi vydání. V původní verzi uživatel na rozlišení 1280 × 800 vidí tři celé karty a to, které vydání je zablokované, musí dolovat — to potřebné je páté. Po přepracování je z karty vidět, že audit log export drží Maya Chen a co k tomu potřebuje Security; na telefonu se majitel a stav drží u sebe a podrobnosti se otevřou ťuknutím na řádek. Stehlik stejný postup používá i při tvorbě prvního návrhu — u pozvánkového formuláře chce vědět, jaká práva komu dává, ještě než klikne na Send.

Nejživější větev diskuse ale není o designu, nýbrž o fintě. Uživatel ada-h00k radí nechat agenta nejdřív udělat program, který vypadá jako software pro Windows 95, a teprve pak na něj aplikovat moderní téma, například Breeze z KDE Plasma. „Vypadá to dost profesionálně na to, aby to uspokojilo i lidi v oblecích,“ píše. dijit přiznává, že tohle byl jeho vlastní cheat code: obvykle žádá dodržení human interface guidelines pro Windows 95 a až v druhém průchodu průzkum webového interaction designu. A trueno popisuje vlastní unicode komponentovou knihovnu „nudnou jako linuxový mailing list“ — klasické modré odkazy `0000FF`, po kliknutí fialové, postranní panel jako rozbalovací strom s `[+]` a `[-]`. Vadí mu spíš opačný extrém: kolega produkuje reporty s tmavým režimem, fialovo-oranžovým svícením, odznaky všude a hromadou vysvětlujícího textu na každé kartě, a diví se, že je lidé nepoužívají.

Druhá linka sporu se točí kolem toho, jestli má smysl psát design pravidla do promptu. piterrro radí rovnou sáhnout po hotovém design systému — shadcn, IBM Carbon nebo čemkoli podobném — a ještě před stavěním nechat agenta napsat user stories. rafram je skeptický: shadcn podle něj slop jen „supernabíjí“. docheinestages namítá, že samotné poukázání na design systém nestačí, protože model dokáže selhat jinak, třeba když místo komponent použije text se středovou tečkou. Stehlik k tomu přidává zkušenost, že nedeterministický systém postaví ze tří zadání tři různé věci bez ohledu na user stories; skill mu začal dávat smysl, až agent dostal konkrétní knihovnu opakovaně použitelných bloků a mohl stavět „továrním“ způsobem. xlii mezitím propojil Claude s Figmou a nechává si komponenty a tokeny přímo odtud.

Nejostřejší kritika přišla na samotný výsledek. docheinestages si všiml, že v ukázce zůstaly stopy slopu: proč je nahoře „8 open releases“, když hned pod tím je znovu číslo 8, a proč se stejná položka objevuje znovu v seznamu vpravo. „Slop není jen fialová barva. Je to cokoli, co je v UI bez důvodu,“ napsal. madibo3156 s ním souhlasí a dodává vlastní definici: slop je artefakt, který vzniká hlavně z toho, že zadavateli chybí vkus na to, aby rozlišil, co by bez LLM nikdy nevzniklo — žádný slušný editor by větu „8 open releases“ nenapsal. Podobnou pochybnost vyslovil i splittydev, jestli se No Slop UI výrazně liší od Taste Skillu; Stehlik přiznal, že o něm nevěděl, ale překryv je podle něj značný a srovnávací sekci na stránku doplní.

Pro čtenáře z toho plyne spíš střízlivost: pravidla v souboru pomůžou s tím, co agent dělá pořád špatně, ale nenahradí rozhodnutí, co v rozhraní vůbec nemá být.

---

[Zpět na index dne](00-index.md)
