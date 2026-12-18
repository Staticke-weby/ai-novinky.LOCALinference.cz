# 50942394
**Keycloak: obcházení autentizace a převzetí účtu**

Hacker News · mahmoudimus · 17. prosinec 2026, 21:44 · 318 bodů / 92 komentářů · [diskuse](https://news.ycombinator.com/item?id=50942394)

Keycloak musí okamžitě dostat záplatu kvůli zranitelnosti CVE-2026-127227, která umožňuje obcházení přihlášení a převzetí účtu. Podle uživatele gmolaire se problém týká jen realemů, které používají identity brokering — tedy přihlašování přes jiného poskytovatele, jako je Google nebo Entra ID — a podle diskuse zasahuje také passkeys. Oprava je ve verzi Keycloak 26.8.3, vydané 15. prosince, a podle gmolaire neexistuje žádný workaround.

Zmínku o passkeys potvrzuje i uživatel dijit: bug prý umožňuje „přepnout uživatele“, což je podle něj brutální zjištění pro někoho, kdo federované přihlašování používá intenzivně a právě ve své organizaci zavedl passkeys. Uklidňuje jen částečně, že pokud instance slouží výhradně interně, není situace tak děsivá, jak se na první pohled zdá — stále je to ale vážné.

Velká část vlákna se točí kolem zmatku v oficiálních dokumentech. Uživatel zmmmmm se ptá, proč všechny verze v kolonce „Affected Products“ na NVD stojí jako „Unaffected“, a floating-io přiznává, že se v tom ztrácí: Red Hat ve svém erratu mluví o verzi 26.4.19, zatímco jinde se píše o opravě v 26.8.x. alasr odhaduje, že starší, ještě podporované verze jsou bezpečné a problém se týká novějších řad 26.7 a 26.8. Pomohlo až upozornění m4ck_, že CVE je uvedené na stránce vydání Keycloak 26.8.3, a alasr doporučuje projít celý seznam oprav v tomto vydání a aktualizovat co nejdřív.

Jiná linka diskuse řeší, koho se to vlastně dotýká. mushufasa se ptá, jestli Keycloak používají i jiné běžné služby, a horsawlarway odpovídá, že dost míst ho provozuje pod cizí značkou — je to podle něj perfektní open-source nástroj od Red Hatu, dnes spravovaný CNCF, který najdeš u několika tisíc menších webů, aniž bys tušil, že pod pokličkou běží právě on. floating-io si myslí, že hodnocení 9,6 je na možnost převzít komukoli účet příliš nízké, a diví se, proč to není kolem dvacítky.

Kdo hledá alternativy, dostane od bbrkse doporučení na Authentik (byť jen z homelabu s patnácti aplikacemi přes OIDC), kdežto olavgg tvrdí, že alternativy není třeba, protože Keycloak je extrémně dobrý a zdarma. Náladu dobře shrnuje c0l0, kterému se některé dny líbí domácí Basic Authentication přes HTTPS, a fHrův stručný komentář „no tak to je v háji“. Zbytek je spíš meta: circularfoyers namítá, že původní titulek tvrdil aktivní zneužití, což podle něj žádný zdroj nepotvrzuje, a UnlockedSecrets oponuje, že když je patch venku a LLM dokážou reverzně inženýřit opravu během minut, rozdíl mezi zveřejněním a aktivním zneužitím už téměř neexistuje.
