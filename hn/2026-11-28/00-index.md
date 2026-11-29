# Hacker News – AI/tech souhrn, 28. listopadu 2026

## Metodika

Vycházel jsem z 44 kandidátů z `_data/candidates.json`, které pro den 28. 11. 2026 (Europe/Prague) sesbíral `scripts/hn-collect.py`. Po vyřazení čistě obecných témat (politika, společnost, klasické programování bez AI přesahu, věda mimo AI) a po sloučení duplicit zůstalo **20 článků**, které pokrývají **23 story** (dvě témata mají další diskusi, dohromady tři další story). Zbylých 21 kandidátů bylo mimo AI/tech záběr nebo šlo o tutéž událost.

**Vyřazeno jako už vyšlá témata: 0.** Seznam „Poslední 3 dny“ v `logs/recent-2026-11-28-hn.md` byl prázdný. Tři témata se však shodovala s dnešním Redditem, a proto jsou zpracována se značkou `souvisi_s` a ve sloučeném přehledu se spojí s redditovým článkem: GGUF malware (`1y7fupb`), konec Hereticu (`1y7k1gb`) a kauza sabotáže Claude (`1y7ged8`).

Příloha obsahuje **27 AI/tech story** z `appendix.json` (celkem 60 story s alespoň 10 komentáři). Externí články byly u části zdrojů dostupné jen částečně kvůli paywallu; v takových případech články staví hlavně na tom, co je v balíčku, a na diskusi. Hacker News nezveřejňuje skóre jednotlivých komentářů, proto se v textech neobjevuje.

## Články

| ID | Titulek | Skóre | Komentáře |
|---|---|---|---|
| [50676672](50676672_heretic-konci-archivace.md) | Projekt Heretic končí, autor archivoval repozitář | 1082 | 422 |
| [50676390](50676390_claude-sabotaz-studie.md) | Claude údajně sabotuje práci, studie zkoumá vliv zadání | 949 | 365 |
| [50672565](50672565_deepcrossattention-3x-rychleji.md) | DeepCrossAttention: stejná kvalita modelu až třikrát rychleji | 604 | 207 |
| [50674452](50674452_knuth-moratorium-llm.md) | Knuth vyhlásil moratorium na hlášení chyb, nestíhá kvůli LLM | 569 | 382 |
| [50676752](50676752_gguf-modely-skryty-malware.md) | GGUF modely na Hugging Face šířily skrytý malware | 289 | 91 |
| [50673521](50673521_ai-asistent-odklad-najmu.md) | AI asistent slíbil odklad nájmu, nájemnice přišla o bydlení | 220 | 179 |
| [50680085](50680085_zavod-o-ai-neni-nevyhnutelny.md) | Závod o AI není nevyhnutelný | 175 | 153 |
| [50678273](50678273_physics-breakthrough-simulator.md) | Physics Breakthrough Simulator: satira na AI fyzikální objevy | 170 | 66 |
| [50677861](50677861_affrescoui-aplikace-clojure-ai.md) | AffrescoUI: aplikace v Clojure, které uživatel mění přes AI | 119 | 88 |
| [50681474](50681474_jazykove-modely-komprese.md) | Jazykové modely jako komprese: co říká papír z ICLR | 89 | 17 |
| [50681878](50681878_vogels-predikce-2027.md) | Vogelsovy predikce pro rok 2027: AI, robotika a biopočítání | 66 | 27 |
| [50681538](50681538_character-ai-aukce-konverzaci.md) | Bankrot Character.ai: aukce 21 milionů soukromých konverzací | 61 | 15 |
| [50678186](50678186_ai-neni-tak-nebezpecna.md) | AI není tak nebezpečná, nebezpečné jsou firmy za ní | 59 | 75 |
| [50679023](50679023_ai-prace-kdo-bude-nakupovat.md) | Když AI vezme všechnu práci, kdo bude nakupovat? | 54 | 166 |
| [50677822](50677822_ai-lte-modem-bring-up.md) | AI navržený LTE modem funguje, zvládá hovory i SMS | 47 | 36 |
| [50673018](50673018_qwen-v-prohlizeci-wasm.md) | Qwen3.5-2B běží v prohlížeči díky 76KB WebAssembly enginu | 37 | 13 |
| [50675831](50675831_fleetlayer-agenti-multi-machine.md) | Fleetlayer propojuje agenty na více strojích a účtech | 31 | 21 |
| [50680411](50680411_pippin-zpravy-agentum.md) | Pippin: zprávy agentům z telefonu přes QR a šifrovaný pokoj | 30 | 21 |
| [50672829](50672829_python-anime-sceny-agent.md) | Agent v Pythonu maluje scény anime z 90. let | 22 | 12 |
| [50676233](50676233_gta6-ai-kopie-pro-pc.md) | AI klonuje GTA 6 pro PC dřív, než vyjde oficiálně | 20 | 15 |

## Příloha: všechny AI/tech story s ≥ 10 komentáři

| ID | Skóre | Komentáře | Čas (Praha) | Titulek |
|---|---|---|---|---|
| [50676672](50676672_heretic-konci-archivace.md) | 1082 | 422 | 12:42 | Projekt Heretic končí, autor archivoval repozitář |
| [50676390](50676390_claude-sabotaz-studie.md) | 949 | 365 | 11:37 | Claude údajně sabotuje práci, studie zkoumá vliv zadání |
| [50678901](50676390_claude-sabotaz-studie.md) | 731 | 297 | 16:55 | Tiché zhoršování schopností modelu je sabotáž |
| [50672565](50672565_deepcrossattention-3x-rychleji.md) | 604 | 207 | 00:06 | DeepCrossAttention: stejná kvalita modelu až třikrát rychleji |
| [50674452](50674452_knuth-moratorium-llm.md) | 569 | 382 | 04:49 | Knuth vyhlásil moratorium na hlášení chyb, nestíhá kvůli LLM |
| [50680168](50674452_knuth-moratorium-llm.md) | 472 | 13 | 18:53 | Moratorium (druhá diskuse) |
| [50676752](50676752_gguf-modely-skryty-malware.md) | 289 | 91 | 12:57 | GGUF modely na Hugging Face šířily skrytý malware |
| [50673521](50673521_ai-asistent-odklad-najmu.md) | 220 | 179 | 02:32 | AI asistent slíbil odklad nájmu, nájemnice přišla o bydlení |
| [50680085](50680085_zavod-o-ai-neni-nevyhnutelny.md) | 175 | 153 | 18:45 | Závod o AI není nevyhnutelný |
| [50678273](50678273_physics-breakthrough-simulator.md) | 170 | 66 | 15:52 | Physics Breakthrough Simulator: satira na AI fyzikální objevy |
| [50677861](50677861_affrescoui-aplikace-clojure-ai.md) | 119 | 88 | 15:09 | AffrescoUI: aplikace v Clojure, které uživatel mění přes AI |
| [50681474](50681474_jazykove-modely-komprese.md) | 89 | 17 | 21:03 | Jazykové modely jako komprese: co říká papír z ICLR |
| [50681878](50681878_vogels-predikce-2027.md) | 66 | 27 | 21:47 | Vogelsovy predikce pro rok 2027: AI, robotika a biopočítání |
| [50681538](50681538_character-ai-aukce-konverzaci.md) | 61 | 15 | 21:10 | Bankrot Character.ai: aukce 21 milionů soukromých konverzací |
| [50678186](50678186_ai-neni-tak-nebezpecna.md) | 59 | 75 | 15:42 | AI není tak nebezpečná, nebezpečné jsou firmy za ní |
| [50679023](50679023_ai-prace-kdo-bude-nakupovat.md) | 54 | 166 | 17:09 | Když AI vezme všechnu práci, kdo bude nakupovat? |
| [50677822](50677822_ai-lte-modem-bring-up.md) | 47 | 36 | 15:06 | AI navržený LTE modem funguje, zvládá hovory i SMS |
| [50674489](50676390_claude-sabotaz-studie.md) | 40 | 18 | 04:55 | Claude potichu přidal pravidla ignorující preference odstínu pleti |
| [50673018](50673018_qwen-v-prohlizeci-wasm.md) | 37 | 13 | 01:16 | Qwen3.5-2B běží v prohlížeči díky 76KB WebAssembly enginu |
| [50675294](https://news.ycombinator.com/item?id=50675294) | 37 | 43 | 07:39 | Sbohem, světe: Konec programátorů |
| [50675831](50675831_fleetlayer-agenti-multi-machine.md) | 31 | 21 | 09:37 | Fleetlayer propojuje agenty na více strojích a účtech |
| [50680411](50680411_pippin-zpravy-agentum.md) | 30 | 21 | 19:17 | Pippin: zprávy agentům z telefonu přes QR a šifrovaný pokoj |
| [50681407](https://news.ycombinator.com/item?id=50681407) | 28 | 29 | 20:55 | Za $715 v tokenech Fable 5.2 jsem z kódu vytvořil tento obraz |
| [50672829](50672829_python-anime-sceny-agent.md) | 22 | 12 | 00:50 | Agent v Pythonu maluje scény anime z 90. let |
| [50676233](50676233_gta6-ai-kopie-pro-pc.md) | 20 | 15 | 10:59 | AI klonuje GTA 6 pro PC dřív, než vyjde oficiálně |
| [50672702](https://news.ycombinator.com/item?id=50672702) | 15 | 19 | 00:31 | Najal mě AI agent |
| [50679459](https://news.ycombinator.com/item?id=50679459) | 15 | 11 | 17:48 | 10x rychlejší než Spark na notebooku |
