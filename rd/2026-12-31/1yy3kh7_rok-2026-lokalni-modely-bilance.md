# 1yy3kh7
**Rok 2026 v lokálních modelech: co vyšlo a co lidé čekali**

r/LocalLLaMA · u/jacek2023 · 31. prosinec 2026, 14:03 · 494 bodů / 72 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yy3kh7/)

Autor příspěvku se po roce vrátil ke svému loňskému seznamu přání pro lokální AI a bod po bodu ho odškrtal. Gemma 4 podle něj vyšla, Qwen 4 „alespoň částečně" také, i když i řada 3.x byla podle něj velkým milníkem. Mistral dodal několik modelů a ten poslední je podle autora opravdu dobrý, pravděpodobně díky pomoci od NVIDIA. Co se nepovedlo: GPT-OSS-2 nepřišel, nový Air od GLM také ne a DeepSeek nenabídl model pod 200 miliard parametrů, i když někteří lidé podle autora jeho Flash modely lokálně používají. LLaMA 5 vyšla, jen se přejmenovala na Muse Glimmer, a dostupné GPU jsou stále dražší — autor to končí strojovým „R.I.P. :)".

Co ho naopak zaskočilo, byl podle vlastních slov hlavní průlom v rychlosti lokální inference, konkrétně nové „vibe coded" enginy. Diskuse se tak rozdělila na dvě linky: co se opravdu stalo a co by si lidé přáli pro rok 2027.

Nejvíc hlasů v diskusi dostal přímočarý tip u/2muchnet42day: „2027: Astra 6.3 — úroveň Opus 5.6 v modelu pod 30B." Podobně míří i u/HilleriHiiri, který prosí, ať si autor přeje Gemmu 5 na začátek roku 2027, a u/thevegit0 doufající v Gemmu 5 v podání MoE.

O DeepSeeku se ale vedl spor. u/Holiday_Point_603 nesouhlasí s autorovým hodnocením: DS V4 Flash má 284B parametrů, ale díky nativnímu 4–8bitovému mixu se vejde výrazně pod 200 GB, což je podle něj lepší než 200miliardový model v nativních 8 nebo 16 bitech. Mistral dostal vlastní přezdívku dne — u/Signal_Confusion_644 ho označuje za „dort roku". A na chybějící GLM Air reagoval u/Jk2EnIe6kE5 tím, že GLM-5.3-Flash je jen jiné jméno, zatímco u/iMrParker vzpomíná na GLM 4.5 Air slovy, že „jednou odešel pro mléko a už se nevrátil".

Koncovka diskuse patří praktickým přáním na malé modely. u/geniusghost07 píše, že 30miliardový model, který spolehlivě zvládá agentní kódování na 12GB systému a nerozsype se při dlouhé session, by byl větší výhra než jakýkoli rekord v benchmarcích. u/PhotographyBanzai přiznává, že na 8GB GPU to byla dřina, ale konec roku přinesl světlé body: QAT a 1.58bitové modely, konkrétně Gemma-4 12B QAT a Bonsai 1.58 bit 27B. u/Mysterious_Stocks věří, že modely půjde pouštět i ze SSD a z CPU, nejen z VRAM a RAM.

Ne všichni jsou optimisté: u/d3xm0rg čeká, že rok 2027 bude temnější a ekosystém se posune směrem k zavřeným modelům, i když doufá, že se mýlí. Poznámka u/KnightOnShiningMotor, že autor jen vyjmenoval jména produktů, které předem nic neznamenají, zůstala s minusovým skóre.

Bilance je tedy smíšená: očekávané řady dorazily, ale největší pokrok přišel tam, kde ho nikdo nečekal — v rychlosti a efektivitě běhu.
