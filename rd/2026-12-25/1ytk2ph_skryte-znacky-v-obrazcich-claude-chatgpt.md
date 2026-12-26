# 1ytk2ph
**Claude i ChatGPT nechávají v obrázcích skryté značky**

r/ClaudeAI · u/Lumpy-Inside-4143 · 25. prosinec 2026, 22:18 · 681 bodů / 133 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1ytk2ph/)

Grafická designérka při práci na projektu zjistila, že JPG soubory, které jí Claude posílá, nesou v metadatech značku o tom, že soubor z Claude pochází. Když si prošla vlastní soubory, mělo ji každé zkontrolované JPG, některé PNG ano, ale žádné PDF. ChatGPT prý dělá totéž a navíc má vodoznak přímo v obrázku, takže ho nese i screenshot; Claude podle ní značí i text neviditelným vzorem. Obě firmy to mají podle autorky popsané na nápovědě, jen o tom nikdo nemluví, a vypnout se to u Claude nedá. Kdo si chce ověřit vlastní soubory, může vyzkoušet stránku claude.com/check-files.

Nejvíc hlasů v diskusi dostal u/Cool-Hornet4434 s varováním, že vodoznak je i v generovaném textu — kdo podle něj používá AI na cokoli víc než na korekturu interpunkce, má otisky Claude v podstatě ve všem, co napíše. Automatický souhrn modu to upřesňuje: u textu nejde o žádná typická „AI slova“, ale o skrytý statistický vzor ve volbě slov, který je pro člověka neviditelný a pozná ho Anthropic; spolehlivě se dá odstranit jen důkladným přepsáním.

Technicky se diskuse shoduje, že u obrázků jde o C2PA content credentials, které se dají odstranit snadno — u/proto-cool je staví proti vodoznaku SynthID od Googlu, jenž sice není úplně neviditelný, ale vydrží screenshot a nesundá se z obrázku jen tak. u/Damokeles rovnou posílá odkaz na githubový nástroj watermarks-remover a píše, že ho používá na mazání značek z metadat, a u/alextsayun to shrnul úsporně: otevřít, udělat screenshot, hotovo. u/JakSilver00 ale namítá, že i přímo od Claude dostal obrázky, u kterých kontrolní stránka tvrdila, že nic nenašla.

Část vlákna řeší, co vlastně značka znamená. u/ikrasnopolsky upozornil, že nadpis se ptá, jestli je výstup „made with Claude“, zatímco výsledek hlásí jen „processed by Claude“ — vysvětlit takové zelené odškrtnutí klientovi bude podle něj legrace. Několik lidí se divilo, že Anthropic vůbec generuje obrázky; souhrn to uvádí na pravou míru: Claude obrázky od nuly netvoří, upravuje existující soubory nebo kreslí kódem, proto to „processed by“.

Proti stížnostem stojí tábor, kterému se označování líbí — „Tohle je dobrá věc,“ píše u/AppropriateDig9401, podobně to vidí u/Busy-Beginning7577. u/Ok-Zookeepergame-698 připomíná, že článek 50 unijního AI Actu žádá označení veškerého AI obsahu. u/baldijo je k autorce tvrdší: grafik by přece o vodoznacích měl vědět. U čtenáře tak zůstává otázka, jestli je označování férová transparentnost, nebo past na profesionály, kteří si AI v práci jen nakousnou.
