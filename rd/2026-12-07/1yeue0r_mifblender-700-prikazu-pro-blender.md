# 1yeue0r
**MifBlender dal Claudovi 700 příkazů pro Blender. Konec tichých chyb v 3D**

r/ClaudeAI · u/Mifsopo_ · 7. prosinec 2026, 05:51 · 323 bodů / 55 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yeue0r/)

Většina spojení AI s Blenderem funguje tak, že agent píše surový `bpy` skript, který se mezi verzemi rozbije a selhává potichu. MifBlender jde opačnou cestou: přes 700 typovaných příkazů, které kontrolují své vstupy, odmítnou špatné volání s vysvětlením a hlásí, co se vlastně změnilo. Pokrývají modelování, UV, PBR, pečení textur, rigging, animace, částice a fyziku, geometry nodes, render i export.

Nástroj běží na Blenderu 3.6 až 5.3, testovaný na šesti buildech, na Windows a díky přispěvatelům i na macOS s Apple Siliconem. Umí exportovat herní FBX, glTF a USD pro Unreal, Unity a Godot. Instaluje se jako plugin do Claude Code přes `/plugin marketplace add mifsopo1/MifBlender` a funguje i s libovolným MCP klientem. Autor na něm strávil zhruba pět měsíců, převážně s Claude Code — každý příkaz projde testem na šesti verzích Blenderu a když Claude narazí na něco, co příkaz neumí, z té mezery vznikne příkaz další.

Diskuse se nejdřív nesla v chvále. Uživatel u/MurkyDoor2737 napsal, že doufá, že autor dostane všechno uznání, které si zaslouží, a u/kalai_arasi21 to označil za „vážně působivé" — přeměnit stovky příkazů Blenderu na něco, co LLM dokáže použít, je podle něj jiná liga kreativity. u/ru5ter ale přidal střízlivou poznámku: je to poctivá práce, ne „slop", nicméně bude záležet jen na tom, jestli to autor udrží dlouhodobě.

Pak přišla technická kritika. u/Legal_Ad2945 si všiml, že drátěný model ve videu na GitHubu vypadá „strašně neoptimalizovaně" vzhledem k dosažené kvalitě, a další ukázky jsou prý ještě horší. Ptal se, jestli v sadě není příkaz, kterým by Claude geometrii po dokončení uklidil, a uzavřel, že tohle „v žádném případě není game-ready". Autor reagoval, že šlo o uspěchaný model pro game jam, a pak svůj vlastní nástroj použil — síť s 248 tisíci trojúhelníky stáhl na 34 tisíc a doložil to srovnáním před a po.

Objevil se i vtipný střet o vzhled. u/Revelation12Studios poznamenal, že to vypadá jako něco z roku 2003, jenže model vychází z reálné soupravy osackého metra z let 1993–2003, takže trefa. Zato nejníže hodnocené komentáře přišly od zkušených blenderistů: podle u/Ok-Strength696 by totéž zvládl za dva týdny a líp, a u/beenyweenies dodal, že by stačilo měsíc se Blender učit a čtrnáct dní stavět — „nepotřebujeme cpát Claude do každého koutu lidské existence".

Proti tomu stojí hlas z praxe: u/skyinthepi3 používal nástroj od předchozí noci na vlastní vedlejší 3D práci a je nadšený, protože vyřešil problémy, na kterých agenti trávili hodiny s minimálním pokrokem. A u/ikrasnopolsky se ptal na praktickou stránku MCP — jestli 700 příkazů jde routovat přes pár meta-nástrojů nebo vyhledávání, aby Claude nespálil polovinu kontextového okna na schémata ještě před prvním tahem.
