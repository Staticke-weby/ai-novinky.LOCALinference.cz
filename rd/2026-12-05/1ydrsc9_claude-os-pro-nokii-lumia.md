# 1ydrsc9
**Neprogramátor postavil s Claudem operační systém pro mrtvou Nokii Lumia**

r/ClaudeAI · u/Hour_Disk_1209 · 5. prosince 2026, 21:45 · 777 bodů / 82 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1ydrsc9/)

Cheip OS — operační systém pro mrtvou Nokii Lumia 735 s 1 GB RAM — dokončil autor, který sám sebe označuje za neprogramátora. Zahrnuje záplaty jádra, uživatelské rozhraní napsané v Rustu, zhruba dvacet systémových aplikací, OTA aktualizace i webový instalátor. Projekt je zdarma a s otevřeným zdrojovým kódem, nová verze vycházela přibližně jednou denně.

Rozdělení práce bylo podle autora jednoduché: on rozhoduje, co postavit, a všechno testuje na skutečném telefonu, Claude píše kód, čte logy z telefonu přes USB a opravuje, co se rozbije — včetně ovladačů, které podle něj jinde neexistovaly. Největší potíže prý nebyly v kódu, ale v paměti na 1 GB, v GPU a ve zprovoznění androidích aplikací.

Právě tady přichází nejvěcnější námitka. Uživatel u/Antique_Atmosphere97 upozornil, že „celý operační systém“ je hodně silné slovo: základ tvoří postmarketOS, nad ním je rustový shell a androidí aplikace běží přes Waydroid. „Přivést mrtvou jednogigovou Lumii takhle daleko ale není málo,“ dodal a zajímalo ho, jak často se vývoj zasekl na věcech, které prozradí jen hardware. Automatické shrnutí diskuse to potvrzuje: rozhraní je záměrně navržené, aby vypadalo jako Android, protože se autorovi líbí, ale samotné androidí aplikace jsou v kontejneru „strašně pomalé“. Nativní rustové aplikace naopak létají, takže je lepší brát zařízení jako „chytrý tupý telefon“.

Volání zatím nefunguje. Uživatel u/Specialist_Wall_5679 se ptal, jestli se dá s telefonem vůbec telefonovat, když má zastaralé 4G antény — podle shrnutí autor na modemových ovladačích s Claudem pracuje a brzy by měly přijít. u/MinscMinsc varoval, že bezpečnost systému je „blízko nule“ a že do zařízení nepatří jediný log.

Zbytek vlákna je směs nadšení a vtipů. Nejvýše hodnocený komentář od u/premiumleo zní „Android na Windows phone. Super“ a projekt vidí jako způsob, jak oživit staré telefony jako záložní kus. u/Portus387 navrhl přidat do systému aplikaci Claude, „aby ho vylepšoval, jak ho používáš“, a u/Rocketval poznamenal, že za mnohem méně ho zablokovali z bezpečnostních důvodů. u/Knucles668 vzpomíná na cyanovou Lumii 920 a ptá se, jestli tuhle éru nečeká osud tuningovaných Civiků z nultých let. u/Heinz2001 už prý od nuly přestavěl firmware starého dronu a čeká, že brzy přijdou televize, lednice a pračky. u/Paperlamp_dev se zajímal, kolik tokenů to spálilo; u/Disillusioned_Sleepr odhadl, že za 200 dolarů v tokenech mohl mít starý Android s větší kapacitou za 60, ale soudit nikoho nehodlá.

Ať už je to z velké části postmarketOS, nebo ne, oživit telefon, na kterém už nikdo nic nevyvíjí, je jiná liga než další aplikace do obchodu.
