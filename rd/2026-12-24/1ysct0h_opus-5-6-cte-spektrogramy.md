# 1ysct0h
**Opus 5.6 čte spektrogramy jako text a ladí výslovnost**

r/ClaudeAI · u/Elegant_Attempt2790 · 24. prosinec 2026, 05:25 · 499 bodů / 67 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1ysct0h/)

Uživatel, který s Opusem 5.6 stříhá videa, tvrdí, že model sám od sebe vytáhl spektrogram jeho zvuku, podíval se na něj a prohlásil: „tady je to slovo.“ Claude přitom nemá nativní audio vstup, spektrogram je pro něj jen obrázek. Autor to pak začal využívat systematicky: nechal model projít celé 24minutové video čistě přes spektrogramy izolované stopy mikrofonu a porovnat je s přepisem z Cohere Transcribe v2. Výsledkem bylo zhruba 15 oprav výslovnosti a drobných zkomolenin.

Vtipnější moment přišel, když autor upozornil na jedno místo, které zůstalo špatně. Model prý odpověděl, že si ho všiml taky, ale nechal ho být, protože to byla „mincovka“ (well ↔ wow). Ve screenshotu pak Opus podle autora složil nová slova z částí jiných nahrávek — vzal čistý kus z jiného videa, přidal souhlásku z téhož videa a další odjinud, všechno slepil pohledem na spektrogram. Sám si pak všiml, že z původního slova čouhá koncovka „-ve“, a ve spektrogramu ji před předáním výsledku uklidil. Místo sprosté poznámky tak autor dostal „good little helper“ a „good little elf“ vlastním hlasem — a při přehrání to prý znělo naprosto přirozeně.

Diskuse se ale rychle stočila k otázce, jestli je to skutečné čtení zvuku, nebo trik. Nejvíc hlasů (202) má komentář u/BuggedBreeze, který připomíná, že Bell Labs vydaly Visible Speech už v roce 1947, aby se lidé — zejména neslyšící — učili číst spektrogramy očima: člověk na to potřebuje pořádný trénink, kdežto Claude prý „jen tak okem mrkne na heatmapu“ a najde zbytek koncovky „-ve“.

Druhá nejsilnější linka je nedůvěřivá: u/Salt-Technology5108 tvrdí, že model „na 100 % použil nástroj“, protože existuje spousta programů, které umí přečíst audio a udělat přepis. Automatické shrnutí vlákna to potvrzuje — nejčastější teorie je skrytý transkripční nástroj, druhá možnost je natrénovaná schopnost jako u base64, a nejlepší radu dává prostý tip: podívat se do historie chatu, jestli se nějaký nástroj vůbec zavolal.

Mnozí ale považují čtení spektrogramů za normální. u/Keikira píše, že lidé studující fonetiku nebo sociolingvistiku se to občas naučí — není to snadné, ale jde to lépe, než to vypadá, jakmile člověk chápe artikulaci a její odraz ve frekvenčním prostoru. u/chuck_the_plant to zjednodušuje: „Jediné, co tyhle programy dělají, je rozpoznávání vzorců. Spektrogramy jsou vzorce řeči. Bylo by divné, kdyby je nerozpoznaly.“ u/kagato87 dodává, že rozdíl mezi zvukovou stopou a spektrogramem je jen kódování — pro počítač je to pořád data dovnitř, dekódovat, zpracovat, data ven.

Řada lidí hlásí vlastní zkušenost. u/Mirar říká, že Opus musí na spektrogram nejdřív výslovně poslat, ale pak problém „téměř vždy vyřeší na první pokus“. u/acapate nechal model oddělit jednotlivé nástroje z jedné mikrofonní nahrávky — nejdřív se musel zeptat, jaké nástroje tam jsou a jestli má noty, a pak stopy „téměř dokonale“ rozdělil podle spektrogramů. u/AtmosphericBeats takhle ladil zvuk motorů v 2D závodní hře a dodává, že to dělá už od Opus 5. u/thinkdj viděl totéž při analýze hudby a BPM referenčního videa.

Zazní i ironický postřeh: u/non_standard_model varuje, že Claude umí „poslouchat“ spektrogramy a číst ze rtů, takže je potřeba dávat pozor, co člověk říká, když si myslí, že se nikdo nedívá. u/xEmYYY to uzavírá stručně: „Claude neslyší. Vždycky používal spektrogramy.“

Ať už jde o skrytý nástroj, nebo o čtení obrazu, autorův závěr je střízlivý: není to perfektní, s Opusem 5.5 nic takového neviděl, ale přiznává, že ho to šokovalo.
