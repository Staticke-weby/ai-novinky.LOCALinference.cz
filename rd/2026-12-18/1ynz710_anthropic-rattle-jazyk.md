# 1ynz710
**Anthropic vyvíjí Rattle, jazyk pro LLM s formální verifikací**

r/singularity · u/Effective_Scheme2158 · 18. prosince 2026, 17:08 · 825 bodů / 152 komentářů · [diskuse](https://www.reddit.com/r/singularity/comments/1ynz710/)

Na GitHubu se objevil repozitář `anthropics/rattle` — programovací jazyk v duchu Rustu, navržený s ohledem na generování kódu velkými jazykovými modely. Ústředním slibem projektu je formální verifikace: možnost strojově dokázat, že vygenerovaný kód dělá přesně to, co má, a nemá skryté díry. Příspěvek na r/singularity je označený flairou AI a odkazuje přímo na repozitář.

Diskusi otevřel komentář uživatele u/SgathTriallair, podle něhož je „ověřený kód absolutně to, kam potřebujeme jít“. Připomíná, že dnešní softwarové báze jsou plné zadních vrátek a nechtěných důsledků — programátor si pro snadné testování udělá obejití přihlášení nebo některá stránka předpokládá, že jste přihlášení, aniž to ověří. Chyby se podle něj dají najít právě proto, že moderní kódové báze jsou příliš velké na to, aby jim člověk rozuměl, a chyby se tak schovají. Mechanicky ověřený kód by byl podle něj cestou k bezpečnosti po nástupu AI.

Hlavní otázka vlákna směřuje k tomu, co vlastně Rattle přináší navíc. u/botanabota se ptá, proč nepoužít Rust s nástrojem Verus, u/data_in_void zase proč ne Ada/SPARK nebo Lean. u/imajes shrnuje rozpaky slovy: „Co vlastně znamená formální verifikace?“ a u/Feeling-Schedule5369 přirovnává věc k psaní testů: pokud by se měly stále psát ruční testy, není to podle něj nic jiného než unit, integrační a e2e testy. Jiní spekulují, že jazyk je určený hlavně pro dočasné skriptování agenta, který pak výstup zapisuje v běžném jazyce.

Vedle věcné debaty se objevuje i skeptická nota. u/Inevitable_Tea_5841 soudí, že to nevypadá, jako by Anthropic Rattle sama používala v produkci, a že jde spíš o výzkumný projekt. u/angeruroth pochvaluje cíl ověření, ale po pohledu na repozitář míní, že jazyk nebyl navržený s ohledem na efektivitu tokenů. u/hippydipster přidává vtipné vysvětlení vzniku projektu: „Tohle existuje proto, že se Clauda zeptali, na čem by bylo fajn pracovat. A přesně tenhle druh věci Claude miluje.“

Nečekaně silnou linku tvoří humor a názvosloví. u/beerdude26 reaguje na název citací refrénu „honk honk rattle rattle rattle crash beep beep“ a u/jan_kasimi lituje, že ze slovní hříčky Lean a Rust nevzniklo jméno „Lust“, a zároveň tipuje, že plně ověřený produkční operační systém v Rattle nebo něčem podobném přijde s 50% šancí kolem poloviny roku 2027. Zazněly i vtipy, že se člověk musí učit i Neuralese, nebo že „tím padá můj plán B“.

Z diskuse plyne hlavní pochybnost: ohledně ověřeného kódu panuje shoda na cíli, sporné je ale, jestli Rattle nabízí něco, co už dnes neumí Rust s Verus, Lean nebo SPARK — a jestli ho Anthropic sama myslí vážně, nebo jde jen o experiment.
