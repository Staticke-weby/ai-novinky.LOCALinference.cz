# 1ye6k5k
**Carbon: model potlačení šumu, který vznikl s pomocí AI**

r/GeminiAI · u/suyashsngh250 · 6. prosince 2026, 10:59 · 1288 bodů / 78 komentářů · [diskuse](https://www.reddit.com/r/GeminiAI/comments/1ye6k5k/)

Autor hledal model na potlačení šumu, který by mohl provozovat na vlastním serveru, a našel open-source projekt DPDFNet od ceva-ip. Ten podle něj fungoval skvěle, ale měl dvě vady: velkou paměťovou stopu a zhruba šest procent vytížení CPU — což by při patnácti a více uživatelích server srazilo. Týden poté, co si koupil antigravity, se proto rozhodl zeptat modelu Carbon, jestli v kódu nevidí optimalizace. Podle svého popisu dostal odpověď, která ho „nechala v úžasu“: výsledek je šestkrát úspornější na CPU (pod jedno procento), s paměťovou stopou 15 MB, a autor ho shrnul jako nejlepší a nejefektivnější model svého druhu. Kód zveřejnil v repozitáři fast-dpdfnet.

Carbon podle něj našel dvě matematická vylepšení výpočtů a „divoký výpočetní trik“, který snižuje počet průchodů přes cache L2/L3. Jediný vlastní nápad, který autor přidal, byl návrh na úpravu SIMD operací — a ten prý přinesl jen třicetiprocentní zlepšení, tedy zlomek toho, co udělal model sám. Carbonu nedal nic než dataset a evaluace.

Nejvýše hodnocenou reakcí je lakonické u/IamNotGorbachev: „Pěkné využití AI.“ Větší část vlákna se ale točí kolem srovnání s hotovými řešeními. u/MorgrainX píše, že má self-hosted věci rád, ale tohle je prý pořád řádově horší než nvidia broadcast, který je také lokální. Jiní naopak oceňují, že někdo AI použil na něco jiného než na další testovací projekt v Blenderu nebo v robotice, a u/lolstuff autorovi doporučuje, aby si o podobných pokusech psal blog nebo točil videa.

Nejostřejší věcná námitka míří na důvěryhodnost čísel. u/Eastern_Bet678 se ptá, jak si model vede na datech, která nebyla ve vzorku, a dodává, že podobné modely „také rády podvádějí“. u/lukasgravel rozvádí totéž: eval set může odměnit změny, které se na jiné druhy šumu nepřenášejí, a ptá se, jestli šestinásobné zlepšení platí i mimo dodaná data. u/jcode777 navrhuje poslat optimalizace zpět do původního repozitáře, aby se daly dál udržovat.

Praktická část diskuse je plná dotazů na nasazení: půjde to v reálném čase jako efekt na mikrofon přes pipewire, v OBS místo nvidia broadcast, jako VST plugin, a hlavně jestli to funguje s Equalizer APO — na to se ptají hned dva lidé. u/Firepal64 se diví, proč nestačil RNNoise. u/bb70red doporučuje vyzkoušet Neon na „extra high“, který je podle něj v audio zpracování a pokročilé matematice o úroveň výš než Carbon, a zmiňuje, že ho použil na korekci místnosti. u/holdmyhanddummy přidává tip na Demucs od Meta pro oddělování nástrojů.

Nejsilněji ale zapůsobil komentář u/EdmontonLAD, bývalého přepisovače leteckého provozu: „Byla to nejhorší práce mého života. Desetisekundové klipy jsem musel poslouchat dvacetkrát a stejně jsem některá slova neslyšel. Tohle je fenomenální.“ Proti tomu stojí stížnost u/roiseeker, že už nemůže poslouchat ani jedno další video s těmi otřesnými zvukovými efekty.

Zůstává otevřená otázka, kterou nikdo ve vlákně nezodpověděl: jestli zlepšení obstojí i na nahrávkách mimo autorův dataset.
