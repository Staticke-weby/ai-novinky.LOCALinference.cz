# 1yxdkvm
**Kelvin Agent Mode: z jedné věty k hotové desce plošných spojů**

r/ClaudeAI · u/Puzzled-Stick9170 · 30. prosinec 2026, 16:53 · 1050 bodů / 112 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yxdkvm/)

Patnáctiletý autor, který před dvěma týdny představil Kelvin — port KiCadu 10 do Rustu —, vydal Kelvin Agent Mode. Nástavba je zdarma a open-source pod GPL-3.0, otevírá a ukládá běžné KiCad 10 soubory a slibuje vzít lidskou větu („chci malý senzor počasí") až k objednatelné desce s pouzdrem. Řídí to postava jménem Chief, která se sepíše specifikaci (velikost, energie, porty, rozpočet) a předá práci šesti specialistům.

Ti se dělí podle oboru: Schematic čte skutečné tabulky pinů, kreslí pojmenované bloky, přidává ESD/TVS ochranu a decoupling; Parts ověřuje konkrétní MPN proti živému skladu LCSC a cenovým hladinám; Layout umisťuje podle elektrické priority a routuje vestavěným nativním autorouterem v Rustu, který nyní dokončí 17 z 20 veřejných testovacích desek; read-only Reviewer má tlačítko Second opinion a zkoumá SPICE i „Kelvin X-ray" (teplo, špičkové proudy, zpětné cesty); Case změří konektory, montážní díry a nejvyšší součástky a postaví pasující pouzdro na 3D tisk či CNC.

Kelvin Agent Mode pohání lokální Claude Code CLI, ale spolupracuje i s Codex, OpenCode, Ollamou/LM Studio a Droidem. Autor na třech reálných deskách (DC zátěž, macropad s ATmega32U4, osmikanálový izolovaný vstup) uvádí průměr 1,08 milionu tokenů na desku místo 7,09 milionu u Backplane, tedy o 84,8 % méně, a čas 5 minut 59 sekund místo 12 minut 9 sekund. Vysvětluje, že navíc využívá vaše vlastní předplatné Claude, a přiznává, že sítě použil paralelní agenty v git worktrees.

Diskuse je plná pochopení i brzdění. Nejvýše hodnocený komentář je lakonický: „Tohle je svatý grál takového appky, pokud to funguje tak, jak se píše," vzkazuje u/Site-Staff. Pod ním se ozývá u/PestoPastaLover s praktickou otázkou, jak si takovou desku nechat vůbec vyrobit — bot tlumočící shodu diskuse odpovídá službami JLCPCB, PCBWay a OSHPark.

Tu hlavní výhradu nadhodil vývojář hardwaru u/Far-Anything9277: úspora tokenů je pěkná věc, ale problém „vibe-hardwaru" je podle něj jinde — chybí hluboké znalosti, které by modelu řekly, na co se dívat. „Teď je mizerný v layoutu desek s vysokofrekvenčními spojeními, mnoha linkami a mnoha vrstvami, i když mu dáte všechny znalosti našich layoutérů," píše. Ať se snaží vyhovět všem požadavkům, vždycky prý některé opomene.

Vedle toho se řeší maličkosti: u/SmashShock upozorňuje, že u tlačítek jiných agentů než Claude vede odkaz jen na jejich GitHub stránku; u/keitarusm tvrdí, že aplikace posílá uživatelská data na trykelvin.app bez ohledu na nastavení; a hned několik lidí (u/college_hustle, u/Spiritual-Metal-1889) se ptá spíš na to, jak je udělané poutavé promo video a web než na samotné desky. u/Additional-Song4826 chce vědět, zda do 6,6× menší spotřeby počítají i opakování po selhání ERC, DRC a autorouteru a která z dvaceti desek routováním stále neprošla. Rýpanec u/Individual_Big873 shrnuje nejzasvěcenější strach dne: „Už se těším, až hasičům vysvětlím, jak jsem to popsal."

Pro hobbyisty a malé projekty to zní jako slušný start; jako náhrada ostříleného návrháře zatím ne.
