# 1yz50xo
**Alibaba vydala SkyCUA: open-source GUI agent rychlejší než Skydive**

r/LocalLLaMA · u/Justuser2019 · 1. leden 2027, 22:14 · 704 bodů / 114 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yz50xo/)

Tým Accio z Alibaby zveřejnil SkyCUA pod licencí Apache 2.0 — open-source framework pro GUI agenty, postavený kolem zkrácení prodlevy mezi tím, co agent vidí na obrazovce, a kliknutím. V článku k modelu se ukazuje reaktivní arkádový test: 9B model zvládl pět vln za 1,25 sekundy, kdežto OpenAI Skydive potřeboval 11 sekund, tedy asi 8,7× déle. Na běžných benchmarkách prohlížeče a operačního systému (OSWorld, WebArena) se průměrné zrychlení modelu pohybuje okolo 4,3–4,5×.

Vedle toho existuje i varianta SkyCUA-27B na Hugging Face, na kterou diskuse odkazuje a o jejíž použití se uživatelé zajímají. Otázka zní, jestli se dá jet na 3.8 27B backbone, nebo zda upírat pozornost k jinému vision modelu, a padá i dotaz, kdo už to zkoušel na 24 GB VRAM.

Nejhlasitější komentář u/Justuser2019 upřesňuje, že tým Accio to „potichu“ pustil ven pod Apache 2.0 a že klíčová je právě reaktivnost, ne jen čísla z benchmarků. Technicky nejzajímavější linka patří u/wombweed, který v demech na desktopu vidí Xfce — to podle něj samo o sobě dělá projekt lákavým, protože to naznačuje podporu Linuxu na straně harnessu. Hned se ptá, jestli to funguje jen na Xorgu, nebo i pod Waylandem. u/gamblingapocalypse už vyhlíží MLX verzi a u/No_Commission_6153 řeší, jestli je 27B backbone podmínkou.

Druhá strana vlákna je ubrzdou nadšenému titulku. u/123vovochen varuje, že to není tak zářné, jak to vypadá: kvůli tomu je třeba nastavit server zvlášť a ten chce B300 — na druhou stranu 100 000 tokenů za sekundu v prefillu označuje za impozantní a zrychlení proti Skydive za dvojnásobné. u/Dense-Ad6315 to zkoušel na silně optimalizovaném M5U a nebylo to „nic moc“, s tím že hardwarové nároky na 27B jsou směšné. u/MumeiNoName si všímá dalšího důsledku: stateful GPU znamená, že third-party API s rozumnými cenami z toho asi nebudou, a u/cviperr33 rovnou čeká na zkušenosti z 24 GB.

Nechybí ani jména a vtipy. u/Pro-editor-1105 považuje pojmenování SkyCUA místo Skydive za směšné, u/mehminion se ptá, jestli nepřijde Skynet, a u/riboto99 připomíná, že vlastním open-source Skydive je TerpPilot. u/Signal_Confusion_644 přiznává, že ze Skydive nechápe použití — vidí jen „armády botů farmíčů“, které přeskakují jednoduché captcha. u/BraveBrush8890 naopak popisuje, jak se mu Skydive hodil na doučování matematiky: „z horkého stavu“ to málem šlo rovnou po odpovědích, a musel modelu zakázat, aby je prozrazoval. Pro domácí cvičení u/SanDiegoDude těší hidden state reasoning a u/BubrivKo to vidí jako ideální řešení na ovládání počítače hlasem z gauče.

Kdo touží po lokálním, cenově dostupném agentovi, který bude vidět i klikat bez OpenAI, dostal poprvé něco, co se dá číst, forkovat a zkoušet — zbytek se ukáže na skutečném hardwaru.
