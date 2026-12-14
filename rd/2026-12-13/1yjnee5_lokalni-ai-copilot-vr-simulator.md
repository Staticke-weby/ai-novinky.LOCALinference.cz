# 1yjnee5
**Sto procent lokální kopilot pro VR simulátor: STT, Qwen4, rozhodovací model a TTS**

r/LocalLLaMA · u/namjuu_ka09114 · 13. prosince 2026, 06:36 · 391 bodů / 64 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yjnee5/)

Autor, který vyhořel na svém hlavním projektu, si jako odpočinkovou odbočku složil MVP simulátoru letu ve stylu Gundam pro VR. Cílem nebyl chatbot v kokpitu, ale kopilot, který v reálném čase ovládá vrstvy HUD, přebírá řízení a pomáhá v boji — a celý běží lokálně, bez jediného cloudového API. Pipeline stojí na převodu řeči na text, modelu Qwen4, rozhodovacím modelu OpenDecider 4B a Qwen3-TTS.

Zátěž je rozdělená mezi jeden pracovní stroj a dvě ESXi virtuálky. Hlavní PC pohání Unity (URP), Meta Quest 3 a dva joysticky; uvnitř je Ryzen 9 7900X, 48 GB RAM, moddovaná 32GB RTX 4080 pro samotnou hru a RTX 5060 s Blackwell FP8 akcelerací pro OpenDecider 4B. První VM s Ryzen 9 9900X, 32 GB RAM a RTX 5090 servíruje přes SGLang 4bitově kvantizovaný Qwen4, druhá s Ryzen 9 9950X, 24 GB RAM a RTX 3090 hostuje v Dockeru faster-whisper a Qwen3-TTS. Rozdělení má udržet latenci v rychlé VR smyčce dost nízko.

Ve hře kopilot poslouchá korejské hlasové povely, přes STT a LLM mapuje záměr na akce, za letu přepíná taktické vrstvy HUD a každý pokyn potvrdí hlasem. Během protivzdušné obrany hlásí varování RWR a přilétající hrozby, při hrozbě nárazu do terénu nebo zásahu raketou na chvíli přebírá řízení a provede automatický úhybný manévr. K tomu běží AI řízená interceptce raket systémy CIWS a multi-target auto lock-on. Autor už zkoušel i napojení OpenBCI, které má do rozhodování přinášet hráčův EEG stav — na desktopu funguje, ale v headsetu se do signálu míchají artefakty z pohybů krku, které teprve filtruje.

Nejvíc rezonoval dojem z videa. Uživatel o0genesis0o napsal, že by z toho „asi vyzvracel žaludek", ale zároveň je to „nejkrásnější věc, kterou jsem za dlouho viděl" — kokpit prý vypadá jako scény z novějších filmů UC Gundam, něco jako Hathaway. Diví se, proč žádná z velkých Gundam her takový pohled a hratelnost nemá, a indie hru by si zahrál i bez AI. Uživatel Tatalebuj se rozplýval hlavně nad momentem, kdy se objeví „AI Mode enabled" a rozjede se bleskově rychlé uhýbání a útok; hned k tomu přidal nápad levelovat Gundamy v různých dovednostech, aby byly smrtelnější proti konkrétním nepřátelům.

Technická část diskuse řeší latenci. RevolutionaryLock535 navrhuje předrenderovat urgentní hlášky, třeba varování před raketou, jednou stejnou TTS a při zásahu rozhodovacího modelu jen přehrát hotový klip — ušetří se tím celý round trip přesně ve chvíli, kdy na latenci záleží, a Qwen3-TTS zůstane jen na „povídání". Plane-Astronomer1376 chválí rozdělení reaktivních věcí na OpenDecider 4B, aby pomalý decode nezastavil boj, a doporučuje fixní prefix system promptu a malé JSON schéma pro výstupy nástrojů. Overanalystive doporučuje na STT parakeet v3, který mu běžel s výrazně nižší latencí a potřebuje kolem 4 GB VRAM.

Ozvali se i lidé s vlastními projekty. Stunning_Mast2001 by rozhodovací model udělal adaptivní na chování hráče, takže by po pár kolech měl každý jinou AI. Jiný popisuje stejný princip ve strategické hře — model navrhne akci, tvrdá pravidla rozhodnou, co je legální — a ptá se, jestli autor musel stavět podobné rulesety. Zazněla i otázka, proč Unity a ne Unreal Engine, a philmarcracken dodal, co se stane, když bude napůl opilý křičet „줴줴이야".

Pro čtenáře je to hlavně ukázka, že plně lokální pipeline dnes utáhne i akční VR smyčku — když se modely rozdělí podle úlohy a hardwaru.
