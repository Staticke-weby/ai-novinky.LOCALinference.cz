# 1yvnnog
**Opus 5.6 vyřešil rušení VHS přes Wi-Fi router: změřil 9,766 Hz**

r/ClaudeAI · u/flatfootgoofyfoot · 28. prosince 2026, 15:58 · 525 bodů / 40 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yvnnog/)

Uživatel digitalizoval staré VHS kazety a v každé nahrávce mu hučel hlasitý, šumivý hukot. Claude Code nakonec přišel na to, že za něj může Wi-Fi router stojící přímo vedle videorekordéru: po odpojení routeru hluk zmizel. Během pátrání si ale nejdřív myslel, že je vadná základní deska VCR, a autorovi doporučil ji vyměnit.

Cesta k diagnóze byla spíš řemeslná než geniální. Claude sám upravil konfigurační soubory OBS pro zachytávání VHS, nahrál zvuk přímo z capture karty a změřil ho, přečetl manuál videorekordéru a vymyslel testy, které šly provést bez dálkového ovladače — třeba pustit telefon přes přední konektory. Porovnal také prázdnou kazetu s nahranou a zjistil, že stejný šum mají obě. Pak se ale rozhodl pro vadnou desku a výměnu VCR; autor ho požádal, ať najde lidi se stejným problémem.

To se ukázalo jako klíčový obrat. Claude našel několik starých diskusních vláken, která za rušení vinila blízké Wi-Fi routery, vzpomněl si, že router vysílá beacon každých 102,4 ms, tedy 9,766krát za sekundu, a vrátil se ke svým dřívějším nahrávkám. Naměřil přesně 9,766 Hz na prázdné i nahrané kazetě, uznal, že se mýlil, a poradil router nekupovat nový. Autor k tomu dodal, že router opravdu stál hned vedle rekordéru, a z celé epizody udělal přehledný graf.

Nejvyšší hodnocení v diskusi ale sesbíral skeptický komentář u/ACTPOCBET: tohle není moment AI vynalézavosti, protože AI sama úkol nezvládla a nabídla špatné řešení — správnou příčinu našla až poté, co hledala podobné zkušenosti ostatních. Autor s tím souhlasí a říká, že právě proto příspěvek zveřejnil. Pod povrchem je tak obava, kterou komentátor pojmenoval ostře: čím víc lidí se bude ptát AI, tím vzácnějším zdrojem se stanou lidská fóra, z nichž se AI učí.

u/6GoesInto8 přiznal, že nejdřív myslel, že autor dal Claudovi software defined radio dongle, a chtěl, aby mu pořídil rtlsdr a nechal ho výsledek zopakovat bez té staré diskuse. u/macrtraxer doplnil, že 102,4 ms odpovídá 9,765625 Hz, takže naměřených 9,766 Hz je téměř přesné číslo. u/VoidscarBulletHeaven označil za nejlepší část to, že model uznal chybu a zachránil autora od zbytečné koupě — většinou prý při nesouhlasu jen přidá na jistotě. u/TriXandApple byl tvrdší: Claude nejdřív odpověděl špatně a bez výhrad, pak udělal něco, co šlo vygooglovat, a přidal analýzu, aby dokázal, že měl pravdu.

Vedle toho se řešila praxe. u/FishScrounger se ptal, jestli by šlo přidat stínění a router nevypojovat, u/ChoiceHelicopter2735 vtipkoval, že bez routeru se autorovi nerozjede ani Claude. u/mityman50 přiznal, že digitalizuje kazety také a router má hned vedle VCR, takže se na záznamy půjde podívat znovu. u/Individual_Big873 to shrnul po svém: ten šum byl router, který asi desetkrát za sekundu křičí své jméno. A u/mrpoopistan přidal tip na další zábavu — nechat Claude načíst PySR a hledat v signálu matematiku pomocí symbolické regrese.

Poučení je jednoduché: model může být užitečný průvodce měřením i experimentem, ale odpověď, která problém skutečně vyřešila, přišla z cizích fór. Autorův router to ostatně potvrdil sám — stačilo ho odpojit.
