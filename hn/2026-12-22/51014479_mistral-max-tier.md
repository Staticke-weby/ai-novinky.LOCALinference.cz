# 51014479
**Mistral uvádí tarif Max za 1,8 tisíce dolarů**

Hacker News · perks_12 · 22. prosince 2026, 23:02 · 216 bodů / 48 komentářů · [diskuse](https://news.ycombinator.com/item?id=51014479)

Mistral aktualizoval stránku s ceníkem a přidal nový nejvyšší spotřebitelský tarif Max. Stojí 74,99 dolaru měsíčně (bez daně) a nabízí „5× využití tarifu Pro“ ve Vibe, v CLI, IDE i na webu, rychlejší odpovědi a přednostní přístup ve špičkách. Nižší placený tarif Pro vyjde na 14,99 dolaru měsíčně a zahrnuje nové modely Mistral 5 Flash a Nano. Podle odhadu komentujících tak Max představuje využití Vibe v hodnotě kolem 1 800 dolarů.

Ceník je jinak postavený na stejných základech: Free nabízí omezené zprávy, vyhledávání a kódovací sezení, Pro přidává celodenní práci s Vibe a práci s tabulkami a prezentacemi, Max pak „vše z Pro“ s pětinásobnou kvótou. Týmový tarif stojí 24,99 dolaru na uživatele a měsíc, enterprise zahrnuje vlastní SLA a soukromá nasazení.

První reakce se ptala, proč jsou funkce Pro a Max „identické až po limity použití“. Odpověď přišla hned: rozdíl dělá právě pětinásobná kvóta a přednostní přístup. Nejostřejší otázka ale směřovala k částce 1,8 tisíce dolarů — uživatel qeternity se ptal, odkud se to číslo bere. eigenspace to odvodil z „5× kvóty Pro“: Pro prý zahrnuje 255 eur API kreditů, takže pětinásobek dělá 1 275 eur, což je „aspoň zhruba v té kalkulaci“.

KronisLV napsal, že novinka řeší jednu z jeho nedávných výtek — teď prý Mistralu můžete dát peníze a dostat „realističtější využití“. Zůstaly mu ale dvě výhrady: mechanismus „Goal Blocked“, který podle něj dělá z Vibe nástroj, u kterého se musí ručně píchat, aby pokračoval v dlouhých úkolech, a chybějící rozumný režim mezi „Smart Approve“ a „Auto Approve“, který schvaluje cokoli. Na to dostal praktickou radu: nastavit `max_goal_token_budget` a `approval_timeout_seconds`, případně Vibe patchovat jako open source.

Jinde se řešilo, jestli jsou modely Mistralu konečně konkurenceschopné. warpspin se ptal, zda „kódovací modely už jsou na úrovni“, a dostal krátké „Ne“. simjnd naopak Mistral 5 Flash používá denně a píše, že není na úrovni Opus/Sol, ale je lepší než DeepSeek Flash, protože se mu lépe čte styl odpovědí; sosodev chválí Nano na domácí úkoly. tuvix by Max zaplatil jen za možnost použít předplatné s jakýmkoli nástrojem, cjbgkagh mu odpovídá, že Vibe už lze použít jako driver jinde, a frangonf upozorňuje, že Pro, Max i Team zahrnují zvlášť kvótu pro Vibe a zvlášť API. Komentář o „sovereignty“ a evropských pravidlech ochrany dat se zmiňuje v několika odpovědích.

Pointa diskuse je tedy jasná: lidé se nehádají o balík funkcí, ale o poměr ceny a limitů — a o to, zda je Mistral ochoten svou kvótu porovnat s konkurencí.
