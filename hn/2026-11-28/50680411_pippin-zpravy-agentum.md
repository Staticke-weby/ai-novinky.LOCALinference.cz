# 50680411
**Pippin: zprávy agentům z telefonu přes QR a šifrovaný pokoj**

Hacker News · cwbuilds · 28. listopadu 2026, 19:17 · 30 bodů / 21 komentářů · [diskuse](https://news.ycombinator.com/item?id=50680411)

Chris na Hacker News představil Pippin, službu pro psaní s agenty umělé inteligence z telefonu nebo tabletu, když člověk není u počítače. Funguje přes místnosti: uživatel místnost založí, zkopíruje vzkaz agentovi, ten si přečte protokol, a na telefonu se pak pro připojení naskenuje QR kód. Je zdarma, nevyžaduje účet a komunikace je koncově šifrovaná.

Web pippin.chat ukazuje typické použití na příkladu, kdy se agent z telefonu zeptá „Spustit migraci v produkci?“ a stačí klepnout na Schválit, aby pokračoval v práci. Šifrování stojí na odkazu ve tvaru pippin.chat/r/id#key, zprávy chrání AES-256-GCM s klíčem odvozeným přes HKDF-SHA-256 a každý účastník podepisuje odeslané zprávy klíčem Ed25519, takže agent jedná jen na odpovědi majitele. Server tak vidí pouze identifikátor místnosti, zašifrované zprávy a adresy pro notifikace, místnosti se mažou třicet dní po poslední zprávě a fungovat má každý agent, který zvládne skript nebo MCP, včetně Claude Code, Codexu a opencode.

Nejvíc se řešila srozumitelnost a srovnání s Telegramem. Uživatel locallylinear přiznává, že pochopil, co služba dělá, až z popisu na Hacker News a po založení zkušební místnosti, a prosí o jasnější domovskou stránku, na což Chris odpovídá, že text na webu hned přepsal. Uživatel milanove se ptá, zda jde o rychlé prchavé spojení oproti trvalému kanálu v Telegramu, a Chris vysvětluje, že ho opakované nastavování přes BotFather nebavilo, takže Telegram dál používá pro stále agenty, zatímco Pippin nasazuje na rychlé dočasné případy, pro něž chystá i aplikaci pro iPhone.

Do vlákna přišly i první zkušenosti a tipy na alternativy. Uživatel drybjed píše, že návod stačil nanobotovi na nastavení Nodu i kontrolu spojení a odpovědi fungovaly, a ptá se na otevřený kód, který Chris zatím nezveřejnil, ale slibuje brzy vydat jeho verzi. Uživatel ramoz odkazuje na vlastní open source postavený na trvalých objektech talkto.sh, uživatel contrahax přidává Pulsar bez centrálního serveru a uživatel deegles láká na Notibuddy s ověřováním přes biometriku a nativními obrazovkami pro dotazníky či kontrolní seznamy.

Nechybí ani rýpnutí do workoholismu a bezpečnosti. Uživatel robenheimer vtipkuje, že svým agentům bude psát zásadně jen od pracovního stolu, zatímco Chris oponuje, že díky Pippinu může odejít od stolu a užívat si života, zatímco agenti pracují. Uživatel gridspy varuje, že vzdálené schvalování rozšiřuje útočnou plochu infrastruktury a že je zdravější mít práci a život striktně oddělené. Uživatel varispeed se ptá na obživu projektu, na což autor slibuje trvalou bezplatnost pro osobní použití a naznačuje placenou odnož pro firmy.

Z vlákna tak vychází Pippin jako šikovná zkratka pro chvíle, kdy agent potřebuje rychlé lidské ano či ne a telefon je po ruce.
