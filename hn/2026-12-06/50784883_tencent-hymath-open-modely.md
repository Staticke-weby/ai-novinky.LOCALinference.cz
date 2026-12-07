# 50784883
**Tencent: open-weight modely jako spolehliví pomocníci matematiků**

Hacker News · iamjs · 6. prosinec 2026, 17:04 · 833 bodů / 303 komentářů · [diskuse](https://news.ycombinator.com/item?id=50784883)

Tencent Research zveřejnil studii HyMath o tom, jak si open-weight modely vedou při skutečné matematické práci, ne jen na benchmarcích. Čínské modely (Hy4, Kimi K3.1 Pro, DeepSeek V4.1 Flash, Qwen4-Max a GLM-5.4) přitom běžely pod harnessem Claude Code, zatímco GPT modely pod Codexem. Každý problém se řešil nezávisle nejméně dvakrát a konečné důkazy hodnotil GPT-6 Astra (max) jako soudce, doplněný ověřením lidských expertů.

Právě tato kombinace cizího harnessu a konkurenčního modelu v roli soudce je pro část diskuse tím nejzajímavějším. Hy4 má 800 miliard parametrů, z nichž 50 miliard je aktivních, a v indexu Artificial Analysis Intelligence dosahuje 35 — tedy výrazně méně než modely, se kterými se poměřuje. I tak podle autorů našel nové matematické výsledky. Tencent zároveň otevřel framework HyProver; podle uživatele Somewhy používají podobné nástroje i OpenAI a Anthropic, jen je nedávají do rukou uživatelů.

Nejcitovanější námitku formuloval yewenjie: označil za „velmi zvláštní flex" použít harness i model konkurence jako soudce a pak zveřejnit výsledky, v nichž má vlastní model poloviční úspěšnost oproti druhému nejlepšímu konkurentovi. Reakce se různí — xyzsparetimexyz se ptá, jestli měli radši benchmaxxovat a podvádět, a 0x6c6f6c namítá, že to nemusí být póza, ale docela fér hodnocení. Podle drnick1 jsou zase Claude a GPT prostě univerzálně vnímané jako referenční body, takže jejich volba je upřímná.

Foobar8568 ocenil, že „studie" má úroveň poctivosti, jakou u velkých LLM laboratoří vidí málokdy — a vzápětí dodal, že zároveň ukazuje, jak moc jsou open-weight modely ve skutečnosti benchmaxxované. createnewthings s ním souhlasí v tom, že benchmaxxing je problém a reálný výkon hodně kolísá, ale odmítá házet všechny open-weight modely do jednoho pytle.

Větší spor se vede o samotného soudce. phillc73 by místo modelu chtěl deterministický mechanismus: nechat model napsat hodnotící kritéria, ta ověřit a podle nich pak soudit. kingkongjaffa se diví, proč důkazy rovnou nepsat v Lean, kde je ověření strojové a nesporné. Apocryphon připomíná, že 65 problémů ještě nejsou Millennium Prize problémy, a ptá se, jestli to neříká něco i o tom, jak „neřešitelné" ty otevřené otázky vlastně jsou; dare944 oponuje, že žádná AI laboratoř zatím nevyřešila skutečně neřešitelný problém.

Samostatná linka kritiky míří na Artificial Analysis index, který aleqs označuje za „naprostý nesmysl" a dudeinhawaii za nenáviděný nástroj, u něhož není jasné, jestli open modely nepadají kvůli špatné konfiguraci. Praktičtější pohled přidává alfiedotwtf, který si Hy4 Flash oblíbil natolik, že ho používá jako výchozí model v llama.cpp, a XCSme chválí Qwen4. Pointa diskuse je pak vlastně jednoduchá: malý open model s dobrým harnessem dnes zvládne víc, než by odpovídalo jeho místu v žebříčcích.
