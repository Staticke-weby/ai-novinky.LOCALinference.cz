# 1ydhog9
**Claude postavil trailer i nástroje pro tahovou hru The Backwave**

r/ClaudeAI · u/schiehll · 5. prosince 2026, 14:22 · 2315 bodů / 369 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1ydhog9/)

Vývojář schiehll staví tahovou taktickou hru The Backwave, ve které posíláte svou mysl zpět v čase do pronajatých těl. Všechno, co je v traileru k vidění kromě aut, zbraní a lidí, podle něj vytvořil Claude — od scén v Blenderu přes shadery až po vlastní realtime engine. Modely dělá v Blenderu a textury v Substance, Claude dostane co nejvíc uměleckého vedení a výsledek se iteruje, dokud scéna nesedí.

Postup je popsaný jako smyčka: zadat atmosféru, kterou má scéna mít, projít a upravit blenderovské výstupy, a pak Claudovi říct, aby Cycles render napodobil v jejich vlastním enginu s realtime světly. Následují dílčí zadání — vlastní render pipeline pro postprocessing, shadery pro okkluzi, vodu, déšť, VFX a částice. Občas si prý Claude zavolá i Codex, aby vygeneroval obrázky na cedule ve scéně.

Pro debugging si nechal napsat macOS aplikaci, která obaluje engine. Když hru přes ni pozastaví, uloží se posledních 30 sekund hraní a on může klikáním do světa scény přidávat komentáře, které zůstanou v kontextu. Z každé session pak vezme ID a pošle Claudovi přesný rámec i třicetisekundový záznam cesty k chybě, aby ji mohl reprodukovat a opravit. Druhá aplikace jménem Lanes hlídá paměť stroje: když běží několik Claudových sessions paralelně přes worktrees, několik instancí Blenderu a enginu, zařadí požadavky do fronty a spustí je, až se uvolní paměť.

Nejvýš v diskusi je ale rada, která se týká propagace, ne kódu. Uživatel wallvermin varuje, že inzerovat hru na vývojářských kanálech se nevyplácí: účet má podle SteamDB jen 240 followerů, a pokud jsou to primárně vývojáři, Steam bude organicky doporučovat hru „lidem jako vaši followeři“ — tedy dalším vývojářům. „Hra vypadá skvěle, odvedl jsi úžasnou práci, ale řekni to všem až po vydání,“ shrnuje svou radu.

Zbytek vlákna řeší, co je vlastně na výsledku práce modelu a co člověka. Uživatel eyesdief píše, že hra nevypadá tak „AI made“ jako jiné ukázky, a připomíná, že záleží, jak tvůrce do generovaného obsahu vloží lidské prvky. DenziiX to rozvádí přirovnáním k Jarvisovi: Iron Man podle něj neřekl „Jarvisi, tady je odkaz mého otce, najdi nový prvek a neudělej chybu“ — AI slouží jako asistence pro rychlejší provedení, ne jako autor. „Tohle žádná AI sama nevytvoří, je v tom spousta plánování a iterací,“ dodává.

Vedle toho se opakuje několik konkrétních chvál: Hansimoisterovi to připomíná XCOM, RedScharlach ocenil přechod, kdy přijede policejní auto — „super elegantní způsob, jak spawnovat nepřátele“. Scott-Whittaker tleská, že hra vzniká na Macu, a unchiusm přiznává velmi podobný postup včetně nástroje na sběr bug reportů a fronty pro Godot sessions, aby mu Mac nezabil paměť. ArtisticCandy3859 se ptá právě na Lanes, protože mu multi-session Claude Code sežral RAM i disk. A nejméně pět lidí chce vědět, jaká je hudba z traileru — odpověď v diskusi nezazněla.

Zůstává otázka, kterou nikdo nezodpověděl: kde přesně končí nástroj a začíná autor. Podle vlákna to tentokrát vypadá, že na straně člověka zůstalo dost.
