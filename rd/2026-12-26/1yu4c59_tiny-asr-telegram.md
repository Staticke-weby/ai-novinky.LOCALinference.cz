# 1yu4c59
**Tiny-ASR od Telegramu: rozpoznávání řeči pro 75 jazyků v ~30–38 MiB**

r/LocalLLaMA · u/ecolang · 26. prosinec 2026, 17:33 · 258 bodů / 35 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yu4c59/)

Telegram na Hugging Face vydal **tinyasr** — knihovnu pro rozpoznávání řeči a sadu kvantovaných INT4 modelů (s float32 checkpointy pro doladění). Jeden jazykový balík má kolem 30–38 MiB, po načtení zabírá zhruba 46 MB RAM a pokrývá 75 jazyků včetně variant písem. Knihovna je napsaná v Rustu s C API a WebAssembly, takže běží na mobilu, desktopu i v prohlížeči.

Stránka modelu slibuje přibližně 39× realtime na Samsung Galaxy Z Fold7, 120× realtime na Apple M5 Pro a 60× v Chromiu (obojí na čtyřech vláknech, v režimu druhého průchodu přes celý kontext, beam=4). Kromě streamování s průběžným přepisem umí dodávat interpunkci, velká písmena, časové značky slov, dělení dlouhých textů na odstavce (přes 700 KB model tinypar), Silero VAD a detekci konce promluvy. Přiložený je i tinylid — identifikace mluveného jazyka ze 78 jazyků postavená na 4bitovém encoderu Whisper-tiny, velká asi 4 MiB. Licence je GPLv3, modely se trénovaly hlavně na korpusu YODAS v3.

Autor příspěvku u/ecolang dodává, že na model narazil při hledání na Hugging Face a zaujalo ho, že „správně poznal i můj regionální dialekt“. u/FizlandDev to shrnul krátce: „38 MB, 75 jazyků, časové značky slov a WebAssembly — to je opravdu šílené,“ a chce to prý v nejbližších dnech vyzkoušet místo placení za Whisper API. Podobně uvažuje u/VladyslavKozak, podle něhož je šílené, kolik paměti si dnes dovolí běžné aplikace, když i plnohodnotné přepisy řeči už vejdou do prohlížeče.

Největší výhrada v diskusi je jazyková. u/lordtryalot píše, že model funguje skvěle, „pokud hledáte jen jeden jazyk“ — míchání jazyků prý podporované není a detektor jazyka slouží jen k výběru jednoho modelu před dekódováním. u/AssistantOriginal611 proto zůstává u Qwen3-ASR v dvojjazyčném režimu angličtina/čínština, kde se jazyky střídají uprostřed věty. Zároveň ale vidí smysl v roli „vždy zapnutého předního filtru“: s vestavěným VAD a detekcí konce promluvy poslat hotový segment těžšímu modelu jen tehdy, když je potřeba. Podobnou otázku klade u/musedkagent — jestli druhý průchod na dlouhé nahrávce přidává znatelnou latenci, než je při takovém zrychlení prakticky zdarma.

Kritika míří i na podmínky použití: u/cocktailpartyfixer nepotěšila kombinace copyleftové licence a „~30 MB na jazyk“ a u/RealMercuryRain, že ho GPL „trochu mrzí“. Jiní hlásí vlastní zkušenost — u/yay-iviss model vyzkoušel a napsal, že je „velmi dobrý, super lehký, kvalitou lepší než Whisper a mnoho jeho variant a realtime ukázka je velmi rychlá“. u/debackerl zůstává u Cohere Transcribe 2 Nano s poloviční chybovostí v angličtině a francouzštině, u/XccesSv2 naopak chválí rychlost a němčinu. u/tracagnotto se ptá, jestli jde o stejný model, který Telegram nasadil u přepisu hlasových zpráv — odpověď v diskusi nezazněla.

Pro každého, kdo chce přepis běžící přímo na zařízení bez GPU a s omezenou pamětí, je tinyasr velmi nízká vstupní cena.
